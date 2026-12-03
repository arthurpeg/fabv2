# Pré-enregistrement n° 26 : le holdout NQ post-2026-08-28, dates de lecture fixées à l'avance

*2026-11-03, écrit et commité avant toute ouverture du holdout. À cette date, les données NQ 1 min postérieures au 2026-08-28 existent dans `cache/lse/NQ_lse_1m.parquet` (London Strategic Edge, symbole `NASDAQ100`). Seule leur couverture a été vérifiée : nombre de barres et trous. Aucun prix, rendement ou signal n'a été calculé dessus.*

## Pourquoi

Le holdout (données postérieures au 2026-08-28) ne s'ouvre qu'une fois ([[wiki/concepts/is-oos]]). Au 2026-11-03, il ne contient que 47 séances. Le calcul de puissance du jour (effets prudents, issus des hors-échantillon déjà faits ; test unilatéral à 5 %) donne :

| Règle | Effet supposé | Puissance à 1,5 an | à 3 ans | à 5 ans |
|---|---|---|---|---|
| H1 mom | +0,08 R/nuit (σ 1,36) | 31 % | 49 % | 67 % |
| H2 M2 | +0,10 σ/trade | 33 % | 52 % | 70 % |
| H3 3n SL | +0,05 R/trade (σ 0,84) | 18 % | 28 % | 39 % |
| H4 rebond | +0,15 σ/nuit | 23 % | 36 % | 51 % |

Une seule lecture rapide serait presque sans information. On fixe donc **trois dates de lecture**. Les deux premières ne peuvent conclure qu'à un succès net : seuil de Haybittle-Peto, z ≥ 3,0, qui laisse le risque global d'erreur proche de 5 %. Le verdict principal est rendu à la dernière date.

## Dates de lecture (données du 2026-08-29 au dernier jour inclus)

| Lecture | Données jusqu'au | Règle de décision |
|---|---|---|
| L1 (intermédiaire) | **2028-02-29** | Succès d'une hypothèse seulement si z ≥ 3,0 ; sinon on continue. Rien d'autre n'est conclu. |
| L2 (intermédiaire) | **2029-08-31** | Succès si z ≥ 3,0. Arrêt pour futilité (non contraignant) si z < 0. |
| L3 (finale) | **2031-08-29** | Verdict : p unilatéral, Holm sur les hypothèses non encore décidées, seuil 0,05. |

Entre deux lectures, il est **interdit** de calculer sur le holdout un prix, un rendement, un signal, un P&L ou du paper trading de ces quatre règles. On peut seulement télécharger les données chaque mois et vérifier leur couverture. Toute ouverture anticipée invalide ce pré-enregistrement, et elle doit être notée au journal.

## Hypothèses (4 essais ; compteur 1 734 → 1 738)

Chaque règle est figée telle qu'elle était à la date indiquée, avec le même code et le même coût.

- **H1 : règle NQ de nuit (mom).** Elle est figée au n° 11 (`run_prereg10.py` / `run_recolte1_atr.py`, compte 20:00) : signe du momentum 12-1, entrée 20:00 ET, SL 2 / TP 5 ATR M15, sortie 9:30 ET, coût 1 tick + 5 $. **Test : R net moyen par trade > 0.**
- **H2 : M2 (EMA 9:30).** Elle est figée au n° 25 (`run_nq_ema930_vbt.py`) : 1 contrat, sans stop, 15 $ l'aller-retour. **Test : P&L net moyen par trade > 0** (t HAC Newey-West, 5 retards).
- **H3 : 3n SL.** Elle est figée au n° 24 (`run_nq_nuit_3n_vbt.py`, version corrigée) : long 20:05 → 03:00 ET si la somme des 3 nuits précédentes est ≤ 0, stop 2 ATR M15, 15 $. **Test : R net moyen par trade > 0.**
- **H4 : rebond après forte baisse.** C'est la ligne « à surveiller » de [[reports/nq_nuit_r3_pente_report]]. Les nuits sont 20:05 → 03:00 ET (open à open), sans stop. On compare les nuits où r3 ≤ −50 bps (r3 = somme des rendements des 3 nuits précédentes) aux autres nuits. **Test : rendement net moyen (coût 1 tick + 5 $) des nuits r3 ≤ −50 bps, moins celui des autres nuits, > 0** (Welch unilatéral). Les nuits sont rapportées en bps.

