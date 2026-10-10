import os,json,pathlib,hashlib,itertools,math
os.chdir('/home/ogi-agent/github/poly_complex')
import sympy as s
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
P=pathlib.Path('campaign-code/theory370/geometry')
def pin(p):
 b=pathlib.Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
data=[]
for m in (11,15):
 U=[u for u in range(1,m) if math.gcd(u,m)==1]
 W=s.Matrix([[int((u*j)%m<=(m-1)//2) for j in range(1,m)] for u in U]);H=2*W-s.ones(len(U),m-1)
 data.append(dict(m=m,units=U,CM_type=list(range(1,(m+1)//2)),reflex_matrix=[[int(v) for v in row] for row in W.tolist()],reflex_rank=int(W.rank()),hodge_sign_rank=int(H.rank()),reflex_smith=[int(a) for a in smith_normal_form(W,domain=ZZ).diagonal()],hodge_half_smith=[int(a) for a in smith_normal_form(H[:,:((m-1)//2)],domain=ZZ).diagonal()],rational_kernel=[list(map(str,v)) for v in W.nullspace()]))
 # The paired equations saturate the entire m11 kernel, since their
 # quotient is the free lattice (x1,...,x5,c), x_(11-i)=c-x_i.
 if m==11:
  equations=[]
  for i in range(1,5):
   v=[0]*10
   for j,z in ((i,1),(11-i,1),(5,-1),(6,-1)):v[j-1]+=z
   assert W*s.Matrix(v)==s.zeros(len(U),1);equations.append(v)
  L=s.Matrix(equations)
  data[-1]['saturated_kernel_basis']=equations;data[-1]['kernel_basis_smith']=[int(a) for a in smith_normal_form(L,domain=ZZ).diagonal()]
  data[-1]['good_modular_primes']={str(p):dict(sign_half_rank=int(s.polys.matrices.DomainMatrix.from_Matrix(H[:,:5]).convert_to(s.GF(p)).rank()),reflex_rank=int(s.polys.matrices.DomainMatrix.from_Matrix(W).convert_to(s.GF(p)).rank()),saturated_kernel_rank=int(s.polys.matrices.DomainMatrix.from_Matrix(L).convert_to(s.GF(p)).rank())) for p in (2,3,5,7,13)}
 else:
  # Nine printed source equations reconstructed against actual full type.
  rels=[[(i,1),(15-i,1),(7,-1),(8,-1)] for i in range(1,7)]+[[(9,1),(12,1),(8,-1),(13,-1)],[(11,1),(12,1),(9,-1),(14,-1)],[(10,1),(12,1),(8,-1),(14,-1)]]
  L=[]
  for rel in rels:
   v=[0]*14
   for j,z in rel:v[j-1]+=z
   assert W*s.Matrix(v)==s.zeros(len(U),1);L.append(v)
  data[-1]['source_relation_basis']=L;data[-1]['relation_smith']=[int(a) for a in smith_normal_form(s.Matrix(L),domain=ZZ).diagonal()]
  data[-1]['actual_primitive_factor_CM_type']=[j for j in range(1,8) if math.gcd(j,15)==1]
  # Turn the last relation into the exceptional balanced degree-four class.
  v=[0]*14
  for j in (10,12,7,1):v[j-1]=1
  assert H*s.Matrix(v)==s.zeros(len(U),1)
  data[-1]['exceptional_four_slot_labels']=[1,7,10,12]
  data[-1]['exceptional_full_torus_weight_nonzero']=[v[i-1]-v[15-i-1] for i in range(1,8)]
dimensions={}
for n in (1,2,3,4):
 t=s.symbols('t');base=sum(math.comb(n,k)**2*t**k for k in range(n+1));poly=s.Poly(base**5,t)
 dimensions[str(n)]=[int(poly.nth(k)) for k in range(5*n+1)]
 # Degree2 source construction uses n diagonal K+ blocks and n(n-1)/2 K blocks.
 assert dimensions[str(n)][1]==5*n*n
out=dict(schema='Theory370CMCharacterKernelExact-v1',status='PASS',freeze=pin(P/'source-proposals-frozen-v1.json'),calculations=data,all_power_Hodge_degree_dimensions=dimensions,divisor_generator_recipe='diagonal pullbacks of (1+sigma^k)^*Theta span K+; cross-factor Poincare pullbacks along (x_r,sigma^k*x_s) span K, rational descent after K-splitting',authority='exact matrices and finite combinatorics; full envelope/classification supplied by written proof',automatic_promotions=0,integral_Betti_marking_supplied=False,Chow_ring_generation_claimed=False)
(P/'cm-character-kernel-exact-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status=out['status'],ranks=[(x['m'],x['reflex_rank'],x['hodge_sign_rank']) for x in data],good=data[0]['good_modular_primes'])))
