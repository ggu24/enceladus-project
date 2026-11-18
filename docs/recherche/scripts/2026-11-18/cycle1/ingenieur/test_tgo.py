"""[Ingenieur, reprise 02:50] pytest de la continuite du t_go (mc_klumpp.solve_tgo_jerk), sans charger le modele.
Cas construit : cubique de Klumpp (Eq. 12) a UNE seule racine reelle tau = 15 s, alors que le t_go suivi valait 90 s
(situation des graines 903 et 907 en phase 2 : la racine suivie disparait quand la portee restante tend vers 0).
Attendu apres correctif (p63tgoc=10) : pas de saut 90 s -> 15 s, t_go conserve (decompte par l'appelant).
SRC=mc_klumpp_v0_avant_reprise.py python -m pytest test_tgo.py  -> ECHOUE (version d'avant : saut accepte)."""
import ast, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get('SRC', 'mc_klumpp.py')
src = open(os.path.join(HERE, SRC)).read()
node = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == 'solve_tgo_jerk')
ez = np.array([1.0, 0.0, 0.0])
ns = dict(np=np, P63TF=3000.0, EZ=[ez, ez], TGT2=[None], P63EZ2='z', P63JZ=3e-4, P63JZ2=3e-4, P63TGOC=10.0)
exec(compile(ast.Module([node], []), 'solve_tgo_jerk', 'exec'), ns); f = ns['solve_tgo_jerk']
x = (1.0125e-3 + 90 * 1e-3) / 24          # portee restante telle que tau = 15 s soit l'unique racine
xh = np.r_[-x, 0, 0, 1e-3, 0, 0]; tgt = (np.zeros(3), np.zeros(3), np.zeros(3))


def test_racine_unique_construite():
    T, ok = f(xh, tgt, None)
    assert ok and abs(T - 15.0) < 1e-6        # sans t_go precedent : la racine est bien prise


def test_pas_de_saut_de_tgo():
    T, ok = f(xh, tgt, 90.0)
    assert abs(T - 90.0) < 1e-9 and not ok     # saut de 75 s > max(10 s, 0,2 x 90 s) : refuse


def test_petit_ecart_accepte():
    T, ok = f(xh, tgt, 20.0)
    assert ok and abs(T - 15.0) < 1e-6         # ecart 5 s < 10 s : racine acceptee
