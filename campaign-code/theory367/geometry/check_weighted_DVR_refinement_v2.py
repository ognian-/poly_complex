"""Exact monomial chart/overlap arithmetic on the actual subsequent DVR resolution."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[3]
OWN=Path(__file__).resolve().parent

def add(x,y):
    return tuple(a+b for a,b in zip(x,y))
def mul(n,x):
    return tuple(n*a for a in x)
# Work in the exact Laurent monomial exponent ring on A,B.
# s=A*B; no approximate substitution or sampled parameter values.
s=(1,1);A=(1,0);B=(0,1)
charts=[];overlap_count=0
for n in range(1,26):
    for k in range(n):
        a=add(mul(k,s),A)
        b=add(mul(n-1-k,s),B)
        assert add(a,b)==mul(n,s)
        c=dict(thickness=n,chart=k,a_exponents=list(a),b_exponents=list(b),
               s_exponents=[1,1],regular_ring="K[A,B], s=A*B",
               reduced_divisor="A*B=0",multiplicities=[1,1])
        if k+1<n:
            An=(0,-1);Bn=add(s,B)
            assert add(An,Bn)==s
            an=add(mul(k+1,s),An)
            bn=add(mul(n-2-k,s),Bn)
            assert an==a and bn==b
            # Inverse: B=1/An, A=s*An, the Laurent monomials are literal.
            assert mul(-1,An)==B and add(s,An)==A
            overlap_count+=1
            c["overlap"]={"A_next":"1/B","B_next":"s*B","inverts_B":True}
        charts.append(c)
assert len(charts)==325 and overlap_count==300
arcs=[]
for n in [(1,1,1),(1,2,3),(2,1,3),(3,2,1),(2,2,2),(4,3,2)]:
    factor_orders=[n[0],n[1],n[1],n[2],n[2],n[2]]
    thickness=sum(factor_orders)
    extra=sum(a-1 for a in factor_orders)
    assert thickness==n[0]+2*n[1]+3*n[2]==6+extra
    arcs.append(dict(base_orders=list(n),old_node_thicknesses=factor_orders,
        raw_ramified_model_regular=all(a==1 for a in factor_orders),
        subsequent_unit_thickness_charts=thickness,
        extra_rational_components=extra,final_rational_tails=thickness,
        final_nodes=thickness,final_components=thickness+1,
        final_SNC=True,all_multiplicities=1,all_node_covers="mu1"))
def pin(p):
    raw=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),sha256=sha256(raw).hexdigest(),bytes=len(raw))
out=dict(schema="Theory367ActualWeightedDVRRefinement-v2",status="PASS",
    completed_utc=datetime.now(timezone.utc).isoformat(),automatic_promotions=0,
    authority="Exact Laurent-monomial identities and multiplicity arithmetic; written prefix-ideal blowups supply geometric properness/SNC.",
    arbitrary_n_proof="Displayed symbolic exponent identity applies for every n>=1; finite1..25 controls are independent checks, not universal exhaustion.",
    chart_count=325,overlap_count=300,chart_records=charts,weighted_arc_controls=arcs,
    raw_ramified_sixchart_model_claimed_regular=False,
    original_global_word_count=60,nearby_formula_uses_subsequently_resolved_model=True,
    input_pins=[pin(OWN/"constructor-choice-DVR-refinement-feedback-v2.json"),pin(Path(__file__))])
with (OWN/"weighted-DVR-refinement-receipt-v2.json").open("x") as f:
    json.dump(out,f,indent=2,sort_keys=True);f.write("\n")
print(json.dumps(dict(status="PASS",charts=len(charts),overlaps=overlap_count,arcs=len(arcs))))
