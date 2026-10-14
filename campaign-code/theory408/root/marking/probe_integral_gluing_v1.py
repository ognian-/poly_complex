from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
rd=lambda p:json.loads(Path(p).read_text())
M=lambda x:matrix(QQ,x)
old=rd('campaign-code/theory407/root/marking/compact-original-marking-data-v1.json')
res=rd('campaign-code/theory407/root/marking/resonant-branch-marking-v1.json')
tau=rd('campaign-code/theory407/root/marking/tauplus-conic-marking-v1.json')
cat=rd('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json')
G=M(old['original22_Gram']);NS=M(old['NS18_basis_original22'])
E=identity_matrix(QQ,22);bp=E[20];bm=E[21];h=bp+bm
ds=[vector(QQ,row+[0,0]) for row in res['branch_difference_original20']]
l0=(2*bp+3*bm-sum(ds,vector(QQ,22)))/5
lines=[l0]+[l0+d for d in ds]
assert sum(lines,vector(QQ,22))+bp==3*h
assert all(v*G*v==-2 and v*G*bp==1 and v*G*bm==0 for v in lines)
assert all(v*G*w==1 for i,v in enumerate(lines) for j,w in enumerate(lines) if i!=j)
L=span(ZZ,list(E.rows())+[l0]);U=L.basis_matrix();GU=U*G*U.transpose()
assert abs(U.det())==QQ(1)/5 and GU.det()==-1
assert all(x in ZZ for x in GU.list()) and all(x%2==0 for x in GU.diagonal())
# Complete primitive NS in the actual geometric unimodular lattice.
T=NS*G
NSrat=NS.row_space()
# A row in U is algebraic iff it pairs trivially with the rational orthogonal.
trans=T.right_kernel().basis_matrix()
Ncoords=(U*G*trans.transpose()).transpose().right_kernel().basis_matrix()
Ncoords=matrix(ZZ,Ncoords.denominator()*Ncoords).row_module().saturation().basis_matrix()
N=Ncoords*U
assert N.rank()==18 and N*G*trans.transpose()==0
GN=N*G*N.transpose()
assert GN.det()==-2304
assert abs(NS.solve_left(N).det())==QQ(1)/720
# Individual tau-plus conics have a geometric sigma-fixed component determined
# by their branch intersections. Their difference coordinates are already proved.
S6=M([list(v) for v in ds]+[list(bp),list(bm)])
G6=S6*G*S6.transpose()
diff=[vector(QQ,row+[0,0]) for row in tau['difference_original20']]
conics=[]
for fam,pair in enumerate([[0,2,1,0,2],[0,0,1,2,2]]):
    fixed=vector(QQ,[pair[j]-pair[0] for j in range(1,5)]+[1,1])*G6.inverse()*S6
    d1,d2=diff[2*fam:2*fam+2]
    r0=fixed+(2*d1+d2)/3
    rr=[r0,r0-d1,r0-d1-d2]
    for r in rr:
        assert r*G*r==-2 and r*G*h==2
        assert [r*G*l for l in lines]==pair
        assert all(x in ZZ for x in r*U.inverse())
    conics.extend(rr)
K=M(old['K16_basis_original20'])
anti_curves=[vector(QQ,list(vector(QQ,c['original16'])*K)+[0,0])+h for c in cat['curves']]
geom=span(ZZ,list(NS.rows())+lines+conics+anti_curves)
J=geom.basis_matrix();GJ=J*G*J.transpose()
index=sqrt(abs(GJ.det()/GN.det()))
enc=lambda m:[[str(v)for v in row]for row in m.rows()]
pin=lambda p:dict(path=str(p),bytes=Path(p).stat().st_size,sha256=sha256(Path(p).read_bytes()).hexdigest())
out=dict(schema='Theory408ActualIntegralCompactGluing-v1',status='PASS',automatic_promotions=0,
    branch_relation='sum_a L_a+Bplus=3h; h=Bplus+Bminus; L_-2=(2Bplus+3Bminus-sum D_a)/5',
    branch_lines_original22=enc(M(lines)),integral_basis_original22=enc(U),integral_Gram=enc(GU),integral_Gram_determinant=str(GU.det()),old_compact_index=5,
    primitive_NS_original22=enc(N),primitive_NS_integral_coordinates=enc(Ncoords),primitive_NS_Gram=enc(GN),primitive_NS_determinant=str(GN.det()),old_NS_index=720,
    tauplus_conic_original22=enc(M(conics)),tauplus_conic_branch_intersections=[[0,2,1,0,2],[0,0,1,2,2]],
    known_geometric_lattice_original22=enc(J),known_geometric_lattice_Gram_determinant=str(GJ.det()),known_geometric_lattice_index_in_NS=str(index),
    primitive_NS_geometric_representatives_supplied=bool(index==1),
    limits=['Primitive NS saturation produces integral Hodge columns; actual equations for all those columns require the geometric lattice index to be1 or additional producers.','Fixed a2 receiver only; no family, geometric cochain comparison or integral codimension2 Hodge generation follows.'],
    inputs=[pin('campaign-code/theory407/root/marking/compact-original-marking-data-v1.json'),pin('campaign-code/theory407/root/marking/resonant-branch-marking-v1.json'),pin('campaign-code/theory407/root/marking/tauplus-conic-marking-v1.json'),pin('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json')])
(D/'integral-gluing-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS compact index5; primitiveNS det',GN.det(),'known actual curves index',index)
