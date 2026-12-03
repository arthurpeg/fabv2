"""Mesure de structure de marché autour du passage des actions Nasdaq en 23/5 (avenant B du n° 26).

Descriptif, hors compteur. Ne calcule JAMAIS de moyenne d'un rendement signé, de prix, de signal ni de P&L :
seulement des volumes, des sommes de carrés de rendements 1 min et des spreads (contrôles permis sur une réserve).

Indicateurs par séance Globex (18:00 → 17:00 ET, datée du jour où elle finit) :
  K1 part de la variance réalisée 21:00 → 04:00 ET        K2 part du volume 21:00 → 04:00
  K3 log(RV 21:00-21:30 / RV 20:30-21:00)                 K4 part de la variance réalisée 9:30 → 10:00
  K5 (sur la période) Σ r²(16:00 → 9:30) / Σ r²(16:00 → 16:00)
  K6 spread médian en ticks 21:00 → 04:00 (bbo Databento seulement)

Usage :
  uv run python run_rupture_23_5.py                          # référence 2025-01-02 → 2026-11-03
  uv run python run_rupture_23_5.py --lecture 2027-03-31 --D 2026-12-07
"""
from __future__ import annotations

import argparse
from pathlib import Path

import sys

import numpy as np
import pandas as pd

TZ = "America/New_York"
REF_DEBUT, REF_FIN = "2025-01-02", "2026-11-03"
JONCTION = pd.Timestamp("2026-08-29").date()  # Databento jusqu'au 2026-08-28, LSE ensuite
LECTURES = {"2027-03-31", "2027-12-31", "2028-02-29", "2029-08-31", "2031-08-29"}
MIN_BARRES = 1200
TICK = 0.25
OUT = Path("results/rupture_23_5")
REPORT = Path("reports/rupture_23_5_reference.md")

# demi-heures depuis 18:00 ET : 0 = 18:00-18:30 … 45 = 16:30-17:00
B_NUIT = range(6, 20)  # 21:00 → 04:00
B_2030, B_21 = 5, 6
B_OUV = 31  # 9:30-10:00


def charger(fin: str) -> pd.DataFrame:
    db = pd.read_parquet("cache/NQ_adj.parquet", columns=["close", "volume"])
    lse = pd.read_parquet("cache/lse/NQ_lse_1m.parquet", columns=["close", "volume"])
    out = []
    for src, d in (("databento", db), ("lse", lse)):
        d = d.copy()
        d.index = d.index.tz_convert(TZ)
        d["seance"] = (d.index + pd.Timedelta(hours=6)).date
        d["src"] = src
        out.append(d)
    db, lse = out
    d = pd.concat([db[db.seance < JONCTION], lse[lse.seance >= JONCTION]])
    d = d[(d.seance >= pd.Timestamp(REF_DEBUT).date()) & (d.seance <= pd.Timestamp(fin).date())]
    return d.sort_index()


