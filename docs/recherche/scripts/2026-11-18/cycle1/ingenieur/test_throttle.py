"""pytest minimal de la routine de manette (mc_klumpp.throttle), sans charger le modele : on extrait la fonction du source."""
import ast, os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mc_klumpp.py')).read()
node = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == 'throttle')
ns = dict(P63THR=0.78, P63TMIN=0.10); exec(compile(ast.Module([node], []), 'throttle', 'exec'), ns); throttle = ns['throttle']

def test_sature_avant_reprise():
    # commande au-dessus du seuil (et meme au-dessus du max) : poussee = (1-beta) T_max, pas de reprise
    assert throttle(1.3, 1.0, False) == (1.0, False)
    assert throttle(0.80, 1.0, False) == (1.0, False)   # 80 % >= 78 % : toujours sature (comme Apollo a 93 %)

def test_reprise_sous_le_seuil():
    a, rec = throttle(0.70, 1.0, False)
    assert rec and abs(a - 0.70) < 1e-12

def test_apres_reprise_module_et_bornes():
    assert throttle(0.90, 1.0, True) == (0.90, True)        # module : pas de retour force au max entre seuil et max
    assert throttle(1.50, 1.0, True) == (1.0, True)         # borne haute (1-beta) T_max
    a, _ = throttle(0.01, 0.97, True, amax_full=1.0)
    assert abs(a - 0.10) < 1e-12                            # borne basse p63tmin * T_max

def test_seuil_tw():
    # justification du seuil : T/W(seuil) > 1 avec T/W plein ~1,47 ; 57 % donnerait < 1
    tw = 1.47 * (1 - 0.02995)
    assert 0.57 * tw < 1.0 < 0.78 * tw
