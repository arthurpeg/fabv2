# Suivi P&L des books FTMO (démo), au 07/12/2026 03:00 ET

Tous les essais FTMO sont additionnés comme un seul compte de 10 000 $ par book (tailles calculées sur ce nominal). Source : `live/etat/<book>/trades.csv` et `compte.json`.

**Total A + B : -424.10 $ de trading** sur 27 trades (2 × 10 000 $ → 19,575.90 $) ; résultat FTMO virtuel -260.70 $.

### Dix dernières journées FTMO ($)

| Jour | A | B | total |
|---|---|---|---|
| 2026-11-24 | -256.35 | +0.00 | -256.35 |
| 2026-11-25 | -271.37 | -248.18 | -519.55 |
| 2026-11-26 | +0.00 | -12.67 | -12.67 |
| 2026-11-27 | +93.24 | +484.64 | +577.88 |
| 2026-11-30 | -50.35 | +0.00 | -50.35 |
| 2026-12-01 | +488.97 | +0.00 | +488.97 |
| 2026-12-02 | -249.78 | -32.49 | -282.27 |
| 2026-12-03 | +487.91 | +490.21 | +978.12 |
| 2026-12-04 | -250.74 | -291.11 | -541.85 |
| 2026-12-07 | -253.24 | +171.87 | -81.37 |

## Book A (mom)

- **P&L cumulé, tous essais : -1,015.66 $** (-10.16 %) sur 15 trades, du 15/11/2026 au 06/12/2026
- Compte continu : 8,984.34 $ ; plus gros creux -1,281.67 $ (-12.82 %)
- Trades gagnants 27 % ; R net moyen -0.28 ; sorties : SL 10, TP 3, heure 2

| Stratégie | Trades | P&L ($) | R net moyen | Spread entrée (pts) | Spread sortie (pts, max) | Glissement entrée (pts) |
|---|---|---|---|---|---|---|
| mom | 15 | -1,015.66 | -0.28 | 1.95 | 1.90 (2.35) | -0.42 |

Spread et glissement en points d'indice (1,5 pt supposé dans le backtest) ; glissement > 0 = exécuté plus cher que le prix affiché.

| Essai MT5 | Trades | P&L ($) | Période |
|---|---|---|---|
| 511480419 | 4 | -1,001.26 | 15/11 → 18/11 |
| 531542597 | 11 | -14.40 | 20/11 → 06/12 |

- **Compte FTMO virtuel** : éval, cycle -0.14 % (meilleur jour +4.96 %), évals achetées 2, rewards 0 (0.00 $) → **résultat FTMO virtuel -173.80 $** (rewards − frais d'éval)
  - 2026-11-19 éval perdu (-10.01 %) → nouvelle éval virtuelle (79 €)

## Book B (3n + M2)

- **P&L cumulé, tous essais : +591.56 $** (+5.92 %) sur 12 trades, du 17/11/2026 au 07/12/2026
- Compte continu : 10,591.56 $ ; plus gros creux -728.80 $ (-6.94 %)
- Trades gagnants 50 % ; R net moyen +0.23 ; sorties : heure 5, SL 4, TP 3

| Stratégie | Trades | P&L ($) | R net moyen | Spread entrée (pts) | Spread sortie (pts, max) | Glissement entrée (pts) |
|---|---|---|---|---|---|---|
| 3n | 9 | +168.44 | +0.08 | 1.99 | 1.87 (1.95) | -0.23 |
| M2 | 3 | +423.12 | +0.67 | 1.45 | 1.45 (1.45) | -0.97 |

Spread et glissement en points d'indice (1,5 pt supposé dans le backtest) ; glissement > 0 = exécuté plus cher que le prix affiché.

| Essai MT5 | Trades | P&L ($) | Période |
|---|---|---|---|
| 541521340 | 12 | +591.56 | 17/11 → 07/12 |

- **Compte FTMO virtuel** : éval, cycle +5.92 % (meilleur jour +4.97 %), évals achetées 1, rewards 0 (0.00 $) → **résultat FTMO virtuel -86.90 $** (rewards − frais d'éval)
