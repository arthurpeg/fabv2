# Suivi P&L des books FTMO (démo), au 15/12/2026 20:00 ET

Tous les essais FTMO sont additionnés comme un seul compte de 10 000 $ par book (tailles calculées sur ce nominal). Source : `live/etat/<book>/trades.csv` et `compte.json`.

**Total A + B : -679.91 $ de trading** sur 37 trades (2 × 10 000 $ → 19,320.09 $) ; résultat FTMO virtuel -347.60 $.

### Dix dernières journées FTMO ($)

| Jour | A | B | total |
|---|---|---|---|
| 2026-12-02 | -249.78 | -32.49 | -282.27 |
| 2026-12-03 | +487.91 | +490.21 | +978.12 |
| 2026-12-04 | -250.74 | -291.11 | -541.85 |
| 2026-12-07 | -253.24 | +171.87 | -81.37 |
| 2026-12-08 | +490.96 | +408.75 | +899.71 |
| 2026-12-09 | -250.39 | +0.00 | -250.39 |
| 2026-12-10 | -252.08 | -99.93 | -352.01 |
| 2026-12-11 | -249.55 | -66.42 | -315.97 |
| 2026-12-14 | -233.17 | +0.00 | -233.17 |
| 2026-12-16 | -3.98 | +0.00 | -3.98 |

## Book A (mom)

- **P&L cumulé, tous essais : -1,513.87 $** (-15.14 %) sur 21 trades, du 15/11/2026 au 15/12/2026
- Compte continu : 8,486.13 $ ; plus gros creux -1,513.87 $ (-15.14 %)
- Trades gagnants 24 % ; R net moyen -0.30 ; sorties : SL 14, TP 4, heure 3

| Stratégie | Trades | P&L ($) | R net moyen | Spread entrée (pts) | Spread sortie (pts, max) | Glissement entrée (pts) |
|---|---|---|---|---|---|---|
| mom | 21 | -1,513.87 | -0.30 | 1.88 | 1.85 (2.35) | +0.26 |

Spread et glissement en points d'indice (1,5 pt supposé dans le backtest) ; glissement > 0 = exécuté plus cher que le prix affiché.

| Essai MT5 | Trades | P&L ($) | Période |
|---|---|---|---|
| 511480419 | 4 | -1,001.26 | 15/11 → 18/11 |
| 531542597 | 17 | -512.61 | 20/11 → 15/12 |

- **Compte FTMO virtuel** : éval, cycle -0.04 % (meilleur jour +0.00 %), évals achetées 3, rewards 0 (0.00 $) → **résultat FTMO virtuel -260.70 $** (rewards − frais d'éval)
  - 2026-11-19 éval perdu (-10.01 %) → nouvelle éval virtuelle (79 €)
  - 2026-12-15 éval perdu (-5.09 %) → nouvelle éval virtuelle (79 €)

## Book B (3n + M2)

- **P&L cumulé, tous essais : +833.96 $** (+8.34 %) sur 16 trades, du 17/11/2026 au 11/12/2026
- Compte continu : 10,833.96 $ ; plus gros creux -728.80 $ (-6.94 %)
- Trades gagnants 50 % ; R net moyen +0.21 ; sorties : heure 7, SL 5, TP 4

| Stratégie | Trades | P&L ($) | R net moyen | Spread entrée (pts) | Spread sortie (pts, max) | Glissement entrée (pts) |
|---|---|---|---|---|---|---|
| 3n | 11 | +495.57 | +0.14 | 1.94 | 1.84 (1.95) | -0.15 |
| M2 | 5 | +338.39 | +0.37 | 1.45 | 1.45 (1.45) | +0.00 |

Spread et glissement en points d'indice (1,5 pt supposé dans le backtest) ; glissement > 0 = exécuté plus cher que le prix affiché.

| Essai MT5 | Trades | P&L ($) | Période |
|---|---|---|---|
| 541521340 | 13 | +1,000.31 | 17/11 → 07/12 |
| 510371967 | 3 | -166.35 | 10/12 → 11/12 |

- **Compte FTMO virtuel** : financé, cycle -1.66 % (meilleur jour +0.00 %), évals achetées 1, rewards 0 (0.00 $) → **résultat FTMO virtuel -86.90 $** (rewards − frais d'éval)
  - 2026-12-08 éval n° 1 validée → financé
