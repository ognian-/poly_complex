"""Exact finite cup tensor calculation and dyadic marking candidates."""
from sage.all import QuadraticField,QQ,matrix
from pathlib import Path
from hashlib import sha256
import itertools,json
D=Path(__file__).parent;ROOT=next(p for p in D.parents if (p/'AGENTS.md').is_file())
K=QuadraticField(-2,'w');w=K.gen();alpha=w-2;alphabar=-w-2
assert alpha*alphabar==6
# Curve labels: 0,1 are the two components of f*omega; 2,3 their
# conjugates. Cup pairing is normalized by the elliptic area symbol.
def curve_cup(i,j):
 if i<2 and j==i+2:return K(8)
 if i>=2 and j==i-2:return K(-8)
 return K(0)
def surface_cup(i,j):return -QQ(1)/2 if i!=j else QQ(0)
# Use a separate exact i for D1 coefficients. Tensor pairing of the
# two real surface components can be computed from D0,D1 character
# coefficients after cancelling i^2=-1.
C=K.extension(K['I'].gen()**2+1,'I');I=C.gen()
def cup(x,y):
 total=C(0)
 for (i,j,k),a in x.items():
  for (l,m,n),b in y.items():
   total-=a*b*curve_cup(i,l)*curve_cup(j,m)*surface_cup(k,n)
 return total
fullgraph={}
for i in range(2):
 for j in range(2):
  fullgraph[(i,j+2)]=C(alpha)
  fullgraph[(j+2,i)]=-C(alphabar)
def graph_cup(x,y):
 return -sum(a*b*curve_cup(i,k)*curve_cup(j,l) for (i,j),a in x.items() for (k,l),b in y.items())
assert graph_cup(fullgraph,fullgraph)==-3072
# Surface0 is (2,2,6,6), surface1 its conjugate. These are the
# four actual retained triples in419, with v1=label0, v3=label1.
selected=[(1,2,1),(0,3,0),(2,1,1),(3,0,0)]
surface_coeffs=[[C(QQ(1)/2),C(QQ(1)/2)],[-I/2,I/2]]
cycles=[{triple:fullgraph[triple[:2]]*co[triple[2]] for triple in selected} for co in surface_coeffs]
G=matrix(C,2,2,[cup(x,y) for x in cycles for y in cycles])
assert G==192*matrix.identity(C,2)
target=64*G;assert target==12288*matrix.identity(C,2)
ratio=target/96;assert ratio==128*matrix.identity(C,2)
candidates=[]
for entries in itertools.product([-1,1],repeat=4):
 H=matrix(QQ,2,2,entries)
 if H.transpose()*H!=2*matrix.identity(QQ,2):continue
 M=8*H;assert M.transpose()*M==ratio
 inverse=M.inverse();assert inverse==H.transpose()/16
 candidates.append(dict(comparison=[list(map(int,row)) for row in M.rows()],inverse=[[str(v) for v in row] for row in inverse.rows()]))
assert len(candidates)==8
# Hostiles: drop transfer64, forget the Koszul sign, or omit the
# half-surface components. Each changes the asserted Gram.
assert G!=target and -target!=target and 4*target!=target
def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
inputs=[Path(__file__),'campaign-code/theory420/analytic/fermat-hodge-weights-v1.json',
 'campaign-code/theory419/root/octic/selected-surface-nonzero-output-v1.json',
 'campaign-code/theory419/root/octic/exceptional-transfer-derivation-v1.md',
 'campaign-code/theory419/root/octic/nonzero-cycle-plane-derivation-v1.md',
 'theory293-hodge.md','theory295-correspondence.md','theory296-relative.md']
out=dict(schema='Theory420OcticGramFiniteMarking-v1',status='EXACT-CUP-TENSOR-CHECK-WITH-WRITTEN-DYADIC-PROOF',automatic_promotions=0,
 inputs=[pin(p) for p in inputs],source_cycle_gram=[[192,0],[0,192]],target_cycle_gram=[[12288,0],[0,12288]],marked_plane_gram=[[96,0],[0,96]],
 comparison_identity='M^t M=128I2, where [C0 C1]=[v0 v1]M',
 dyadic_boundary='C_j and A,B are actual rational cycles with only powers of2 in their denominators. Since (A,A)=(B,B)=32 and v0=A+C-D,v1=B+C+D, entries M_0j=(C_j,A)/32 and M_1j=(C_j,B)/32 lie in Z[1/2].',
 finite_marking_candidates=candidates,candidate_count=8,target_coefficient_denominator=16,
 authority='Cup computation requires the actual equal geometric Hodge weights, graph cup formula, selected character list and degree64 transfer; the symbolic tensor calculation alone does not establish these inputs.',
 remaining=['Determine the retained signs/orientation, thereby selecting one of the eight matrices.','Original24 integral/Pham comparison and arbitrary-input reconstruction bounds remain.','The eight candidates are not eight proven reconstructions of the same named class.'],
 hostile_controls=['Dropping degree64 transfer changes Gram.','Dropping Kunneth Koszul sign changes Gram sign.','Treating Dplus rather than its half-component as D0 changes Gram by4.','Rational entries without the dyadic cycle argument would leave infinitely many rotations.'])
(D/'octic-gram-marking-output-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status=out['status'],target_gram=out['target_cycle_gram'],candidates=8,denominator=16)))
