"""Independent receipts compared with frozen period packet; no producer import."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations
import json
from sage.all import Matrix,ZZ
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
base=ROOT/'campaign-code/theory358/periods'
mine=json.loads((OUT/'period-coordinate-matrix.json').read_text())
marked=json.loads((base/'marked-thirty-tori.json').read_text())
M=Matrix(ZZ,84,30,lambda i,j:mine['columns'][j][i])
assert M==Matrix(ZZ,marked['native_coordinate_matrix'])
assert mine['labels']==[[c['stratum'],c['sheet']] for c in marked['cycles']]
U=Matrix(ZZ,marked['smith_left']);V=Matrix(ZZ,marked['smith_right'])
assert abs(U.det())==abs(V.det())==1
assert U*M*V==Matrix(ZZ,84,30,lambda i,j:1 if i==j and i<24 else 0)
pairs=list(combinations(range(5),2))
R=Matrix(ZZ,30,10,lambda i,j:(-1)**mine['labels'][i][0].index(next(v for v in mine['labels'][i][0] if v not in pairs[j])) if set(pairs[j])<=set(mine['labels'][i][0]) else 0)
assert M*R==0 and R==Matrix(ZZ,marked['incidence_relation_matrix'])
Dr,Ur,Vr=R.smith_form();assert Ur*R*Vr==Dr and abs(Ur.det())==abs(Vr.det())==1
assert [abs(Dr[i,i]) for i in range(10) if Dr[i,i]]==[1]*6
Q=Matrix(ZZ,30)
for i in range(10):
 for k in range(3):Q[3*i+k,3*i]=1
 Q[3*i,3*i+1]=-1;Q[3*i+1,3*i+1]=1
 Q[3*i,3*i+2]=-1;Q[3*i+2,3*i+2]=1
D=(M*Q).smith_form()[0];factors=[abs(int(D[i,i])) for i in range(30) if D[i,i]]
assert factors==[1]*14+[3]*10
comparison={'schema':'Theory358IndependentTorusPacketCrosscheck-v1',
 'native84x30_matrix_exactly_matches':True,'native_unimodular_certificates_checked':True,
 'six_primitive_incidence_relations':True,'norm_difference_smith_factors':factors,
 'norm_difference_index':3**10,'no_integral_character_split':True,
 'source_convention_review':'Sertoz literal negative-difference Pham multiplier requires product(1-zeta^(-a)); positive-difference adaptation requires explicit choice. Preserved as append-only convention supplement, not a torus correction.',
 'localized_Gysin_review':'PASS source-premised rational/cyclotomic class existence on all16 full-support characters; finite coordinate deck rotations act trivially on oriented Thom supported cohomology. Exact character projector kills every nonempty-support term. Duality uses inverse characters, also full-support. No integral saturated lift or chosen chain.',
 'pins':{str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in [base/'marked-thirty-tori.json',base/'actual-period-matrix.json',base/'integral-splitting-control.json',base/'periods-freeze.json',base/'actual-boundary-tori-proof.md',base/'character-localized-gysin-advisory.md']},'automatic_promotions':0}
(OUT/'period-crosscheck.json').write_text(json.dumps(comparison,indent=2,sort_keys=True)+'\n')
print(json.dumps({'native_matrix_matches':True,'relations_rank':6,'norm_difference_index':3**10,'localized_Gysin':'PASS-source-premised'},indent=2))
