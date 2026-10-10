import ast,itertools,json,pathlib,hashlib,datetime,time
P=pathlib.Path(__file__).resolve().parent
source=pathlib.Path('theory329-scroll-receiver.json');raw=source.read_bytes();d=json.loads(raw)
# Parse literal polynomial into exponent vectors with exact integer arithmetic.
def poly(node):
    zero=(0,)*6
    if isinstance(node,ast.Constant):return {zero:node.value}
    if isinstance(node,ast.Name):
        a=[0]*6;a[int(node.id[1:])]=1;return {tuple(a):1}
    if isinstance(node,ast.UnaryOp):return {a:-c for a,c in poly(node.operand).items()}
    if isinstance(node,ast.BinOp):
        A=poly(node.left);B=poly(node.right)
        if isinstance(node.op,(ast.Add,ast.Sub)):
            Z=A.copy();sgn=-1 if isinstance(node.op,ast.Sub)else 1
            for a,c in B.items():Z[a]=Z.get(a,0)+sgn*c
            return {a:c for a,c in Z.items()if c}
        if isinstance(node.op,ast.Mult):
            Z={}
            for a,c in A.items():
                for b,e in B.items():
                    v=tuple(x+y for x,y in zip(a,b));Z[v]=Z.get(v,0)+c*e
            return {a:c for a,c in Z.items()if c}
        if isinstance(node.op,ast.Pow):
            assert isinstance(node.right,ast.Constant)
            Z={zero:1}
            for _ in range(node.right.value):
                R={}
                for a,c in Z.items():
                    for b,e in A.items():
                        v=tuple(x+y for x,y in zip(a,b));R[v]=R.get(v,0)+c*e
                Z=R
            return Z
    raise ValueError(ast.dump(node))
F=poly(ast.parse(d['integral_cubic'].replace('^','**'),mode='eval').body)
assert all(sum(a)==3 for a in F)
monos=sorted({tuple(sorted([i,j,k]))for i,j,k in itertools.product(range(3),repeat=3)})
monidx={t:i for i,t in enumerate(monos)}
rows=[]
for p in (2,3):
    start=time.monotonic();linear=list(itertools.product(range(p),repeat=3));triple={}
    for u,v,w in itertools.combinations_with_replacement(linear,3):
        coeff=[0]*10
        for i,j,k in itertools.product(range(3),repeat=3):coeff[monidx[tuple(sorted((i,j,k)))]]+=u[i]*v[j]*w[k]
        triple[tuple(sorted((u,v,w)))]=tuple(c%p for c in coeff)
    terms=[]
    for ex,c in F.items():
        if c%p:terms.append(([i for i,n in enumerate(ex)for _ in range(n)],c%p))
    count=0;solutions=[];chart_counts=[]
    for piv in itertools.combinations(range(6),3):
        free=[(i,j)for i in range(3)for j in range(6)if j not in piv and j>piv[i]]
        n_chart=0
        for values in itertools.product(range(p),repeat=len(free)):
            R=[[0]*6 for _ in range(3)]
            for i,j in enumerate(piv):R[i][j]=1
            for(i,j),v in zip(free,values):R[i][j]=v
            cols=list(map(tuple,zip(*R)));coeff=[0]*10
            for inds,c in terms:
                t=triple[tuple(sorted(cols[i]for i in inds))]
                for i,a in enumerate(t):coeff[i]+=c*a
            coeff=[a%p for a in coeff];count+=1
            if not any(coeff):solutions.append(dict(pivots=list(piv),RREF=R));n_chart+=1
        chart_counts.append(dict(pivots=list(piv),plane_candidates=p**len(free),zero_restrictions=n_chart))
    expect=1
    for i in range(3):expect*=p**(6-i)-1
    denom=1
    for i in range(3):denom*=p**(3-i)-1
    expect//=denom
    assert count==expect
    rows.append(dict(prime=p,all_Grassmann_Fp_points_checked=count,geometric_planes_over_algebraic_closure_claimed=False,all_twenty_RREF_charts=chart_counts,Fp_planes=solutions,plane_count=len(solutions),elapsed_seconds=time.monotonic()-start,characteristic_zero_lift_claimed=False))
out=dict(schema='Theory369Literal329FiniteGrassmannPlaneProbe-v1',status='PASS',timestamp_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),source=dict(path=str(source),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),method='Complete RREF enumeration of F2/F3 rational Grassmann points, literal homogeneous polynomial restriction; pointwise polynomial evaluation is not used',literal_integer_terms=len(F),fields=rows,automatic_promotions=0,new_native_ports=0,full_parent_closed=False,remaining='Fp rational-plane inventory alone gives neither characteristic-zero lifting nor a rational Hodge target outside V; actual p-adic/Hensel deformation and marked cycle action are needed')
(P/'finite329-allplanes-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps([{k:v for k,v in r.items()if k not in ['Fp_planes','all_twenty_RREF_charts']}for r in rows],indent=2))
