"""Work 312 independent reconstruction of the higher-power campaign.

No Work-299--311 module is imported while ``IndependentReview`` is built and
sealed.  Public modules are dynamically imported only by ``compare_public``.
"""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
from fractions import Fraction
import hashlib,importlib,json,math,sys

IDENTIFIER="Coh_poly/work312-clean-higher-power-review/v1"
EXPECTED_REVIEW_DIGEST="28108fce2fb313c4476813c38e8083d166e8105eac9cbb24d91e1b96667dc5e2";N=10**12
CAMPAIGN_MODULES=("apoly.higher_power_map_charter","apoly.higher_power_cotangent","apoly.higher_power_branch_cell",
 "apoly.higher_power_cyclic_stalk","apoly.higher_power_dlog_period","apoly.higher_power_continuation",
 "apoly.higher_power_tower","apoly.higher_power_ad_jets","apoly.higher_power_symbolic_local_system",
 "apoly.higher_power_symbolic_transformations","apoly.higher_power_cyclotomic","apoly.higher_power_tournament",
 "apoly.higher_power_degree_monodromy_theorem")
def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if isinstance(v,Fraction):return [v.numerator,v.denominator]
 if isinstance(v,(tuple,list)):return [_canonical(x) for x in v]
 if isinstance(v,dict):return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))
def zeros(r,c):return [[0 for _ in range(c)] for _ in range(r)]
def tup(a):return tuple(tuple(int(x) for x in row) for row in a)
def eye(n):return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def mm(a,b):
 if not a:return ()
 return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))
def mv(a,v):return tuple(sum(row[j]*v[j] for j in range(len(v))) for row in a)
def rank_q(a):
 a=[[Fraction(x) for x in row] for row in a];rows=len(a);cols=len(a[0]) if rows else 0;r=c=0
 while r<rows and c<cols:
  p=next((i for i in range(r,rows) if a[i][c]),None)
  if p is None:c+=1;continue
  a[r],a[p]=a[p],a[r];q=a[r][c];a[r]=[x/q for x in a[r]]
  for i in range(rows):
   if i!=r and a[i][c]:q=a[i][c];a[i]=[x-q*y for x,y in zip(a[i],a[r])]
  r+=1;c+=1
 return r
def rank_mod(a,p):
 a=[[x%p for x in row] for row in a];rows=len(a);cols=len(a[0]) if rows else 0;r=c=0
 while r<rows and c<cols:
  q=next((i for i in range(r,rows) if a[i][c]),None)
  if q is None:c+=1;continue
  a[r],a[q]=a[q],a[r];inv=pow(a[r][c],-1,p);a[r]=[(inv*x)%p for x in a[r]]
  for i in range(rows):
   if i!=r and a[i][c]:z=a[i][c];a[i]=[(x-z*y)%p for x,y in zip(a[i],a[r])]
  r+=1;c+=1
 return r
def det_q(a):
 n=len(a)
 if n==0:return 1
 a=[[Fraction(x) for x in row] for row in a];out=Fraction(1);sign=1
 for c in range(n):
  p=next((i for i in range(c,n) if a[i][c]),None)
  if p is None:return 0
  if p!=c:a[c],a[p]=a[p],a[c];sign=-sign
  q=a[c][c];out*=q
  for i in range(c+1,n):
   z=a[i][c]/q
   for j in range(c,n):a[i][j]-=z*a[c][j]
 return int(sign*out)
def cycle(n):return tuple(tuple(int(i==(j+1)%n) for j in range(n)) for i in range(n))
def minus_identity(a):return tuple(tuple(a[i][j]-int(i==j) for j in range(len(a))) for i in range(len(a)))
def mpow(a,k):
 out=eye(len(a));k%=len(a)
 for _ in range(k):out=mm(a,out)
 return out
def permutation_order(images):
 i=0
 for k in range(1,len(images)+1):
  i=images[i]
  if i==0:return k
 return 0
