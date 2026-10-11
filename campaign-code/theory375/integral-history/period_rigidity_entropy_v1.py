"""Actual face-signature rigidity and finite-translation stabilizer controls."""
from pathlib import Path
from itertools import product
from collections import defaultdict
from fractions import Fraction
import datetime,hashlib,json,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import theory348_integral as C
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
cycles=[C.boundary(4,{a:1},C.COMPLETED)for a in range(81)]+[C.coordinate_inclusion(3,{I:1})for I in C.AXIS_SETS[3]]
P=[[c.get(a,0)for a in range(324)]for c in cycles]
signatures=[tuple(row[a]for row in P[:81])for a in range(324)]
assert len(set(signatures))==324
assert all(sum(x*x for x in s)==2 and sum(s)==0 and s.count(1)==s.count(-1)==1 for s in signatures)
allowed=[dict(source=a,targets=[b for b in range(324)if signatures[b]==signatures[a]])for a in range(324)]
assert all(x['targets']==[x['source']]for x in allowed)
# Tracial positive all-period columns are convex combinations of signatures.
# Each signature's +1/-1 positions force every supported column to match it.
convex_extreme_checks=[]
for a,s in enumerate(signatures):
 pos=s.index(1);neg=s.index(-1);compatible=[b for b,t in enumerate(signatures)if t[pos]==1 and t[neg]==-1]
 assert compatible==[a];convex_extreme_checks.append(dict(face=a,positive_cube=pos,negative_cube=neg,only_compatible_face=a))
# A real, nonpositive doubly stochastic hostile fixes all periods but is not Id.
# u in kerP, v orthogonal to1 give A=Id+u v^t; compute u as a native exact coboundary.
import theory349_integral as D
u=D.arithmetic_delta(2,{0:1});assert u and sum(u.values())==0
assert all(C.evaluate(u,c)==0 for c in cycles)
first=next(iter(u)); other=next(a for a in range(324)if a!=first and u.get(a,0)==0)
v={first:1,other:-1}
negative=[]
for a,ua in u.items():
 for b,vb in v.items():
  entry=int(a==b)+ua*vb
  if entry<0:negative.append([a,b,entry])
assert negative

G=list(product(range(3),repeat=4));zero=(0,0,0,0)
def add(a,b):return tuple((x+y)%3 for x,y in zip(a,b))
def extend(H,g):return frozenset(add(h,tuple(k*x%3 for x in g))for h in H for k in range(3))
subgroups={frozenset([zero])};front=list(subgroups)
while front:
 H=front.pop()
 for g in G:
  if g in H:continue
  K=extend(H,g)
  if K not in subgroups:subgroups.add(K);front.append(K)
assert len(subgroups)==212
I=C.AXIS_SETS[3][0];missing=next(i for i in range(4)if i not in I);T=frozenset(g for g in G if g[missing]==0)
checks=[]
for H in sorted(subgroups,key=lambda h:(len(h),sorted(h))):
 tang=H&T
 if len(H)>=9:assert len(tang)>=3
 # T acts freely on all27 native faces of the compact slice.
 slice_faces=[a for a in range(324)if C.decode_cell(3,a)[1]==I and C.decode_cell(3,a)[0][missing]==0]
 orbits=[];remaining=set(slice_faces)
 while remaining:
  a=min(remaining);vv,axes=C.decode_cell(3,a);orb={C.cell_address(add(vv,g),axes)for g in tang};assert len(orb)==len(tang);remaining-=orb;orbits.append(sorted(orb))
 checks.append(dict(subgroup=[list(g)for g in sorted(H)],size=len(H),tangential_intersection_size=len(tang),compact_slice_orbits=orbits,unit_period_impossible_if_nontrivial_tangential=True))
J={C.cell_address(v,I):1 for v in C.VERTICES if all(v[i]==2 for i in I)}
expected=[0]*81+[1,0,0,0];assert [C.evaluate(J,c)for c in cycles]==expected
def translate(c,g):return {C.cell_address(add(C.decode_cell(3,a)[0],g),C.decode_cell(3,a)[1]):n for a,n in c.items()}
orbit={tuple(sorted(translate(J,g).items()))for g in G};H=[g for g in G if translate(J,g)==J]
assert len(orbit)==27 and len(H)==3
assert all([C.evaluate(dict(atom),c)for c in cycles]==expected for atom in orbit)
mean=defaultdict(Fraction)
for atom in orbit:
 for a,n in atom:mean[a]+=Fraction(n,27)
assert dict(mean)=={C.cell_address(v,I):Fraction(1,27)for v in C.VERTICES}
out=dict(schema='Theory375NativePeriodRigidityAndIntegralEntropy-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='PASS',all85_native_period_matrix=P,puncture_only_signatures=[list(s)for s in signatures],distinct_signature_count=324,puncture_column_norm_squared=2,all_positive_support_allowed=allowed,convex_extreme_checks=convex_extreme_checks,positive_period_rigidity='Any324x324 nonnegative uniform-tracial cochain map A with P81 A=P81 equalsId; the requested unital+tracial all85 class is a subclass. Columnsum1 makes each fixed signature an extreme convex combination, with unique compatible face.',nonpositive_hostile=dict(formula='A=Id+u v^t',u=C.encode(u),v=C.encode(v),P85_u_zero=True,sum_u_zero=True,sum_v_zero=True,negative_entries=negative,all_periods_preserved=True,unital=True,uniform_tracial=True),translation_subgroups=checks,subgroup_count=212,stabilizer_proof='An exact integer atom with compactI012period1 cannot have nontrivial H intersection tangentT=ker fourthcoordinate: free tangential orbits partition its27facecycle and force period divisibleby3. Hence |H|<=3, orbit>=27.',entropy=dict(receiver='Classical Shannon entropy of a G81-invariant countable law on integer cochains, each atom exact85period tuple(0puncture;1,0,0,0)',minimum='log27 natural units',equality='Uniform on one orbit of size27. Countable orbit-mixture decomposition H(law)=H(orbitweights)+sum weight log(orbitsize), including infiniteentropy.',attaining_integral_J=C.encode(J),stabilizer=[list(g)for g in H],distinct_atoms=27,orbit=[C.encode(dict(a))for a in sorted(orbit)],mean_equals_f=True,atomwise_periods=expected,native_VN_density_entropy_identified=False,broader_period_selectors_closed=False),work2_fresh_solver=dict(executed=False,reason='No changed radius/cochain input is necessary for these new all-input rigidity and entropy proofs. Existing generic certificate is input; replay solely as trust ritual omitted.',existing_full84_solver_not_reclassified=True),automatic_promotions=0,native_ports=0,full_parent_closed=False)
p=OUT/'native-period-rigidity-entropy-receipt-v1.json';assert not p.exists();p.write_text(json.dumps(out,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n')
print(json.dumps(dict(status='PASS',signatures=324,puncture_only_rigidity='Id',subgroups=212,orbit=27,minimum_entropy='log27',nonpositive_negative_entries=len(negative),pin=pin(p))))
