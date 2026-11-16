# Veille A, cycle 2 : rapport (aucun papier lu)

## (1) Résumé
1. J'ai reçu la consigne du cycle 2 à **04:16** (heure de Paris), alors que la limite était 04:22. Six minutes ne suffisent pas pour lire un papier en entier et en faire une fiche sérieuse. **Je n'ai donc lu aucun papier**, et rien n'est compté.
2. Deux PDF sont téléchargés et convertis en texte, prêts pour le cycle suivant :
   - arXiv:2408.08020, environ 6 100 mots ;
   - arXiv:2512.03410, environ 3 900 mots.
3. **tomita2026** (MERL TR2026-014) : `curl` sur merl.com ne produit aucun fichier, car le proxy bloque ce domaine (déjà constaté au cycle 1). WebFetch n'a pas été retenté faute de temps. Sans PDF, une lecture en entier est impossible ici.
4. Aucune conclusion nouvelle sur la nouveauté de P25 ni sur la porte « atterrir où l'on est ». Les conclusions de la critique croisée (cycle 1, `cycle1/veilleA/CRITIQUE.md`) restent valables.

## (2) Affirmations
1. Les deux PDF arXiv sont téléchargeables et lisibles [VÉRIFIÉ : `pdf/2408.08020.txt` et `pdf/2512.03410.txt`].
2. merl.com est inaccessible par `curl` [VÉRIFIÉ : aucun fichier écrit].

## (3) Fiches
Aucune fiche : aucun papier n'a été lu.

## (4) Ce qui n'a pas marché
La consigne est arrivée à 6 minutes de la limite.

## (5) Livrables
- `/tmp/claude-0/-home-claude-enceladus-project/7fb8998e-7a10-5221-8941-afb24a69729b/scratchpad/cycle2/veilleA/pdf/` : 2408.08020 et 2512.03410, PDF et texte.

## (6) Inaccessible
- **tomita2026** : K. Tomita, P. Elango, A. P. Vinod, S. Di Cairano, A. Weiss, « Powered Descent Decision Making: A Reachability-Steering Approach », AIAA SciTech 2026.
  - Liens tentés : https://www.merl.com/publications/docs/TR2026-014.pdf et doi:10.2514/6.2026-0328.
  - Blocage : proxy sur merl.com, et AIAA payant.
  - Pourquoi il compte : c'est l'antériorité la plus proche de la forme de garantie de P25 (cible réduite quand le problème est infaisable, faisabilité récursive par un ensemble contrôlable).

## (7) Questions pour Aug
1. Peux-tu déposer le PDF de TR2026-014 dans `docs/recherche/papiers/tomita2026.pdf` ?
2. Faut-il reporter les 3 lectures au prochain cycle, dans l'ordre tomita2026, 2408.08020 puis 2512.03410 ?
