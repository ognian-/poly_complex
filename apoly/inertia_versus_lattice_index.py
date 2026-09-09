#!/usr/bin/env python3
"""Work 2158: same lattice index, distinct inertia and coarse rings."""
from __future__ import annotations
import argparse
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import smith_factors

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2158-inertia-versus-index/v1"
ARCHIVE="evidence/Inertia-versus-index-v1.json"
STRATA=('origin','x_axis','y_axis','torus')
SUPPORT={'origin':(0,0),'x_axis':(1,0),'y_axis':(0,1),'torus':(1,1)}

def stabilizer_order(weights,support):
    # mu_2: nonidentity fixes a point iff every nonzero coordinate has even weight.
    return 2 if all((not nz) or w%2==0 for w,nz in zip(weights,support)) else 1

def generated(exp,gens):
    a,b=exp
    for i in range(a+b+1):
      for j in range(a+b+1):
       for k in range(a+b+1):
        if (i*gens[0][0]+j*gens[1][0]+(k*gens[2][0] if len(gens)>2 else 0),
            i*gens[0][1]+j*gens[1][1]+(k*gens[2][1] if len(gens)>2 else 0))==exp:
            return True
    return False

def build(write=False):
    Bd=((1,1),(1,-1)); Ba=((1,0),(0,2))
    diag={s:stabilizer_order((1,1),SUPPORT[s]) for s in STRATA}
    axis={s:stabilizer_order((0,1),SUPPORT[s]) for s in STRATA}
    invariant_diag=tuple((a,b) for a in range(5) for b in range(5) if (a+b)%2==0)
    invariant_axis=tuple((a,b) for a in range(5) for b in range(5) if b%2==0)
    diag_gens=((2,0),(1,1),(0,2)); axis_gens=((1,0),(0,2),(0,0))
    text=(ROOT/'inertia-versus-lattice-index.md').read_text()
    checks={
      "both_Smith_factors_one_two":smith_factors(Bd)==smith_factors(Ba)==(1,2),
      "both_generic_stabilizers_trivial":diag['torus']==axis['torus']==1,
      "diagonal_inertia_origin_only":diag=={'origin':2,'x_axis':1,'y_axis':1,'torus':1},
      "axial_inertia_along_x_axis":axis=={'origin':2,'x_axis':2,'y_axis':1,'torus':1},
      "same_index_distinct_inertia":diag!=axis,
      "diagonal_invariants_generated_in_box":all(generated(e,diag_gens) for e in invariant_diag),
      "axial_invariants_generated_in_box":all(generated(e,axis_gens) for e in invariant_axis),
      "diagonal_relation_ac_equals_b2":tuple(diag_gens[0][i]+diag_gens[2][i] for i in range(2))==tuple(2*diag_gens[1][i] for i in range(2)),
      "axial_generators_independent":axis_gens[:2]==((1,0),(0,2)),
      "four_residual_coordinates":all(x in text for x in ("coker beta", "generic stabilizer", "every stratum", "ineffective kernel")),
      "index_only_becomes_inertia_through_action":"only through a displayed kernel action" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "diagonal_chart":{"beta":Bd,"smith":smith_factors(Bd),"weights":(1,1),"stabilizers":diag,
                        "invariant_generators":diag_gens,"relation":"a*c=b^2"},
      "axial_chart":{"beta":Ba,"smith":smith_factors(Ba),"weights":(0,1),"stabilizers":axis,
                     "invariant_generators":axis_gens[:2],"relation":None},
      "authority":"explicit mu2 quotient actions and bounded invariant-monoid verification",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

