"""Literal scheme orbits, arithmetic subgroup descent, and exact integral images."""
from pathlib import Path
import hashlib,json,sys,time
from itertools import product
from collections import Counter
from sage.all import QQ,ZZ,matrix,vector,prod,PolynomialRing
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
sys.path.insert(0,str(ROOT/'campaign-code/theory436/octic'))
import orbit_core_v1 as core
t0=time.time();K,L,R,x,F,z,c,s,D,PS=core.setup();ii=z*z
old=json.loads((ROOT/'campaign-code/theory436/octic/orbit-lattice-output-v1.json').read_text())
arith=json.loads((ROOT/'campaign-code/theory438/octic/galois-marking-output-v1.json').read_text())
A=old['Aoki'];coords=matrix(ZZ,A['orbit_in_integral_basis']);chars=[tuple(v)for v in A['characters']]
def key(w):return ((w[0]+w[1]-2*w[2])%8,(w[3]+w[4]-2*w[5])%8,(w[3]-w[0])%2)
def equations(k):
 u,v,e=k;x0,x1,x2,x3,x4,x5=x
 return [x2*x2-c*z**u*x0*x1,x5*x5-c*z**v*x3*x4,
         x0**4+(-1)**u*x1**4-ii*(-1)**e*x3**4-ii*(-1)**(v+e)*x4**4]
keys=list(product(range(8),range(8),range(2)));phase_by_key={};classpattern_by_key={};multiplicity=Counter()
for tail in product(range(8),repeat=5):
 w=(0,)+tail;k=key(w);pattern=tuple(sum(a*b for a,b in zip(al,w))%8 for al in chars)
 if k in classpattern_by_key:assert classpattern_by_key[k]==pattern
 else:phase_by_key[k]=w;classpattern_by_key[k]=pattern
 multiplicity[k]+=1
assert set(phase_by_key)==set(keys) and len(set(classpattern_by_key.values()))==128
class_index={key(tuple(w)):j for j,w in enumerate(A['phases'])};assert len(class_index)==128
C=matrix(ZZ,[coords.row(class_index[k])for k in keys]);index={k:j for j,k in enumerate(keys)}

# Canonical normalized ideals have a common monic Groebner basis with coprime
# leading terms x2^2,x5^2,x0^4 in this explicit variable order.
S=PolynomialRing(L,names=('x2','x5','x0','x1','x3','x4'),order='lex')
y2,y5,y0,y1,y3,y4=S.gens();toS=R.hom([y0,y1,y2,y3,y4,y5],S)
def normal_form(f,gs):
 rem=S.zero()
 while f:
  lead=max(f.dict());co=f.dict()[lead]
  for g in gs:
   gl=max(g.dict())
   if all(a>=b for a,b in zip(lead,gl)):
    diff=tuple(a-b for a,b in zip(lead,gl));f-=S({diff:co/g.dict()[gl]})*g
    break
  else:
   term=S({lead:co});rem+=term;f-=term
 return rem
gbs=[]
for k in keys:
 fs=equations(k);gs=[toS(f)for f in fs]
 assert [g.lm()for g in gs]==[y2**2,y5**2,y0**4]
 # Buchberger's product criterion applies; direct reduction gives the same basis.
 gb=tuple(gs);gbs.append(gb)
 for gi,gj in [(gs[0],gs[1]),(gs[0],gs[2]),(gs[1],gs[2])]:
  assert normal_form(gj.lm()*gi-gi.lm()*gj,gs)==0
 w=phase_by_key[k];phase=R.hom([z**a*q for a,q in zip(w,x)],R)
 seed=equations((0,0,0))
 assert phase(seed[0])==z**(2*w[2])*fs[0]
 assert phase(seed[1])==z**(2*w[5])*fs[1]
 assert phase(seed[2])==fs[2]
 assert normal_form(toS(F),gs)==0
