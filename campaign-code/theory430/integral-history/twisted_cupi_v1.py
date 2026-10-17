"""A guarded cochain-level obstruction for the original twisted Postnikov continuation."""
from pathlib import Path
from itertools import combinations
import json,random
D=Path(__file__).resolve().parent;R=D.parents[2];qr=json.load(open(R/'campaign-code/theory428/integral-history/affine-q8-full-output-v1.json'));qrows=qr['rows'];table=qr['group_multiplication'];inv=[next(h for h in range(8)if table[g][h]==0)for g in range(8)]
def action(g,label):
 j,*e=label;r=qrows[g];return(r['puncture_permutation'][j],*(sum(r['linear'][i][k]*e[k]for k in range(4))+r['deck_seams'][j][i]for i in range(4)))
def shift(g,S):return frozenset(action(g,x)for x in S)
def plus(*sets):
 o=frozenset()
 for s in sets:o=o.symmetric_difference(s)
 return o
N=7
faces=lambda n:list(combinations(range(N),n+1))
def delta(p,a):return {f:plus(*(a.get(f[:i]+f[i+1:],frozenset())for i in range(p+2)))for f in faces(p+1)}
def add(a,b):return {f:plus(a.get(f,frozenset()),b.get(f,frozenset()))for f in set(a)|set(b)}
def cupi(p,a,q,b,i):
 n=p+q-i
 if i<0:return {f:frozenset()for f in faces(n)}
 out={}
 for f in faces(n):
  terms=[]
  for U in combinations(range(n+1),n-i):
   U0={u for j,u in enumerate(U,1)if(u+j)%2==0};U1=set(U)-U0;fa=tuple(v for j,v in enumerate(f)if j not in U0);fb=tuple(v for j,v in enumerate(f)if j not in U1)
   if len(fa)==p+1 and len(fb)==q+1:terms.append(a.get(fa,frozenset())&b.get(fb,frozenset()))
  out[f]=plus(*terms)
 return out
def clean(a):return {k:v for k,v in a.items()if v}
labels=[(0,0,0,0,0),(14,1,-1,0,2),(80,-1,0,1,0)]
rows=[];nonclosed=False
for seed in range(1,9):
 rng=random.Random(seed);a={f:frozenset(x for x in labels if rng.randrange(2))for f in faces(3)};kap=delta(3,a);b=add(cupi(3,a,3,a,1),cupi(3,a,4,kap,2));defect=delta(5,b);sqkap=cupi(4,kap,4,kap,2);assert clean(defect)==clean(sqkap);assert not clean(delta(4,kap))
 naive=delta(5,cupi(3,a,3,a,1));nonclosed|=bool(clean(defect))
 gaugecount=0
 for g in range(8):
  ga={f:shift(g,z)for f,z in a.items()};gkap=delta(3,ga);gb=add(cupi(3,ga,3,ga,1),cupi(3,ga,4,gkap,2));assert clean(gb)==clean({f:shift(g,z)for f,z in b.items()});gaugecount+=1
 # Different local vertex frames are compared through actual affine/deck action.
 frames=[(seed+2*i)%8 for i in range(N)];local={f:shift(inv[frames[f[0]]],z)for f,z in a.items()};globalized={f:shift(frames[f[0]],z)for f,z in local.items()};assert globalized==a
 rows.append(dict(seed=seed,degree3_support=sum(bool(z)for z in a.values()),first_kappa4_support=sum(bool(z)for z in kap.values()),candidate5_support=sum(bool(z)for z in b.values()),degree6_defect={str(k):[list(x)for x in sorted(v)]for k,v in clean(defect).items()},naive_Sq2_c_nonclosed=bool(clean(naive)),all8_actual_affine_deck_equivariance_checks=True,local_vertex_frames=frames))
assert nonclosed
out=dict(schema='Theory430TwistedCupIObstruction-v1',status='PASS',source='Medina-Mardones2105.08025v3 Definition7 and Theorem10;componentwise finite-support permutation-coefficient adaptation reconstructed here',receiver='Actual coefficient module M/2=F2[{0..80}xZ4] with literalQ8 affine/deck permutations, tested on ordered simplex local trivializations',formula='For cdegree3 and kappa=delta c, b=c cup_1 c+c cup_2 kappa satisfies delta b=kappa cup_2 kappa.',rows=rows,checks=64,global_k5_constructed=False,precise_missing_producer='Global normalized firstk4 representative and chosen compatible cochain nullhomotopy of kappa cup_2 kappa in the actual twistedP3 model, followed by local-to-global descent. The native cubical3-skeleton alone has no5simplices and cannot supply this by degree truncation.',reopening='Given global firstk4 and its compatibleSq2 nullhomotopy v, b+v is the candidate global degree5 cocycle; identify it with the spherePostnikov class and validate global action/normalization.',guard='The finite simplices carry the actual coefficient action but are not asserted to be the globalP3 model. No globalk5 or higherk6 promotion; currentcompletepi5 group remains input. General finite-support cup_i is executable; source theorem is not a global twistedPostnikov construction.',automatic_promotions=0);(D/'twisted-cupi-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS twisted cupi exactdefect 8changed64actions',flush=True)
