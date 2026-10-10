"""All kernel directions, all eight inherited full-chart seeds. Exact bounded trees."""
import ast,json,pathlib,hashlib,itertools,datetime
P=pathlib.Path(__file__).parent
def pin(p):
 b=pathlib.Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
old=pathlib.Path('campaign-code/theory369/geometry')
prior=json.load(open(old/'finite329-allplanes-receipt-v1.json'));source=pathlib.Path(prior['source']['path']);raw=source.read_bytes();assert hashlib.sha256(raw).hexdigest()==prior['source']['sha256']
tree=ast.parse((old/'finite329_allplanes_probe_v1.py').read_text());helper=next(n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name=='poly');env={'ast':ast};exec(compile(ast.Module(body=[helper],type_ignores=[]),'<frozen-parser>','exec'),env);F=env['poly'](ast.parse(json.loads(raw)['integral_cubic'].replace('^','**'),mode='eval').body)
monos=sorted({tuple(sorted((i,j,k))) for i,j,k in itertools.product(range(3),repeat=3)});idx={t:i for i,t in enumerate(monos)}
def restrict(R):
 cols=list(map(tuple,zip(*R)));out=[0]*10
 for ex,coef in F.items():
  inds=[i for i,n in enumerate(ex)for _ in range(n)];u,v,w=(cols[i]for i in inds)
  for a,b,c in itertools.product(range(3),repeat=3):out[idx[tuple(sorted((a,b,c)))]]+=coef*u[a]*v[b]*w[c]
 return out
def affine_solutions(A,b,p):
 w=[[x%p for x in row]+[v%p] for row,v in zip(A,b)];nc=len(w[0])-1;r=0;piv=[]
 for c in range(nc):
  z=next((i for i in range(r,len(w)) if w[i][c]),None)
  if z is None:continue
  w[r],w[z]=w[z],w[r];iv=pow(w[r][c],-1,p);w[r]=[(v*iv)%p for v in w[r]]
  for i in range(len(w)):
   if i!=r:
    z=w[i][c];w[i]=[(v-z*q)%p for v,q in zip(w[i],w[r])]
  piv.append(c);r+=1
 if any(not any(row[:nc]) and row[nc] for row in w):return [],r,w
 free=[c for c in range(nc) if c not in piv];ans=[]
 for vals in itertools.product(range(p),repeat=len(free)):
  x=[0]*nc
  for c,v in zip(free,vals):x[c]=v
  for i,c in enumerate(piv):x[c]=(w[i][-1]-sum(w[i][j]*x[j] for j in free))%p
  ans.append(x)
 return ans,r,w
seeds=json.load(open('campaign-code/theory369/review/geometry/corrected-Grassmann-successor-seeds-v1.json'))['all_full_chart_lifts']
rows=[]
for si,seed in enumerate(seeds):
 p=seed['p'];R=seed['reduction_RREF'];piv=seed['pivots'];positions=[(i,j) for i in range(3) for j in range(6) if j not in piv];assert len(positions)==9
 J=seed['firstorder_jacobian'];states=[R];levels=[];last_failure=[]
 for k in range(1,9):
  nxt=[];fail=[]
  for S in states:
   cs=restrict(S);assert all(c%(p**k)==0 for c in cs)
   ds,rank,rr=affine_solutions(J,[-c//(p**k) for c in cs],p)
   if not ds:fail.append(dict(matrix=S,coefficients=cs,obstructed_RREF=rr))
   for delta in ds:
    T=[r[:] for r in S]
    for(i,j),v in zip(positions,delta):T[i][j]+=p**k*v
    assert all(c%(p**(k+1))==0 for c in restrict(T));nxt.append(T)
  levels.append(dict(from_exponent=k,to_exponent=k+1,input_states=len(states),compatible_states=len(nxt),killed_states=len(fail),all_compatible_matrices=nxt,obstruction_witnesses=fail))
  states=nxt
  if not states:break
  if len(states)>10000:break
 contains=all([int(k==c)for k in range(6)]==[sum(int(piv[i]==c)*R[i][k]for i in range(3))%p for k in range(6)]for c in (3,4))
 rows.append(dict(seed_id='seed'+str(si),p=p,reduction_RREF=R,pivots=piv,positions=positions,jacobian_rank=seed['rank'],kernel_dimension=9-seed['rank'],contains_directrix=contains,levels=levels,all_unramified_branches_dead=not states,final_states=states,final_exponent=levels[-1]['to_exponent'],ramified_exclusion_via_formal_etale_nine_equation_subsystem=seed['rank']==9 and not states,ramified_other_cases_pending=seed['rank']<9))
 print(si,p,seed['rank'],[(v['to_exponent'],v['compatible_states'])for v in levels],flush=True)
out=dict(schema='Theory370Literal329CompleteUnramifiedHenselTrees-v1',status='PASS',timestamp_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),source=pin(source),seed_source=pin('campaign-code/theory369/review/geometry/corrected-Grassmann-successor-seeds-v1.json'),freeze=pin(P/'source-proposals-frozen-v1.json'),seeds=rows,method='Every affine linear solution of the fixed full nine-variable Jacobian is enumerated at every level, and every child is checked by actual literal cubic substitution. Full open Grassmann charts retain below-pivot directions.',automatic_promotions=0,characteristic_zero_plane_claimed=False,full_parent_closed=False)
(P/'hensel-all-kernel-trees-v1.json').write_text(json.dumps(out,indent=2)+'\n')
