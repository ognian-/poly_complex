"""Freeze paired blind packets before conditioned work and source intake."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha
paths=['theory325-blind-geometry.md','theory325-blind-analysis.md']
install('theory325-blind-halo.json',json_data({'schema':'Theory325BlindHalo-v1',
 'baseline':json.loads((ROOT/'theory325-baseline.json').read_text())['commit'],
 'packets':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
 'clients':['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],
 'standing_obligations':15,'blind_hard_discharges':0,
 'ordering':'both fresh paired blind packets frozen before conditioning and corpus intake',
 'visibility':'prior324 verdicts visible;325 plans, results and corpus suggestions hidden',
 'automatic_promotions':0}))
