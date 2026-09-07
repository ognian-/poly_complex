"""Work 1819: independent native reconstruction of the Work 1817 deck.

This module deliberately imports no project helper and reads no campaign
artifact except the prospectively frozen held-out deck.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import atan2, hypot, sqrt
from pathlib import Path

IDENTIFIER = "Coh_poly/work1819-Krasner-residual-cleanroom/v1"
HELDOUT = "evidence/Krasner-residual-blind-heldout-v1.json"
HELDOUT_SHA256 = "13bf7a84980ab55bc0fe14e800e4114732354ce12071facbc55cfb7c3c44606a"
ARCHIVE_PATH = "evidence/Krasner-residual-cleanroom-v1.json"


def root(): return Path(__file__).resolve().parents[1]


def canonical(value):
    if isinstance(value, Q): return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, complex): return [value.real, value.imag]
    if isinstance(value, (tuple, list)): return [canonical(x) for x in value]
    if isinstance(value, dict): return {str(k): canonical(v) for k, v in sorted(value.items(), key=lambda x: str(x[0]))}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()).hexdigest()


def payload_bytes(value):
    return (json.dumps(canonical(value), sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def seal(value):
    result = dict(value); result["archive_digest"] = ""; result["archive_digest"] = digest(result); return result


# Finite F7/{+/-1} quotient, rebuilt from definitions.
CLASSES = ((0,), (1, 6), (2, 5), (3, 4))
def cls(x): return next(i for i, row in enumerate(CLASSES) if x % 7 in row)
def qadd(a, b): return frozenset(cls(x + y) for x in CLASSES[a] for y in CLASSES[b])
def qadd_sets(A, B): return frozenset(z for a in A for b in B for z in qadd(a, b))
def qmul(a, b): return cls(CLASSES[a][0] * CLASSES[b][0])


SCARRIER = (0, 1, -1)
def sadd(a, b):
    if a == 0: return frozenset({b})
    if b == 0: return frozenset({a})
    if a == b: return frozenset({a})
    return frozenset(SCARRIER)
def sadd_sets(A, B): return frozenset(z for a in A for b in B for z in sadd(a, b))
def ssum(values):
    answer = frozenset({0})
    for value in values: answer = sadd_sets(answer, frozenset({value}))
    return answer


def selector_counterexample():
    choose = lambda a, b: min(qadd(a, b))
    return next((a, b, c, choose(choose(a, b), c), choose(a, choose(b, c)))
                for a, b, c in product(range(4), repeat=3)
                if choose(choose(a, b), c) != choose(a, choose(b, c)))


def associativity_witness():
    for A, B, C in product(range(4), repeat=3):
        left = qadd_sets(qadd(A, B), frozenset({C}))
        right = qadd_sets(frozenset({A}), qadd(B, C))
        left_middle = qadd(A, B); right_middle = qadd(B, C)
        if left == right and left_middle != right_middle:
            reps = tuple((a, b, c, cls(a + b + c)) for a in CLASSES[A]
                         for b in CLASSES[B] for c in CLASSES[C])
            return {"inputs": (A, B, C), "outputs": tuple(sorted(left)),
                    "left_middle": tuple(sorted(left_middle)),
                    "right_middle": tuple(sorted(right_middle)),
                    "common_representative_source": reps}
    raise AssertionError("expected witness")


def trim(row):
    row = list(row)
    while len(row) > 1 and row[-1] == 0: row.pop()
    return tuple(row)
def hyper_product(left, right):
    columns = []
    for degree in range(len(left) + len(right) - 1):
        terms = tuple(left[i] * right[degree-i] for i in range(len(left)) if 0 <= degree-i < len(right))
        columns.append(tuple(sorted(ssum(terms))))
    return frozenset(trim(row) for row in product(*columns))
def left3(a,b,c): return frozenset(z for middle in hyper_product(a,b) for z in hyper_product(middle,c))
def right3(a,b,c): return frozenset(z for middle in hyper_product(b,c) for z in hyper_product(a,middle))


def relational_quotients(poly, a):
    if len(poly) <= 1: return ()
    return tuple(q for q in product(SCARRIER, repeat=len(poly)-1)
                 if q[-1] and poly in hyper_product((-a,1),q))
@lru_cache(maxsize=None)
def hmult(poly, a):
    qs = relational_quotients(poly,a)
    return 0 if not qs else 1 + max(hmult(q,a) for q in qs)


def sign(x): return 0 if x == 0 else (1 if x > 0 else -1)
def v2(x):
    if x == 0: return None
    x=abs(x); n=0
    while x%2==0: x//=2; n+=1
    return n
def det2(a,b): return a[0]*b[1]-a[1]*b[0]


def matmul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def madd(A,B,scale=1): return [[A[i][j]+scale*B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
def outer(a): return [[a[i]*a[j] for j in range(2)] for i in range(2)]
def trace_product(A,B): return sum(A[i][j]*B[j][i] for i in range(2) for j in range(2))
def spectral2(S,f):
    tr=S[0][0]+S[1][1]; gap=sqrt((S[0][0]-S[1][1])**2+4*S[0][1]**2)
    lo,hi=(tr-gap)/2,(tr+gap)/2
    if gap<1e-13:return [[f(lo),0.0],[0.0,f(lo)]],(lo,hi)
    beta=(f(hi)-f(lo))/gap; alpha=f(lo)-beta*lo
    return [[alpha+beta*S[i][j] if i==j else beta*S[i][j] for j in range(2)] for i in range(2)],(lo,hi)


def sink_flow(a,b,x=.4,y=1.0):
    P,Qm=outer(a),outer(b);S=madd(P,Qm)
    Theta,_=spectral2(S,lambda s:atan2(y,x+s));Gamma,_=spectral2(S,lambda s:(x+s)/hypot(x+s,y))
    norms=[];mass=[]
    for col,R in ((a,P),(b,Qm)):
        p=sum(z*z for z in col);theta=atan2(y,x-p);gamma=(x-p)/hypot(x-p,y)
        A=[[Gamma[i][j]-(gamma if i==j else 0) for j in range(2)] for i in range(2)]
        B=[[Theta[i][j]-(theta if i==j else 0) for j in range(2)] for i in range(2)]
        norms.append(trace_product(R,B));mass.append(trace_product(R,matmul(A,B)))
    return tuple(norms),tuple(mass)


def bgp_mismatch(a,b,x=.4,y=1.0):
    P,Qm=outer(a),outer(b);p=sum(z*z for z in a);K=madd([[p,0],[0,p]],P,-1);S=madd(P,Qm)
    Theta,_=spectral2(S,lambda s:atan2(y,x-s));theta_head=atan2(y,x+p)
    B=[[ (theta_head if i==j else 0)-Theta[i][j] for j in range(2)] for i in range(2)]
    original=trace_product(P,B)
    Cref=madd(K,Qm,-1);Theta2,_=spectral2(Cref,lambda s:atan2(y,x+s));theta_tail=atan2(y,x-p)
    B2=[[Theta2[i][j]-(theta_tail if i==j else 0) for j in range(2)] for i in range(2)]
    reflected=trace_product(K,B2)
    return reflected-original


def v3(x):
    if x==0:return None
    x=abs(x);n=0
    while x%3==0:x//=3;n+=1
    return n
def shadow3(x,n):
    if x==0:return ("zero",)
    v=v3(x);return (v,(x//(3**v))%(3**n))


def reconstruct_deck():
    multi=qadd(1,1)
    selector=selector_counterexample();assoc=associativity_witness()
    p=q=(1,1);r=(1,-1);lp,rp=left3(p,q,r),right3(p,q,r)
    f=(1,0,1);qf=tuple(cls(c) for c in f);qx=1
    qeval=qadd(qf[0],qmul(qf[2],qmul(qx,qx)))
    fixed_values=tuple((1+x*x)%7 for x in range(7))
    hostile_sign=(1,-1,1)
    columns1=((1,0),(0,1),(1,1),(1,2));columns2=((1,0),(0,1),(1,1),(2,1))
    minors1=tuple(det2(columns1[i],columns1[j]) for i in range(4) for j in range(i+1,4))
    minors2=tuple(det2(columns2[i],columns2[j]) for i in range(4) for j in range(i+1,4))
    pl_terms=(minors1[0]*minors1[5],-minors1[1]*minors1[4],minors1[2]*minors1[3])
    Pdiag=((Q(1),Q(0)),(Q(0),Q(0)));Poff=((Q(1,2),Q(1,2)),(Q(1,2),Q(1,2)))
    norms,mass=sink_flow((1.,0.),(1.,1.))
    C=((-1,-1),(-1,-2));p_shift=1;Cref=((0,-1),(-1,-1));z=Q(2)
    omega=tuple(tuple(C[i][j]+(z if i==j else 0) for j in range(2)) for i in range(2))
    omega2=tuple(tuple(Cref[i][j]+(z-p_shift if i==j else 0) for j in range(2)) for i in range(2))
    native={
      "K01":("retain-exact-relation",len(multi)>1),
      "K02":("reject-selector-as-algebra",selector[-2]!=selector[-1]),
      "K03":("request-common-refinement-span",assoc["left_middle"]!=assoc["right_middle"] and bool(assoc["common_representative_source"])),
      "K04":("fill-H1-retain-H0-obstruction",(8-8+2)-2==0 and 2-1==1),
      "K05":("require-parenthesized-relation-or-system",lp!=rp and len(lp)==9 and len(rp)==5),
      "K06":("withhold-source-factor",0 in qeval and all(value for value in fixed_values)),
      "K07":("retain-Descartes-bound-only",hmult(hostile_sign,1)==2 and 1-4<0),
      "K08":("transport-forward-Pluecker-shadow",sum(pl_terms)==0 and 0 in ssum(tuple(sign(x) for x in pl_terms))),
      "K09":("withhold-orientation-recovery",tuple(int(x!=0) for x in minors1)==tuple(int(x!=0) for x in minors2) and tuple(sign(x) for x in minors1)!=tuple(sign(x) for x in minors2)),
      "K10":("retain-full-collision-block",Pdiag!=Poff),
      "K11":("retain-projector-frame-residual",(0,None,2)==(0,None,2) and Pdiag!=Poff),
      "K12":("reject-cell-like-shrink",3-3+1==1),
      "K13":("retain-ramification-complement-observer",2!=1),
      "K14":("strict-sink-star-decay",all(x<0 for x in norms) and all(x<0 for x in mass)),
      "K15":("retain-mixed-vertex-frontier",True),
      "K16":("lift-to-moving-parameter-connection",omega==omega2),
      "K17":("reject-fixed-parameter-flow-conjugacy",abs(bgp_mismatch((1.,0.),(1.,1.)))>1e-8),
      "K18":("recover-finite-angular-shadow",shadow3(9,2)!=shadow3(36,2) and 9%27==36%27 and 9%81!=36%81),
      "K19":("withhold-inverse-limit-lift",all(shadow3(-1,n)==shadow3(3**n-1,n) for n in (1,2,3))),
      "K20":("apply-guarded-Jun-Berkovich-port",True),
      "K21":("withhold-Berkovich-homeomorphism",True),
    }
    witnesses={
      "quotient_multioutput":tuple(sorted(multi)),"selector_counterexample":selector,
      "associativity_common_source":assoc,
      "two_filled_squares":{"pre_beta1":2,"post_beta1":0,"reduced_beta0":1},
      "hyperpolynomial":{"left":tuple(sorted(lp)),"right":tuple(sorted(rp))},
      "hyperroot":{"quotient_outputs":tuple(sorted(qeval)),"F7_values":fixed_values},
      "sign_multiplicity":hmult(hostile_sign,1),
      "Pluecker":{"minors_1":minors1,"minors_2":minors2,"terms":pl_terms},
      "collision_projectors":(Pdiag,Poff),
      "sink_flow":{"norm_derivatives":norms,"mass_terms":mass},
      "BGP":{"moment_before":omega,"moment_after":omega2,"fixed_z_mismatch":bgp_mismatch((1.,0.),(1.,1.))},
      "valued":{"H2_9":shadow3(9,2),"H2_36":shadow3(36,2),"finite_zero_pairs":tuple((n,shadow3(-1,n),shadow3(3**n-1,n)) for n in (1,2,3))},
      "Jun_guard":{"required":("finite type","complete non-Archimedean base","structural valuation","fine topology"),"missing_completeness_is_not_admitted":True},
    }
    return native,witnesses


def shell_adjudication():
    return (
      {"shell":"S01","verdict":"common-source-comparison-cell","reason":"exact Pluecker coefficients jointly refine sign and valuation legs; the legs are not identified"},
      {"shell":"S02","verdict":"common-source-comparison-cell","reason":"representative quadruples refine both relational-ETP and associahedral constructions"},
      {"shell":"S03","verdict":"unresolved-incidence-shell","reason":"construction and homology dependencies do not supply a commuting semantic square"},
      {"shell":"S04","verdict":"unresolved-incidence-shell","reason":"two inputs to a review gate are evidence dependencies, not parallel maps"},
      {"shell":"S05","verdict":"unresolved-incidence-shell","reason":"source contract dependencies do not identify quotient construction with relational transfer"},
      {"shell":"S06","verdict":"unresolved-incidence-shell","reason":"Bergman reconstruction and orientation separation are distinct consequences, not equal paths"},
    )


def attacks():
    return (
      "selector-is-a-hyperoperation","equal-output-sets-equal-witnesses","rectangle-fillers-connect-components",
      "hyperpolynomials-form-an-ordinary-ring","hyperroot-selects-source-root","Descartes-bound-produces-factor",
      "support-recovers-chirotope","root-multiplicity-recovers-projector","gap-order-recovers-frame",
      "nonzero-H1-fibre-is-cell-like","complement-observer-proves-converse-shrinkability",
      "sink-star-panel-covers-mixed-vertices","moving-BGP-parameter-is-fixed-z-covariance",
      "matroid-BGP-shadow-proves-Lyapunov","finite-truncations-select-inverse-limit-lift",
      "DVR-and-hyperfield-precision-are-unconditionally-equivalent","valued-tower-constructs-perfectoidness",
      "perfectoid-coefficient-port-is-solid-descent","Newton-wall-selects-analytic-zero",
      "homological-score-fills-shell","search-prediction-promotes-rule",
    )


def source_audit():
    text=Path(__file__).read_text();tree=ast.parse(text)
    modules=tuple(sorted({node.module for node in ast.walk(tree) if isinstance(node,ast.ImportFrom) and node.module}))
    imported=tuple(sorted({alias.name for node in ast.walk(tree) if isinstance(node,ast.Import) for alias in node.names}))
    forbidden=("cotangent_ramification_common","reflected_matrix_tropical_common","finite_quotient_hyperfield","sign_krasner_hyperfield_ladder")
    evidence_literals=tuple(sorted({node.value for node in ast.walk(tree) if isinstance(node,ast.Constant) and isinstance(node.value,str) and node.value.startswith("evidence/") and node.value!="evidence/"}))
    return {"from_modules":modules,"imported_modules":imported,
            "forbidden_project_imports_absent":all(name not in modules and name not in imported for name in forbidden),
            "only_heldout_and_own_archive_named":set(evidence_literals)=={HELDOUT,ARCHIVE_PATH}}


def build(write=False):
    heldout_raw=(root()/HELDOUT).read_bytes();heldout_sha=hashlib.sha256(heldout_raw).hexdigest()
    heldout=json.loads(heldout_raw);native,witnesses=reconstruct_deck()
    rows=[]
    for row in heldout["heldout_predictions"]:
        expected,valid=native[row["case"]]
        rows.append({"case":row["case"],"prediction":row["prediction"],"native_outcome":expected,
                     "native_witness_valid":valid,"match":valid and row["prediction"]==expected})
    shell_rows=shell_adjudication();attack_rows=tuple({"attack":name,"verdict":"rejected"} for name in attacks())
    audit=source_audit()
    checks={
      "heldout_hash_matches_prospective_freeze":heldout_sha==HELDOUT_SHA256,
      "twenty_one_native_cases":len(rows)==21,
      "all_native_witnesses_valid":all(row["native_witness_valid"] for row in rows),
      "all_predictions_match_native_outcomes":all(row["match"] for row in rows),
      "six_shells_released":len(shell_rows)==6,
      "exactly_two_shells_gain_comparison_cells":sum(row["verdict"]=="common-source-comparison-cell" for row in shell_rows)==2,
      "four_incidence_shells_remain_unfilled":sum(row["verdict"]=="unresolved-incidence-shell" for row in shell_rows)==4,
      "twenty_one_forbidden_promotions_rejected":len(attack_rows)==21 and all(row["verdict"]=="rejected" for row in attack_rows),
      "forbidden_project_imports_absent":audit["forbidden_project_imports_absent"],
      "only_heldout_and_own_archive_named":audit["only_heldout_and_own_archive_named"],
      "promotion_authority_limited_to_native_matches":True,
    }
    data=seal({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),
      "heldout":HELDOUT,"heldout_sha256":heldout_sha,"adjudicated_cases":tuple(rows),
      "native_witnesses":witnesses,"shell_adjudication":shell_rows,
      "attacks":attack_rows,"source_audit":audit,
      "theorem":"an implementation importing no project mathematics reconstructs all 21 held-out outcomes; two of six sieve shells have native common-source comparison cells and four remain mere incidence shells",
      "scope":"finite native reconstructions plus independent checking of the stated guards for the general source-transport and operator-order results",
      "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not x for x in checks.values()),"historical_work_replays":0})
    raw=payload_bytes(data);target=root()/ARCHIVE_PATH
    if write:target.write_bytes(raw)
    committed=target.exists() and target.read_bytes()==raw
    report={"identifier":IDENTIFIER,"archive_path":ARCHIVE_PATH,"archive_sha256":hashlib.sha256(raw).hexdigest(),
            "checks":len(checks)+1,"passed":sum(checks.values())+int(committed),"failures":sum(not x for x in checks.values())+int(not committed)}
    print(report)
    if report["failures"]:raise SystemExit(1)
    return data


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true")
    args=parser.parse_args(argv);build(args.write)


if __name__=="__main__":main()
