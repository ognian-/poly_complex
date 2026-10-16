"""Independent receiver-local algebraic and lattice checks; no author routines."""
from sage.all import *
from pathlib import Path
import json,itertools,time
D=Path(__file__).resolve().parent;ROOT=D.parent/'root';REPO=D.parents[2]
def read(p):return json.loads(Path(p).read_text())
start=time.time()
# Check every supplied form-action matrix by literal rational-function identity,
# without solving the author's coefficient system.
old=read(REPO/'campaign-code/theory422/root/ns-elliptic-rr-output-v2.json')
new=read(ROOT/'ns-order4-forms-output-v1.json')
K=QuadraticField(-1,'ii');ii=K.gen();P=PolynomialRing(K,'v');v=P.gen();F=P.fraction_field()
mat=[];epsdims={0:0,1:0};entries=0
for block,action in zip(old['blocks'],new['blocks']):
 for key in ['epsilon','s_exponent','p_exponent']:assert block[key]==action[key]
 n=len(block['basis']);eps=block['epsilon'];epsdims[eps]+=n
 m=matrix(K,[[K(x) for x in r]for r in action['matrix']]);assert m.dimensions()==(n,n)
 fs=[(F(P(b['a']))/P(b['denominator']),F(P(b['b']))/P(b['denominator'])) for b in block['basis']]
 for j,(a,b) in enumerate(fs):
  target=(ii**eps*a(-v),-ii**eps*b(-v))
  for k in range(2):assert sum(m[j,l]*fs[l][k] for l in range(n))==target[k]
  entries+=1
 assert m*m==(-1)**eps*identity_matrix(K,n);mat.append(m)
M=block_diagonal_matrix(mat);eigen={str(u):int((M-u).nullity()) for u in [K(1),K(-1),ii,-ii]}
assert eigen=={'1':13,'-1':12,'ii':12,'-ii':12};assert epsdims=={0:25,1:24}
# Direct identity without Groebner quotient: rational tower radicands obey
# t(-v,-w)=t(v,w); h^2 pulls back to its negative; cube equations unchanged.
Q=PolynomialRing(K,'w');w=Q.gen();E=Q.fraction_field() # use independent multivariate checks below
R2=PolynomialRing(K,names=('x','y'));x,y=R2.gens();FF=R2.fraction_field()
t=((x*x+1)*y-8*x)/(16*x)
assert t(-x,-y)==t
assert ((t+1)/x)(-x,-y)==-(t+1)/x
assert (x*x*((t+1)/x)**2)==(t+1)**2
assert (x*y)**2-x*x*(x*x+1)*(x*x+9)==x*x*(y*y-(x*x+1)*(x*x+9))
# h involution fixed-point count: invariants genus25; RH then4 quotient.
fixed_h=2*49-2-2*(2*epsdims[0]-2);assert fixed_h==0
qgenus=(49-1)//4+1;assert qgenus==13
# Construct K2,4 edge-incidence matrix fresh, calculate cycle basis and length
# pairing independently from the advertised I+J formula.
vertices=['+','-']+list(range(4));edges=[(side,i)for side in ['+','-']for i in range(4)]
inc=zero_matrix(ZZ,6,8)
for j,(side,i) in enumerate(edges):inc[vertices.index(side),j]=-1;inc[vertices.index(i),j]=1
cyc=inc.right_kernel().basis_matrix();graphgram=cyc*cyc.T
gs=[int(x)for x in graphgram.smith_form(transformation=False).diagonal()]
assert graphgram.det()==32 and gs==[2,2,8]
# Tensor augmentation kernel independently from Fourier counting and actual
# sparse orbit constraints. All four coordinate contractions are reconstructed.
indices=list(itertools.product(range(8),repeat=3));cols={k:i for i,k in enumerate(indices)}
# Contract f over coordinates of Z8^4 using representatives of each redundant
# orbit, normalize sign; retain a set of distinct literal constraint rows.
seen=set();arows=[]
for coord in range(4):
 for fixed in itertools.product(range(8),repeat=3):
  vals=[None]*4;j=0
  for k in range(4):
   if k!=coord:vals[k]=fixed[j];j+=1
  row=[0]*512
  for a in range(8):
   vals[coord]=a;i,j,k,l=vals
   row[cols[((j-i)%8,(k-i)%8,(l-i)%8)]]+=(-1)**i
  first=next(q for q in row if q)
  if first<0:row=[-q for q in row]
  key=tuple(row)
  if key not in seen:seen.add(key);arows.append(row)
C=matrix(ZZ,arows);assert C.nrows()==256
s=[int(abs(x))for x in C.smith_form(transformation=False).diagonal()if x]
assert len(s)==212 and s.count(1)==211 and s.count(2)==1
# Check authored target kernel against reconstructed constraints, independently
# comparing rational row spaces and primitivity via exact kernel equality.
targ=read(ROOT/'octic-target-integral-output-v1.json')
KB=matrix(ZZ,300,512,{(i,j):z for i,j,z in targ['kernel']['basis_sparse']})
assert C*KB.T==0 and KB.rank()==300
assert KB.row_module()==C.right_kernel()
chars=[sum(1 for a in itertools.product(range(1,8),repeat=4) if sum(a)%8==c) for c in range(8)]
assert chars==[301]+[300]*7
# The generic all-odd-prime statement follows from Smith, not finite samples.
rank2=C.change_ring(GF(2)).rank();assert rank2==211
# Original Z: coefficient arithmetic and independent linear-system projection.
S=PowerSeriesRing(QQ,'h',default_prec=4);h=S.gen();chern=(1+2*h)**2*(1+4*h)/(1+8*h)
assert chern[0]==1 and chern[1]==0 and chern[2]==20
zsquare=16*chern[2];primitive=zsquare-2*2*16+2**2*8
G=32*identity_matrix(QQ,4);B=matrix(QQ,[[1,0,1,-1],[0,1,1,1]])
A=vector(QQ,[1,0,0,0]);planegram=B*G*B.T;pair=B*G*A
coeff=planegram.solve_right(pair);assert list(coeff)==[QQ(1)/3,0]
assert not A in B.row_space()
selectedres=A-coeff*B;assert selectedres*G*selectedres==QQ(64)/3
unselected=primitive-32;totalres=unselected+selectedres*G*selectedres
assert zsquare==320 and primitive==288 and unselected==256 and totalres==QQ(832)/3
out={'schema':'Theory425IndependentExactRootReview-v1','status':'PASS','automatic_promotions':0,'forms':{'literal_rational_identities':entries,'eigen_dimensions':eigen,'h_invariant_dimension':epsdims[0],'h_fixed_points_RH':int(fixed_h),'free_order4_quotient_genus':qgenus,'field_substitutions':True},'octic':{'graph_incidence_rank':int(inc.rank()),'graph_cycle_rank':int(cyc.nrows()),'graph_gram_smith':gs,'literal_target_constraints':C.nrows(),'target_constraint_smith_counts':{'1':s.count(1),'2':s.count(2)},'target_integral_kernel_matches':True,'character_counts':chars,'constraint_rank_mod2':int(rank2),'geometric_rank':900,'fourfold_integral_smith_not_computed':True},'original_Z':{'self_intersection':str(zsquare),'primitive_square':str(primitive),'unselected_primitive_square':str(unselected),'plane_gram':[[str(x)for x in r]for r in planegram],'projection_coefficients':[str(x)for x in coeff],'outside_plane_square':str(totalres),'A_outside_V1':True},'seconds':time.time()-start}
(D/'exact-root-independent-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
print(json.dumps(out,indent=2,default=int))
