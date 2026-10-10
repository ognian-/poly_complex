import pathlib,json,itertools,ast,hashlib,datetime,time
P=pathlib.Path(__file__).parent
ns={'__file__':str(P/'hensel_tree_v1.py')};text=(P/'hensel_tree_v1.py').read_text();exec(text[:text.index('seeds=json.load')],ns)
F=ns['F'];idx=ns['idx'];solve=ns['affine_solutions'];pin=ns['pin']
seeds=json.load(open('campaign-code/theory369/review/geometry/corrected-Grassmann-successor-seeds-v1.json'))['all_full_chart_lifts']
def multiply(a,b,N):
 z=[0]*N
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b[:N-i]):
    if y:z[i+j]+=x*y
 return z
def evaluate(R,p,e,N):
 out=[[0]*N for _ in range(10)];cache={}
 for exp,c in F.items():
  inds=[i for i,n in enumerate(exp) for _ in range(n)]
  for a,b,d in itertools.product(range(3),repeat=3):
   key=tuple(sorted(((a,inds[0]),(b,inds[1]),(d,inds[2]))))
   if key not in cache:cache[key]=multiply(multiply(R[key[0][0]][key[0][1]],R[key[1][0]][key[1][1]],N),R[key[2][0]][key[2][1]],N)
   row=out[idx[tuple(sorted((a,b,d)))]]
   for i,v in enumerate(cache[key]):row[i]+=c*v
 # Canonical digits in O/(pi^N); p carries e uniformizer places.
 for row in out:
  for k in range(N):
   q,r=divmod(row[k],p);row[k]=r
   if k+e<N:row[k+e]+=q
 return out
rows=[]
for si,seed in enumerate(seeds):
 if seed['rank']==9:continue
 p=seed['p'];positions=seed['all_nine_positions'];J=seed['firstorder_jacobian']
 for e in (2,3,4):
  N=2*e+3;R=[[[v]+[0]*(N-1) for v in row] for row in seed['reduction_RREF']];states=[R];levels=[];t=time.monotonic();bound=False
  for k in range(1,N):
   new=[];fail=[]
   for S in states:
    cs=evaluate(S,p,e,k+1);assert all(all(v==0 for v in row[:k]) for row in cs)
    ds,rank,rr=solve(J,[-row[k] for row in cs],p)
    if not ds:fail.append(dict(matrix_series=S,obstruction_digit=[row[k] for row in cs],reduced_augmented_system=rr))
    for delta in ds:
     T=[[a[:] for a in r]for r in S]
     for(i,j),v in zip(positions,delta):T[i][j][k]=v
     assert all(not any(row) for row in evaluate(T,p,e,k+1));new.append(T)
   levels.append(dict(uniformizer_exponent=k+1,input_states=len(states),compatible_states=len(new),killed_states=len(fail),all_compatible_series=new,obstruction_witnesses=fail))
   states=new
   if not states:break
   if len(states)>4000 or time.monotonic()-t>90:bound=True;break
  row=dict(seed_id='seed'+str(si),p=p,ramification_index=e,ring='Z_p[pi]/(pi^e-p)',rank=seed['rank'],levels=levels,all_branches_dead=not states,budget_stopped=bound,final_exponent=levels[-1]['uniformizer_exponent'],elapsed_seconds=time.monotonic()-t,other_Eisenstein_units_and_residue_extensions_excluded=False)
  rows.append(row);print(si,p,e,[(v['uniformizer_exponent'],v['compatible_states'])for v in levels],flush=True)
  (P/'ramified-pure-Eisenstein-trees-v1.json').write_text(json.dumps(dict(schema='Theory370BoundedPureEisensteinPlaneTrees-v1',status='RUNNING',preprobe=pin(P/'ramified_question_v1.json'),probe_rows=rows,automatic_promotions=0),indent=2)+'\n')
out=dict(schema='Theory370BoundedPureEisensteinPlaneTrees-v1',status='PASS_BOUNDED',preprobe=pin(P/'ramified_question_v1.json'),probe_rows=rows,automatic_promotions=0,all_ramified_extensions_excluded=False,characteristic_zero_plane_claimed=False)
(P/'ramified-pure-Eisenstein-trees-v1.json').write_text(json.dumps(out,indent=2)+'\n')