assert len(set(gbs))==128
embeddings=[];perms=[]
for item in arith['field_embeddings']:
 a=item['zeta_image_power'];label=item['label'];sign=int(label.split(':')[1]);cp=sign*c*(1 if a in(1,3)else ii)
 def sigma(t,a=a,cp=cp):return sum(K(L(t)[j])[b]*z**(a*b)*cp**j for j in range(2)for b in range(4))
 kk=next(j for j in(0,2,4,6)if cp/c==z**j);ee=((a-1)//2)%2
 perm=[];T=matrix(ZZ,item['Aoki_basis_action'])
 for j,(u,v,e)in enumerate(keys):
  dest=((a*u+kk)%8,(a*v+kk)%8,(e+ee)%2);perm.append(index[dest])
  f1=equations((u,v,e));f2=equations(dest)
  assert [R({ex:sigma(co)for ex,co in f.dict().items()})for f in f1]==f2
  assert C.row(j)*T==C.row(index[dest])
 embeddings.append(dict(label=label,a=a,k=kk,e=ee,T=T));perms.append(perm)
labels=[r['label']for r in embeddings];mult=[[labels.index(q)for q in row]for row in arith['composition_table']]
identity=labels.index('1:+1')
for g,h in product(range(8),repeat=2):
 assert all(perms[g][perms[h][j]]==perms[mult[g][h]][j]for j in range(128))
stabilizers=[[labels[g]for g in range(8)if perms[g][j]==j]for j in range(128)]

def closure(initial):
 out=set(initial)|{identity}
 while True:
  new=out|{mult[g][h]for g in out for h in out}
  if new==out:return tuple(sorted(out))
  out=new
subgroups={closure([])}
while True:
 extra={closure((*h,g))for h in subgroups for g in range(8)}-subgroups
 if not extra:break
 subgroups|=extra
def rows(M):return [[int(v)for v in r]for r in M.rows()]
I=matrix.identity(ZZ,36);receipts=[]
for group in sorted(subgroups,key=lambda h:(len(h),h)):
 unused=set(range(128));orbits=[]
 while unused:
  j=min(unused);orb=sorted({perms[g][j]for g in group});orbits.append(orb);unused-=set(orb)
 fixed=matrix.block([[embeddings[g]['T']-I for g in group]]).left_kernel().basis_matrix()
 sums=matrix(ZZ,[sum((C.row(j)for j in orb),vector(ZZ,36))for orb in orbits])
 image=matrix(ZZ,[fixed.row_module().coordinate_vector(r)for r in sums.rows()])
 H=image.row_module().basis_matrix();N=sum((embeddings[g]['T']for g in group),matrix(ZZ,36,36))
 norm=matrix(ZZ,[fixed.row_module().coordinate_vector(r)for r in N.rows()])
 factors=[int(v)for v in H.elementary_divisors()if v]
 assert image.rank()==fixed.nrows()
 assert image.row_module()==norm.row_module() # empirically checked, not assumed
 denominators=[int((vector(QQ,[int(a==b)for a in range(fixed.nrows())])*H.change_ring(QQ).inverse()).denominator())for b in range(fixed.nrows())]
 rec=dict(subgroup=[labels[g]for g in group],order=len(group),fixed_field_degree=8//len(group),
          fixed_rank=int(fixed.nrows()),fixed_basis=rows(fixed),orbit_sizes=dict(Counter(map(len,orbits))),
          scheme_orbits=orbits,orbit_cycles_in_Aoki_basis=rows(sums),orbit_cycles_in_fixed_basis=rows(image),
          orbit_image_Hermite_basis=rows(H),image_smith=factors,image_index=int(prod(factors)),
          fixed_basis_minimal_multipliers_in_orbit_image=denominators,
          orbit_image_equals_full_subgroup_norm=True)
 receipts.append(rec)
full=next(r for r in receipts if r['order']==8)
assert full['fixed_rank']==6 and full['image_smith']==arith['norm_image_smith_in_fixed']
assert full['image_index']==256
out=dict(schema='Theory439ActualSchemeOrbitDescent-v1',status='PASS',automatic_promotions=0,native_ports=0,
         receiver=core.RECEIVER,field=core.FIELD_MODEL,scheme_equations='q1=x2^2-c*z^u*x0*x1; q2=x5^2-c*z^v*x3*x4; q3=x0^4+(-1)^u*x1^4-i*(-1)^e*x3^4-i*(-1)^(v+e)*x4^4',
         scheme_keys=keys,scheme_representative_phases=[phase_by_key[k]for k in keys],scheme_to_class_indices=[class_index[k]for k in keys],
         distinct_schemes=128,distinct_primitive_classes=128,diagonal_group_order=32768,diagonal_scheme_stabilizer_order=256,
         diagonal_phase_multiplicity=dict(Counter(multiplicity.values())),scheme_Galois_stabilizers=stabilizers,
         Galois_permutations=[dict(label=r['label'],a=r['a'],k=r['k'],e=r['e'],permutation=p)for r,p in zip(embeddings,perms)],
         all_actual_scheme_Galois_stabilizers_trivial=all(v==['1:+1']for v in stabilizers),
         subgroup_count=len(receipts),subgroup_receipts=receipts,
         Q_orbit_cycle_image_index=full['image_index'],Q_orbit_cycle_image_smith=full['image_smith'],
         Q_orbit_cycles=len(full['scheme_orbits']),Q_orbit_cycle_geometric_degree=16*8,
         full_Chow_descent_image_determined=False,
         hostile_separator='The diagonal phase stabilizer has order256, whereas the arithmetic Galois stabilizer is trivial. Dividing an arithmetic norm by256 or8 is not geometric orbit descent.',
         authority='advisory exact actual-scheme and lattice computation; source-dependent descent proof separately supplied',elapsed_seconds=time.time()-t0)
(P/'orbit-descent-output-v2.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:out[k]for k in ['status','distinct_schemes','all_actual_scheme_Galois_stabilizers_trivial','subgroup_count','Q_orbit_cycles','Q_orbit_cycle_image_smith','Q_orbit_cycle_image_index','elapsed_seconds']}),flush=True)
for r in receipts:print(r['subgroup'],'fixed',r['fixed_rank'],'index',r['image_index'],'smith',r['image_smith'],flush=True)
