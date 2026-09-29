"""Freeze completed blind packets before the post-blind corpus challenge."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha
paths=['theory322-blind-geometry.md','theory322-blind-analysis.md']
install('theory322-blind-halo.json',json_data({
 'schema':'Theory322BlindHalo-v1',
 'baseline':json.loads((ROOT/'theory322-baseline.json').read_text())['commit'],
 'packets':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
 'clients':['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],
 'standing_obligations':15,'blind_hard_discharges':0,
 'ordering':'strict paired blind packets frozen before conditioned roles and corpus challenge',
 'freshness':'two fresh blind agents; new bounded post-blind corpus role reuses a previous RDIC agent because agent-thread creation limit was reached',
 'automatic_promotions':0}))
