"""Independent reconstruction and interface adversarial review; writes only reviewer artifacts."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations,product
from collections import Counter
from functools import lru_cache
import json,gzip,hashlib,importlib.util,sys,copy,random
from sage.all import matrix,vector,QQ,ZZ
R=Path.cwd(); O=R/'campaign-code/theory381/review-integral'; B=R/'campaign-code/theory381/integral-history'; N=R/'campaign-code/theory381/root/nygaard'
sys.dont_write_bytecode=True
report={'schema':'Theory381IndependentIntegralChecks-v1','automatic_promotions':0,'native_ports':0,'formal_proofs':0}
def read(p): return json.loads(gzip.open(p,'rt').read() if str(p).endswith('.gz') else Path(p).read_text())
def module(path,name):
 spec=importlib.util.spec_from_file_location(name,path); m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def clean(d):return {k:v for k,v in d.items() if v}
def add(*terms):
 o={}
 for z,c in terms:
  for k,v in z.items():o[k]=o.get(k,0)+c*v
 return clean(o)
def dec(z):return {i:F(v) for i,v in z}
def pin(p):
 p=Path(p);v=p.read_bytes();return {'path':str(p.relative_to(R)) if p.is_relative_to(R)else str(p),'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest()}
seals=[]
for p in [B/'primary-seal-v1.json',N/'primary-seal-v1.json']:
 d=read(p); pins=d.get('pins',d.get('files'));fails=[]
 for a in pins:
  q=Path(a['path']); z=q.read_bytes()
  if len(z)!=a['bytes'] or hashlib.sha256(z).hexdigest()!=a['sha256']:fails.append(a['path'])
 assert not fails
 seals.append({'seal':pin(p),'verified_files':len(pins)})
report['seals']=seals
sources=read(B/'source-reread-v1.json.gz');ns=0
for a in sources:
 for s in a['spans']:
  p=Path(s['path']);z=p.read_bytes();assert hashlib.sha256(z).hexdigest()==s['sha256'];ls=z.decode().splitlines();expected='\n'.join(ls[s['start_line']-1:s['end_line']]);assert expected.strip()==s['text'].strip();ns+=1
report['sources']={'actions':len(sources),'exact_spans_reconstructed':ns}
# Reconstruct periodic cubical incidence from combinatorial coordinates, independently.
V=list(product(range(3),repeat=4));VI={v:i for i,v in enumerate(V)};A={k:list(combinations(range(4),k))for k in range(5)}
def addr(v,I):return VI[v]*len(A[len(I)])+A[len(I)].index(I)
def cb(k,i):
 v,I=V[i//len(A[k])],A[k][i%len(A[k])];o={}
 for j,t in enumerate(I):
  J=I[:j]+I[j+1:];w=tuple((x+(l==t))%3 for l,x in enumerate(v));o[addr(w,J)]=o.get(addr(w,J),0)+(-1)**j;o[addr(v,J)]=o.get(addr(v,J),0)-(-1)**j
 return clean(o)
def boundary(k,z):return add(*[(cb(k,i),c)for i,c in z.items()])
def delta(k,z):return clean({i:sum(z.get(j,0)*c for j,c in cb(k+1,i).items())for i in range(81*len(A[k+1]))})
def ev(z,c):return sum(z.get(i,0)*a for i,a in c.items())
cycles=[cb(4,i)for i in range(81)]+[{addr(v,I):1 for v in V if all(v[j]==0 for j in range(4)if j not in I)}for I in A[3]]
assert all(not boundary(3,z)for z in cycles)
# Only inherited input representatives imported; boundaries/checks above are independent.
sys.path.insert(0,str(R/'apoly'));import theory348_integral as old
sections=old.top_dual(old.DEFAULT_ROOT)
harm={addr(v,I):q/27 for I,q in zip(A[3],[F(1,9),F(-1,10),F(1,11),F(-1,12)])for v in V}
packet=read(B/'work2-signed-v1.json.gz');vertices=[]
for reg in packet['regions']:
 for row in reg['vertices']:
  a,b=F(row['a']),F(row['b']);f=add((harm,1),(sections['boundary',0],a),(sections['boundary',1],b),(sections['boundary',40],-a),(sections['boundary',41],-b));r=dec(row['residual']);h=dec(row['primitive']);J=dec(row['integral_J']);y=list(map(F,row['dual']));radius=F(row['radius'])
  assert add((f,1),(J,-1),(delta(2,h),-1))==r
  assert max(map(abs,r.values()))==radius==max(a/8,-b/8,(F(1,9)-b)/27)
  cyc=add(*[(z,t)for z,t in zip(cycles,y)]);assert sum(map(abs,cyc.values()))<=1 and ev(f,cyc)==radius
  assert [ev(f,c)for c in cycles[:81]]==[a if i==0 else b if i==1 else -a if i==40 else -b if i==41 else 0 for i in range(81)]
  vertices.append([str(a),str(b),str(radius)])
z=add((cycles[81],1),*[(cycles[i],1)for i in range(2,81,3)])
assert sum(map(abs,z.values()))==27 and not boundary(3,z)
assert ev(sections['boundary',0],z)-ev(sections['boundary',40],z)==0
assert ev(sections['boundary',1],z)-ev(sections['boundary',41],z)==-1
assert ev(harm,z)==F(1,9)
report['work2']={'independent_vertex_equations':len(vertices),'vertices':vertices,'translated_cycle_l1':27,'all_integer_lower_bound':'For c<=7/18 the slice distance is 1/9+c; for c>=7/18, c/8 dominates (1/9+c)/27 because c>=8/171. Star periods a,c are in [0,1/2].','interpolation':'Each displayed polygon is where exactly its selected affine maximum dominates. Their union is the closed square. One common J=0 interpolates all full primal/primitive certificates.'}
for row in read(B/'degree2-correction-v1.json')['rows']:
 f,h,J=dec(row['input']),dec(row['primitive']),dec(row['original_integral_lift']);near=dec(row['nearest_integer']);assert f==add((J,1),(delta(1,h),1));assert delta(2,f)==delta(2,J)!= {} and delta(2,near)!=delta(2,f);assert max(abs(f.get(i,0)-J.get(i,0))for i in range(486))==F(3,5)
 for i in range(486):
  x=f.get(i,F(0));choices=[j for j in range(int(x)-2,int(x)+3)if abs(x-j)<F(3,5)];assert choices==[near.get(i,0)]
L=read(B/'degree2-lifting-volume-v1.json');rs=L.get('rows',L.get('cycles'))
assert rs is not None
for i,row in enumerate(rs):
 c=dec(row['cycle']);h=dec(row['half_period_cocycle']);assert not boundary(2,c) and not delta(2,h) and sum(map(abs,c.values()))==9 and max(map(abs,h.values()))==F(1,18)
 assert [ev(h,dec(t['cycle']))for t in rs]==[F(1,2)if j==i else 0 for j in range(6)]
report['degree2']={'nonzero_coboundary_exact_optima':['3/5','3/5'],'sharp_lifting_volume':'1/18','independent_marked_cycles':6,'source_bound':'37/18','universal_basis_input':'Inherited integral H2 rank-six coordinate identification, not inferred from these six checks alone.'}
# Exterior: reconstruct wedge matrix via permutation inversions in concatenated words.
e=module(B/'exterior_principal_v1.py','ext');ext=[]
for ell,d,m,Ld in [([2,-1,3],3,-2,6),([1,0],1,0,1),([-3,2],7,5,3)]:
 out=e.execute(dict(schema='ExteriorPrincipalInput-v1',linear_form=ell,content=d,through_degree=Ld,power=m));n=len(ell);size=2**n;M=matrix(ZZ,size,size)
 for mask in range(size):
  word=[j for j in range(n)if mask>>j&1]
  for j,c in enumerate(ell):
   if j not in word:M[mask|1<<j,mask]=c*(-1)**sum(x>j for x in word)
 assert M*M==0 and M.rank()==size//2
 assert M.column_space().saturation()==M.column_space()
 for r in out['rows']:
  k=r['degree'];D=(d if k==1 else 1)*M;actual=matrix(ZZ,size,size,{(i,j):v for i,j,v in r['differential_sparse']});assert D==actual
  U=matrix.diagonal(ZZ,[m**(i.bit_count()+k)for i in range(size)]);T=matrix.diagonal(ZZ,[m**(i.bit_count()+k-1)for i in range(size)]);assert D*U==T*D
 ext.append({'ell':ell,'content':d,'power':m,'verified_differentials':len(out['rows']),'torsion':out['module_torsion_invariants']})
report['exterior']=ext
# Public entry validation via direct callable functions; additional CLI smoke tests are separate.
t=module(B/'cubical_ternary_v1.py','ternary'); fl=module(B/'sl3_flag_building_v1.py','flag');flags=module(N/'lattice_flag_homotopy_v1.py','flags')
# Independently flatten tensor cubical cells, using total ordered coordinate boundary.
def flat(z):return { (tuple(x for c in cs for x in c[0]),tuple(4*j+i for j,c in enumerate(cs)for i in c[1])):F(v)for cs,v in z.items()}
def inf_bd(z):
 terms=[]
 for (v,I),c in z.items():
  for j,a in enumerate(I):
   J=I[:j]+I[j+1:];w=list(v);w[a]+=1;terms.extend([({(tuple(w),J):c},(-1)**j),({(v,J):c},-(-1)**j)])
 return add(*terms)
def source_bd(c):
 v,I=c;o=[]
 for j,a in enumerate(I):
  J=I[:j]+I[j+1:];w=list(v);w[a]+=1;o.extend([((tuple(w),J),(-1)**j),((v,J),-(-1)**j)])
 return o
patterns=[]
for m in range(1,4):
 for k in range(3):
  for I in combinations(range(4),k):
   c=((0,0,0,0),I);q=flat(t.Q(c,m));T=flat(t.T(c,m));qd=add(*[(flat(t.Q(f,m)),s)for f,s in source_bd(c)])
   assert add((inf_bd(q),1),(qd,-1))==T
   assert add((inf_bd(T),1),*[(flat(t.T(f,m)),s)for f,s in source_bd(c)])=={}
   # Translate across negative and positive period seams on infinite cover.
   sh=(-3,6,0,3);cs=(sh,I);qt=flat(t.Q(cs,m));assert qt=={(tuple(x+m*sh[i%4]for i,x in enumerate(v)),J):a for (v,J),a in q.items()}
   patterns.append([m,list(I),len(T),len(q)])
# For every triple character, deck sign of a target triple translation is product.
charchecks=0
for chars in product(range(16),repeat=3):
 for m in (1,2,3):
  for axis in range(4):
   actual=(-1)**sum(m*((c>>axis)&1)for c in chars);combined=(-1)**(m*sum((c>>axis)&1 for c in chars));assert actual==combined;charchecks+=1
report['ternary']={'independent_total_cube_boundary_patterns':patterns,'translated_patterns':33,'character_compositions':charchecks,'precise_guard':'On cochains the input characters epsilon1,epsilon2,epsilon3 combine to output m(epsilon1+epsilon2+epsilon3) modulo2. This is not a map to independently arbitrary output characters.'}
# General flag map and inverse verified by a separate diagonal matrix action.
random.seed(381);flagcount=0
G=matrix(QQ,[[2,0,0],[0,1,0],[0,0,1]])
for j in range(80):
 A0=matrix.identity(ZZ,3)
 for _ in range(5):
  a,b=random.sample(range(3),2);v=random.randint(-2,2)*(2 if a==0 else 1);E=matrix.identity(ZZ,3);E[a,b]=v;A0=A0*E
 if max(abs(x)for x in A0.list())>100:continue
 u=vector(ZZ,[random.randint(-4,4)for _ in range(3)]);v=u.cross_product(vector(ZZ,[random.randint(-4,4)for _ in range(3)]))
 if not u or not v:continue
 out=fl.execute(dict(schema='SL3FlagBuildingInput-v1',line=list(map(int,u)),plane_normal=list(map(int,v)),subgroup_element=[[int(x)for x in r]for r in A0.rows()]))
 assert vector(QQ,out['target_flag'][0]).cross_product(G.inverse()*u)==0
 assert vector(QQ,out['target_flag'][1]).cross_product(G.transpose()*v)==0
 assert matrix(QQ,out['twisted_subgroup_element'])==G.inverse()*A0*G
 flagcount+=1
report['SL3']={'changed_incident_flags':flagcount,'index_argument':'Reduction SL3(Z)->SL3(F2) is onto; stabilizer of nonzero covector e1 has orbit all seven nonzero covectors. The conjugate subgroup stabilizes a nonzero vector and has the same index.'}
# Root mathematical separator independently enumerated modulo16 from literal lattice inverses.
C1=matrix(QQ,[[4,0],[0,1]]);D1=C1;C2=matrix(QQ,[[8,0],[0,2]]);D2=matrix(QQ,[[8,4],[0,2]])
def p_int(M,p):return all(QQ(x).denominator()%p for x in M.list())
counts=[0,0,0]
for a,b,c,d in product(range(16),repeat=4):
 if (a%2,b%2,c%2,d%2)!=(1,0,0,1):continue
 H=matrix(QQ,[[a,b],[c,d]]);x=p_int(D1.inverse()*H*C1,2);y=p_int(D2.inverse()*H*C2,2);counts[0]+=x;counts[1]+=y;counts[2]+=x and y
assert counts==[2048,2048,0]
valid=[]
for name in ['flags-positive-input-v1.json','flags-changed-input-v1.json','flags-single-stage-0-input-v1.json','flags-single-stage-1-input-v1.json','flags-joint-obstruction-input-v1.json','cm11-p23-flag-input-v1.json','cm11-p67-flag-input-v1.json']:
 inp=read(N/name);out=flags.check(inp);cert=out['linear_certificate'];payload=out['linear_system'];AA=matrix(QQ,payload['matrix']);bb=vector(QQ,payload['right_side'])
 if out['solution_exists']:
  x=vector(QQ,[QQ(a['numerator'])/a['denominator']for a in cert['solution']]);assert AA*x==bb
  assert p_int(matrix(QQ,[list(x)]),inp['prime'])
  K=matrix(QQ,len(x),len(cert['kernel_basis']),lambda i,j:cert['kernel_basis'][j][i]);assert AA*K==0 and K.rank()==len(x)-AA.rank()
 else:
  obs=cert['obstruction'];lam=vector(ZZ,obs['linear_combination']);mod=obs['modulus'];assert all(int(z)%mod==0 for z in lam*AA)and int(lam*bb)%mod!=0
 valid.append({'input':name,'solution_exists':out['solution_exists'],'independent_certificate_reconstruction':True})
report['root_flags']={'mod16_counts':counts,'checked_inputs':valid}
# Changed rational p-integral witness and reduced-image test: lower need not preserve upper lattice.
inp=read(N/'cm11-p23-flag-input-v1.json');inp['target_differentials']=[[[-3]]];out=flags.check(inp);assert out['solution_exists'] and out['homotopy'][0][0][0]=={'numerator':-2,'denominator':3}
report['root_flags']['changed_unit_denominator_witness']='-2/3 in Z_2'
# Malformed boundary tests and mathematically hostile guards, no process mutation.
validation=[]
for service,fn,base in [('ternary',t.execute,read(B/'ternary-positive-cli-input-v1.json')),('exterior',e.execute,read(B/'exterior-positive-cli-input-v1.json')),('flag',fl.execute,read(B/'flag-positive-input-v1.json')),('lattice',flags.check,read(N/'flags-positive-input-v1.json'))]:
 cases=[('null',None),('array',[]),('missing',{}),('extra',{**base,'unknown':0}),('schema',{**base,'schema':None})]
 keys={'ternary':'power','exterior':'content','flag':'line','lattice':'prime'};key=keys[service]
 for bad in [True,1.5,'2',{},None]:cases.append((f'{key}:{bad!r}',{**base,key:bad}))
 if service=='ternary':cases.extend([('duplicate_axes',{**base,'axes':[0,0]}),('descending_axes',{**base,'axes':[2,1]}),('out_of_bounds_power',{**base,'power':4}),('axis_bool',{**base,'axes':[True]})])
 if service=='exterior':cases.extend([('nonprimitive',{**base,'linear_form':[2,4]}),('zero_linear',{**base,'linear_form':[0,0]}),('degree_budget',{**base,'through_degree':7}),('power_budget',{**base,'power':6})])
 if service=='flag':cases.extend([('zero_vector',{**base,'line':[0,0,0]}),('nonincident',{**base,'line':[1,0,0],'plane_normal':[1,0,0]}),('wrong_subgroup',{**base,'subgroup_element':[[1,1,0],[0,1,0],[0,0,1]]}),('bad_matrix',{**base,'subgroup_element':[[1]]})])
 if service=='lattice':
  for p in sorted(N.glob('flags-hostile-*-input-v1.json')):cases.append((p.name,read(p)))
  cases.extend([('exponent_budget',{**base,'retained_exponent':9}),('rank_bool',{**base,'source_dimensions':[True,1]}),('operators_unpaired',{**base,'source_operator':[],'target_operator':None}),('dimension_shape',{**base,'source_dimensions':[1]})])
 for label,inp in cases:
  try:fn(inp);status='WRONGLY_ACCEPTED'
  except (ValueError,TypeError,KeyError,OverflowError) as err:status='guard-rejected'
  except Exception as err:status='UNCAUGHT_'+type(err).__name__
  validation.append({'service':service,'case':label,'status':status})
assert all(r['status']=='guard-rejected'for r in validation),validation
report['interface_tests']=validation
# Actual CM11 scalar cochain quotient independently read from original matrices.
cm=[]
for r in read(R/'campaign-code/theory381/geometry/cm11-bar-matrices-v1.json')['rows']:
 d=matrix(ZZ,r['differential']);P=matrix(ZZ,r['degree2_Frobenius']);S=matrix(ZZ,r['exterior_section']);W=matrix(ZZ,r['exterior_Frobenius']);H=matrix(ZZ,r['retained_homotopy']);j=2 if r['prime']==23 else 1
 assert list(d.row(0))==[-1 if i==10 else 0 for i in range(65)]
 assert d*H==P*S-S*W;v=int(H[10,j]);assert v==(-2 if r['prime']==23 else 6)
 cm.append({'prime':r['prime'],'homotopy':v,'discrepancy':-v,'quotient_not_Frobenius_stable':True})
report['CM11']=cm
# Tor complexes reconstructed with fixed coordinate order, map on each summand computed.
tor=0;kill=0
for p,c,b,s in product([2,3,5],[1,2,4],[1,2,3],[1,2,4]):
 a=c*s;an=a+c;m=min(a,b);mn=min(an,b);d0=vector(ZZ,[-p**b,p**a]);d1=vector(ZZ,[p**a,p**b]);z=vector(ZZ,[p**(b-m),-p**(a-m)]);zn=vector(ZZ,[p**(b-mn),-p**(an-mn)])
 assert d1*d0==0 and d1*z==0
 transition=matrix.diagonal(ZZ,[p**c,1]);lam=p**(c+m-mn);assert transition*zn==lam*z
 assert matrix(ZZ,[[p**a,p**b]])*transition==matrix(ZZ,[[p**an,p**b]])
 if a>=b:assert lam==p**c;kill+=1
 tor+=1
report['solid_tower']={'independent_signed_Tor_cases':tor,'stable_middle_transitions':kill,'source_contraction':'Uniform tail bound p^(cJ) on every compact test space; sectionwise telescoping defines an inverse of 1-shift. Constant target product map splits by finite recursive sums.','category':'Module objects over p-adically topologized solid W in D(Solid), relative derived solid tensor, not an analytic-ring completion inferred merely from notation.','perfect_exchange':'Finite-cell unit modules and retracts are dualizable; their tensor functor preserves all limits.','nonperfect_separator':'Solid localization colim(W --p--> W) is nonzero because filtered colimits are exact and its value at the one-point compact projective test object contains 1. All p-power cones become zero.'}
# Initialized affine obstruction independently from elementary finite differences.
rec=read(B/'recorder-initialized-obstruction-v1.json');tri=rec['actual_initialized_triples'];assert [z['initialized']for z in tri]==[[16,1],[20,1],[24,1]] and [z['output']for z in tri]==[[8,4],[9,4],[10,4]]
report['recorder']={'exact_three_state_finite_difference':'a11=4a21; 24k(4a21)^2=0; k nonzero over R implies first column zero.','scope':'Only affine invertible encoders into H_k. Full source clone f=t^3+t+1, subtraction,1 contains t^3 and is not replaced by a 12xy-only restriction.'}
# Contact subgroup finite reduction and exact composition of polynomial lifts.
mod2=[a for a in product(range(2),repeat=4)if (a[0]*a[3]-a[1]*a[2])%2];allowed=[a for a in mod2 if a[0]*a[2]%2==0 and a[1]*a[3]%2==0];assert len(mod2)==6 and len(allowed)==2
report['contact']={'GL2_F2_order':6,'admissible_reductions':allowed,'index':3,'composition_proof':'F_M(a,b,c)=(M(a,b),det(M)c+q_M(a,b)); direct expansion gives det(M)q_N+q_M(N(a,b))=q_MN. Unique zero-constant contact lift fixes origin.'}
(O/'independent-checks-v1.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');print('PASS independent checks',len(validation), 'interface guards',flush=True)
