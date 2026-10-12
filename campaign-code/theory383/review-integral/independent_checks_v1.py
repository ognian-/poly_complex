from pathlib import Path
import sys,json,gzip,hashlib,runpy,copy,itertools
from fractions import Fraction as F
from sage.all import matrix,vector,ZZ,QQ,identity_matrix
R=Path.cwd();D=R/'campaign-code/theory383/review-integral';P=R/'campaign-code/theory383/integral-history';sys.path.insert(0,str(R/'apoly'))
import theory348_integral as C,theory349_integral as AC
out={'schema':'Theory383IndependentIntegralChecks-v1','automatic_promotions':0,'native_ports':0,'checks':[]}
def record(name,**data):
 out['checks'].append(dict(name=name,status='PASS',**data));print(name,'PASS',flush=True);(D/'independent-checks-v1.json').write_text(json.dumps(out,indent=2,default=str))
def rd(n):return json.load(gzip.open(P/n,'rt') if n.endswith('.gz') else open(P/n))
def dec(a):return {int(i):F(x) for i,x in a if F(x)}
seal=rd('primary-seal-v1.json');pins=seal['artifacts'];bad=[]
for p in pins:
 b=Path(p['path']).read_bytes()
 if len(b)!=p['bytes'] or hashlib.sha256(b).hexdigest()!=p['sha256']:bad.append(p['path'])
assert not bad;record('primary-seal-digests',files=len(pins))
# Work2: reconstruct original input, primal correction equation and full dual using actual cycles.
cycles=[C.boundary(4,{v:1},C.COMPLETED)for v in range(81)]+[C.coordinate_inclusion(3,{I:1})for I in C.AXIS_SETS[3]]
harm=C.add(*[({C.cell_address(v,I):q/27 for v in C.VERTICES},1)for I,q in zip(C.AXIS_SETS[3],[F(1,9),F(-1,10),F(1,11),F(-1,12)])]);sections=C.top_dual()
def original(t):return C.add((harm,1),*( (sections['boundary',i],s*t)for i,s in[(0,-1),(1,-1),(40,1),(41,1)]))
w=rd('work2-diagonal-v1.json.gz')
for a in w['vertex_certificates']:
 t=F(a['t']);r=dec(a['residual']);j=dec(a['J']);h=dec(a['primitive']);f=original(t);n=a['integer_periods'];rad=F(a['radius']);
 assert C.add((f,1),(j,-1),(AC.arithmetic_delta(2,h),-1))==r
 assert all(x.denominator==1 for x in j.values()) and [C.evaluate(j,c)for c in cycles]==n
 assert max(map(abs,r.values()))==rad==min(t/7,(1-t)/8)
 y=list(map(F,a['dual']));z=C.add(*[(c,q)for c,q in zip(cycles,y)]);assert sum(map(abs,z.values()))<=1
 assert sum(q*(C.evaluate(f,c)-v)for q,c,v in zip(y,cycles,n))==rad
assert sum(abs(q)for q in C.add((cycles[0],1),(cycles[1],1)).values())==14
assert all(sum(map(abs,c.values()))==8 for c in cycles[:81])
for a in w['anisotropic_probes']:
 t=F(a['t']);f=original(t);weights=list(map(F,w['anisotropic_weights']))
 for b in a['two_declared_sectors']:
  r=dec(b['residual']);y=list(map(F,b['dual']));n=b['integer_periods'];rad=F(b['radius']);assert[C.evaluate(r,c)for c in cycles]==[C.evaluate(f,c)-v for c,v in zip(cycles,n)]
  z=C.add(*[(c,q)for c,q in zip(cycles,y)]);assert sum(abs(q)*weights[i]for i,q in z.items())<=1
  assert max(abs(q)/weights[i]for i,q in r.items())==rad==sum(q*(C.evaluate(f,c)-v)for q,c,v in zip(y,cycles,n))
