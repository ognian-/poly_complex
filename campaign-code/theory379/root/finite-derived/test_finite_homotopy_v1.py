from pathlib import Path
import json,sys,itertools,random,copy,hashlib,subprocess
sys.path.insert(0,str(Path(__file__).parent));from finite_homotopy_v1 import check,SCHEMA
D=Path(__file__).parent;R=D.parents[3]
def save(n,d):p=D/n;p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n');return p
def inp(p,n,ds,dt,S,T,F):return dict(schema=SCHEMA,prime=p,exponent=n,source_dimensions=ds,target_dimensions=dt,source_differentials=S,target_differentials=T,map=F)
def two(p,n,d0,d1,a,b):return inp(p,n,[1,1],[1,1],[[[d0]]],[[[d1]]],[[[a]],[[b]]])
# New entire ghost-ideal family, exhaustively checked in small rings.
small=[]
for p,n in [(2,2),(2,3),(2,4),(3,2),(3,3)]:
 m=p**n
 for a in range(1,n):
  d=p**a;k=max(a,n-a);ghosts=set();chainmaps=0;checks=0
  for f0 in range(m):
   for f1 in range(m):
    if d*(f0-f1)%m:continue
    chainmaps+=1
    zero_on_cohomology=(f0*p**(n-a))%m==0 and f1%d==0
    if zero_on_cohomology:ghosts.add((f0-f1)%m)
    predicted=f0==f1 and f0%d==0
    brute=any((h*d)%m==f0 and (d*h)%m==f1 for h in range(m))
    assert predicted==brute
    # Actual generic solver on every chain map, with no arithmetic shortcut.
    out=check(two(p,n,d,d,f0,f1));assert out['same_as_zero_in_homotopy_category']==brute;checks+=1
  assert ghosts==set(range(0,m,p**k));assert all(x*y%m==0 for x in ghosts for y in ghosts)
  small.append(dict(p=p,n=n,a=a,chainmaps=chainmaps,solver_checks=checks,ghost_classes=len(ghosts),predicted_ghost_order=p**min(a,n-a),all_compositions_zero=True))
# Changed actual coupled receiver and supplied homotopy.
p=5;q=p**3;m=p**8;S=[[q*q,p*q,0],[0,q**3,p*p*q],[0,0,q**4]];H=[[1,2,0],[0,1,1],[3,0,1]]
def mm(A,B):return [[sum(a*b for a,b in zip(row,col))%m for col in zip(*B)] for row in A]
x=inp(p,8,[3,3],[3,3],[S],[S],[mm(H,S),mm(S,H)]);save('coupled-p5-nullhomotopy-input-v1.json',x);save('coupled-p5-nullhomotopy-output-v1.json',check(x));assert check(x)['same_as_zero_in_homotopy_category']
g=two(5,8,5**4,5**4,5**4,0);save('changed-ghost-p5-input-v1.json',g);save('changed-ghost-p5-output-v1.json',check(g));assert not check(g)['same_as_zero_in_homotopy_category']
z=inp(3,2,[1,2,1],[1,2,1],[[[3],[0]],[[0,3]]],[[[3],[0]],[[0,3]]],[[[3]],[[3,6],[0,3]],[[3]]]);save('three-term-nullhomotopy-input-v1.json',z);save('three-term-nullhomotopy-output-v1.json',check(z));assert check(z)['same_as_zero_in_homotopy_category']
# Zero-dimensional terms and no unknowns.
for val,answer in [(0,True),(1,False)]:assert check(inp(2,1,[1],[1],[],[],[[[val]]]))['same_as_zero_in_homotopy_category']==answer
assert check(inp(3,2,[1,0,1],[1,0,1],[[],[[]]],[[],[[]]],[[[0]],[],[[0]]]))['same_as_zero_in_homotopy_category']
# Unrelated literal rank-two random comparisons overF2, brute all homotopies.
rng=random.Random(379);random_checks=0
for _ in range(48):
 m=2;S=[[rng.randrange(2) for j in range(2)] for i in range(2)];T=[[rng.randrange(2) for j in range(2)] for i in range(2)];F0=[[rng.randrange(2) for j in range(2)] for i in range(2)];F1=[[rng.randrange(2) for j in range(2)] for i in range(2)]
 if mm(T,F0)!=mm(F1,S):continue
 brute=any(mm([list(t[:2]),list(t[2:])],S)==F0 and mm(T,[list(t[:2]),list(t[2:])])==F1 for t in itertools.product(range(2),repeat=4))
 assert check(inp(2,1,[2,2],[2,2],[S],[T],[F0,F1]))['same_as_zero_in_homotopy_category']==brute;random_checks+=1
hostiles=[]
for label,edit in [('boolean-prime',lambda a:a.update(prime=True)),('composite-prime',lambda a:a.update(prime=4)),('wrong-map',lambda a:a.update(map=[[[1]],[[0]]])),('unknown-field',lambda a:a.update(extra=0)),('wrong-schema',lambda a:a.update(schema='Wrong')),('boolean-entry',lambda a:a.update(map=[[[True]],[[0]]])),('bad-dimension',lambda a:a.update(source_dimensions=[2,1])),('exponent-budget',lambda a:a.update(exponent=13))]:
 a=two(3,2,3,3,3,0);edit(a);save('hostile-'+label+'-input-v1.json',a)
 try:check(a);raise AssertionError('accepted hostile '+label)
 except ValueError as e:hostiles.append(dict(label=label,reason=str(e)))
a=copy.deepcopy(z);a['source_differentials']=[[[1],[0]],[[1,0]]]
try:check(a);raise AssertionError('d_squared accepted')
except ValueError as e:hostiles.append(dict(label='d-squared',reason=str(e)))
save('tests-receipt-v1.json',dict(status='PASS',small_complete_classifications=small,generic_solver_chainmaps=sum(r['solver_checks'] for r in small),independent_rank2_brute_cases=random_checks,hostiles=hostiles,changed_actual_receiver='p5 s3 coupled finite specialization mod5^8',automatic_promotions=0))
print(json.dumps(dict(status='PASS',generic_solver_checks=sum(r['solver_checks'] for r in small),rank2_brute=random_checks,hostiles=len(hostiles))))
