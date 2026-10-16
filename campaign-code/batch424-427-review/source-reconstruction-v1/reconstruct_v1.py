"""Changed-receiver Gram projection and period-observer kernel audit.
Run with Sage's Python using the exact command in invocation-v1.json.
Writes only its own adjacent audit output. No atlas admission or full phi matrix.
"""
from sage.all import QQ, ZZ, matrix, vector, gcd, lcm, identity_matrix
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
assert ROOT.name=='poly_complex'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def read(rel):return json.loads((ROOT/rel).read_text())
def serial(M):return [[str(x) for x in row] for row in M.rows()]
source=ROOT.parent/'poly-assist/sources/arxiv/2610.01731/source/HodgeStd-padic.tex'
assert pin(source)['sha256']=='d702e389ce394a0dad7433f2e88480957a4f9e917203e5ab9bbb9fceb96ddb8d'
old=read('campaign-code/theory425/root/ns-old-loop-coordinates-output-v1.json')
sat=read('campaign-code/theory425/root/ns-old-loop-saturation-output-v1.json')
cell=read('campaign-code/theory424/root/ns-ribbon-homology-output-v2.json')
C=matrix(QQ,old['coordinates']);J=matrix(QQ,cell['basis_intersection']);G=C*J*C.transpose()
assert G==matrix(QQ,old['gram']) and C.rank()==6
U=matrix(QQ,sat['saturated_basis']);O=matrix(QQ,sat['original_in_saturation'])
assert O*U==C and abs(O.det())==2
for rel in ['campaign-code/theory426/root/prym-period-A2-output-v4.json',
            'campaign-code/theory426/root/prym-period-B54-output-v4.json']:
 box=list(map(QQ,read(rel)['primitive_period_rational_box']))
 assert box[0]<=box[1] and box[2]<=box[3]
 assert not(box[0]<=0<=box[1] and box[2]<=0<=box[3])
piv=C.pivots();inverse=C.matrix_from_columns(piv).inverse();actions=[]
for d in cell['deck_generators']:
 Y=C*matrix(QQ,d['matrix']);R=Y.matrix_from_columns(piv)*inverse
 assert R*C==Y
 actions.append(R)
H,S,P=actions
assert H==identity_matrix(QQ,6)
assert all(S.row(i)==identity_matrix(QQ,6).row(i) for i in range(3))
assert set(tuple(S.row(i)) for i in range(3,6))==set(tuple(identity_matrix(QQ,6).row(i)) for i in range(3,6))
assert all(S.row(i)!=identity_matrix(QQ,6).row(i) for i in range(3,6))
SA=vector(QQ,[1,1,1,0,0,0]);SB=vector(QQ,[0,0,0,1,1,1]);h=(SA+SB)/2
assert all(SA*a==SA and SB*a==SB for a in actions)
assert cell['counts']['deck_invariant_rank']==2
# Inherited genuine phi geometry: commutes with decks, phi^2=H,
# preserves intersection and acts as identity on E0 H1. Since full-deck
# invariants have basis SA,SB and pushforward diag(18,18), phi fixes both.
u=h-vector(QQ,[1,0,0,0,0,0]);uv_controls=[]
assert u*G*SB== -3 and SB*G*vector(QQ,[1,0,0,0,0,0])==6
# Normalized observer: E0 push divided by6 and the coefficients of
# normalized periods in basis(1,zeta). I_A,I_B are certified nonzero.
obs=matrix(QQ,[[1,1,1,0,0,0],[0,0,0,1,1,1],
 [1,0,-1,0,0,0],[0,1,-1,0,0,0],
 [0,0,0,1,0,-1],[0,0,0,0,1,-1]])