Ce qui est seulement rapporté, sans verdict : les variantes (M2 + taille, M2 + stop, 3n sans stop), ES et YM, et les stats en $, Sharpe et drawdown.

## Données

- **Source principale : Databento `GLBX.MDP3`, `ohlcv-1m`, `NQ.v.0`**, achetée à chaque date de lecture pour la période du 2026-08-29 à la date de lecture. C'est la même source que tous les tests précédents.
- **Roulements.** Les nuits (H1, H3, H4) suivent la règle de `run_sessions.py`. Pour H2 (intraday), la série est non ajustée, comme dans le code figé.
- **Source de repli : London Strategic Edge** (`NASDAQ100`), si Databento n'est plus disponible. Ses roulements tombent à d'autres dates que Databento (vérifié sur 2026-01 → 08-28 : 2026-03-18, 2026-06-14 → 16). Avec cette source, on exclut tout trade dont la fenêtre contient un saut open / close précédent supérieur à 0,6 % à l'ouverture de Globex (18:00 ET), du 7 au 22 d'un mois de mars, juin, septembre ou décembre. Le nombre de trades exclus est rapporté.
- **Trous de données.** On applique les règles de chaque code figé : une séance sans barre de 9:30 ou de 9:35 est sautée (H2), et une nuit sans barre d'entrée ou de sortie est sautée.

## Interdit après calcul

On ne change ni les règles, ni les coûts, ni les seuils, ni les dates de lecture, ni la source de données, sauf si Databento est indisponible. On ne fixe pas de nouvelle date de lecture pour une hypothèse en échec, et on n'ajoute aucun filtre.

## Avenant A (2026-11-03, commité avant tout calcul sur le holdout)

À la demande de l'utilisateur, les quatre hypothèses sont calculées dès maintenant sur la fenêtre **du 2026-08-29 au 2026-11-03**, qui compte 47 séances RTH.

- Cette fenêtre est **considérée comme vue**. Le calcul est exploratoire : **aucun verdict**, et il ne compte dans aucune des lectures L1, L2 ou L3.
- **Le holdout officiel du n° 26 commence désormais le 2026-11-04.** Ce jour-là n'existe pas encore, donc aucune de ces données n'a été vue. Tout le reste ne change pas : hypothèses, règles, coûts, dates de lecture, seuils et source.
- **Données de ce calcul anticipé.** Databento NQ.v.0 jusqu'au 2026-08-28, puis London Strategic Edge (`NASDAQ100`, `cache/lse/NQ_lse_1m.parquet`) à partir du 2026-08-29. Les deux séries sont sur le même contrat (septembre) à la jonction.
- **Roulement de la série LSE.** On applique la règle de repli du n° 26 : un saut open / close précédent de plus de 0,6 % à l'ouverture de Globex (18:00 ET), entre le 7 et le 22 septembre. Les barres antérieures sont ajustées en ratio pour H1, qui a besoin de rendements mensuels. Pour H2 à H4, aucune fenêtre de trade ne contient l'ouverture de 18:00.
- **Code.** Celui de chaque règle, sans changement ; seuls les fichiers d'entrée et la date de fin du calendrier changent.
- **Puissance attendue.** Environ 47 nuits pour H1, environ 18 trades pour H2, environ 20 pour H3 et environ 5 pour H4. Les intervalles seront très larges.

Compteur : 1 738 → 1 742 (4 essais exploratoires).

## Avenant B (2026-12-03, commité avant le passage du Nasdaq en 23/5)

**Événement.** Nasdaq prévoit d'ouvrir le trading des actions au comptant 23 h sur 24 à partir du dimanche **2026-12-06** : séance de nuit 21:00 → 04:00 ET (3:55 selon Nasdaq), pause de toutes les places 20:00 → 21:00 ET, séance normale inchangée. Le NQ (CME) garde ses horaires. Sources : [nasdaq.com/23-5-trading](https://www.nasdaq.com/23-5-trading), consulté le 2026-12-03.

