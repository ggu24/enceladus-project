"""Trajectoire de référence initiale du SCvx (« ligne droite » vers le site).

La seule exigence : respecter les conditions aux deux bouts (départ x_i, arrivée au site au repos). Elle n'a pas besoin
d'être réalisable : la commande virtuelle du sous-problème absorbe l'écart au début.

SCvx = « Successive Convexification » : on résout une suite de problèmes convexes, chacun linéarisé autour d'une
trajectoire de référence ; ce module fournit la toute première référence.
Fonction principale : reference_initiale, appelée par scvx.scvx (bloc 3) quand on ne lui donne pas de référence.
"""
import numpy as np
from autonomy import config


def reference_initiale(m, xi, t, m_brulee=None):
    """Construit une première trajectoire grossière (Xb, Wb) qui sert de point de départ à la boucle SCvx.

    Position et vitesse : l'arc balistique depuis x_i, ramené linéairement vers l'état visé x_but (config.x_but(),
    section arrivee ; le site au repos par défaut) :
        x(t_k) = (1 - s_k) x_balistique(t_k) + s_k x_but,  s_k = (t_k - t_0) / t_b.
    Masse : z linéaire de ln m_i à ln(m_i - m_brulee).
    Commande : la poussée qu'il faudrait pour passer d'une vitesse à la suivante (différences finies),
        u_k = (v_{k+1} - v_k) / dt - a(r_k, v_k),  sigma_k = ||u_k||.

    Entrées :
        m        : modèle de dynamique (EnceladusDescent, config.modele())
        xi       : état initial (7,) = [r (3, km), v (3, km/s), z = ln m (m en kg)], repère du site
        t        : grille des nœuds (N+1,), en s ; t_b = t[-1] - t[0] est la durée de la descente
        m_brulee : masse d'ergols (kg) que la référence suppose consommée entre t_0 et t_N ;
                   None : prend config.SCVX['m_brulee']
    Sortie :
        (Xb, Wb) : Xb états de référence aux nœuds (N+1, 7), mêmes unités que xi ;
                   Wb commandes de référence (N, 4) = [u (3, km/s²), sigma = ||u|| (km/s²)]
    Lève ValueError si m_brulee est négatif ou dépasse les ergols disponibles (masse finale sous la masse sèche).
    """
    # vérifier que la masse brûlée est possible (sinon z finirait sous ln m_dry et le SOCP serait infaisable)
    m_brulee = config.SCVX['m_brulee'] if m_brulee is None else m_brulee
    m_i, ergols = np.exp(xi[6]), np.exp(xi[6]) - m.lander.m_dry
    if not 0 <= m_brulee <= ergols:
        raise ValueError('scvx.m_brulee = %.0f kg impossible : à l\'allumage le lander a %.0f kg dont %.0f kg d\'ergols '
                         '(m_dry = %.0f kg). La référence finirait sous la masse sèche : prendre m_brulee <= %.0f kg.'
                         % (m_brulee, m_i, ergols, m.lander.m_dry, ergols))
    
    # s : avancement normalisé de 0 (départ) à 1 (arrivée) sur la grille
    N = len(t) - 1
    s = (t - t[0]) / (t[-1] - t[0])

    # arc balistique (moteur coupé, commande nulle) depuis xi, propagé avec la vraie dynamique
    Xbal = m.propagate(xi, t, np.zeros((N, 4)), rtol=1e-10, atol=1e-12)

    # position/vitesse : mélange linéaire balistique -> état visé ; masse : z interpolé linéairement
    Xb = np.empty((N + 1, 7))
    Xb[:, :6] = (1 - s)[:, None] * Xbal[:, :6] + s[:, None] * config.x_but()
    Xb[:, 6] = xi[6] + s * (np.log(np.exp(xi[6]) - m_brulee) - xi[6])

    # commande : accélération de poussée qui explique le changement de vitesse entre deux nœuds,
    # moins l'accélération naturelle (gravité, termes du repère tournant) ; sigma = sa norme (relaxation serrée)
    Wb = np.zeros((N, 4))
    for k in range(N):
        Wb[k, :3] = (Xb[k + 1, 3:6] - Xb[k, 3:6]) / (t[k + 1] - t[k]) - m.accel(Xb[k, :3], Xb[k, 3:6])
        Wb[k, 3] = np.linalg.norm(Wb[k, :3])
    return Xb, Wb
