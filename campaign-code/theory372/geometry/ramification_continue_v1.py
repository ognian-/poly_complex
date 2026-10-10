"""Actual full-kernel continuation and general-Eisenstein ideal checks."""
import pathlib,json,itertools,gzip,hashlib,math,datetime
from fractions import Fraction
from sage.all import ZZ,QQ,matrix
P=pathlib.Path(__file__).parent
old=pathlib.Path('campaign-code/theory370/geometry');ns={'__file__':str(old/'hensel_tree_v1.py')};source=(old/'hensel_tree_v1.py').read_text();exec(source[:source.index('seeds=json.load')],ns);F=ns['F'];idx=ns['idx'];solve=ns['affine_solutions']
seeds=json.load(open('campaign-code/theory369/review/geometry/corrected-Grassmann-successor-seeds-v1.json'))['all_full_chart_lifts']
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def mul(a,b,N):
 z=[0]*N
 for i,x in enumerate(a[:N]):
  if not x:continue
  for j,y in enumerate(b[:N-i]):
   if y:z[i+j]+=x*y
 return z
cache_inv={};power_checks=0
def ring_data(p,e,u,v,N):
 key=(p,e,u,v,N)
 if key not in cache_inv:
  inv=pow(u,-1,p**N);unitinv=[(inv*((-v*inv)**i))%(p**N) for i in range(N)]
  T=matrix(ZZ,e,e)
  for i in range(e-1):T[i+1,i]=1
  T[0,e-1]=p*u
  if v:T[1,e-1]=p*v
  powers=[];c=matrix(ZZ,e,1,[1]+[0]*(e-1))
  for k in range(N):powers.append(list(c.column(0)));c=T*c
  invpower=(T**N).inverse()
  cache_inv[key]=(unitinv,powers,invpower)
 return cache_inv[key]
def norm_and_check(raw,p,e,u,v,N):
 global power_checks
 unitinv,powers,invpower=ring_data(p,e,u,v,N);row=raw[:]
 for k in range(N):
  q,r=divmod(row[k],p);row[k]=r
  for j,a in enumerate(unitinv[:max(0,N-k-e)]):row[k+e+j]+=q*a
 # Independent membership in pi^N integral power-basis ideal.
 rem=[sum(raw[k]*powers[k][i]for k in range(N))for i in range(e)]
 vals=invpower*matrix(ZZ,e,1,rem);zero=all(x.denominator()%p for x in vals.list())
 assert zero==(not any(row));power_checks+=1;return row
def evaluate(R,p,e,u,v,N):
 out=[[0]*N for _ in range(10)];cache={}
 for exp,c in F.items():
  inds=[i for i,n in enumerate(exp)for _ in range(n)]
  for a,b,d in itertools.product(range(3),repeat=3):
   key=tuple(sorted(((a,inds[0]),(b,inds[1]),(d,inds[2]))))
   if key not in cache:cache[key]=mul(mul(R[key[0][0]][key[0][1]],R[key[1][0]][key[1][1]],N),R[key[2][0]][key[2][1]],N)
   row=out[idx[tuple(sorted((a,b,d)))]]
   for i,z in enumerate(cache[key]):row[i]+=c*z
 return [norm_and_check(row,p,e,u,v,N)for row in out]
pure=json.loads(gzip.decompress(pathlib.Path('campaign-code/theory370/geometry/ramified-pure-Eisenstein-trees-v1.json.gz').read_bytes()));units=json.load(open('campaign-code/theory371/geometry/changed-ramification-unit-trees-v3.json'));tasks=[]
for r in pure['probe_rows']:
 if not r['all_branches_dead']:
  e=r['ramification_index'];tasks.append(dict(seed_id=r['seed_id'],p=r['p'],e=e,u=1,v=0,start=r['levels'][-1]['uniformizer_exponent'],states=r['levels'][-1]['all_compatible_series'],cap=11 if e==2 else 12 if e==3 else 14,input_receipt='theory370-pure-terminal'))
for r in units['probe_rows']:
 if not r['all_branches_dead']:tasks.append(dict(seed_id=r['seed_id'],p=r['p'],e=r['e'],u=r['u'],v=0,start=r['final_exponent'],states=r['levels'][-1]['all_compatible_series'],cap=11,input_receipt='theory371-quadratic-unit-terminal'))