# New interior interpolations use actual 324/486 coordinates, not merely formula.
new=[]
for ia,ib,t in[(0,1,F(5,12)),(2,3,F(12,25))]:
 a,b=w['vertex_certificates'][ia],w['vertex_certificates'][ib];ta,tb=F(a['t']),F(b['t']);s=(t-ta)/(tb-ta)
 assert a['integer_periods']==b['integer_periods'];j=dec(a['J']);h=C.add((dec(a['primitive']),1-s),(dec(b['primitive']),s));r=C.add((dec(a['residual']),1-s),(dec(b['residual']),s));assert C.add((original(t),1),(j,-1),(AC.arithmetic_delta(2,h),-1))==r;rad=max(map(abs,r.values()));assert rad==min(t/7,(1-t)/8);new.append({'t':str(t),'radius':str(rad)})
record('Work2-original-primal-dual-and-new-interior',endpoints=4,anisotropic_sector_certificates=6,new_interiors=new,all_integer_sector_lower_bound='Puncture sector zero implies 2t/14; any nonzero puncture implies (1-t)/8; exhaustive dichotomy for this input only.')
# Rebuild diagonal independently as ordered subsets of each cube. No primary diagonal function used.
def diag(c):
 v,I=c
 for n in range(len(I)+1):
  for J in itertools.combinations(I,n):
   K=tuple(i for i in I if i not in J);w=tuple((v[i]+int(i in J))%3 for i in range(4));yield ((v,J),(w,K)),(-1)**sum(a>b for a in J for b in K)
def label(k,l):return ('p',l[1])if k==3 and l[0]=='boundary'else ('e',)+(l[1]if k==3 else l)
def proj(c):
 v,I=c;return{label(len(I),l):z for l,z in C.projection(len(I),{C.cell_address(v,I):1}).items()}
def hc(l):
 if l[0]=='p':return{(l,('e',)):1,(('e',),l):1}
 I=l[1:];return {(('e',)+J,('e',)+tuple(i for i in I if i not in J)):(-1)**sum(a>b for a in J for b in I if b not in J)for n in range(len(I)+1)for J in itertools.combinations(I,n)}
checks=0
for k in range(4):
 for a in range(C.CELL_COUNTS[k]):
  c=C.decode_cell(k,a);lhs={};rhs={}
  for(x,y),u in diag(c):
   for l,v in proj(x).items():
    for m,w0 in proj(y).items():lhs[l,m]=lhs.get((l,m),0)+u*v*w0
  for l,u in proj(c).items():
   for lm,v in hc(l).items():rhs[lm]=rhs.get(lm,0)+u*v
  assert {x:v for x,v in lhs.items()if v}=={x:v for x,v in rhs.items()if v}
  z={a:1};rhs=C.add((C.boundary(k+1,C.contraction(k,z))if k<3 else{},1),(C.contraction(k-1,C.boundary(k,z))if k else{},1));assert C.add((z,1),(C.inclusion(k,C.projection(k,z)),-1))==rhs;checks+=1
B=matrix(ZZ,324,81,{(a,j):v for j in range(81)for a,v in C.boundary(4,{j:1},C.COMPLETED).items()});sm=B.smith_form(transformation=False);assert [abs(sm[i,i])for i in range(81)if sm[i,i]]==[1]*80;assert B*vector(ZZ,[1]*81)==0
record('X3-independent-ordered-diagonal-and-relative-Smith',cell_identities=checks,homotopy_identities=checks,relative_rank=80,coefficients='Z',H3_rank=84,punctures=80)
# Reconstruct all stored Lie matrices, use independent Smith calls and verify equal lattices.
l=rd('lie-weight9-full-integral-v1.json');A=matrix(ZZ,l['coordinate_matrices']['cycle']);B=matrix(ZZ,l['coordinate_matrices']['boundary']);sa=A.smith_form(transformation=False);sb=B.smith_form(transformation=False)
assert [abs(sa[i,i])for i in range(88)]==[1]*88==[abs(sb[i,i])for i in range(88)];T=A.solve_right(B);assert all(t in ZZ for t in T.list())and abs(T.det())==1
record('weight9-independent-full-integer-lattices',dimensions=list(A.dimensions()),relative_change_of_basis_determinant=str(T.det()),rational_joint_kernel_dimension='Inherited Theory382 exact face computation; reconstructed face checks below.')
# Independently rebuild exterior multiplication by counting inversions; changed composite gcd and max power.
def prod(u,v):return(u|v,0 if u&v else(-1)**sum(i>j for i in range(3)if u>>i&1 for j in range(3)if v>>j&1))
E=runpy.run_path(str(P/'exterior_second_v1.py'));erows=[]
for n,a,b,m in[(2,18,30,7),(3,30,24,30),(3,7,11,2)]:
 z=E['execute'](dict(schema='ExteriorSecondInput-v1',rank=n,a=a,b=b,power=m));N=2**n;A0=a//__import__('math').gcd(a,b);B0=b//__import__('math').gcd(a,b);K=matrix(ZZ,2*N,3*N)
 for u in range(N):
  for block,target,mask,c in[(0,0,1,1),(1,1,2,1),(2,0,2,B0),(2,1,1,A0)]:
   w0,sg=prod(u,mask);K[target*N+w0,block*N+u]+=c*sg
 L=matrix(ZZ,z['second_matrix']);assert K*L==0 and K.right_kernel().rank()==L.rank();S=L.smith_form(transformation=False);assert all(abs(S[i,i])==1 for i in range(L.rank()));bad=matrix(ZZ,L);bad[2,2*N]*=-1;assert K*bad!=0;erows.append([n,a,b,m,L.rank()])
