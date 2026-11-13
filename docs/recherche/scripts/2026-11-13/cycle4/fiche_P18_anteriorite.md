# Veille B, cycle 4 : antériorité de P18 (borne de poussée $\lVert T\rVert \le \rho(m)$)

## Fiche : kunhippurayil2021thesis (texte lu en entier, WebFetch en 3 passes : car. 0–100k, 100k–200k, 200k–244k)
- Référence : S. A. Kunhippurayil, *Exact and Approximate Relaxation Techniques for Computational Guidance*, thèse de doctorat, Utah State University, août 2021 (dir. M. W. Harris). Fiche du dépôt : https://digitalcommons.usu.edu/etd/8172 ; PDF ouvert : https://core.ac.uk/download/478906475.pdf (lisible par WebFetch, refusé au curl) ; PDF USU : https://digitalcommons.usu.edu/cgi/viewcontent.cgi?article=9314&context=etd (échec côté site, et curl refusé par le proxy).
- Éditeur : Utah State University (DigitalCommons@USU). DOI : aucun trouvé.
- Problème attaqué : (ch. 4) LCvx à $t_f$ fixé pour des contraintes annulaires $0<\rho_1\le g(u)\le\rho_2$ ; (ch. 5) guidage d'ascension martienne (MAV) ; (ch. 6) non-singularité avec contraintes mixtes sur une variété.
- Motivation : guidage calculé en temps réel (descente sur Mars, MAV, rentrée de la navette avec contrainte d'échauffement, §6.1).
- Méthode : principe du minimum géométrique (Th. 3.2, d'après Bonalli 2018 et Dmitruk 1993) ; ch. 4 : commandabilité de $(A,B)$ LTI (Th. 4.1–4.4, recherche linéaire sur l'instant de commutation) ; ch. 6 : observabilité forte du système dual $\Sigma^\top=(-A^\top,-C^\top,B^\top,D^\top)$ (Hyp. 6.1), Th. 6.2 : aucun intervalle non dégénéré avec $u\in\operatorname{int}U$.
- **Classe du ch. 6 (§6.3)** : dynamique **linéaire** $\dot x=A(t)x+B(t)u$ ; contrainte mixte **égalité linéaire** $C(t)x+D(t)u-y(t)=0$ ; ensemble de commande $U(w)=\{u: g(u,w)\le0\}$ paramétré par une **seconde commande** $w$, **pas par l'état**. Exemple carburant (§6.7) : $\ddot x=-g+u$, $6\le\lVert u\rVert\le10$ m/s², pente de descente $x_1-x_2=0$, **aucune masse**.
- Masse ailleurs : §4.7.3 (descente martienne) en $z=\ln m$ avec bornes $\rho_{1,2}e^{-\tilde z(t)}$ approchées (« approximates »), §4.8 : la preuve en dimension finie n'aboutit pas ; ch. 5 : $\tau(t)$ fonction connue du temps, pas de l'état.
- Ce qui bloque selon l'auteur : ch. 7 (travaux futurs) : variétés quadratiques (cotangent dépendant de la trajectoire), extension des résultats de normalité aux systèmes **non linéaires** (« open challenge »), problèmes singuliers d'ordre infini (§6.9, ex. 2).
- Pertinence Encelade : 2/5 (cadre de preuve, pas d'application). Catégorie : `01 LCvx - atterrissage propulse`.
- **Verdict vis-à-vis de P18 : ne couvre pas P18** (linéaire, contraintes mixtes en égalité, pas de masse, pas de borne dépendant de l'état).
- Publications associées citées (bibliographie de la thèse) : Kunhippurayil, Harris & Jansson, « LCvx of OCPs with annular control constraints », *Automatica* (accepté) ; Kunhippurayil & Harris, « Strong observability as a sufficient condition for non-singularity in optimal control with mixed constraints », *Automatica* (soumis) — c'est le ch. 6 (la version CTT ~2022 mentionnée dans la consigne n'a pas été vérifiée).

## Blackmore, Açıkmeşe & Carson 2012 (SCL 61(8):863–870) : non lu, connu de seconde main
- Version ouverte : aucune trouvée. NTRS 20140001972 (version ACC 2012, Montréal) : pas de téléchargement ; handle JPL hdl:2014/42802 : demande de permission non accordée ; ResearchGate : URL trop longue pour WebFetch ; DOI Elsevier et zbMATH 1251.49039 : demande de permission non accordée.
- Contenu d'après Malyuta et al. 2021 (arXiv:2106.09125, au registre, lu ici aux §« Nonlinear Dynamics », Problèmes 24–25, Condition 7, Th. 6, Cor. 1–2, encadré « Examples of Losslessly Convexifiable Nonlinear Systems ») :
  - Problème 24 : $\dot x=f(t,x,u,g(u))$, **bornes constantes** $\rho_{\min}\le g(u)\le\rho_{\max}$ (24c) ; relaxation (25) : $g(u)\le\sigma$, $\rho_{\min}\le\sigma\le\rho_{\max}$, $\sigma$ remplace $g(u)$ **dans la dynamique** (25b).
  - Th. 6 : sans perte si Conditions 2 et 7 ; Condition 7 = commandabilité totale de $\{\nabla_x f,\nabla_u f\}$ sur toutes les trajectoires admissibles (« generally quite difficult to check »).
  - Cor. 2 : $x=(x_1,x_2)$, $\dot x_1=f_1(t,x,u)$, $\dot x_2=f_2(t,g(u))$ (masse), $b$ affine, $x_2(t_f)$ libre, $\operatorname{null}(M)=\{0\}$ (éq. 28) + Condition 2. Exemple : fusée avec gravité non linéaire et traînée (S14), $\dot m=-\alpha\lVert T\rVert$.
  - Gabarit commun : $\rho_{\min}>0$ (Problème 6, p. 7).

## Analyse : P18 est-il un corollaire ?
Changement de variable $u'=T/\rho(m)$ (licite par H2, $\rho>0$) : $\lVert u'\rVert\le1$ (borne constante), $\dot v=g(r,v)+\rho(m)u'/m$, $\dot m=-\alpha\rho(m)\lVert u'\rVert$. La relaxation de P18 ($\lVert T\rVert\le\Gamma\le\rho(m)$, $\dot m=-\alpha\Gamma$) **coïncide exactement** avec la relaxation (25) de Blackmore et al. ($\Gamma=\rho(m)\sigma$), coût $-m(t_f)$ avec $\zeta=0$. Donc P18 **entre dans le Th. 6** (problème 24 général), mais :
1. **pas dans le Cor. 2** : après normalisation, $f_2=-\alpha\rho(x_2)\sigma$ dépend de $x_2=m$ (le Cor. 2 exige $f_2(t,g(u))$) ; avant normalisation, c'est la borne qui dépend de l'état (le gabarit exige des bornes constantes). P18 tombe exactement entre les deux.
2. la Condition 7 générique **échoue littéralement** : $\nabla_{u'}f=[0;\ \rho/m\,I_3;\ 0]$, et $m$ n'est commandé que par $\sigma$ [SUPPOSÉ : la convention exacte de SCL 2012 sur $\sigma$ dans $\nabla_u f$ n'est pas vérifiable sans le texte] ; c'est pourquoi le Cor. 2 traite la masse à part.
3. $\rho_{\min}=0$ chez nous, $\rho_{\min}>0$ dans le gabarit (le cas $\rho_{\min}=0$ est connu en LTI : Wang 2026, Th. 6.2, au registre).

L'argument de signe de P18 ($\dot p_m=\mu\rho'(m)\ge0 \Rightarrow \mu\equiv0$) est précisément ce qui remplace le Cor. 2 pour $f_2(t,x_2,\sigma)$.

**Verdict** : P18 n'est le corollaire direct d'aucun théorème que j'ai pu vérifier ; c'est une **extension d'une demi-page du Cor. 2 de Blackmore et al. 2012** (au sens du tutoriel de Malyuta et al.) au cas $\dot m=-\alpha\rho(m)\sigma$ / borne $\rho(m)$, $\rho'\ge0$. Lemme utile à écrire, à présenter explicitement comme tel (« dans le cadre de [Blackmore 2012, Th. / Cor.], on vérifie la condition par un argument de signe »), pas comme contribution. Réserve : la menace principale (texte original SCL 2012) reste non lue ; si son énoncé autorise déjà $f_2(t,x,g(u))$ ou un ensemble $U(x)$, P18 devient un corollaire direct.