def par_seance(d: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    d = d.copy()
    m = (d.index.hour * 60 + d.index.minute - 18 * 60) % (24 * 60)
    d["b"] = m // 30
    d = d[d.b <= 45]
    d["r"] = np.log(d.close).groupby(d.seance).diff()  # 1er rendement de séance exclu (NaN)
    d["r2"] = d.r**2
    n = d.groupby("seance").size()
    ok = n[n >= MIN_BARRES].index
    d = d[d.seance.isin(ok)]
    rv = d.pivot_table(index="seance", columns="b", values="r2", aggfunc="sum").reindex(columns=range(46)).fillna(0)
    vol = d.pivot_table(index="seance", columns="b", values="volume", aggfunc="sum").reindex(columns=range(46)).fillna(0)
    k = pd.DataFrame(index=rv.index)
    k["K1"] = rv[list(B_NUIT)].sum(axis=1) / rv.sum(axis=1)
    k["K2"] = vol[list(B_NUIT)].sum(axis=1) / vol.sum(axis=1)
    with np.errstate(divide="ignore"):
        k["K3"] = np.log(rv[B_21] / rv[B_2030]).replace([np.inf, -np.inf], np.nan)
    k["K4"] = rv[B_OUV] / rv.sum(axis=1)
    k["src"] = d.groupby("seance").src.first()
    return k, rv, vol


def k5(d: pd.DataFrame) -> float:
    """Σ r²(16:00 → 9:30) / Σ r²(jour plein), nuits de roulement LSE exclues (règle du n° 26)."""
    t = d.index
    hm = t.hour * 100 + t.minute
    cl = d.close[hm == 1559]
    op = d.close[hm == 929]  # clôture de 9:29 ≈ ouverture 9:30
    cl.index, op.index = cl.index.date, op.index.date
    j = pd.DataFrame({"cl": cl.groupby(level=0).last(), "op": op.groupby(level=0).last()}).dropna()
    nuit = np.log(j.op / j.cl.shift(1))
    plein = np.log(j.cl / j.cl.shift(1))
    # roulement LSE : saut > 0,6 % à 18:00 entre le 7 et le 22 de mars / juin / sept. / déc.
    lse = d[d.src == "lse"]
    g = lse[(lse.index.hour == 18) & (lse.index.minute == 0)]
    excl = set()
    for ts, row in g.iterrows():
        prev = lse.close[:ts - pd.Timedelta(minutes=1)]
        if len(prev) and ts.month in (3, 6, 9, 12) and 7 <= ts.day <= 22:
            if abs(row.close / prev.iloc[-1] - 1) > 0.006:
                excl.add((ts + pd.Timedelta(hours=6)).date())
    garde = ~j.index.isin(excl)
    return float((nuit[garde] ** 2).sum() / (plein[garde] ** 2).sum())


def k6(debut: str, fin: str) -> pd.Series:
    b = pd.read_parquet("cache/databento_bbo/NQ_v0_bbo1m.parquet", columns=["bid_px_00", "ask_px_00"])
    b.index = b.index.tz_convert(TZ)
    b["seance"] = (b.index + pd.Timedelta(hours=6)).date
    b = b[(b.seance >= pd.Timestamp(debut).date()) & (b.seance <= pd.Timestamp(fin).date())]
    h = b.index.hour
    b = b[(h >= 21) | (h < 4)]
    s = (b.ask_px_00 - b.bid_px_00) / TICK
    s = s[(s > 0) & (s < 100)]
    return s.groupby(b.seance[s.index]).median()


def nw_t(x: pd.Series, lags: int = 5) -> tuple[float, float]:
    x = x.dropna().to_numpy()
    n = len(x)
    e = x - x.mean()
    v = e @ e / n
    for l in range(1, lags + 1):
        v += 2 * (1 - l / (lags + 1)) * (e[l:] @ e[:-l]) / n
    return x.mean(), x.mean() / np.sqrt(v / n)


def reference() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    d = charger(REF_FIN)
    k, rv, vol = par_seance(d)
    k["K6"] = k6(REF_DEBUT, REF_FIN)
    k.to_csv(OUT / "reference_seances.csv")
    prof = pd.DataFrame({
        "debut_ET": [f"{(18 * 60 + 30 * b) // 60 % 24:02d}:{(30 * b) % 60:02d}" for b in range(46)],
        "part_variance": (rv.div(rv.sum(axis=1), axis=0)).median().values,
        "part_volume": (vol.div(vol.sum(axis=1), axis=0)).median().values,
    })
    prof.to_csv(OUT / "reference_profil.csv", index=False)
    v5 = k5(d)
    # concordance des sources sur 2026-01 → 2026-08-28 (mêmes séances, Databento contre LSE)
    db = pd.read_parquet("cache/NQ_adj.parquet", columns=["close", "volume"])
    ls = pd.read_parquet("cache/lse/NQ_lse_1m.parquet", columns=["close", "volume"])
    conc = {}
    for nom, x in (("databento", db), ("lse", ls)):
        x = x.copy(); x.index = x.index.tz_convert(TZ)
        x["seance"] = (x.index + pd.Timedelta(hours=6)).date; x["src"] = nom
        x = x[(x.seance >= pd.Timestamp("2026-01-05").date()) & (x.seance < JONCTION)]
        conc[nom] = par_seance(x)[0]
    c = conc["databento"].join(conc["lse"], rsuffix="_lse", how="inner")

    lignes = [
        "# Passage du Nasdaq en 23/5 : profil de référence du NQ (avant la rupture)",
        "",
        "*2026-12-03. Descriptif, hors compteur. Avenant B du [n° 26](../PREREGISTRATION_26.md). "
        f"Code : [run_rupture_23_5.py](../run_rupture_23_5.py). Séances {REF_DEBUT} → {REF_FIN} "
        "(Databento jusqu'au 2026-08-28, London Strategic Edge ensuite), toutes déjà explorées. "
        "Aucun rendement signé n'est moyenné : volumes et carrés de rendements 1 min seulement.*",
        "",
        f"Séances gardées : {len(k)} (≥ {MIN_BARRES} barres) ; dont LSE : {(k.src == 'lse').sum()}.",
        "",
        "## Indicateurs de référence",
        "",
        "| Indicateur | Médiane | Moyenne | Écart-type par séance |",
        "|---|---|---|---|",
    ]
    noms = {"K1": "K1 part de variance 21:00 → 04:00", "K2": "K2 part de volume 21:00 → 04:00",
            "K3": "K3 log(RV 21:00-21:30 / RV 20:30-21:00)", "K4": "K4 part de variance 9:30 → 10:00",
            "K6": "K6 spread médian 21:00 → 04:00 (ticks, Databento ≤ 2026-08-28)"}
    for kk, lab in noms.items():
        x = k[kk].dropna()
        lignes.append(f"| {lab} | {x.median():.4f} | {x.mean():.4f} | {x.std():.4f} |")
    lignes += [f"| K5 Σ r² nuit 16:00 → 9:30 / Σ r² jour plein (sur la période) | {v5:.4f} | | |", ""]
    lignes += [
        "## Concordance Databento / LSE (2026-01-05 → 2026-08-28, mêmes séances)",
        "",
        "| Indicateur | Moyenne Databento | Moyenne LSE | Corrélation par séance |",
        "|---|---|---|---|",
    ]
    for kk in ("K1", "K2", "K3", "K4"):
        lignes.append(f"| {kk} | {c[kk].mean():.4f} | {c[kk + '_lse'].mean():.4f} | {c[kk].corr(c[kk + '_lse']):.3f} |")
    lignes += [
        "",
        f"Séances communes : {len(c)}. Si une source diffère nettement, les lectures M1 / M2 (LSE) se comparent "
        "à la référence LSE seule (2026-01 → 2026-11-03), pas au mélange.",
        "",
        "## Profil médian par demi-heure (heure de New York)",
        "",
        "| Début | Part de variance | Part de volume |",
        "|---|---|---|",
    ]
    for _, r in prof.iterrows():
        mark = " ←" if r.debut_ET in ("20:30", "21:00", "09:30") else ""
        lignes.append(f"| {r.debut_ET}{mark} | {r.part_variance:.4f} | {r.part_volume:.4f} |")
    lignes += ["", "Sorties : `results/rupture_23_5/reference_seances.csv`, `reference_profil.csv`.", ""]
    REPORT.write_text("\n".join(lignes), encoding="utf-8")
    print("\n".join(lignes[:30]))
    print(c[["K1", "K1_lse", "K2", "K2_lse"]].describe().loc[["mean", "count"]])


def lecture(fin: str, D: str) -> None:
    if fin not in LECTURES:
        raise SystemExit(f"date de lecture non pré-enregistrée : {fin} (permises : {sorted(LECTURES)})")
    if pd.Timestamp.today().normalize() < pd.Timestamp(fin):
        raise SystemExit(f"lecture {fin} : la date n'est pas encore atteinte")
    ref = pd.read_csv(OUT / "reference_seances.csv", index_col=0)
    d = charger(fin)
    d = d[d.seance >= pd.Timestamp(D).date()]
    k, _, _ = par_seance(d)
    lignes = [f"# Lecture {fin} (D = {D}) : {len(k)} séances après D", "", "| Ind. | Réf. | Après D | Écart | t NW |", "|---|---|---|---|---|"]
    for kk in ("K1", "K2", "K3", "K4"):
        m, t = nw_t(k[kk] - ref[kk].mean())
        lignes.append(f"| {kk} | {ref[kk].mean():.4f} | {k[kk].mean():.4f} | {m:+.4f} | {t:.2f} |")
    lignes.append(f"| K5 | (voir référence) | {k5(d):.4f} | | |")
    print("\n".join(lignes))
    (OUT / f"lecture_{fin}.md").write_text("\n".join(lignes), encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--lecture")
    ap.add_argument("--D")
    a = ap.parse_args()
    if a.lecture:
        lecture(a.lecture, a.D)
    else:
        reference()
