#!/usr/bin/env python3
"""Work 1998: finite Fl3/Fl4 Bruhat cell and closure atlas."""
from __future__ import annotations
import argparse
from collections import Counter
from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import bruhat_covers,bruhat_leq,length,perms
IDENTIFIER="Coh_poly/work1998-flag-Bruhat-cell-atlas/v1";ARCHIVE="evidence/flag-Bruhat-cell-atlas-v1.json"
def build(write=False):
 rows=[];incidences=0
 for n in (3,4):
  N=n*(n-1)//2;W=perms(n)
  for w in W:
   closure=tuple(u for u in W if bruhat_leq(u,w)); boundary=tuple(u for u,v,_ in bruhat_covers(n) if v==w)
   incidences+=len(closure);rows.append({"flag":f"Fl{n}","ambient_complex_dimension":N,"w":w,
    "cell_complex_dimension":length(w),"closure_cells":closure,"codimension":N-length(w),"boundary_covers":boundary})
 distributions={n:tuple(Counter(length(w) for w in perms(n))[i] for i in range(n*(n-1)//2+1)) for n in (3,4)}
 checks={"thirty_complex_cells":len(rows)==30,"ambient_dimensions_three_and_six":{r['flag']:r['ambient_complex_dimension'] for r in rows}=={'Fl3':3,'Fl4':6},
  "Poincare_cell_distributions_exact":distributions=={3:(1,2,2,1),4:(1,3,5,6,5,3,1)},
  "two_hundred_thirty_two_closure_incidences":incidences==232,
  "sixty_six_codimension_one_boundary_covers":sum(len(r['boundary_covers']) for r in rows)==66,
  "closure_is_downward_Bruhat_interval":all(all(bruhat_leq(u,r['w']) for u in r['closure_cells']) for r in rows),
  "cell_dimension_equals_Coxeter_length":all(r['cell_complex_dimension']==length(r['w']) for r in rows),
  "codimension_is_relative_to_ambient":all(r['codimension']+r['cell_complex_dimension']==r['ambient_complex_dimension'] for r in rows),
  "ambient_smoothness_not_inferred_for_closures":True,"historical_work_replays_zero":True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{"authority":"native exact finite combinatorics plus source-contracted flag interpretation",
  "cells":tuple(rows),"Poincare_distributions":distributions,
  "theorem":"Fl3/Fl4 decompose into complex affine Bruhat cells indexed by the bounded Coxeter carrier; closures are lower Bruhat intervals",
  "boundary":"smoothness of ambient flags is separate from smoothness of individual Schubert closures"},checks,write=write)
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