for si in [0,2]:
 seed=seeds[si]
 for u in [1,-1]:tasks.append(dict(seed_id='seed'+str(si),p=2,e=2,u=u,v=1,start=1,states=[[[[v]for v in row]for row in seed['reduction_RREF']]],cap=11,input_receipt='new-general-Eisenstein-pi2=2pi+2u'))
 for u in [3,5,7,9,11,13,15]:tasks.append(dict(seed_id='seed'+str(si),p=2,e=4,u=u,v=0,start=1,states=[[[[v]for v in row]for row in seed['reduction_RREF']]],cap=14,input_receipt='new-quartic-unit-class'))
rows=[]
for task in tasks:
 si=int(task['seed_id'][4:]);seed=seeds[si];p,e,u,v=task['p'],task['e'],task['u'],task['v'];N=task['cap'];states=[[[a[:]+[0]*(N-len(a))for a in r]for r in S]for S in task['states']];levels=[];budget=False
 for k in range(task['start'],N):
  new=[];fails=[]
  for R in states:
   cs=evaluate(R,p,e,u,v,k+1);assert all(not any(r[:k])for r in cs)
   ds,rank,rr=solve(seed['firstorder_jacobian'],[-r[k]for r in cs],p)
   if not ds:fails.append(dict(parent_series=R,obstruction_digit=[r[k]for r in cs],augmented_RREF=rr))
   for delta in ds:
    T=[[a[:]for a in r]for r in R]
    for(i,j),z in zip(seed['all_nine_positions'],delta):T[i][j][k]=z
    assert all(not any(r)for r in evaluate(T,p,e,u,v,k+1));new.append(T)
  levels.append(dict(exponent=k+1,input_states=len(states),compatible_states=len(new),killed_states=len(fails),all_compatible_series=new,all_obstruction_witnesses=fails));states=new
  if not states:break
  if len(states)>4096:budget=True;break
 result=dict(seed_id=task['seed_id'],p=p,e=e,u=u,v=v,ring=f'Z_{p}[pi]/(pi^{e}-{p}*({u}+{v}*pi))',inherited_start=task['start'],input_receipt=task['input_receipt'],depth_cap=N,state_cap=4096,all_nine_positions=seed['all_nine_positions'],levels=levels,all_branches_dead=not states,budget_stopped=budget,final_exponent=levels[-1]['exponent']);rows.append(result)
 print(task['seed_id'],p,e,u,v,[(x['exponent'],x['compatible_states'])for x in levels],flush=True)
out=dict(schema='Theory372AllSurvivingAndGeneralRamifiedPlaneTrees-v1',status='PASS-BOUNDED',question=pin(P/'ramification_question_v1.json'),primary_before_constructor=pin(P/'before-constructor-seal-v1.json'),complete_facets_before_probe=pin(P/'complete-facet-before-probe-seal-v1.json'),literal_cubic=pin(ns['source']),necessary_seed_source=pin('campaign-code/theory369/review/geometry/corrected-Grassmann-successor-seeds-v1.json'),necessary_pure_terminal_input=pin('campaign-code/theory370/geometry/ramified-pure-Eisenstein-trees-v1.json.gz'),necessary_changed_unit_terminal_input=pin('campaign-code/theory371/geometry/changed-ramification-unit-trees-v3.json'),probe_rows=rows,independent_power_basis_ideal_membership_checks=power_checks,all_ramified_extensions_excluded=False,characteristic_zero_plane_supplied=False,automatic_promotions=0)
raw=json.dumps(out,ensure_ascii=False,separators=(',',':')).encode();f=P/'continued-general-Eisenstein-trees-v1.json.gz';f.write_bytes(gzip.compress(raw,mtime=0))
summary=dict(schema='Theory372RamificationContinuationSummary-v1',status='PASS-BOUNDED',full_lossless=pin(f),uncompressed_sha256=hashlib.sha256(raw).hexdigest(),rows=[{k:v for k,v in r.items()if k!='levels'}|dict(level_counts=[[x['exponent'],x['compatible_states']]for x in r['levels']])for r in rows],power_basis_checks=power_checks,all_ramified_extensions_excluded=False,actual_cycle_supplied=False,automatic_promotions=0);(P/'ramification-summary-v1.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n');print('PASS',len(rows),power_checks,flush=True)
