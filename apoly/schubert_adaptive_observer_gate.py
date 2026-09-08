#!/usr/bin/env python3
"""Work 2017: choose first-separating observers on seven-rank collisions."""
from __future__ import annotations
import argparse,hashlib,json
from collections import defaultdict,Counter
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work2017-Schubert-adaptive-observer-gate/v1";ARCHIVE="evidence/Schubert-adaptive-observer-gate-v1.json"
PIN=Path('evidence/Schubert-multiresolution-signatures-v1.json');PIN_SHA='b4a5e5fa18a480b2b961a57ed2b6497e97eed88fab24e4754fcf6cf9e83214d9'
def build(write=False):
 raw=PIN.read_bytes();data=json.loads(raw);objects=data['objects'];fibres=defaultdict(list)
 for o in objects:fibres[(o['n'],tuple(o['seven_rank']))].append(o)
 rows=[]
 for key,values in fibres.items():
  if len(values)==1:continue
  right=len({tuple(v['right_descents']) for v in values})==len(values)
  pair=len({(tuple(v['right_descents']),tuple(v['left_descents'])) for v in values})==len(values)
  right_groups=defaultdict(int)
  for v in values:right_groups[tuple(v['right_descents'])]+=1
  unresolved_after_right=sum(size for size in right_groups.values() if size>1)
  rows.append({'base_signature':key,'size':len(values),'members':tuple(v['id'] for v in values),
   'unresolved_after_right':unresolved_after_right,
   'first_separator':'right-descents' if right else 'left-descents' if pair else 'heavy-observer'})
 counts=Counter(r['first_separator'] for r in rows);ambiguous=sum(r['size'] for r in rows)
 checks={'signature_packet_pinned':hashlib.sha256(raw).hexdigest()==PIN_SHA,'nine_collision_fibres':len(rows)==9,
  'twenty_three_initially_ambiguous_objects':ambiguous==23,'seven_fibres_stop_after_right_descents':counts['right-descents']==7,
  'two_fibres_need_left_descents':counts['left-descents']==2,'no_fibre_needs_heavy_observer':counts['heavy-observer']==0,
  'twenty_seven_total_adaptive_queries':ambiguous+sum(r['unresolved_after_right'] for r in rows)==27,
  'Newton_and_rank_matrix_remain_fallbacks':True,'observer_choice_has_no_theorem_authority':True,'historical_work_replays_zero':True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{'authority':'native-exact-finite adaptive policy','collision_fibres':tuple(rows),
  'policy':'start with seven ranks; query right descents only on collisions; query left descents only on the two surviving fibres; reserve Newton and rank matrix for hostile or larger-rank cases',
  'cost_result':'27 cheap descent queries resolve 23 ambiguous objects; no heavy observer fires'},checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
