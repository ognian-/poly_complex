"""All actual GF4 terminals, plus full nonmonomial Witt/Eisenstein trees.

Every level is exhaustive in the original nine free Grassmann coordinates.
Old exact terminal lists are necessary inputs; extinct GF2 lists are not replayed.
"""
import gzip, hashlib, itertools, json, pathlib
from sage.all import *
P=pathlib.Path(__file__).parent
old=pathlib.Path('campaign-code/theory372/geometry/ramification_continue_v1.py')
ns={'__file__':str(old)};s=old.read_text();exec(s[:s.index('pure=json.loads')],ns)
Fpoly=ns['F'];idx=ns['idx'];seed=ns['seeds'][2]
K=GF(4,'w');w=K.gen();J=matrix(K,seed['firstorder_jacobian']);ker=J.right_kernel().basis();digits=list(K)
def pin(p):
    p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def scale(a,c):return(a[0]*c,a[1]*c)
def mulpair(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1])
def mul(a,b,N):
    r=[(0,0)]*N
    for i,x in enumerate(a[:N]):
        if x==(0,0):continue
        for j,y in enumerate(b[:N-i]):
            if y!=(0,0):r[i+j]=add(r[i+j],mulpair(x,y))
    return r
cache={};checks=0
def ring_data(e,u,v,N):
    key=(e,u,v,N)
    if key not in cache:
        inv=pow(u,-1,2**N);unitinv=[(inv*((-v*inv)**i))%(2**N)for i in range(N)]
        T=matrix(ZZ,e,e)
        for i in range(e-1):T[i+1,i]=1
        T[0,e-1]=2*u
        if v:T[1,e-1]=2*v
        powers=[];vec=vector(ZZ,[1]+[0]*(e-1))
        for k in range(N):powers.append(vec);vec=T*vec
        cache[key]=(unitinv,powers,(T**N).inverse())
    return cache[key]
def normalize(raw,e,u,v,N):
    global checks
    unitinv,powers,inv=ring_data(e,u,v,N);row=list(raw)
    for k in range(N):
        qs=[];rs=[]
        for c in range(2):q,r=divmod(row[k][c],2);qs.append(q);rs.append(r)
        row[k]=tuple(rs)
        for j,a in enumerate(unitinv[:max(0,N-k-e)]):row[k+e+j]=add(row[k+e+j],scale(tuple(qs),a))
    for c in range(2):
        val=sum((raw[k][c]*powers[k]for k in range(N)),vector(ZZ,e))
        zero=all(x.denominator()%2 for x in inv*val)
        assert zero==all(x[c]==0 for x in row);checks+=1
    return row
def ev(R,e,u,v,N):
    out=[[(0,0)]*N for _ in range(10)];products={}
    for exp,c in Fpoly.items():
        inds=[i for i,n in enumerate(exp)for _ in range(n)]
        for a,b,d in itertools.product(range(3),repeat=3):
            key=tuple(sorted(((a,inds[0]),(b,inds[1]),(d,inds[2]))))
            if key not in products:products[key]=mul(mul(R[key[0][0]][key[0][1]],R[key[1][0]][key[1][1]],N),R[key[2][0]][key[2][1]],N)
            ix=idx[tuple(sorted((a,b,d)))];out[ix]=[add(x,scale(y,c))for x,y in zip(out[ix],products[key])]
    return[normalize(r,e,u,v,N)for r in out]
previous=json.loads(gzip.decompress(pathlib.Path('campaign-code/theory373/geometry/unramified-quadratic-residue-v1.json.gz').read_bytes()))
tasks=[]
for i,r in enumerate(previous['rows']):
    assert not r['budget_stopped']and not r['all_branches_dead']
    terminals=r['levels'][-1]['all_series'];start=r['levels'][-1]['exponent']
    assert (r['e'],start,len(terminals))in[(3,7,64),(4,9,256)]
    tasks.append(dict(kind='all-actual-inherited-GF4-terminals',input_row=i,e=r['e'],u=1,v=0,start=start,cap=14 if r['e']==3 else 18,states=terminals))
