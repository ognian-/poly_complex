import ast,json,pathlib,hashlib,itertools,datetime
P=pathlib.Path(__file__).resolve().parent
def pin(p):
    b=pathlib.Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
prior=P/'finite329-allplanes-receipt-v1.json';d=json.load(open(prior));source=pathlib.Path(d['source']['path']);raw=source.read_bytes();assert hashlib.sha256(raw).hexdigest()==d['source']['sha256']
tree=ast.parse((P/'finite329_allplanes_probe_v1.py').read_text());helper=next(n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name=='poly');env={'ast':ast};exec(compile(ast.Module(body=[helper],type_ignores=[]),'<frozen-parser>','exec'),env);F=env['poly'](ast.parse(json.loads(raw)['integral_cubic'].replace('^','**'),mode='eval').body)
monos=sorted({tuple(sorted((i,j,k)))for i,j,k in itertools.product(range(3),repeat=3)});idx={t:i for i,t in enumerate(monos)}
def restrict(R):
    cols=list(map(tuple,zip(*R)));out=[0]*10
    for ex,coef in F.items():
        inds=[i for i,n in enumerate(ex)for _ in range(n)];u,v,w=(cols[i]for i in inds)
        for a,b,c in itertools.product(range(3),repeat=3):out[idx[tuple(sorted((a,b,c)))]]+=coef*u[a]*v[b]*w[c]
    return out
def solve(A,b,p):
    w=[[x%p for x in row]+[v%p]for row,v in zip(A,b)];nr=len(w);nc=len(w[0])-1;r=0;piv=[]
    for c in range(nc):
        k=next((i for i in range(r,nr)if w[i][c]),None)
        if k is None:continue
        w[r],w[k]=w[k],w[r];v=pow(w[r][c],-1,p);w[r]=[(a*v)%p for a in w[r]]
        for i in range(nr):
            if i!=r:
                v=w[i][c];w[i]=[(a-v*b)%p for a,b in zip(w[i],w[r])]
        piv.append(c);r+=1
    good=all(any(row[:nc])or row[nc]==0 for row in w)
    x=[0]*nc
    if good:
        for i,c in enumerate(piv):x[c]=w[i][-1]
    return good,r,x,w
rows=[]
for field in d['fields']:
    p=field['prime']
    for entry in field['Fp_planes']:
        R=entry['RREF'];piv=entry['pivots'];free=[(i,j)for i in range(3)for j in range(6)if j not in piv and j>piv[i]]
        coeff=restrict(R);assert all(a%p==0 for a in coeff)
        rhs=[-a//p for a in coeff];derivs=[]
        for i,j in free:
            S=[r[:]for r in R];S[i][j]+=p
            dif=[(a-b)//p for a,b in zip(restrict(S),coeff)];derivs.append([v%p for v in dif])
        J=list(map(list,zip(*derivs)));good,rank,delta,rref=solve(J,rhs,p)
        lifted=None
        if good:
            lifted=[r[:]for r in R]
            for(i,j),x in zip(free,delta):lifted[i][j]+=p*x
            assert all(c%(p*p)==0 for c in restrict(lifted))
        # A rowspace contains the directrix span(e3,e4) iff those target
        # vectors equal their unique combination determined by pivot entries.
        contains=True
        for col in (3,4):
            v=[int(k==col)for k in range(6)];comb=[sum(v[piv[i]]*R[i][k]for i in range(3))%p for k in range(6)]
            contains &= comb==v
        rows.append(dict(prime=p,RREF=R,pivots=piv,free_positions=free,contains_pinned_directrix=bool(contains),integer_restriction=coeff,rhs_mod_p=[v%p for v in rhs],firstorder_jacobian=J,jacobian_rank=rank,linear_system_solvable=good,RREF_augmented_system=rref,lift_mod_p_squared=lifted,characteristic_zero_lift_claimed=False,ramified_lift_excluded=False))
out=dict(schema='Theory369Literal329FirstOrderPlaneLifting-v1',status='PASS',timestamp_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),finite_inventory=pin(prior),literal_cubic=d['source'],method='Necessary flat lift in the same RREF chart over Z/p²: exact restriction coefficients divided by p and linear derivative modulo p; successful candidate verified by literal mod-p² polynomial restriction',planes=rows,automatic_promotions=0,full_parent_closed=False,remaining='Unramified p-adic successive lifts, characteristic-zero actual equations/class action, geometric Fpbar planes and ramified lifts remain distinct pending operands')
(P/'finite329-firstorder-lifting-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps([dict(prime=p,total=sum(r['prime']==p for r in rows),outside_directrix=sum(r['prime']==p and not r['contains_pinned_directrix']for r in rows),outside_firstorder_liftable=sum(r['prime']==p and not r['contains_pinned_directrix']and r['linear_system_solvable']for r in rows),all_firstorder_liftable=sum(r['prime']==p and r['linear_system_solvable']for r in rows))for p in(2,3)],indent=2))
