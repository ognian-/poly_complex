"""Changed-unit rings: actual all-kernel finite trees, no original pure-unit replay."""
import pathlib,json,itertools,ast,hashlib,time
P=pathlib.Path(__file__).parent
old=pathlib.Path('campaign-code/theory370/geometry');ns={'__file__':str(old/'hensel_tree_v1.py')};source=(old/'hensel_tree_v1.py').read_text();exec(source[:source.index('seeds=json.load')],ns);F=ns['F'];idx=ns['idx'];solve=ns['affine_solutions'];pin=ns['pin']
seeds=json.load(open('campaign-code/theory369/review/geometry/corrected-Grassmann-successor-seeds-v1.json'))['all_full_chart_lifts']
def mul(a,b,N):
 z=[0]*N
 for i,x in enumerate(a[:N]):
  for j,y in enumerate(b[:N-i]):z[i+j]+=x*y
 return z

def normalize(row,p,e,u,N):
 # pi^e=p*u implies p=pi^e/u; digit carry multiplies by u^-1.
 # Compute in the integral power basis first with pi^e=p*u, then
 # convert coefficient valuations to uniformizer digits using p=pi^e/u.
 # More convenient exact test/evaluation: ring polynomial reduction
 # mod pi^N through canonical carries via an integer unit inverse mod p^N.
 inv=pow(u,-1,p**N)
 for k in range(N):
  q,r=divmod(row[k],p);row[k]=r
  if k+e<N:row[k+e]+=q*inv
 return row

def evaluate(R,p,e,u,N):
 out=[[0]*N for _ in range(10)];cache={}
 for exp,c in F.items():
  inds=[i for i,n in enumerate(exp)for _ in range(n)]
  for a,b,d in itertools.product(range(3),repeat=3):
   key=tuple(sorted(((a,inds[0]),(b,inds[1]),(d,inds[2]))))
   if key not in cache:cache[key]=mul(mul(R[key[0][0]][key[0][1]],R[key[1][0]][key[1][1]],N),R[key[2][0]][key[2][1]],N)
   row=out[idx[tuple(sorted((a,b,d)))]]
   for i,v in enumerate(cache[key]):row[i]+=c*v
 normalized=[normalize(row[:],p,e,u,N)for row in out]
 for raw,digits in zip(out,normalized):
  powers=[sum(raw[k]*(p*u)**(k//e)for k in range(r,N,e))for r in range(e)]
  zero_power=all(v%(p**max(0,(N-r+e-1)//e))==0 for r,v in enumerate(powers))
  assert zero_power==(not any(digits))
 return normalized
rows=[]
for si,e,u in [(0,2,3),(0,2,5),(0,2,7),(4,2,-1),(2,2,3),(2,2,5),(2,2,7)]:
 seed=seeds[si];p=seed['p'];N=2*e+3;positions=seed['all_nine_positions'];J=seed['firstorder_jacobian'];R=[[[v]+[0]*(N-1)for v in row]for row in seed['reduction_RREF']];states=[R];levels=[];budget=False
 for k in range(1,N):
  new=[];fail=[]
  for S in states:
   cs=evaluate(S,p,e,u,k+1);assert all(not any(row[:k])for row in cs)
   ds,rank,rr=solve(J,[-row[k]for row in cs],p)
   if not ds:fail.append(dict(series=S,obstruction_digit=[row[k]for row in cs],augmented_RREF=rr))
   for delta in ds:
    T=[[a[:]for a in r]for r in S]
    for(i,j),v in zip(positions,delta):T[i][j][k]=v
    assert all(not any(row)for row in evaluate(T,p,e,u,k+1));new.append(T)
  levels.append(dict(exponent=k+1,input_states=len(states),compatible_states=len(new),killed=len(fail),all_compatible_series=new,obstruction_witnesses=fail));states=new
  if not states:break
  if len(states)>4096:budget=True;break
 rows.append(dict(seed_id='seed'+str(si),p=p,e=e,u=u,ring='Z_p[pi]/(pi^e-p*u)',all_nine_positions=positions,jacobian_rank=seed['rank'],levels=levels,all_branches_dead=not states,budget_stopped=budget,final_exponent=levels[-1]['exponent']))
 print(si,p,e,u,[(x['exponent'],x['compatible_states'])for x in levels],flush=True)
out=dict(schema='Theory371ChangedRamificationUnitTrees-v1',status='PASS-BOUNDED',question=pin(P/'ramification-unit-question-v1.json'),frozen_before_constructor=pin(P/'before-constructor-seal-v3.json'),literal_cubic=ns['pin'](ns['source']),necessary_seed_source=pin('campaign-code/theory369/review/geometry/corrected-Grassmann-successor-seeds-v1.json'),old_pure_family_comparison=pin('campaign-code/theory370/geometry/ramified-summary-v1.json'),probe_rows=rows,all_ramified_extensions_excluded=False,characteristic_zero_plane_supplied=False,automatic_promotions=0)
(P/'changed-ramification-unit-trees-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',flush=True)