for e in[3,4]:
    for u in[1,3]:
        for v in[1,-1]:
            states=[[[[(int(z),0)]for z in row]for row in seed['reduction_RREF']]]
            tasks.append(dict(kind='new-full-GF4-nonmonomial-Eisenstein',input_row=None,e=e,u=u,v=v,start=1,cap=14 if e==3 else 18,states=states))
rows=[]
for task in tasks:
    N=task['cap'];states=[[[[tuple(z)for z in a]+[(0,0)]*(N-len(a))for a in row]for row in R]for R in task['states']]
    levels=[];budget=False
    # Changed ring tasks start from the actual seed, because inherited pure-ring
    # terminals do not satisfy a changed carry relation without rechecking.
    for k in range(task['start'],N):
        new=[];failed=[]
        for pi,R in enumerate(states):
            residual=ev(R,task['e'],task['u'],task['v'],k+1)
            assert all(all(z==(0,0)for z in r[:k])for r in residual)
            rhs=vector(K,[-(K(r[k][0])+K(r[k][1])*w)for r in residual])
            try:base=J.solve_right(rhs)
            except ValueError:
                failed.append(dict(parent_index=pi,obstruction_digit=[str(z)for z in rhs]));continue
            for params in itertools.product(digits,repeat=len(ker)):
                delta=base+sum((c*v for c,v in zip(params,ker)),vector(K,9));T=[[a[:]for a in row]for row in R]
                for(i,j),z in zip(seed['all_nine_positions'],delta):
                    co=list(z.polynomial());T[i][j][k]=(int(co[0])if co else 0,int(co[1])if len(co)>1 else 0)
                assert all(all(z==(0,0)for z in r)for r in ev(T,task['e'],task['u'],task['v'],k+1));new.append(T)
        levels.append(dict(exponent=k+1,input_states=len(states),compatible_states=len(new),all_series=new,
            failed_parents=failed,all_affine_kernel_digits_exhausted=True));states=new
        print(task['kind'],task['e'],task['u'],task['v'],k+1,len(states),flush=True)
        if not states:break
        if len(states)>4096:budget=True;break
    rows.append({k:v for k,v in task.items()if k!='states'}|dict(input_terminal_count=len(task['states']),
        ring=f'Z2[w,pi]/(w2+w+1,pi{task["e"]}-2*({task["u"]}+{task["v"]}*pi))',
        residue_field='GF4 only for new digits; integer Witt coefficient multiplication uses w2+w+1=0',
        original_nine_positions=seed['all_nine_positions'],levels=levels,all_branches_dead=not states,budget_stopped=budget,final_exponent=levels[-1]['exponent']))
out=dict(schema='Theory374FullGF4TerminalAndGeneralEisensteinContinuation-v1',status='PASS-BOUNDED',before_constructor=pin(P/'before-constructor-seal-v1.json'),
    original_cubic=pin(ns['ns']['source'])if 'ns'in ns else pin('campaign-code/theory370/geometry/hensel_tree_v1.py'),
    necessary_terminal_input=pin('campaign-code/theory373/geometry/unramified-quadratic-residue-v1.json.gz'),
    corrected_chart=pin('campaign-code/theory369/review/geometry/corrected-Grassmann-successor-seeds-v1.json'),
    independent_power_basis_membership_checks=checks,kernel_dimension=len(ker),all_inherited_branches_preserved=True,
    rows=rows,unrestricted_residue_Eisenstein_fields_pending=True,characteristic_zero_plane_supplied=False,automatic_promotions=0)
raw=json.dumps(out,separators=(',',':')).encode();(P/'GF4-complete-new-orders-v1.json.gz').write_bytes(gzip.compress(raw,mtime=0))
summary={k:v for k,v in out.items()if k!='rows'}
summary['rows']=[{k:v for k,v in r.items()if k!='levels'}|dict(level_counts=[[l['exponent'],l['compatible_states']]for l in r['levels']])for r in rows]
summary['full']=pin(P/'GF4-complete-new-orders-v1.json.gz');(P/'GF4-new-order-summary-v1.json').write_text(json.dumps(summary,indent=2)+'\n')
print('PASS',checks,flush=True)
