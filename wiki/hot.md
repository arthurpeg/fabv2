---
type: hot
updated: 2026-12-09 20:08
---

> **Généré automatiquement par `wiki/update_hot.py` (hook Stop). Ne pas éditer à la main**, sauf le bloc « Prochaines actions », conservé à chaque régénération.

# État courant

- Compteur global d'essais : **2 127** (source : [[reports/propfirm_bb_report]])
- Dernier pré-enregistrement : n° 32 ([[PREREGISTRATION_32]])
- Idées abandonnées au registre : 54 ([[wiki/Failed Ideas/ledger]])
- Dernière activité : 2026-12-09

## Expériences ouvertes

| Expérience | Statut | Verdict |
|---|---|---|
| [[wiki/experiments/fade-gap-indices\|Fade de gap sur indices (\|z\| > 1, régime post-0DTE)]] | paper-trading | candidat (dépend du régime) |
| [[wiki/experiments/m2-bande-bruit-nq\|BB : bande de bruit (« Beat the Market », Zarattini et al.) sur NQ]] | active | rejeté (DSR) ; aucun test sur données neuves ; forward n° 32 (1re lecture 2028-02-29) |
| [[wiki/experiments/ml-anomalies\|Machine learning sur les anomalies que les filtres classiques n'ont pas améliorées]] | active | 1er essai (filtre binaire sur mom) rejeté ; autres candidates à faire |
| [[wiki/experiments/nq-nuit-momentum\|Règle NQ de nuit : momentum 12-1, entrée 20:00 ET]] | active | candidat |
| [[wiki/experiments/propfirm-ftmo-option\|Prop firm comme option : FTMO 1-Step avec des trades au hasard]] | active | EV positive sans edge (si les rewards sont versés) |

## Dernières entrées du journal (8)

- [2026-12-09] fix | Mise à jour du VPS refusée à 19:51 (Paris) sur 0b18a05 (« TESTS EN ECHEC », sortie de pytest réduite à « ss » dans maj_auto.log) alors que tests/test_live.py passe 19/19 en local avec la même commande | Les bots gardent l'ancien code (9d849cc) ; nouveau commit poussé pour relancer les tests sur le VPS
- [2026-12-09] fix | Compte financé B branché (510371967, détecté le 09/12 13:43 ET) ; solde lu à 0 $ pendant la connexion du terminal → controle_compte reprend le 1er solde non nul comme solde initial (live/bot.py, test test_solde_initial_nul_repris, test_live 19/19) | Virtuel B en financé depuis le 08/12 17:00 ET (risque 1 %, tailles sur le nominal 10 000 $, indépendantes du solde MT5) ; 2 signaux manqués sur l'ancien compte coupé (Trade disabled) avant le branchement : 3n long du 08/12 20:05 et M2 du 09/12 9:35
- [2026-12-08] query | Journal VPS du 08/12 : éval B réelle (541521340, FTMO-Server4) à l'objectif | 3n long 2,02 lots le 07/12 20:05 ET, TP à 21:36 (+408,75 $, +1,66 R, objectif ramené à 1,67 R = besoin restant) → +10,00 % (compte 11 000,31 $) ; FTMO coupe le trading à 21:52 ET ; meilleur jour 4,97 % ≤ 50 % × 10,00 % (marge 0,03 pt) ; le virtuel passe en financé à la fin de journée FTMO du 08/12 (17:00 ET) ; A (531542597) mom TP +490,96 $, éval +4,77 % ; exécution conforme
- [2026-12-03] schema | Dépôt d'extrait public pour les papiers nuit et FX (github.com/arthurpeg/overnight-fx-research, local C:\Users\arthu\overnight-fx-research) : git filter-repo sur 266 fichiers (pré-enregistrements 10-17, 21, 24, 26-29, code, rapports, résultats, papiers), dates conservées, hash d'origine dans chaque message, mentions FTMO retirées de 2 fichiers non pré-enregistrés (prereg24_report, pyproject), anciens PDF retirés ; annexes des deux papiers repointées (nouveaux hashes, plus de « historique jamais réécrit ») | Pré-enregistrements identiques bit à bit ; aucune mention FTMO / compte / VPS dans l'historique de l'extrait ; papier prop firm non publié (risque de bannissement) ; reste à créer le dépôt GitHub, pousser, rendre fabv2 privé (accès VPS d'abord), Zenodo
- [2026-12-03] fix | Papiers publics nuit et FX : date « revised December 2026 », figure 1 de la nuit (étiquettes 17:00 / 18:30 / 19:00 qui se chevauchaient ; arrêt CME montré par un trou), déclaration de conflit d'intérêts dans le papier sur la nuit (sans nommer la firme) ; e-mail retiré de build_calendar_macro.py (CONTACT_EMAIL dans .env) | aucun calcul ; papier prop firm gardé non publié (risque de bannissement) ; dépôt public qui expose les comptes : décision en suspens
- [2026-12-03] prereg | Passage des actions Nasdaq en 23/5 (prévu le 2026-12-06 : nuit 21:00 → 04:00 ET, pause 20:00 → 21:00) déclaré avant la date : avenant B du n° 26 et avenant A du n° 32 (commit 4a748e2) ; règles, verdicts et dates inchangés, avant / après D rapporté sans verdict ; mesure descriptive de structure K1-K6 (run_rupture_23_5.py, hors compteur), lectures M1 2027-03-31 / M2 2027-12-31 | Référence 2025-01 → 2026-11-03 (457 séances) : K1 part de variance 21:00 → 04:00 = 0,121, K2 part de volume 0,070, K3 saut à 21:00 ≈ 0 (−0,04), K4 part 9:30-10:00 = 0,133, K5 variance nuit / jour plein 0,43, K6 spread 3 ticks ; Databento et LSE concordent (corrélation 0,99-1,00) ; détectable à M1 (≈ 75 séances, t ≥ 3) : K1 +0,02, K2 +0,008
- [2026-11-26] decision | mom ne tient jamais plus d'une nuit : pas d'entrée sur une nuit qui enjambe un férié, en éval comme en financé (live/bot.py ev_mom ; garde-fou dans suivi : une position mom encore ouverte le lendemain de son entrée à 9:29:57 est fermée, « sortie ramenée » ; tests test_live 18/18, test_book_A_jour_ferie réécrit ; live/README) | Cause : position du 25/11 20:00 ET (1,19 lot, éval A) programmée jusqu'au 27/11 9:29:57 à travers Thanksgiving, contraire à la règle intraday de l'utilisateur ; fermée par le bot le 26/11 à 10:48 ET après la mise à jour (b0cdfcc) à 26 221,53, +93,24 $ (+0,38 R), éval A −1,87 %, règle d.arrêt 16 trades −7,10 R (marge +4,07 R) ; ≈ 9 nuits/an retirées (148 sur 3 981 séances 2011-2026), coût non chiffré
- [2026-11-25] schema | Papiers publics (nuit, FX/yen, prop firm) passés en version complète après un avis de relecteur : règles divulguées (mom SL 2 ATR / TP 5 ATR, 3n, M2), annexe des pré-enregistrements avec commits GitHub, corrections (Holm sur 21 tests, 2 694 jours, réplication « au centième » nuancée, p 0,0015 = bootstrap pré-enregistré), citations Krohn-Mueller-Whelan 2024, Carpenter 2000, Goetzmann-Ingersoll-Ross 2003, figures (make_paper_figures.py), contrôle du carry du yen au comptant (run_jpy_spot_carry.py, hors compteur), continuation de l'or retirée de « à surveiller » (n° 21) | Comptant 2016-2025 +1,74 bp (t 3,9) contre 6J +1,90 : pas le carry ; profil par demi-heure de NQ : ≈ 2/3 de la nuit avant 02:00 ET, +0,7 bp l'heure de l'ouverture d'Eurex ; n° 10 à 17 commités avec leurs résultats, ordre invérifiable (leçon 10 bis)

## Prochaines actions

<!-- NEXT-ACTIONS:START -->
- **Vrais comptes FTMO en éval depuis le 2026-11-14** : A = compte 511480419 (FTMO-Server), B = 541521340 (FTMO-Server4), 10 000 $ chacun, bascule automatique faite (démo archivée dans `live/etat/archive/`). 1er trade réel : mom SL le 15/11 (A éval −2,50 %, B 0 %) ; relire le journal (`git fetch origin vps-journal`). Toujours en attente de la réponse du support FTMO (A + B long la même nuit, voir [[live/README]]).
- **Plan FTMO retenu (2026-11-04)** : compte A = mom, compte B = 3n + M2, règle des annonces + cible + attente, éval 2,5 % / financé 1 %, scaling 10k → 400k ; détail dans [[wiki/experiments/propfirm-ftmo-option]] (section « Plan retenu »).
- Reprendre les n° 10 à 13 dans `RESULTS.md` (les rapports existent, la synthèse s'arrête au n° 9).
- Holdout NQ : plan figé au n° 26 (mom, M2, 3n SL, rebond) ; fenêtre 2026-08-29 → 11-03 déjà vue (avenant A), holdout officiel à partir du 2026-11-04. Télécharger chaque mois (`uv run python fetch_lse.py NASDAQ100 NQ futures 2026-01-01 <date>`) sans rien calculer ; 1re lecture le 2028-02-29 (Databento acheté à cette date).
- **Rupture Nasdaq 23/5** (avenant B du n° 26) : noter au journal la date D effective du lancement (prévu le 2026-12-06). Mesure descriptive M1 le **2027-03-31** puis M2 le 2027-12-31 : `uv run python run_rupture_23_5.py --lecture 2027-03-31 --D <D>` (volumes et variances seulement, jamais de rendement moyen).
- Or : fenêtre 16:00 → 19:00 NY autour de l'arrêt (+1,4 bp net, choisie après coup, nulle en 2016-19) : candidate au holdout, voir [[reports/gc_sessions_report]].
- Paper trading : fade de gap indices (avec interrupteur de régime) et M2 NQ.
- ~~Or : continuation 17:00 → 5:00 NY sur le reste du jour~~ : ❌ échec du n° 21 le 2026-11-21 (or au comptant 2003-2015, pente nulle), voir [[reports/prereg21_report]].
- **N° 28 (short yen en session US)** : aucun calcul sur le yen après le 2026-08-28 avant la lecture L1 du 2028-02-29 (acheter alors 6J.v.0 Databento avec NQ), puis `uv run python run_prereg28.py --lecture 2028-02-29`.
<!-- NEXT-ACTIONS:END -->