**Ce qui ne change pas.** H1 à H4, règles, coûts, seuils, dates de lecture, source de données, et les verdicts L1 / L2 / L3 calculés sur tout le holdout (à partir du 2026-11-04). Aucune hypothèse n'est ajoutée ou retirée, aucun filtre n'est ajouté.

**Date de rupture D.** La première séance où la séance de nuit 21:00 ET a effectivement lieu (prévue le soir du 2026-12-06). Si le lancement est reporté, D est la date effective, notée au journal **avant** tout calcul de la mesure ci-dessous. Si le lancement n'a pas eu lieu au 2027-03-31, cet avenant reste sans objet jusqu'au lancement.

**Ajouté, rapporté sans verdict, à chaque lecture L1 / L2 / L3** : pour H1 à H4, les mêmes statistiques séparément sur les nuits avant D (2026-11-04 → veille de D, environ 22 nuits) et à partir de D. Rien n'en est conclu : la puissance ne le permet pas.

**Mesure de structure de marché (descriptive, hors compteur).** Elle ne calcule **jamais** de moyenne d'un rendement signé, de prix, de signal ni de P&L : seulement des volumes, des sommes de carrés de rendements 1 min et des spreads. C'est l'extension, déclarée ici, des contrôles de qualité permis sur une réserve ([[wiki/reserves]]). Code : `run_rupture_23_5.py` (branche `main`), figé au commit de cet avenant, à l'exception de la date de fin des données.

- Séance = jour Globex 18:00 ET → 17:00 ET (heure de New York). Séances de moins de 1 200 barres exclues (fériés, demi-séances). Rendement 1 min = log(close / close précédent) ; le premier rendement de chaque séance (18:00, qui peut contenir un roulement LSE) est exclu.
- Indicateurs par séance :
  - **K1** part de la variance réalisée (somme des carrés) entre 21:00 et 04:00 ET dans celle de la séance ;
  - **K2** part du volume 21:00 → 04:00 ;
  - **K3** log(RV 21:00-21:30 / RV 20:30-21:00) : saut de variance à l'ouverture du comptant de nuit ;
  - **K4** part de la variance réalisée 9:30 → 10:00 ;
  - **K5** part de la variance 16:00 → 9:30 dans la variance 16:00 → 16:00, calculée sur la période (somme des carrés des rendements 16:00 → 9:30, divisée par celle des rendements de jour plein) ;
  - **K6** spread médian en ticks 21:00 → 04:00, seulement quand les données bbo Databento existent (achat à L1).
- **Référence** : séances du 2025-01-02 au 2026-11-03 (Databento jusqu'au 2026-08-28, LSE ensuite), données déjà explorées, calculée le 2026-12-03 ; profil par demi-heure de la variance et du volume publié dans `reports/rupture_23_5_reference.md`.
- **Lectures de la mesure** : M1 avec les données LSE jusqu'au **2027-03-31**, M2 jusqu'au **2027-12-31**, puis aux dates L1 / L2 / L3 avec Databento. Statistique : moyenne après D moins moyenne de référence, t de Newey-West (5 retards) sur les valeurs par séance (K1 à K4, K6) ; K5 rapporté sans t.
- **Lecture** fixée d'avance : « la formation du prix se déplace vers la nuit » si K1 **et** K2 augmentent avec t ≥ 3 ; « effet d'ouverture à 21:00 » si K3 augmente avec t ≥ 3 ; sinon « pas de changement mesurable ». Aucune de ces lectures ne modifie une règle tradée ni un verdict du n° 26 ou du n° 32 ; elles servent à interpréter un échec ou un succès au holdout.

*Précision (2026-12-03, même jour, avant D) : le code de la mesure, `run_rupture_23_5.py`, est figé au commit qui suit celui de cet avenant (profil de référence calculé sur des données explorées) ; seule la date de fin des données change aux lectures.*
