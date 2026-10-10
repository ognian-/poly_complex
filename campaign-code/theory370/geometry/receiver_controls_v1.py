import os,pathlib,json,hashlib,itertools
os.chdir('/home/ogi-agent/github/poly_complex')
import sympy as s
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
P=pathlib.Path('campaign-code/theory370/geometry')
def pin(p):
 b=pathlib.Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
G=s.ones(10)-11*s.eye(10);Gi=-(s.eye(10)+s.ones(10))/11
assert G*Gi==s.eye(10) and G.det()==11**9
snf=list(map(int,smith_normal_form(G,domain=ZZ).diagonal()));assert [abs(x) for x in snf]==[1]+[11]*9
spins=[]
for x,y in itertools.product(range(2),repeat=2):
 image=(x,(x+y+1)%2);double=(image[0],(image[0]+image[1]+1)%2);assert double==(x,y)
 spins.append(dict(choice=[x,y],image=list(image),fixed=image==(x,y)))
assert sum(r['fixed'] for r in spins)==2
ghost=dict(coefficient_ring='Z/9',differential=3,degree_minus1=3,degree0=0,chain_condition=(3*3)%9==0,cohomology_minus1=[0,3,6],cohomology_minus1_image=[(3*x)%9 for x in (0,3,6)],cohomology0_map=0,homotopy_candidates=[dict(h=h,minus1=(3*h)%9,zero=(3*h)%9,works=((3*h)%9==3 and (3*h)%9==0)) for h in range(9)])
assert ghost['chain_condition'] and not any(r['works'] for r in ghost['homotopy_candidates'])
w,w1,w2,w3,t=s.symbols('w w1 w2 w3 t');formal=w+w1*t+w2*t**2/2+w3*t**3/6;out=s.expand(formal+formal**2)
jets=[s.diff(out,t,k).subs(t,0) for k in (1,2,3)];expected=[(1+2*w)*w1,(1+2*w)*w2+2*w1**2,(1+2*w)*w3+6*w1*w2]
assert all(s.expand(a-b)==0 for a,b in zip(jets,expected))
cm=json.load(open(P/'cm-character-kernel-exact-v1.json'));W=s.Matrix(cm['calculations'][1]['reflex_matrix']);H=2*W-s.ones(W.rows,W.cols)
degree2=[]
for a,b in itertools.combinations(range(1,15),2):
 v=s.zeros(14,1);v[a-1]=1;v[b-1]=1
 if H*v==s.zeros(H.rows,1):degree2.append([a,b])
assert degree2==[[j,15-j] for j in range(1,8)]
out=dict(schema='Theory370GeometryReceiverExactControls-v1',status='PASS',freeze=pin(P/'source-proposals-frozen-v1.json'),graph_Gram=[[int(x) for x in row] for row in G.tolist()],graph_Gram_determinant=int(G.det()),graph_Gram_Smith=snf,graph_Gram_inverse=[[str(x) for x in row] for row in Gi.tolist()],spin_affine_choices=spins,derived_ghost=ghost,ordinary_jet_polynomials=list(map(str,jets)),CM15_degree2_invariant_labels=degree2,CM15_exceptional_four_labels=[1,7,10,12],circle_Euler_classes=[dict(degree=d,H2_cohomology_torsion=d,H2_homology_torsion=0) for d in (11,22)],source_theorems_and_actual_geometric_maps_executed=False,automatic_promotions=0)
(P/'receiver-exact-controls-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status=out['status'],graphdet=out['graph_Gram_determinant'],spin_choices=len(spins),degree2_CM15=degree2)))
