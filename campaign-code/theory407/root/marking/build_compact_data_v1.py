from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
rd=lambda p:json.load(open(p))
old=rd('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json');res=rd(D/'resonant-branch-marking-v1.json');new=rd(D/'tauplus-conic-marking-v1.json');data=rd('campaign-code/theory405/root/marking/decomposition-data-v2.json');cat=rd('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json')
M=lambda x:matrix(QQ,x);K=M(old['actual_complement_basis_in_Pham_cycles']);D4=M(res['branch_difference_original20']);E=K.stack(D4);T=E.transpose().inverse();G20=M(old['intersection_Gram']);GB=matrix(QQ,[[-2,3],[3,-2]]);G22=block_diagonal_matrix(G20,GB)
A4=M(new['difference_original16']);L=A4.transpose().solve_right(identity_matrix(QQ,16)) if False else (A4*A4.transpose()).inverse()*A4
assert L*A4.transpose()==identity_matrix(QQ,4)
Pi=M(data['transcendental_projector']);Pa=M(cat['anti_projector_16_by16']);Pr=identity_matrix(QQ,16)-Pi-Pa
assert A4.transpose()*L*Pr==Pr
NS=[]
for row in M(cat['anti_basis_8_by16']).stack(A4).rows():NS.append(list(row*K)+[QQ(0)]*2)
for row in D4.rows():NS.append(list(row)+[QQ(0)]*2)
NS.extend([[QQ(0)]*20+[1,0],[QQ(0)]*20+[0,1]])
NS=M(NS);assert NS.rank()==18
H=matrix(QQ,[[0,1],[1,0]]);S=matrix(QQ,[[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]]);Sigma=matrix(QQ,[[0,-1,0,0],[1,-1,0,0],[0,0,0,-1],[0,0,1,-1]])
B=M(data['C_transpose'])*S;Bs=B*Sigma.transpose();rows=[]
for j in range(2):v=[QQ(0)]*134;v[j]=1;rows.append(v)
for row in NS.rows():
 for j in range(2):
  v=[QQ(0)]*134
  for k in range(22):v[2+2*k+j]=row[k]
  rows.append(v)
for BB in [B,Bs]:rows.append([QQ(0)]*46+list((K.transpose()*BB).list())+[QQ(0)]*8)
Basis=M(rows);G134=block_diagonal_matrix(H,G22.tensor_product(H),G22.tensor_product(S));Gram=Basis*G134*Basis.transpose()
assert Basis.rank()==40 and Gram.rank()==40
assert G20.det()==5 and G22.det()==-25 and abs(E.det())==81
enc=lambda m:[[str(v)for v in row]for row in m.rows()]
pin=lambda p:dict(path=str(p),bytes=Path(p).stat().st_size,sha256=sha256(Path(p).read_bytes()).hexdigest())
out=dict(schema='Theory407CompactOriginalMarkingData-v1',status='PASS',automatic_promotions=0,marking='Theory407-original20-Pham-plus-oriented-boundary2-rational-v1',ordered_basis='Original20 oriented Pham cycles, then Bplus=(z,V-i*u^3), Bminus=(z,V+i*u^3). Rational basis; not a claimed unimodular integral basis.',original20_to_K16_D4=enc(T),K16_D4_to_original20=enc(E.transpose()),K16_basis_original20=enc(K),tauplus_difference_coordinate_map_4_by16=enc(L),tauplus_difference_original16=enc(A4),tauplus_difference_to_six_conics=new['difference_matrix'],original22_Gram=enc(G22),original20_Gram_determinant=str(G20.det()),original22_Gram_determinant=str(G22.det()),K16_D4_index_in_original20=str(abs(E.det())),original22_index_in_unimodular_K3=5,NS18_basis_original22=enc(NS),NS18_Gram=enc(NS*G22*NS.transpose()),full134_Hodge40_basis=enc(Basis),full134_Hodge40_Gram=enc(Gram),full134_Hodge40_Gram_determinant=str(Gram.det()),rational_hodge_dimension=40,equation_domain_dimension=40,integral_full_Hodge_generation=False,full_integral_gluing_matrix=False,inputs=[pin(D/'resonant-branch-marking-v1.json'),pin(D/'tauplus-conic-marking-v1.json'),pin('campaign-code/theory405/root/marking/decomposition-data-v2.json')])
(D/'compact-original-marking-data-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS fullrational134 Hodge40 Gramdet',Gram.det(),'NSdet',(NS*G22*NS.transpose()).det())
