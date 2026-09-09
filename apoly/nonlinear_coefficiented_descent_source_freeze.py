#!/usr/bin/env python3
"""Work 2184: freeze sources and nonlinear descent laboratories."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from nonlinear_descent_common import cohomology_ranks, mc_axis_solutions, orientation_kind, rank_q

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2184-nonlinear-coefficiented-descent-source-freeze/v1"
ARCHIVE="evidence/Nonlinear-coefficiented-descent-source-freeze-v1.json"
PINS={
 'evidence/Nonlinear-coefficiented-descent-charter-v1.json':'4fca32b3e6bf1ecd975f3a310b717477e9c99531f1678450a36506c54e0bee60',
 'theory-101.md':'c1274ffac6165d0da982e853f5aa04de5b8c575968025a2599ea4b6294558f0c',
 'evidence/Exceptional-P1-coefficient-recovery-v1.json':'2425d2d700b058a36fda25486b3abaa9297059382a6a4bd9081e389c7c118682',
 'evidence/Unified-native-lift-complex-v1.json':'1883603814927fa91edad36b2475348c02da4813ce59c767e8e6b53e6a6c596c',
 'evidence/C5-contraction-higher-cells-v1.json':'39b47387f2749cda35100357a9331b6653ecf1559559cb49412e964017749a4a',
 'evidence/Rectangular-exponent-response-v1.json':'3b7884c2234ddea238ab5027207f105c72f4a1f5eb6679635fd4c86d4e43fa82',
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def build(write=False):
 text=(ROOT/'nonlinear-coefficiented-descent-source-freeze.md').read_text()
 constant=cohomology_ranks({0:2,1:1},{0:((-1,1),)})
 zero=cohomology_ranks({0:2,1:1},{0:((0,0),)})
 mc5=mc_axis_solutions(5)
 orientations=tuple(orientation_kind(a,b) for a in (False,True) for b in (False,True))
 checks={
  'six_local_inputs_content_pinned':all(sha(p)==d for p,d in PINS.items()),
  'Curry_constructible_variance_frozen':'opposite variance' in text,
  'exit_path_hypotheses_frozen':all(x in text for x in ('Treumann','Lejay','declared constructible')),
  'Manetti_Getzler_MC_groupoid_interface':all(x in text for x in ('Manetti','Getzler','gauge or higher groupoid')),
  'quotient_and_cotangent_interfaces_frozen':all(x in text for x in ('Tag 04UI','Tag 08SS')),
  'Taylor_DGA_and_Kadeishvili_frozen':all(x in text for x in ('Ferraro--Alvarez','Kadeishvili')),
  'Tor_independence_sources_frozen':all(x in text for x in ('Tag 065Y','Tag 08IB')),
  'EML_scope_frozen':'does not enlarge' in text,
  'constant_interval_cohomology_1_0':constant=={0:1,1:0},
  'same_stalk_zero_map_cohomology_2_1':zero=={0:2,1:1},
  'all_25_first_order_vectors_but_9_quadratic_lifts':5**2==25 and len(mc5)==9,
  'orientation_profile_one_sink_one_source_two_mixed':tuple(sorted(orientations))==('mixed','mixed','sink','source'),
  'root_and_Tor_controls_named':all(x in text for x in ('Root orders two and six','[Z --2-> Z]')),
  'C5_and_rectangular_inputs_named':all(x in text for x in ('all 31 Taylor cells','Smith packets `(1,1)` and `(1,6)`')),
  'fixtures_have_no_global_authority':'not a completeness claim' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'contract':'nonlinear-coefficiented-descent-source-freeze.md',
  'external_sources':(
   {'role':'cellular coefficients','url':'https://arxiv.org/abs/1303.3255'},
   {'role':'exit paths and constructible stacks','url':'https://arxiv.org/abs/0708.0659'},
   {'role':'constructible hypersheaves via exit paths','url':'https://arxiv.org/abs/2102.12325'},
   {'role':'dg Lie deformation theory','url':'https://arxiv.org/abs/math/0507284'},
   {'role':'nilpotent L-infinity groupoids','url':'https://arxiv.org/abs/math/0404003'},
   {'role':'quotient stacks','url':'https://stacks.math.columbia.edu/tag/04UI'},
   {'role':'cotangent complex','url':'https://stacks.math.columbia.edu/tag/08SS'},
   {'role':'Taylor DGA','url':'https://arxiv.org/abs/2507.06364'},
   {'role':'homotopy transfer','url':'https://arxiv.org/abs/1905.10877'},
   {'role':'Tor independence','url':'https://stacks.math.columbia.edu/tag/065Y'},
   {'role':'derived base change','url':'https://stacks.math.columbia.edu/tag/08IB'},
   {'role':'EML syntax','url':'https://arxiv.org/abs/2603.21852'},
  ),
  'local_pins':tuple({'path':p,'sha256':d} for p,d in PINS.items()),
  'fixtures':{'constant_interval':constant,'zero_restriction_interval':zero,
              'MC_F5_solutions':mc5,'orientation_profile':orientations,
              'root_orders':(2,6),'nonflat_map':((2,),)},
  'authority':'definitions, primary-source interfaces, and finite fixtures only',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

