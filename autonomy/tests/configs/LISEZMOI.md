# Configs des tests

Chaque test charge sa config au début :

```python
from autonomy import config
config.charge('bloc_1')     # lit autonomy/tests/configs/bloc_1.yaml
```

Le fichier ne contient que les clés à changer : tout le reste vient de `autonomy/config/autonomy.yaml`.
Une clé mal orthographiée lève une erreur (au lieu d'être ignorée en silence).

Pour essayer une variante sans toucher au test : créer `autonomy/tests/configs/mon_essai.yaml`, puis

```bash
python -m autonomy.tests.test_bloc_1 mon_essai
```

L'état d'allumage est mis en cache par jeu de paramètres (`autonomy/cache/allumage_<orbite>_<empreinte>.npz`) :
changer `h_p`, `t_lead`, `t_b`, `n` ou le ciblage relance le calcul (~5 s), revenir en arrière réutilise l'ancien.
