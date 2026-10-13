"""Changed original-receiver comparisons: six-state graph and single-J11 torsion."""
from pathlib import Path
import json,hashlib,itertools
from sage.all import QQ,ZZ,GF,matrix,vector,PolynomialRing
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).parent
def enc(A):return [[str(x) for x in row] for row in A.rows()]
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
p=ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json'
L=matrix(QQ,json.loads(p.read_bytes())['boundary_capacitance'])
# Literal lexicographic periodic3 four-cube order, then a declared changed
# six-label map: first digit retained, second digit1/2 merged, last two forgotten.
words=list(itertools.product(range(3),repeat=4))
labels=[(x,y) for x in range(3) for y in range(2)]
groups=[[i for i,w in enumerate(words) if (w[0],int(w[1]!=0))==label] for label in labels]
J=matrix(QQ,81,6)
for c,g in enumerate(groups):
 for i in g:J[i,c]=1
G=J.T*J;P=G.inverse()*J.T;A=P*L*J
assert all(A[i,j]<=0 for i in range(6) for j in range(6) if i!=j)
assert A*vector(QQ,[1]*6)==0 and G*A==A.T*G
native_edges={(i,j) for i in range(6) for j in range(i) if sum(abs(a-b) for a,b in zip(labels[i],labels[j]))==1}
assert len(native_edges)==7
extra=[dict(vertices=[labels[i],labels[j]],conductance=str(-(G*A)[i,j])) for i in range(6) for j in range(i) if A[i,j] and (i,j) not in native_edges]
assert extra
memory=P*L*L*J-A*A
assert memory==P*L*(matrix.identity(QQ,81)-J*P)*L*J
clock=QQ(66)/5;T=matrix.identity(QQ,81)-L/clock;coarse=P*T*J
assert P*T*T*J-coarse*coarse==memory/(clock*clock)
F=GF(5);basis=[matrix(F,[[1,0],[0,-1]]),matrix(F,[[0,1],[0,0]]),matrix(F,[[0,0],[1,0]])]
gens=[matrix(F,[[1,1],[0,1]]),matrix(F,[[1,0],[1,1]])]
ad=[]
for g in gens:
 cols=[]
 for b in basis:
  x=g*b*g.inverse();cols.append(vector(F,[x[0,0],x[0,1],x[1,0]]))
 ad.append(matrix(F,cols).T)
coinvariant=block=None
coinvariant=(ad[0]-matrix.identity(F,3)).augment(ad[1]-matrix.identity(F,3))
assert coinvariant.rank()==3
Q=PolynomialRing(ZZ,'t');t=Q.gen();weil=t**10+24*t**5+243
order3=weil(1);twist3=weil(-1);order9=order3*twist3
assert (order3,twist3,order9)==(268,220,58960)
assert ZZ(order9).valuation(5)==1
out=dict(schema='Theory399NativeGraphAndSingleJacobianGuards-v1',automatic_promotions=0,
 inputs=[pin(p)],six_state=dict(labels=labels,groups=groups,coarse_Gram=enc(G),generator=enc(A),
  original_native_graph_edges=7,extra_positive_couplings=extra,
  second_order_memory_rank=memory.rank(),second_order_memory=enc(memory),
  conclusion='Declared six-label compression has actual extra wrap couplings; it is not the original seven-edge two-by-one native graph. Any removal changes energy/transition law. Original metric/state/clock adapter remains open.'),
 single_J11=dict(Weil_polynomial=str(weil),F3_points=str(order3),quadratic_twist_F3_points=str(twist3),
  F9_points=str(order9),F9_five_primary_order=5,anti_Frobenius_five_torsion_dimension=1,
  adjoint_generators=[enc(a) for a in ad],adjoint_coinvariant_rank=3,
  conclusion='The three independent anti-Frobenius order-five directions on J11^3 cannot inject into the original single J11(F9)[5]. Any SL2(F5)-equivariant linear map from its adjoint3 module to a one-dimensional representation is zero.',
  guards=['Uses the already constructed nonzero order-five class and pinned Weil polynomial.',
          'Only the finite F9 rational five-torsion/Albanese receiver is bounded.',
          'No impossibility for arbitrary Chow kernels, extension fields, other target varieties or characteristic-zero cycles.',
          'Rational cohomology kills these torsion classes.']),
 native_composable=False,whole_parent_closed=False)
target=OUT/'native-graph-and-torsion-v1.json';assert not target.exists();target.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS six-label native graph guard, memoryrank',memory.rank(),'and originalF9five-torsion rank1 versus adjoint3')
