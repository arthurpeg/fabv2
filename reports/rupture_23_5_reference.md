# Passage du Nasdaq en 23/5 : profil de référence du NQ (avant la rupture)

*2026-12-03. Descriptif, hors compteur. Avenant B du [n° 26](../PREREGISTRATION_26.md). Code : [run_rupture_23_5.py](../run_rupture_23_5.py). Séances 2025-01-02 → 2026-11-03 (Databento jusqu'au 2026-08-28, London Strategic Edge ensuite), toutes déjà explorées. Aucun rendement signé n'est moyenné : volumes et carrés de rendements 1 min seulement.*

Séances gardées : 457 (≥ 1200 barres) ; dont LSE : 45.

## Indicateurs de référence

| Indicateur | Médiane | Moyenne | Écart-type par séance |
|---|---|---|---|
| K1 part de variance 21:00 → 04:00 | 0.1120 | 0.1205 | 0.0604 |
| K2 part de volume 21:00 → 04:00 | 0.0668 | 0.0704 | 0.0238 |
| K3 log(RV 21:00-21:30 / RV 20:30-21:00) | -0.0850 | -0.0362 | 0.6432 |
| K4 part de variance 9:30 → 10:00 | 0.1238 | 0.1327 | 0.0567 |
| K6 spread médian 21:00 → 04:00 (ticks, Databento ≤ 2026-08-28) | 3.0000 | 3.8277 | 1.3645 |
| K5 Σ r² nuit 16:00 → 9:30 / Σ r² jour plein (sur la période) | 0.4304 | | |

## Concordance Databento / LSE (2026-01-05 → 2026-08-28, mêmes séances)

| Indicateur | Moyenne Databento | Moyenne LSE | Corrélation par séance |
|---|---|---|---|
| K1 | 0.1333 | 0.1333 | 1.000 |
| K2 | 0.0784 | 0.0781 | 0.993 |
| K3 | -0.0029 | 0.0007 | 0.994 |
| K4 | 0.1405 | 0.1405 | 0.999 |

Séances communes : 164. Si une source diffère nettement, les lectures M1 / M2 (LSE) se comparent à la référence LSE seule (2026-01 → 2026-11-03), pas au mélange.

## Profil médian par demi-heure (heure de New York)

| Début | Part de variance | Part de volume |
|---|---|---|
| 18:00 | 0.0109 | 0.0064 |
| 18:30 | 0.0062 | 0.0039 |
| 19:00 | 0.0072 | 0.0046 |
| 19:30 | 0.0066 | 0.0045 |
| 20:00 | 0.0138 | 0.0072 |
| 20:30 ← | 0.0085 | 0.0056 |
| 21:00 ← | 0.0083 | 0.0056 |
| 21:30 | 0.0072 | 0.0052 |
| 22:00 | 0.0060 | 0.0044 |
| 22:30 | 0.0048 | 0.0038 |
| 23:00 | 0.0047 | 0.0035 |
| 23:30 | 0.0040 | 0.0031 |
| 00:00 | 0.0042 | 0.0032 |
| 00:30 | 0.0040 | 0.0029 |
| 01:00 | 0.0060 | 0.0036 |
| 01:30 | 0.0062 | 0.0038 |
| 02:00 | 0.0081 | 0.0052 |
| 02:30 | 0.0075 | 0.0046 |
| 03:00 | 0.0137 | 0.0075 |
| 03:30 | 0.0096 | 0.0059 |
| 04:00 | 0.0143 | 0.0083 |
| 04:30 | 0.0091 | 0.0058 |
| 05:00 | 0.0088 | 0.0056 |
| 05:30 | 0.0071 | 0.0050 |
| 06:00 | 0.0085 | 0.0055 |
| 06:30 | 0.0077 | 0.0056 |
| 07:00 | 0.0118 | 0.0080 |
| 07:30 | 0.0103 | 0.0079 |
| 08:00 | 0.0135 | 0.0106 |
| 08:30 | 0.0171 | 0.0149 |
| 09:00 | 0.0168 | 0.0200 |
| 09:30 ← | 0.1238 | 0.1219 |
| 10:00 | 0.0738 | 0.0875 |
| 10:30 | 0.0550 | 0.0689 |
| 11:00 | 0.0401 | 0.0571 |
| 11:30 | 0.0328 | 0.0502 |
| 12:00 | 0.0281 | 0.0428 |
| 12:30 | 0.0235 | 0.0392 |
| 13:00 | 0.0235 | 0.0372 |
| 13:30 | 0.0199 | 0.0352 |
| 14:00 | 0.0191 | 0.0360 |
| 14:30 | 0.0181 | 0.0343 |
| 15:00 | 0.0182 | 0.0360 |
| 15:30 | 0.0313 | 0.0704 |
| 16:00 | 0.0111 | 0.0239 |
| 16:30 | 0.0037 | 0.0062 |

Sorties : `results/rupture_23_5/reference_seances.csv`, `reference_profil.csv`.
