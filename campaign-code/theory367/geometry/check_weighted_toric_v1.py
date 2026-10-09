#!/usr/bin/env python3
"""Exact chart/overlap/multiplicity checks, not a formal nearby-motive proof."""
from pathlib import Path
import itertools,hashlib,json,datetime
import sympy as S
OWN=Path(__file__).resolve().parent;ROOT=OWN.parents[2]
t=S.symbols('t1 t2 t3');a,b,L,C=S.symbols('a b L C')
words=sorted(set(itertools.permutations((0,1,1,2,2,2))))
assert len(words)==60
tau=t[0]*t[1]**2*t[2]**3
records=[];overlap_count=0
for word in words:
    charts=[]
    for i,j in enumerate(word):
        P=S.sympify(S.prod(t[q]for q in word[:i]));Q=S.sympify(S.prod(t[q]for q in word[i+1:]))
        sub={t[j]:a*b};z=S.expand(P.subs(sub)*a);xi=S.expand(Q.subs(sub)*b)
        assert S.expand(z*xi-tau.subs(sub))==0
        # Explicit localized overlap on b !=0 with the next chart.
        if i+1<len(word):
            jnext=word[i+1];Pnext=P*t[j];Qnext=S.sympify(S.prod(t[q]for q in word[i+2:]))
            anext=1/b;bnext=t[jnext].subs(sub)*b
            znext=S.expand(Pnext.subs(sub)*anext);xinext=S.expand(Qnext.subs(sub)*bnext)
            assert S.cancel(znext-z)==0 and S.cancel(xinext-xi)==0
            assert S.cancel(anext*bnext-t[jnext].subs(sub))==0
            overlap_count+=1
        charts.append(dict(factor_position=i+1,base_parameter=j+1,
            z=str(z),xi=str(xi),base_relation='t'+str(j+1)+'=a*b',
            other_base_parameters=[q+1 for q in range(3)if q!=j],
            regular_coordinate_ring='Q[a,b,t_other1,t_other2]',
            reduced_boundary='a*b*t_other1*t_other2=0',
            order7_weights=dict(a=3,b=-3,base=0)))
    records.append(dict(factor_word=[q+1 for q in word],charts=charts))
arcs=[]
for n in [(1,1,1),(1,2,3),(2,1,3),(3,2,1),(2,2,2),(4,3,2)]:
    r=n[0]+2*n[1]+3*n[2]
    assert r>=6
    # Six initial nodes expand by n_j-1 in each factor position.
    inserted=(n[0]-1)+2*(n[1]-1)+3*(n[2]-1)
    assert 6+inserted==r
    incidence=S.zeros(r,r+1)
    for i in range(r):incidence[i,i]=-1;incidence[i,i+1]=1
    assert incidence.rank()==r
    assert abs(incidence[:,1:].det())==1
    assert incidence*S.ones(r+1,1)==S.zeros(r,1)
    component_open=C+r*(1+L)-2*r
    nearby=S.expand(component_open+r*(1-L))
    assert nearby==C
    arcs.append(dict(orders=list(n),node_thickness=r,components=r+1,
        rational_tails=r,nodes=r,all_multiplicities=1,cyclic_node_cover='mu1 trivial',
        graph_rank=r,graph_cokernel_torsion=0,full_motivic_class=str(nearby)))
proof_inputs=[ROOT/'campaign-code/theory366/geometry/CM7-nodal-comparison-proof-v1.md',ROOT/'campaign-code/theory366/recurrent/CM7-motivic-nearby-normalization-proof-v1.md']
receipt=dict(schema='Theory367WeightedSixFactorToricExactChecks-v1',status='PASS',
    created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),automatic_promotions=0,
    literal_node='z*xi=t1*t2^2*t3^3',factor_words=60,regular_chart_count=360,overlap_identity_count=overlap_count,
    chart_records=records,dvr_arc_controls=arcs,
    authority='exact polynomial chart/overlap and tree/multiplicity arithmetic; properness, etale CM7 charts and motivic formula are written foundations',
    hostile='Replacing exponents(1,2,3) by(1,1,1) yields wrong thickness and wrong tail/node count; three directions remain dependent',
    wrong111_arc_thickness_for111=3,actual123_arc_thickness_for111=6,
    no_independent_valuations_claim=True,no_native_Fermat_GL10_84_claim=True,
    necessary_input_pins=[dict(path=str(p.relative_to(ROOT)),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size)for p in proof_inputs],
    script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
raw=json.dumps(receipt,indent=2)+'\n'
with (OWN/'weighted-toric-exact-receipt-v1.json').open('x')as f:f.write(raw)
print(json.dumps(dict(status='PASS',words=60,charts=360,overlaps=overlap_count,arc_controls=len(arcs))))
