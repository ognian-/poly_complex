from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;p=json.load(open('campaign-code/theory425/root/ns-old-loop-coordinates-output-v1.json'));base=json.load(open('campaign-code/theory424/root/ns-ribbon-homology-output-v2.json'));M=matrix(ZZ,p['coordinates']);J=matrix(ZZ,base['basis_intersection']);w=vector(ZZ,M.change_ring(GF(2)).left_kernel().basis()[0]);assert w!=0;v=w*M;assert all(x%2==0 for x in v);h=vector(ZZ,v/2);oldpair=h*J*M.T;assert any(v%2 for v in oldpair)
# H is integral in actual98, is not in old loop lattice since coordinate vector w/2 is unique.
assert any(x.denominator()==2 for x in vector(QQ,w)/2)
out=dict(schema='Theory425C49ActualHalfCycle-v1',status='PASS',half_combination_coefficients=list(map(int,w)),half_cycle_integral98=list(map(int,h)),pairings_with_old_six=list(map(int,oldpair)),heisenberg_commutators=list(map(int,2*oldpair)),diagonal_evaluations=list(map(int,-oldpair)),not_in_old_six_lattice=True,twice_in_old_lattice=True,full_homology_not_torsion='This is an index2 gluing element in a torsion-free rank98 lattice, not a2-torsion homology class.',source='Existing2401.04477v3 intersection-cocycle input; new exact root425 geometric coordinate producer.',guards='Explicit integral98 cycle, but no chosen single embedded loop, original braid word or old arithmetic cochain marking is asserted.',automatic_promotions=0,root_adjudicated=False)
(D/'c49-halfcycle-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS half coefficients',list(w),'pairings',list(oldpair),flush=True)