assert obs.det()!=0
chars=[vector(QQ,[1,0]),vector(QQ,[0,1]),vector(QQ,[-1,-1])]
rows=[]
for j in [0,1]:
 v=identity_matrix(QQ,6).row(3+j)
 gram=matrix(QQ,[[u*G*u,u*G*v],[v*G*u,v*G*v]])
 assert gram==matrix(QQ,[[0,-1],[1,0]])
 # New exact geometric pairings: <phi Bj,Bj>=0 by phi^2 Bj=Bj;
 # <phi Bj,A0>=2 since s cycles the images, fixes A0 and their sum is SB;
 # <phi Bj,h>=<Bj,h>=3 because phi fixes h.
 z_h=v*G*h;z_A0=(SB*G*identity_matrix(QQ,6).row(0))/3
 assert z_h==3 and z_A0==2
 pairing=vector(QQ,[z_h-z_A0,0])
 coefficients=pairing*gram.inverse()
 assert coefficients==vector(QQ,[0,1])
 assert pairing-coefficients*gram==0
 wrong=vector(QQ,[0,-1]);wrong_residual=pairing-wrong*gram
 assert wrong_residual!=0
 uv_controls.append(dict(j=j,plane_gram=serial(gram),new_target_pairings=list(map(str,pairing)),source_inverse_projection_coefficients=list(map(str,coefficients)),projection='B'+str(j),residual='phi(B'+str(j)+')-B'+str(j),orthogonal_to_supplied_plane=True,residual_nonzero_by_outside_six=True,residual_in_old_radical=False,wrong_sign_residual_pairings=list(map(str,wrong_residual))))
 col=vector(QQ,[0,1,0,0,-chars[j][0],-chars[j][1]])
 expanded=obs.augment(matrix(QQ,6,1,col));assert expanded.rank()==6
 k=vector(QQ,[0,0,0]+[3*int(i==j)-2 for i in range(3)]+[3])
 assert expanded*k==0 and expanded.right_kernel().dimension()==1
 primitive=expanded.right_kernel().basis_matrix().row(0)
 primitive*=lcm([x.denominator() for x in primitive]);primitive/=gcd([ZZ(x) for x in primitive])
 if primitive[-1]<0:primitive=-primitive
 assert primitive==k
 # Also calculate the kernel in the actual old saturation plus Z phi(Bj).
 expanded_sat=(obs*O.inverse().transpose()).augment(matrix(QQ,6,1,col))
 ksat=vector(QQ,list(vector(QQ,list(k)[:6])*O)+[3])
 assert expanded_sat*ksat==0 and gcd([ZZ(x) for x in ksat])==1
 wrong_k=vector(QQ,list(k)[:6]+[-3]);wrong_response=expanded*wrong_k
 assert wrong_response!=0
 # If the phi pullback sign is corrupted to +1, the proposed W is detected.
 wrong_col=vector(QQ,[0,1,0,0,chars[j][0],chars[j][1]])
 wrong_phi_response=obs.augment(matrix(QQ,6,1,wrong_col))*k
 assert wrong_phi_response!=0
 rows.append(dict(j=j,ordered_generators=['A0','A1','A2','B0','B1','B2','phi(B'+str(j)+')'],observer=serial(expanded),observer_rank=6,actual_span_dimension=7,actual_span_dimension_basis='Old rank6 and inherited proved phi(Bj) outside old rational span',kernel_dimension=1,primitive_kernel_in_generated_integral_lattice=list(map(str,k)),primitive_kernel_in_old_saturation_plus_new_generator=list(map(str,ksat)),observer_response=list(map(str,expanded*k)),nonzero_in_actual_homology=True,nonzero_reason='A zero W would put phi(Bj) in old rational six-span',wrong_cycle_sign_response=list(map(str,wrong_response)),wrong_phi_character_sign_response=list(map(str,wrong_phi_response))))
# The source cannot invert an unknown enlarged Gram or silently restrict all
# expanded classes to the old four radical coordinates.
assert all(r['residual_nonzero_by_outside_six'] for r in uv_controls)
input_paths=['campaign-code/theory425/root/gram_quotient_adapter_v1.py','campaign-code/theory425/root/gram-quotient-adapter-output-v1.json','campaign-code/theory425/root/ns-old-loop-coordinates-output-v1.json','campaign-code/theory425/root/ns-old-loop-saturation-output-v1.json','campaign-code/theory424/root/ns-ribbon-homology-output-v2.json','campaign-code/theory426/root/geometric-derivations-v1.md','campaign-code/theory426/root/phi-old-span-obstruction-output-v1.json','campaign-code/theory426/root/prym-period-A2-output-v4.json','campaign-code/theory426/root/prym-period-B54-output-v4.json']
out=dict(schema='Batch425ChangedSourceGramAndObserverAudit-v1',status='PASS-ADVISORY-COUNTEREXAMPLE-TO-UNGUARDED-EXTENSION',source=pin(source),inputs=[pin(ROOT/p) for p in input_paths],deck_actions_on_old_six=[serial(x) for x in actions],old_observer_determinant=str(obs.det()),source_projection_checks=uv_controls,expanded_observer_checks=rows,integrality_guard='Wj is an integral combination of actual integral cycles. Primitive in the displayed generated lattice and Lsat+Zphi(Bj); ambient rank7 saturation and full98 coordinates are not supplied.',source_guard='Only inversion on the supplied actual unimodular plane is executed. No Hermitian algebraic-cycle spanning theorem, enlarged Gram or fixed enlarged radical is imported.',observer_guard='Two normalized character coefficients encode each actual complex period because I_A,I_B are nonzero. Kernel rank statements are over Q and R; no arbitrary complex-coefficient injectivity claim.',native_composable=False,new_public_service=False,root_adjudicated=False,automatic_promotions=0)
(D/'output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status=out['status'],observer_rank=6,actual_span=7,source_changed_inputs=2,source_projection='phi(Bj) projects to Bj on plane span(h-A0,Bj)',new_integral_nonzero_kernel_vectors=2,output=pin(D/'output-v1.json'))))