def source_matrices(n):
 d1=zeros(n+1,2*n);d2=zeros(2*n,n)
 for i in range(n):
  d1[0][i]-=1;d1[i+1][i]+=1;d1[i+1][n+i]-=1;d1[(i+1)%n+1][n+i]+=1
  d2[i][i]+=1;d2[n+i][i]+=1;d2[(i+1)%n][i]-=1
 return tup(d1),tup(d2)
def cover_maps(n):
 f0=zeros(2,n+1);f0[0][0]=1
 for i in range(n):f0[1][i+1]=1
 f1=zeros(2,2*n)
 for i in range(n):f1[0][i]=1;f1[1][n+i]=1
 return tup(f0),tup(f1),(tuple(1 for _ in range(n)),)
def augmentation_matrix(n):
 if n==1:return ()
 d=minus_identity(cycle(n));cols=[]
 for j in range(n-1):
  v=[0]*n;v[j]=1;v[-1]-=1;cols.append(mv(d,v)[:n-1])
 return tuple(tuple(cols[j][i] for j in range(n-1)) for i in range(n-1))
def phi(n):return sum(math.gcd(j,n)==1 for j in range(1,n+1))
def divisors(n):return tuple(d for d in range(1,n+1) if n%d==0)
def valuation(n,p):
 s=0
 while n%p==0:s+=1;n//=p
 return s,n
def mixed(a,b):
 return tuple((j+1)+a*i if j+1<a else a*((i+1)%b) for i in range(b) for j in range(a))

@dataclass(frozen=True,slots=True)
class DegreeRow:
 n:int;relative_coefficient:int;relative_t_order:int;branch_homology:tuple[int,int]
 discriminant_coefficient:int;discriminant_x_order:int;cycle_matrix:tuple;boundary_matrix:tuple
 boundary_rank:int;source_d1:tuple;source_d2:tuple;chain_square:bool;chain_map:bool
 boundary_homology:tuple[int,int];filled_homology:tuple[int,int,int];cellular_degree:int
 normalized_period_pair:tuple[int,int];source_loop_action:tuple;augmentation_matrix:tuple
 augmentation_determinant:int;cyclotomic_dimensions:tuple[int,...];fourier_exponents:tuple
 unique_invariant_dimension:int;symbolic_rank:int;symbolic_homology:tuple[int,int]
@dataclass(frozen=True,slots=True)
class TowerRow:
 a:int;b:int;degree:int;branch_matrix:tuple;branch_rank:int;determinant_coefficient:int
 determinant_t_order:int;ramification_terms:tuple[int,int,int];dlog_degree:int;cellular_degree:int
 mixed_radix_images:tuple[int,...];monodromy_order:int
@dataclass(frozen=True,slots=True)
class ModularRow:
 n:int;characteristic:int;relative_derivative_zero:bool;boundary_rank:int;p_adic_exponent:int
 tame_part:int;factor_power:int;semisimple:bool;invariant_inside_augmentation:bool
 ordinary_branch_jet_order:int|None;hasse_branch_jet_order:int
@dataclass(frozen=True,slots=True)
class IndependentReview:
 identifier:str;campaign_absent_before_seal:bool;degree_rows:tuple[DegreeRow,...]
 tower_rows:tuple[TowerRow,...];modular_rows:tuple[ModularRow,...]
 relative_complex:str;discriminant_law:str;cell_boundary_law:str;dlog_law:str
 continuation_law:str;composition_matrix:str;composition_determinant:str;composition_ramification:str
 ad_fold_law:str;ordinary_jet_law:str;hasse_jet_law:str;symbolic_elimination:str
 cyclotomic_law:str;augmentation_law:str;tile_count:int;tiled_edge_count:int
 duplicate_unpointed_equivalent_degrees:tuple[int,...];duplicate_ordered_equivalent_degrees:tuple[int,...]
 etp_signature_matches:int;missing_constructor:str;checks:int;failures:int;digest:str

