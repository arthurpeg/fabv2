# Suivi P&L des books FTMO (démo), au 08/12/2026 21:37 ET

Tous les essais FTMO sont additionnés comme un seul compte de 10 000 $ par book (tailles calculées sur ce nominal). Source : `live/etat/<book>/trades.csv` et `compte.json`.

**Total A + B : +225.22 $ de trading** sur 30 trades (2 × 10 000 $ → 20,225.22 $) ; résultat FTMO virtuel -260.70 $.

### Dix dernières journées FTMO ($)

| Jour | A | B | total |
|---|---|---|---|
| 2026-11-26 | +0.00 | -12.67 | -12.67 |
| 2026-11-27 | +93.24 | +484.64 | +577.88 |
| 2026-11-30 | -50.35 | +0.00 | -50.35 |
| 2026-12-01 | +488.97 | +0.00 | +488.97 |
| 2026-12-02 | -249.78 | -32.49 | -282.27 |
| 2026-12-03 | +487.91 | +490.21 | +978.12 |
| 2026-12-04 | -250.74 | -291.11 | -541.85 |
| 2026-12-07 | -253.24 | +171.87 | -81.37 |
| 2026-12-08 | +490.96 | +408.75 | +899.71 |
| 2026-12-09 | -250.39 | +0.00 | -250.39 |

## Book A (mom)

- **P&L cumulé, tous essais : -775.09 $** (-7.75 %) sur 17 trades, du 15/11/2026 au 08/12/2026
- Compte continu : 9,224.91 $ ; plus gros creux -1,281.67 $ (-12.82 %)
- Trades gagnants 29 % ; R net moyen -0.19 ; sorties : SL 11, TP 4, heure 2

| Stratégie | Trades | P&L ($) | R net moyen | Spread entrée (pts) | Spread sortie (pts, max) | Glissement entrée (pts) |
|---|---|---|---|---|---|---|
| mom | 17 | -775.09 | -0.19 | 1.89 | 1.85 (2.35) | -0.03 |

Spread et glissement en points d'indice (1,5 pt supposé dans le backtest) ; glissement > 0 = exécuté plus cher que le prix affiché.

| Essai MT5 | Trades | P&L ($) | Période |
|---|---|---|---|
| 511480419 | 4 | -1,001.26 | 15/11 → 18/11 |
| 531542597 | 13 | +226.17 | 20/11 → 08/12 |

- **Compte FTMO virtuel** : éval, cycle +2.26 % (meilleur jour +4.96 %), évals achetées 2, rewards 0 (0.00 $) → **résultat FTMO virtuel -173.80 $** (rewards − frais d'éval)
  - 2026-11-19 éval perdu (-10.01 %) → nouvelle éval virtuelle (79 €)

## Book B (3n + M2)

- **P&L cumulé, tous essais : +1,000.31 $** (+10.00 %) sur 13 trades, du 17/11/2026 au 07/12/2026
- Compte continu : 11,000.31 $ ; plus gros creux -728.80 $ (-6.94 %)
- Trades gagnants 54 % ; R net moyen +0.34 ; sorties : heure 5, TP 4, SL 4

| Stratégie | Trades | P&L ($) | R net moyen | Spread entrée (pts) | Spread sortie (pts, max) | Glissement entrée (pts) |
|---|---|---|---|---|---|---|
| 3n | 10 | +577.19 | +0.24 | 1.94 | 1.83 (1.95) | -0.12 |
| M2 | 3 | +423.12 | +0.67 | 1.45 | 1.45 (1.45) | -0.97 |

Spread et glissement en points d'indice (1,5 pt supposé dans le backtest) ; glissement > 0 = exécuté plus cher que le prix affiché.

| Essai MT5 | Trades | P&L ($) | Période |
|---|---|---|---|
| 541521340 | 13 | +1,000.31 | 17/11 → 07/12 |

- **Compte FTMO virtuel** : financé, cycle +0.00 % (meilleur jour +0.00 %), évals achetées 1, rewards 0 (0.00 $) → **résultat FTMO virtuel -86.90 $** (rewards − frais d'éval)
  - 2026-12-08 éval n° 1 validée → financé
