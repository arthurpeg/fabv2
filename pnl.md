# Suivi P&L des books FTMO (démo), au 01/12/2026 21:11 ET

Tous les essais FTMO sont additionnés comme un seul compte de 10 000 $ par book (tailles calculées sur ce nominal). Source : `live/etat/<book>/trades.csv` et `compte.json`.

**Total A + B : -746.51 $ de trading** sur 20 trades (2 × 10 000 $ → 19,253.49 $) ; résultat FTMO virtuel -260.70 $.

### Dix dernières journées FTMO ($)

| Jour | A | B | total |
|---|---|---|---|
| 2026-11-19 | -241.54 | -249.83 | -491.37 |
| 2026-11-20 | -248.66 | +0.00 | -248.66 |
| 2026-11-23 | +495.97 | +30.89 | +526.86 |
| 2026-11-24 | -256.35 | +0.00 | -256.35 |
| 2026-11-25 | -271.37 | -248.18 | -519.55 |
| 2026-11-26 | +0.00 | -12.67 | -12.67 |
| 2026-11-27 | +93.24 | +484.64 | +577.88 |
| 2026-11-30 | -50.35 | +0.00 | -50.35 |
| 2026-12-01 | +488.97 | +0.00 | +488.97 |
| 2026-12-02 | -249.78 | +0.00 | -249.78 |

## Book A (mom)

- **P&L cumulé, tous essais : -999.59 $** (-10.00 %) sur 12 trades, du 15/11/2026 au 01/12/2026
- Compte continu : 9,000.41 $ ; plus gros creux -1,281.67 $ (-12.82 %)
- Trades gagnants 25 % ; R net moyen -0.34 ; sorties : SL 8, TP 2, heure 2

| Stratégie | Trades | P&L ($) | R net moyen | Spread entrée (pts) | Spread sortie (pts, max) | Glissement entrée (pts) |
|---|---|---|---|---|---|---|
| mom | 12 | -999.59 | -0.34 | 1.92 | 1.88 (1.95) | -0.48 |

Spread et glissement en points d'indice (1,5 pt supposé dans le backtest) ; glissement > 0 = exécuté plus cher que le prix affiché.

| Essai MT5 | Trades | P&L ($) | Période |
|---|---|---|---|
| 511480419 | 4 | -1,001.26 | 15/11 → 18/11 |
| 531542597 | 8 | +1.67 | 20/11 → 01/12 |

- **Compte FTMO virtuel** : éval, cycle +0.02 % (meilleur jour +4.96 %), évals achetées 2, rewards 0 (0.00 $) → **résultat FTMO virtuel -173.80 $** (rewards − frais d'éval)
  - 2026-11-19 éval perdu (-10.01 %) → nouvelle éval virtuelle (79 €)

## Book B (3n + M2)

- **P&L cumulé, tous essais : +253.08 $** (+2.53 %) sur 8 trades, du 17/11/2026 au 26/11/2026
- Compte continu : 10,253.08 $ ; plus gros creux -728.80 $ (-6.94 %)
- Trades gagnants 50 % ; R net moyen +0.17 ; sorties : heure 3, SL 3, TP 2

| Stratégie | Trades | P&L ($) | R net moyen | Spread entrée (pts) | Spread sortie (pts, max) | Glissement entrée (pts) |
|---|---|---|---|---|---|---|
| 3n | 6 | -202.53 | -0.13 | 1.95 | 1.95 (1.95) | -0.33 |
| M2 | 2 | +455.61 | +1.07 | 1.45 | 1.45 (1.45) | -2.40 |

Spread et glissement en points d'indice (1,5 pt supposé dans le backtest) ; glissement > 0 = exécuté plus cher que le prix affiché.

| Essai MT5 | Trades | P&L ($) | Période |
|---|---|---|---|
| 541521340 | 8 | +253.08 | 17/11 → 26/11 |

- **Compte FTMO virtuel** : éval, cycle +2.53 % (meilleur jour +4.97 %), évals achetées 1, rewards 0 (0.00 $) → **résultat FTMO virtuel -86.90 $** (rewards − frais d'éval)