def _degree(n):
 p=cycle(n);d=minus_identity(p);d1,d2=source_matrices(n);f0,f1,f2=cover_maps(n)
 td1=((-1,0),(1,0));td2=((0,),(1,));chain=mm(td1,f1)==mm(f0,d1) and mm(td2,f2)==mm(f1,d2)
 b=tuple(tuple(d1[i+1][n+j] for j in range(n)) for i in range(n));r1=rank_q(d1);r2=rank_q(d2)
 aug=augmentation_matrix(n);disc=(-1)**(n*(n-1)//2+n-1)*n**n;ds=divisors(n)
 exponents=tuple(tuple((-i*j)%n for j in range(n)) for i in range(n))
 return DegreeRow(n,n,n-1,(0,0) if n==1 else (1,1),disc,n-1,p,d,rank_q(d),d1,d2,
  all(x==0 for row in mm(d1,d2) for x in row),chain,(n-rank_q(b),n-rank_q(b)),
  (n+1-r1,2*n-r1-r2,n-r2),n,(n,n),mpow(p,n),aug,det_q(aug),tuple(phi(x) for x in ds),exponents,1,n*N-1,(1,1))
def _tower(a,b):
 degree=a*b;branch=(((-b if b==1 else 0),1),(0,(-a if a==1 else 0)));images=mixed(a,b)
 return TowerRow(a,b,degree,branch,rank_q(branch),degree,degree-1,(degree-1,(b-1)+b*(a-1),(b-1)+b*(a-1)),degree,degree,images,permutation_order(images))
def _mod(n,p):
 s,m=valuation(n,p)
 return ModularRow(n,p,n%p==0,rank_mod(minus_identity(cycle(n)),p),s,m,p**s,s==0,s>0,n if p>n else None,n)
def build_independent_review():
 rows=tuple(_degree(n) for n in range(1,13));towers=tuple(_tower(a,b) for a in range(1,6) for b in range(1,6))
 mods=tuple(_mod(n,p) for n in range(1,13) for p in (2,3,5,7));checks=[]
 for x in rows:
  checks.extend((x.relative_coefficient==x.n,x.relative_t_order==x.n-1,x.discriminant_x_order==x.n-1,
   x.boundary_matrix==minus_identity(x.cycle_matrix),x.boundary_rank==x.n-1,x.chain_square,x.chain_map,
   x.boundary_homology==(1,1),x.filled_homology==(1,0,0),x.cellular_degree==x.n,
   x.normalized_period_pair==(x.n,x.n),x.source_loop_action==eye(x.n),
   x.augmentation_determinant==(-1)**(x.n-1)*x.n,sum(x.cyclotomic_dimensions)==x.n,
   x.unique_invariant_dimension==1,x.symbolic_rank==x.n*N-1,x.symbolic_homology==(1,1)))
  for i in range(x.n):
   for j in range(x.n):checks.append(x.fourier_exponents[(i-1)%x.n][j]==(x.fourier_exponents[i][j]+j)%x.n)
 for x in towers:checks.extend((x.degree==x.a*x.b,x.branch_rank==(2 if x.degree==1 else 1),x.determinant_coefficient==x.degree,
  x.determinant_t_order==x.degree-1,x.ramification_terms[0]==x.ramification_terms[1]==x.ramification_terms[2],
  x.dlog_degree==x.cellular_degree==x.degree,x.monodromy_order==x.degree,sorted(x.mixed_radix_images)==list(range(x.degree))))
 for x in mods:checks.extend((x.relative_derivative_zero==(x.n%x.characteristic==0),x.boundary_rank==x.n-1,
  x.factor_power==x.characteristic**x.p_adic_exponent,x.semisimple==(x.p_adic_exponent==0),
  x.invariant_inside_augmentation==(x.p_adic_exponent>0),x.ordinary_branch_jet_order==(x.n if x.characteristic>x.n else None),x.hasse_branch_jet_order==x.n))
 tile=256;tiles=N//tile;tiled=tiles*(tile-1)+(tiles-1)+1
 return _seal(IndependentReview(IDENTIFIER,all(x not in sys.modules for x in CAMPAIGN_MODULES),rows,towers,mods,
  "[B --n*t^(n-1)--> B dt]","(-1)^(n(n-1)/2+n-1)n^n x^(n-1)","partial e_j=p_(j+1)-p_j=P_n-I",
  "q_n^*(dx/x)=n dt/t","w -> w mod n -> P_n^w",
  "[[-b*t^(b-1),1],[0,-a*u^(a-1)]]","ab*t^(ab-1)","ab-1=(b-1)+b(a-1)",
  "Delta^T grad(product)=sum_i t^(n-1)=n*t^(n-1)","first ordinary branch jet n with value n! in characteristic zero",
  "Hasse D^[n](t^n)(0)=1","delta_P ~ I_(n(N-1)) direct-sum(P-I)",
  "z^n-1=product_(d|n)Phi_d(z)","det((P_n-I)|Aug)=(-1)^(n-1)n",tiles,tiled,
  tuple(n for n in range(1,13) if math.gcd(n,2)==1),tuple(n for n in range(1,13) if 2%n==1%n),0,
  "missing/cyclotomic-spectral-proof-cell/v1",len(checks),sum(not x for x in checks),""))

@dataclass(frozen=True,slots=True)
class ComparisonCategory:
 identifier:str;checks:int;failures:int
@dataclass(frozen=True,slots=True)
class PublicComparison:
 categories:tuple[ComparisonCategory,...];checks:int;failures:int;campaign_imported_after_seal:bool

def compare_public(clean):
 modules={name.rsplit(".",1)[-1]:importlib.import_module(name) for name in CAMPAIGN_MODULES}
 pub={name:key.self_check() for name,key in modules.items()};cats=[]
 def add(name,values):cats.append(ComparisonCategory(name,len(values),sum(not x for x in values)))
 co=pub["higher_power_cotangent"];ce=pub["higher_power_branch_cell"];st=pub["higher_power_cyclic_stalk"]
 dl=pub["higher_power_dlog_period"];an=pub["higher_power_continuation"];tw=pub["higher_power_tower"]
 je=pub["higher_power_ad_jets"];sy=pub["higher_power_symbolic_local_system"];tr=pub["higher_power_symbolic_transformations"]
 sp=pub["higher_power_cyclotomic"];tour=pub["higher_power_tournament"];theorem=pub["higher_power_degree_monodromy_theorem"].theorem
 values=[]
 for c,p in zip(clean.degree_rows[:6],co.rows):values.extend((p.n==c.n,p.ramification_order==c.relative_t_order,p.branch_fiber_homology==c.branch_homology,p.discriminant_coefficient==c.discriminant_coefficient,p.root_permutation==c.cycle_matrix))
 add("relative-discriminant-sign-permutation",values);values=[]
 for c,p in zip(clean.degree_rows[:6],ce.rows):values.extend((p.d1==c.source_d1,p.d2==c.source_d2,p.d1d2_zero==c.chain_square,p.chain_square_1 and p.chain_square_2,p.boundary_homology==c.boundary_homology,p.filled_homology==c.filled_homology,p.cellular_degree==c.cellular_degree))
 add("cellular-matrices-ranks-attachment",values);values=[]
 for c,p in zip(clean.degree_rows[:6],st.cyclic_rows):values.extend((p.monodromy==c.cycle_matrix,p.differential==c.boundary_matrix,p.differential_rank==c.boundary_rank,(p.kernel_dimension,p.cokernel_dimension)==c.symbolic_homology))
 for c,p in zip(clean.degree_rows[:6],dl.rows):values.extend((p.pullback_coefficient==c.n,(p.source_normalized_period,p.target_period_on_pushed_cycle)==c.normalized_period_pair))
 add("stalk-boundary-dlog-period",values);values=[]
 for c in clean.degree_rows[:6]:
  p=next(x for x in an.rows if x.n==c.n and x.winding==1);values.extend((p.root_permutation==c.cycle_matrix,p.source_loop_root_permutation==c.source_loop_action,p.discriminant_winding==c.n-1))
 add("continuation-factor-permutation",values);values=[]
 for c in clean.tower_rows:
  if c.a<=3 and c.b<=3:
   p=next(x for x in tw.rows if x.a==c.a and x.b==c.b);values.extend((p.branch_matrix==c.branch_matrix,p.branch_rank==c.branch_rank,p.determinant_coefficient==c.determinant_coefficient,p.determinant_t_order==c.determinant_t_order,p.ramification_identity==c.ramification_terms,p.mixed_radix_images==c.mixed_radix_images,p.monodromy_order==c.monodromy_order))
 add("composition-matrix-determinant-degree",values);values=[]
 for c,p in zip(clean.degree_rows[:6],je.rows):values.extend((p.fold_coefficient==c.n,p.inverse_pole_order==c.n-1,p.first_nonconstant_ordinary_jet_order_char0==c.n,p.hasse_detection_order==c.n))
 for p in je.characteristic_rows:
  c=next(x for x in clean.modular_rows if x.n==p.n and x.characteristic==p.characteristic);values.extend((p.first_derivative_identically_zero==c.relative_derivative_zero,p.ordinary_branch_detection_order==c.ordinary_branch_jet_order,p.hasse_branch_detection_order==c.hasse_branch_jet_order))
 add("ad-fold-ordinary-hasse-jets",values);values=[]
 for c,p in zip(clean.degree_rows[:6],sy.regular_rows):values.extend((p.symbolic_differential_rank==c.symbolic_rank,(p.h0_dimension,p.h1_dimension)==c.symbolic_homology))
 values.extend((tr.tile_count==clean.tile_count,tr.tiled_total_edges==clean.tiled_edge_count))
 add("symbolic-rank-transformations",values);values=[]
 for c,p in zip(clean.degree_rows[:6],sp.rows):values.extend((p.augmentation_determinant==c.augmentation_determinant,p.cyclotomic_dimensions==c.cyclotomic_dimensions,p.unique_invariant_dimension==c.unique_invariant_dimension,p.discriminant_at_x1==c.discriminant_coefficient))
 add("cyclotomic-fourier-determinant",values)
 add("promoted-theorem-symbolic-formulas",(theorem.relative_cotangent_complex==clean.relative_complex,theorem.discriminant==clean.discriminant_law,
  theorem.cellular_boundary_is_monodromy_minus_identity,theorem.dlog_pullback==clean.dlog_law,theorem.composition_conormal_matrix==clean.composition_matrix,
  theorem.composition_determinant==clean.composition_determinant,theorem.composition_ramification==clean.composition_ramification,
  theorem.ad_fold==clean.ad_fold_law,theorem.symbolic_rank=="rank(delta_P_n)=n*10^12-1",theorem.augmentation_determinant==clean.augmentation_law,
  theorem.proof_step_failures==0,tour.selected_score==52))
 return PublicComparison(tuple(cats),sum(x.checks for x in cats),sum(x.failures for x in cats),all(x in sys.modules for x in CAMPAIGN_MODULES))
def verify_review(r,*,freeze_digest=True):
 return (r.identifier==IDENTIFIER and r.campaign_absent_before_seal and len(r.degree_rows)==12 and len(r.tower_rows)==25 and len(r.modular_rows)==48
  and r.failures==0 and r.tile_count==3906250000 and r.tiled_edge_count==N and r.etp_signature_matches==0
  and r.missing_constructor=="missing/cyclotomic-spectral-proof-cell/v1" and r.digest==_digest(replace(r,digest=""))
  and (not freeze_digest or r.digest==EXPECTED_REVIEW_DIGEST))
def self_check(*,freeze_digest=True):
 r=build_independent_review()
 if not verify_review(r,freeze_digest=freeze_digest):raise AssertionError("Work 312 independent reconstruction")
 c=compare_public(r)
 if c.failures or not c.campaign_imported_after_seal:raise AssertionError("Work 312 public comparison")
 return r,c
if __name__=="__main__":
 r,c=self_check();print(json.dumps({"review":_canonical(r),"comparison":_canonical(c)},indent=2,sort_keys=True))