record('exterior-independent-signed-kernel-and-hostile',changed_cases=erows)
# Fiveary changed axes and explicit wrong Koszul source noncycle; full matrices supplied by primary function but boundary independently recomputed.
V=runpy.run_path(str(P/'cubical_fiveary_v1.py'))
def bd_cube(c):
 v,I=c
 for j,i in enumerate(I):
  J=tuple(k for k in I if k!=i);w=list(v);w[i]+=1;yield(tuple(w),J),(-1)**j;yield(v,J),-(-1)**j
def tbd(cs):
 before=0
 for j,c in enumerate(cs):
  for z,v in bd_cube(c):yield cs[:j]+(z,)+cs[j+1:],v*(-1)**before
  before+=len(c[1])
def bdict(z):
 r={}
 for cs,v in z.items():
  for x,w0 in tbd(cs):r[x]=r.get(x,0)+v*w0
 return{k:v for k,v in r.items()if v}
frows=[]
for axes in[(0,1),(0,3),(1,2),(2,3)]:
 c=((0,0,0,0),axes);v=V['V'](c,3);s=V['S'](c,3);rhs=bdict(v)
 for f,sg in bd_cube(c):
  for x,u in V['V'](f,3).items():rhs[x]=rhs.get(x,0)-sg*u
 assert{k:v for k,v in rhs.items()if v}==s;assert bdict(V['S'](c,3,True));frows.append({'axes':axes,'V_terms':len(v),'defect_terms':len(s)})
record('fiveary-independent-product-boundary-and-Koszul-hostile',changed_cases=frows)
# Source branch exact rational algebra, fresh endpoints all three directions / radices and literal table assumptions.
E=runpy.run_path(str(P/'eml_projective_v1.py'));S=runpy.run_path(str(P/'source376_projective_branch_v1.py'));new=[]
for B0 in[5,49,99]:
 l,a,b=1,3,1
 for direction in[-1,0,1]:
  for left,right in[(F(l,B0),F(a+1,B0)),(F(l+1,B0),F(a,B0))]:
   z=S['execute']({'schema':'Source376ProjectiveBranchInput-v1','radix':B0,'left_digit':l,'read_digit':a,'write_digit':b,'direction':direction,'left':[left.numerator,left.denominator],'right':[right.numerator,right.denominator]});target=list(map(F,z['target_values']));tail=B0*right-a
   expected=[(b+left)/B0,tail]if direction==1 else[left,(b+tail)/B0]if direction==0 else[B0*left-l,(l+(b+tail)/B0)/B0]
   assert target==expected;new.append([B0,direction,str(left),str(right)])
for a,b in[((-17,31),(29,-7)),((1000000,-999999),(-999999,1000000))]:
 z=E['execute']({'schema':'EMLProjectiveInput-v1','left':list(a),'right':list(b)});assert list(map(F,z['exact_values']))==[F(*a)+F(*b),F(*a)*F(*b),1/F(*a)]
record('projective-EML-and-literal-branch-independent-arithmetic',new_full_prefix_cases=len(new),changed_signed_pair_cases=2,guard='Membership in allowed complete-symbol table is an input assumption, not checked by digits.')
out['status']='PASS';(D/'independent-checks-v1.json').write_text(json.dumps(out,indent=2,default=str))
