"""New actual cellular power maps; original signed incidence is necessary input."""
from collections import Counter
from itertools import product, combinations
from pathlib import Path
from hashlib import sha256
import json, gzip, sys, signal, time
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'apoly'))
import theory348_integral as N
import sympy as S

def pin(p):
    b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,value):
    p=HERE/name;b=(json.dumps(value,sort_keys=True,indent=2)+'\n').encode()
    with p.open('xb') as f:f.write(gzip.compress(b,mtime=0)if name.endswith('.gz')else b)
    return pin(p)
def column(p,d,a):
    v,I=N.decode_cell(d,a); c=Counter()
    for offsets in product(range(p),repeat=d):
        w=[p*x%3 for x in v]
        for axis,k in zip(I,offsets):w[axis]=(p*v[axis]+k)%3
        c[N.cell_address(tuple(w),I)]+=1
    return dict(c)
def apply(cols,c):
    out=Counter()
    for a,n in c.items():
        for b,m in cols[a].items():out[b]+=n*m
    return {a:v for a,v in out.items()if v}

def main():
    signal.signal(signal.SIGALRM,lambda signum,frame: (_ for _ in ()).throw(TimeoutError('Actual power execution budget180s exhausted; no theorem no-path')))
    signal.alarm(180)
    started=time.perf_counter()
    goal=json.loads((HERE/'power-independent-goal-v1.json').read_text())
    choice=json.loads((HERE/'constructor-selection-gate-v1.json').read_text())
    assert choice['complete_original_requests']==293
    top=N.top_basis(79); dual=N.top_dual(79); labels=[v for v in range(81)if v!=79]
    rows=[]; allcols=[]; squares=0; period_checks=0
    for p in goal['input_powers']:
        cols={d:[column(p,d,a)for a in range(N.CELL_COUNTS[d])]for d in range(4)}
        for d in range(4):
            for a,col in enumerate(cols[d]):
                actual=N.boundary(d,col)
                expected=apply(cols[d-1],N.boundary(d,{a:1}))if d else {}
                assert actual==expected,(p,d,a);squares+=1
        A=S.Matrix([[sum((p*v+k)%3==w for k in range(p))for v in range(3)]for w in range(3)])
        M=S.kronecker_product(A,A,A,A)
        C=S.Matrix([[M[w,v]-M[79,v]for v in labels]for w in labels])
        for v in labels:
            chain=apply(cols[3],top[('boundary',v)])
            for w in labels:
                assert N.evaluate(dual[('boundary',w)],chain)==C[labels.index(w),labels.index(v)]
                period_checks+=1
        for d in range(4):
            for I in combinations(range(4),d):
                chain=N.coordinate_inclusion(d,{I:1},N.RETAINED)
                assert apply(cols[d],chain)=={a:p**d*n for a,n in chain.items()}
        det=int(C.to_DM().det().element)
        if p%3:assert det==p**104
        else:assert C==S.zeros(80)
        if p==2:assert C[labels.index(1),labels.index(0)]==1
        rows.append(dict(power=p,one_dimensional_matrix=[list(map(int,A.row(i)))for i in range(3)],
            one_dimensional_determinant=int(A.det()),extra_homology_matrix=[list(map(int,C.row(i)))for i in range(80)],
            extra_homology_determinant=str(det),extra_homology_rank=80 if det else 0,
            full_H3_determinant=str(det*p**12),coordinate_H3_factor=p**3,
            actual_cellular_squares=1215,actual_extra_periods=6400,
            field_Frobenius_degree3_scalar=p**3,field_Frobenius_extra_determinant=str(p**240),
            maps_original_X_to_itself=True,restriction_is_degree_p4_cover=False,
            required_cover_domain_grid_size=3*p,cover_domain_H3_rank=3+81*p**4))
        print('CHECKPOINT actual-power',p,'independent80-matrix determinant checked',flush=True)
        allcols.append(dict(power=p,columns={str(d):[[[a,v]for a,v in sorted(c.items())]for c in cols[d]]for d in range(4)}))
    cref=save('actual-power-chain-columns-v2.json.gz',dict(rows=allcols,coefficient='Z',C4_attached=False,automatic_promotions=0))
    save('actual-power-exact-receipt-v2.json',dict(schema='Theory368ActualPowerExactReceipt-v2',status='PASS',automatic_promotions=0,
        authority='Exact bounded cellular construction and all actual marked evaluations; all-integer power proof is separately written',
        independent_goal=pin(HERE/'power-independent-goal-v1.json'),selection_gate=pin(HERE/'constructor-selection-gate-v1.json'),
        necessary_incidence_source=pin(ROOT/'apoly/theory348_integral.py'),code=pin(Path(__file__).resolve()),chain_columns=cref,
        powers=rows,chain_squares=squares,marked_extra_period_checks=period_checks,elapsed_seconds=time.perf_counter()-started,resource_budget_seconds=180,
        positive_counterexample=dict(power=2,input_B=0,output_beta=1,actual_period=1,scalar_Frobenius_period=0),
        native_checker_calls=0,Source_instances=0,broader_parent_closed=False))
    print('PASS actual power maps:',squares,'cellular squares;',period_checks,'marked periods; actual p2 != scalar arithmetic Frobenius')
if __name__=='__main__':main()
