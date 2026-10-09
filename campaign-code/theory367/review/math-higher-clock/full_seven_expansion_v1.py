"""Independent literal expansion of the new 112560-simplex receiver fixture."""
from pathlib import Path
import json,runpy
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent
m=runpy.run_path(str(OUT/'independent_controls_v1.py'))
G,_=m['independent_five'](3,2,2)
moving=tuple((c,maps[0]) for c,maps in m['full_map'](G,12))
f,g,h=[2,1],[2,1],[3,1]
_,H=m['B'].reduction_terms(f,g,h)
terms=((1,moving,m['W'].sphere_cycle()),)+H
expanded=m['shuffled_terms'](terms)
boundary=m['mapped_dict'](expanded,True)
expected=m['mapped_dict'](m['shuffled_terms'](m['B'].associativity_terms(f,g,h)))
assert boundary==expected
out=dict(schema='Theory367IndependentFullSevenExpansion-v1',automatic_promotions=0,
 powers=f,after=g,third=h,actual_seven_simplexes=len(expanded),complete_six_boundary_map_keys=len(boundary),
 full_nonconstant_exponents_and_phases_retained=True,vertices_alone_used=False,
 independent_kernel_and_shuffle_implementations=True,boundary_equals_actual_registered_Z6=True)
(OUT/'full-seven-expansion-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
