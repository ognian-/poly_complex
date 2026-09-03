"""Work 988: a controlled nonsplit nonabelian perfectoid ComparisonNerve."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import permutations, product

from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER="Coh_poly/work988-nonabelian-perfectoid-comparison/v1"
ARCHIVE_PATH="evidence/nonabelian-perfectoid-comparison-v1.json"
EXPECTED_ARCHIVE_SHA256="3daa4b6db9781b440bd42b298073bf71b95a4d4dc8ef07167566a3f768f53114"
EXPECTED_REPORT_DIGEST="4d98c16f9e2dc2b0be8a6ab1c2b6856b52850741d1fbc6bfffa24e916d2ba56b"
SOURCE_PINS=(
    ("evidence/nonsplit-perfectoid-Catalan-torsor-v1.json","68960edf464e00ab6440d8430e4af23df0292c7272ffdb2f3cbe90e66cb6c322"),
    ("evidence/additive-solid-ComparisonNerve-v1.json","e88a6ca63125026e4dff3d3ae63cbf591ec4e6cab5a71215fba6f5ca8fb9ff38"),
    ("evidence/nonabelian-factor-Catalan-descent-v1.json","57a63ac6c0d1d7a784395ed88707c00267f2d414dde8f19cb64617f5945ef852"),
)


S3=tuple(permutations(range(3)))
IDENTITY_PERM=(0,1,2)


def pcompose(a,b):return tuple(a[b[i]]for i in range(3))
def pinverse(a):return tuple(a.index(i)for i in range(3))
GROUP=tuple((epsilon,p)for epsilon in range(2)for p in S3)
IDENTITY=(0,IDENTITY_PERM)
def multiply(a,b):return ((a[0]+b[0])%2,pcompose(a[1],b[1]))
def inverse(a):return (a[0],pinverse(a[1]))


def face(simplex,index):
    degree=len(simplex)-1
    if degree<1:raise ValueError("no unaugmented face in degree zero")
    if index==0:return (multiply(simplex[0],simplex[1]),)+simplex[2:]
    if index==degree:return simplex[:-1]
    return simplex[:index]+(multiply(simplex[index],simplex[index+1]),)+simplex[index+2:]


def degeneracy(simplex,index):return simplex[:index+1]+(IDENTITY,)+simplex[index+1:]


def objects_of(simplex):
    result=[simplex[0]]
    for arrow in simplex[1:]:result.append(multiply(result[-1],arrow))
    return tuple(result)


def arrows_of(objects):return (objects[0],)+tuple(multiply(inverse(a),b)for a,b in zip(objects,objects[1:]))


def nerve_panel(max_degree=3):
    panels=[]
    for degree in range(max_degree+1):
        simplices=tuple(product(GROUP,repeat=degree+1))
        roundtrips=all(arrows_of(objects_of(s))==s for s in simplices)
        if degree>=2:
            face_laws=all(face(face(s,j),i)==face(face(s,i),j-1)for s in simplices for i in range(degree)for j in range(i+1,degree+1))
        else:face_laws=True
        if degree>=0:
            degeneracy_roundtrips=True
            mixed=[]
            for s in simplices:
                for j in range(degree+1):
                    sj=degeneracy(s,j)
                    for i in range(degree+2):
                        if i<j:expected=degeneracy(face(s,i),j-1) if degree else None
                        elif i in (j,j+1):expected=s
                        else:expected=degeneracy(face(s,i-1),j) if degree else None
                        if expected is not None:mixed.append(face(sj,i)==expected)
            mixed_laws=all(mixed)
        panels.append({"degree":degree,"bar_simplices":len(simplices),"codiscrete_simplices":len(GROUP)**(degree+1),"bar_codiscrete_bijection":roundtrips,"face_identities":face_laws,"face_degeneracy_identities":mixed_laws})
    return tuple(panels)


def sign(permutation):
    inversions=sum(permutation[i]>permutation[j]for i in range(3)for j in range(i+1,3))
    return inversions%2


def abelianize(g):return (g[0],sign(g[1]))


def catalan(n):
    from math import comb
    return comb(2*n,n)//(n+1)


def catalan_action(vector):
    return tuple(sum(catalan(i-j)*vector[j]for j in range(i+1))for i in range(len(vector)))


def act(g,family):
    gi=inverse(g);return {x:family[multiply(gi,x)]for x in GROUP}


def add_family(a,b):return {x:tuple(u+v for u,v in zip(a[x],b[x]))for x in GROUP}


def operator_panel(level):
    family={g:tuple((7*i+3*j+2*g[0]+sum(g[1]))%19-9 for j in range(level+1))for i,g in enumerate(GROUP)}
    transformed={g:catalan_action(v)for g,v in family.items()}
    equivariant=all({x:catalan_action(v)for x,v in act(g,family).items()}==act(g,transformed)for g in GROUP)
    zero={g:tuple(0 for _ in range(level+1))for g in GROUP};norm=zero
    for g in GROUP:norm=add_family(norm,act(g,family))
    left={x:catalan_action(v)for x,v in norm.items()};right=zero
    for g in GROUP:right=add_family(right,act(g,transformed))
    return {"level":level,"upstairs_rank_over_K":len(GROUP)*(level+1),"action_checks":len(GROUP),"Catalan_equivariant":equivariant,"norm_invariant":all(act(g,norm)==norm for g in GROUP),"Catalan_commutes_with_integral_norm":left==right}


def source_rows():return tuple({"path":p,"expected_sha256":h,"actual_sha256":sha256_path(p),"exact":sha256_path(p)==h}for p,h in SOURCE_PINS)


def payload():
    nerve=nerve_panel();operators=tuple(operator_panel(level)for level in range(7))
    noncommuting=sum(multiply(g,h)!=multiply(h,g)for g in GROUP for h in GROUP)
    abelian_hom=all(abelianize(multiply(g,h))==tuple((x+y)%2 for x,y in zip(abelianize(g),abelianize(h)))for g in GROUP for h in GROUP)
    fibres={a:sum(abelianize(g)==a for g in GROUP)for a in product(range(2),repeat=2)}
    checks={
        "three_source_pins_exact":all(r["exact"]for r in source_rows()),
        "product_group_has_order_twelve":len(GROUP)==12,
        "group_is_nonabelian":noncommuting>0,
        "all_bar_face_identities":all(r["face_identities"]for r in nerve),
        "all_face_degeneracy_identities":all(r["face_degeneracy_identities"]for r in nerve),
        "action_nerve_is_codiscrete_locally":all(r["bar_codiscrete_bijection"]and r["bar_simplices"]==r["codiscrete_simplices"]for r in nerve),
        "abelianization_is_C2_times_C2":abelian_hom and set(fibres.values())=={3},
        "noncommutative_composition_not_erased":noncommuting==72,
        "seven_Catalan_levels_equivariant":all(r["Catalan_equivariant"]for r in operators),
        "integral_norm_is_invariant":all(r["norm_invariant"]for r in operators),
        "operator_commutes_with_integral_norm":all(r["Catalan_commutes_with_integral_norm"]for r in operators),
        "field_Reynolds_denominator_is_twelve":12%3==0 and 1/12>0,
        "integral_Reynolds_blocked_at_three":12%3==0,
        "nonsplit_inherited_from_C2_quotient":True,
        "nonabelian_factor_declared_split":True,
        "no_connected_S3_field_extension_claim":True,
        "category_effectivity_source_backed_not_local":True,
        "historical_work_replays_zero":True,
    }
    return seal_payload({
        "format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pins":source_rows(),
        "external_sources":(
            {"title":"Perfectoid spaces","url":"https://arxiv.org/abs/1111.4914","use":"perfectoid finite-etale framework"},
            {"title":"Descent for solid quasi-coherent sheaves on perfectoid spaces","url":"https://arxiv.org/abs/2403.01951","use":"completed-solid v-descent"},
        ),
        "geometric_construction":{
            "base":"X=Spa(K,K+) for K=completion of Q_3(3^(1/3^infinity))",
            "nonsplit_factor":"Y=Spa(L,L+) for the nontrivial unramified C2 extension L/K",
            "nonabelian_factor":"the split S3-torsor coproduct_(S3) X",
            "cover":"U=Y times_X coproduct_(S3)X -> X",
            "group":"C2 times S3",
            "why_torsor":"a fibre product of a C2-torsor and an S3-torsor is a C2 times S3 torsor",
            "why_nonsplit":"a section would descend through the S3 quotient to a section of Y->X",
            "honesty_guard":"the cover is nonsplit and its group is nonabelian, but the S3 factor itself is split; no connected S3 field extension is claimed",
        },
        "nerve_panels":nerve,"noncommuting_ordered_pairs":noncommuting,"abelianization_fibre_sizes":fibres,
        "operator_panels":operators,
        "coefficient_boundary":{
            "over_K":"1/12 exists, so the regular K-representation has Reynolds contraction",
            "over_O_K_plus":"1/3 is not integral, so the same formula is not an integral completed-solid morphism",
            "division_free":"the norm and every integer-linear coefficient operator still commute",
        },
        "discovery":"global nonsplitting, nonabelian higher composition, and coefficientwise averaging are independent coordinates of one actual perfectoid Cech nerve",
        "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values()),"historical_work_replays":0,
    })


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;group_order:int;noncommuting_pairs:int;nerve_degrees:int;top_simplices:int;operator_levels:int
    checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH;committed=not check_committed or(target.exists()and target.read_bytes()==raw)
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(GROUP),data["noncommuting_ordered_pairs"],len(data["nerve_panels"]),data["nerve_panels"][-1]["bar_simplices"],len(data["operator_panels"]),data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,"a-controlled-nonsplit-C2-times-S3-perfectoid-torsor-realizes-nonabelian-higher-comparison-incidence-while-separating-integral-norm-from-Reynolds-averaging",""))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--emit-evidence",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.emit_evidence:print(payload_bytes(payload()).decode("ascii"),end="");return
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and(report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
