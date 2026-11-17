# Scripts de la nuit du 17 nov. 2026

Copiés depuis le scratchpad de la session (les chemins absolus `/tmp/...` cités dans les rapports n'existent plus) : relancer depuis le dossier du rôle. Les `nominal*.pkl` ne sont pas versionnés : `mc_final.py` les régénère (homotopie, `TargetingError` si le ciblage ne converge pas).

- `cycle1/ANGLE.md`, `cycle1/COMMUN.md` : angle, critère et consignes données aux agents.
- `cycle1/ingenieur/` : **script unique** `mc_final.py` (+ `mc_term_TR.py`, `seq.py`, `bstar.json`), commandes de la configuration finale (`CMD_FINAL.txt`), reproductibilité (`REPRO.txt`, `cmp_out.txt`, `cmp_158_161.txt`), nominaux (`nom_*.txt`), variante `mc_final_v2.py` (patch du Reviewer : `aimmap=1`, exception enregistrée comme échec) et test exploratoire du point visé (`AIM1_L2.jsonl`, `aim_stats.txt`).
- `cycle1/experimentateur/` : MC confirmatoire pré-enregistré (`PREREG.txt`, `SHA256_0300.txt`, `FINAL_L2.jsonl`, `FINAL_P3.jsonl`, `stats.py`, `run.sh`), balayage exploratoire de $q_c$ (`qc.sh` ; sorties au cycle suivant).
- `cycle1/theoricien/` : lemme P25 v2 (`lemme_P25_v2.md`), constantes de Grönwall et cas jouet (`calc_p25.py`), vérification du certificat (`check_g.py`).
- `cycle1/reviewer/` : revue du pré-enregistrement, `MANQUES_PAPIER.md` (ce qui manque au papier, plan des nuits), patch `reviewer_mc_final.patch`.
- `cycle1/veille/` : rapport et critique (3 papiers lus en entier ; les PDF et textes extraits ne sont pas versionnés).
- Chaque rôle a son `RAPPORT.md` et son `CRITIQUE.md`.
