from pathlib import Path
from fractions import Fraction as Q
import json,subprocess,sys,hashlib
D=Path(__file__).resolve().parent
from matrix_jump_v1 import check,load_L
base={'schema':'Theory408MatrixJumpRequest-v1','receiver':'original-L81-M81-in-geometric-BL2','entries':[[0,0,'1'],[0,1,'1/2'],[1,0,'1/2'],[1,1,'1']]}
changed={**base,'entries':[[0,0,'2'],[2,7,'-3/5'],[7,2,'-3/5'],[7,7,'1/3'],[80,80,'5/7']]}
cases={'positive':base,'changed':changed,'commutative-hostile':{**base,'receiver':'L-infinity-original-geometry'},'float-hostile':{**base,'entries':[[0,1,.5]]},'duplicate-hostile':{**base,'entries':[[0,1,'1'],[0,1,'1']]},'noncanonical-hostile':{**base,'entries':[[0,1,'2/4']]}}
rows=[]
for n,q in cases.items():
 p=D/f'matrix-jump-{n}-input-v1.json';p.write_text(json.dumps(q,indent=2)+'\n')
 r=subprocess.run([sys.executable,str(D/'matrix_jump_v1.py'),str(p)],capture_output=True,text=True)
 out=json.loads(r.stdout);assert(out['status']=='checked-instance')==(n in['positive','changed'])
 (D/f'matrix-jump-{n}-output-v1.json').write_text(r.stdout);rows.append({'name':n,'exit_code':r.returncode,'status':out['status']})
L=load_L();checks=0
for i in range(81):
 q={**base,'entries':[[i,i,'1']]};out=check(q);Y={(a,b):Q(v)for a,b,v in out['entries']}
 assert all(Y.get((j,j),0)==L[j][i]for j in range(81));checks+=1
for i,j in [(0,1),(2,7),(40,41),(0,80)]:
 out=check({**base,'entries':[[i,j,'1']]});assert out['entries']==[[i,j,str((L[i][i]+L[j][j])/2)]];checks+=1
out={'schema':'Theory408GeometricMatrixJump-v1','automatic_promotions':0,'cli_cases':rows,'exact_basis_checks':checks,'maximum_exit_rate':str(max(L[i][i]for i in range(81))),
'actual_carrier':'Original Rosenblatt U in [0,1]^3; i=floor(81U1), r=81U1-i, tail=(r,U2,U3). Unitary (Wf)_i(v)=f((i+v1)/81,v2,v3)/9 maps L2(mu) to C81 tensor L2([0,1]^3). Eij transport cells at fixed tail.',
'quantum_generator':'G(X)=(DX+XD)/2-sum_(i!=j)q_ij Eji X Eij, D=diag(L_ii), q_ij=-L_ij. Thus G(diag f)=diag(L81f), and G(Eij)=(d_i+d_j)Eij/2 for i!=j. Symmetry gives normalized-trace reversibility.',
'complete_positivity_proof':'For0<=h<=1/max d_i use Kraus K0=sqrt(I-hD), Kij=sqrt(h q_ij)Eij. Their map sum K*XK is unital and trace-preserving, equals I-hG+O(h²), and its product limit is exp(-tG). Matrix amplification gives complete positivity.',
'faithful_normal_geometric_state':'Choose any enumeration e_m of the Fourier orthonormal basis of the tail cube and weights w_m>0,sum w_m=1. sigma=(I81/81) tensor sum_m w_m |e_m><e_m| is a faithful normal state on B(L2(mu)). Since |e_m|=1, sigma(M_f)=integral f dmu. On M81 tensor I it is normalized trace. G tensor id preserves it.',
'return':'id_M81 tensor omega_tail is a normal sigma-preserving conditional expectation onto M81 tensor I; it intertwines G tensor id with G. The diagonal return agrees with cell averages on multiplication observables.',
'hostile':'M81 cannot embed unitally into the commutative L-infinity(mu): [E01,E10]=E00-E11!=0. The enlarged B(L2) receiver is mandatory.',
'guards':['No smooth/H1/Dirac-square, physical force or native instruction comparison is supplied.','The infinite tail is retained; the normal state is not tracial on all B(L2).','Tensor identity on the tail leaves infinite spectral multiplicity, so no compact resolvent or full Hilbert heat trace follows.','Bernstein subordination preserves the finite matrix diagonal restriction, with the same declared clock; it is not a geometric metric identification.'],'native_composable':False}
(D/'matrix-jump-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS6 actual CLI cases and85 exact matrix-basis checks')
