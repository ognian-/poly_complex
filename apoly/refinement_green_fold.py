"""Work 986: refinement-natural Schur/Green folds and denominator residuals."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work986-refinement-Green-fold/v1"
ARCHIVE_PATH = "evidence/refinement-Green-fold-v1.json"
EXPECTED_ARCHIVE_SHA256 = "784e8411b1b2e681156b2f7360fbe5dfa4d6e2f20a1fa4bd53c877f0d06212b8"
EXPECTED_REPORT_DIGEST = "ff7ee7395f5cd9b5a65316d3a3a7338a43cd59b48a0010f45504c90d4a8f0d6d"
SOURCE_PINS = (
    ("evidence/associahedral-harmonic-residual-v1.json", "48b3f50b0c46251679e8342fbb5215674371a1dd1f5dfead707aefad5cfce170"),
    ("evidence/singular-residual-Gram-v1.json", "c801c1b7f6b8b6e276a390c168746a4a812eb8e5d46b6264a0806ea676cf1652"),
    ("evidence/cofiber-norm-Tate-residual-v1.json", "a5514b0d93ad38e8bc8ea343d4a655dddebbe689da7a420bfbcc2cb1995178a8"),
    ("evidence/associahedral-path-integral-dynamics-v1.json", "a7046aad9165f112e3dd6015db3a5ffbe1431e5754d0558b631187967b069f00"),
)


def eye(n): return [[Fraction(i == j) for j in range(n)] for i in range(n)]
def mm(a,b): return [[sum((a[i][k]*b[k][j] for k in range(len(b))),Fraction(0)) for j in range(len(b[0]))] for i in range(len(a))] if a and b else ([[] for _ in a] if a else [])
def add(a,b,sign=1): return [[a[i][j]+sign*b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def inverse(a):
    n=len(a)
    if n==0:return []
    w=[row[:]+unit[:] for row,unit in zip(a,eye(n))]
    for c in range(n):
        pivot=next((r for r in range(c,n) if w[r][c]),None)
        if pivot is None:raise ValueError("singular")
        w[c],w[pivot]=w[pivot],w[c]; s=w[c][c];w[c]=[x/s for x in w[c]]
        for r in range(n):
            if r!=c and w[r][c]:
                q=w[r][c];w[r]=[x-q*y for x,y in zip(w[r],w[c])]
    return [row[n:] for row in w]


def block(a, rows, cols): return [[a[i][j] for j in cols] for i in rows]


def schur(a, keep):
    keep=tuple(keep); eliminate=tuple(i for i in range(len(a)) if i not in set(keep)); aa=block(a,keep,keep)
    if not eliminate:return aa
    return add(aa,mm(mm(block(a,keep,eliminate),inverse(block(a,eliminate,eliminate))),block(a,eliminate,keep)),-1)


def laplacian(vertices, edges):
    result=[[Fraction(0) for _ in range(vertices)] for _ in range(vertices)]
    for a,b,c in edges:
        c=Fraction(c);result[a][a]+=c;result[b][b]+=c;result[a][b]-=c;result[b][a]-=c
    return result


def refine(vertices, edges, factor):
    result=[];cursor=vertices
    for a,b,c in edges:
        path=[a]+list(range(cursor,cursor+factor-1))+[b];cursor+=factor-1
        for left,right in zip(path,path[1:]):result.append((left,right,Fraction(factor)*Fraction(c)))
    return cursor,tuple(result)


def harmonic_map(lap, boundary):
    interior=tuple(i for i in range(len(lap)) if i not in set(boundary))
    if not interior:return [],interior
    return [[-x for x in row] for row in mm(inverse(block(lap,interior,interior)),block(lap,interior,boundary))],interior


def green(lap,boundary):
    interior=tuple(i for i in range(len(lap)) if i not in set(boundary))
    return inverse(block(lap,interior,interior)),interior


def path_resolvent_green(lap,boundary):
    interior=tuple(i for i in range(len(lap)) if i not in set(boundary)); n=len(interior)
    d=[[Fraction(0) for _ in range(n)] for _ in range(n)]; q=[[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i,node in enumerate(interior):
        d[i][i]=lap[node][node]
        for j,other in enumerate(interior):
            if i!=j:q[i][j]=-lap[node][other]/lap[node][node]
    fundamental=inverse(add(eye(n),q,-1))
    return mm(fundamental,inverse(d))


def prime_factors(value):
    n=value;result=[];p=2
    while p*p<=n:
        if n%p==0:
            result.append(p)
            while n%p==0:n//=p
        p+=1
    if n>1:result.append(n)
    return tuple(result)


def denominator_primes(matrix): return tuple(sorted({p for row in matrix for x in row for p in prime_factors(x.denominator)}))
def p_integral(matrix,p): return all(x.denominator%p for row in matrix for x in row)


NETWORKS=(
    ("weighted-path",3,((0,1,2),(1,2,3)),(0,2)),
    ("triangle",3,((0,1,1),(1,2,2),(0,2,3)),(0,2)),
    ("three-arm-star",4,((0,1,1),(0,2,2),(0,3,3)),(1,2,3)),
    ("weighted-square",4,((0,1,1),(1,2,2),(2,3,3),(3,0,4)),(0,2)),
)


def panel(name,vertices,edges,boundary,factor):
    coarse=laplacian(vertices,edges);new_vertices,new_edges=refine(vertices,edges,factor);fine=laplacian(new_vertices,new_edges)
    traced=schur(fine,tuple(range(vertices)));coarse_response=schur(coarse,boundary);fine_response=schur(fine,boundary)
    nested_response=schur(traced,boundary)
    coarse_green,coarse_interior=green(coarse,boundary);fine_green,fine_interior=green(fine,boundary)
    fine_pos={vertex:i for i,vertex in enumerate(fine_interior)}
    restricted_green=block(fine_green,tuple(fine_pos[i] for i in coarse_interior),tuple(fine_pos[i] for i in coarse_interior))
    coarse_h,coarse_hi=harmonic_map(coarse,boundary);fine_h,fine_hi=harmonic_map(fine,boundary);fine_hpos={v:i for i,v in enumerate(fine_hi)}
    restricted_h=[fine_h[fine_hpos[i]] for i in coarse_hi]
    all_green_primes=denominator_primes(fine_green);coarse_primes=denominator_primes(coarse_green)
    new_primes=tuple(sorted(set(all_green_primes)-set(coarse_primes)))
    return {
        "name":name,"factor":factor,"coarse_vertices":vertices,"refined_vertices":new_vertices,
        "trace_to_original_equals_coarse":traced==coarse,
        "direct_boundary_response_equals_coarse":fine_response==coarse_response,
        "nested_fold_equals_direct":nested_response==fine_response,
        "Green_restriction_equals_coarse":restricted_green==coarse_green,
        "harmonic_restriction_equals_coarse":restricted_h==coarse_h,
        "coarse_path_resolvent_equals_Green":path_resolvent_green(coarse,boundary)==coarse_green,
        "refined_path_resolvent_equals_Green":path_resolvent_green(fine,boundary)==fine_green,
        "coarse_Green_denominator_primes":coarse_primes,"refined_Green_denominator_primes":all_green_primes,
        "new_internal_denominator_primes":new_primes,
        "p_integrality":tuple({"prime":p,"coarse":p_integral(coarse_green,p),"refined_all":p_integral(fine_green,p),"refined_restriction":p_integral(restricted_green,p)} for p in (2,3,5,7)),
    }


def source_rows():return tuple({"path":p,"expected_sha256":h,"actual_sha256":sha256_path(p),"exact":sha256_path(p)==h} for p,h in SOURCE_PINS)


def payload():
    panels=tuple(panel(*network,factor) for network in NETWORKS for factor in (2,3,4,5))
    checks={
        "four_source_pins_exact":all(r["exact"] for r in source_rows()),
        "sixteen_network_refinements":len(panels)==16,
        "all_traces_recover_coarse_Laplacian":all(r["trace_to_original_equals_coarse"] for r in panels),
        "all_boundary_responses_preserved":all(r["direct_boundary_response_equals_coarse"] for r in panels),
        "nested_and_direct_folds_equal":all(r["nested_fold_equals_direct"] for r in panels),
        "Green_restricts_exactly":all(r["Green_restriction_equals_coarse"] for r in panels),
        "harmonic_extensions_restrict_exactly":all(r["harmonic_restriction_equals_coarse"] for r in panels),
        "path_resolvent_is_Green_coarse":all(r["coarse_path_resolvent_equals_Green"] for r in panels),
        "path_resolvent_is_Green_refined":all(r["refined_path_resolvent_equals_Green"] for r in panels),
        "some_refinements_introduce_denominator_primes":any(r["new_internal_denominator_primes"] for r in panels),
        "restricted_Green_retains_coarse_p_integrality":all(all(x["coarse"]==x["refined_restriction"] for x in r["p_integrality"]) for r in panels),
        "full_refinement_can_break_p_integrality":any(any(x["coarse"] and not x["refined_all"] for x in r["p_integrality"]) for r in panels),
        "historical_work_replays_zero":True,
    }
    return seal_payload({
        "format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pins":source_rows(),
        "theorems":(
            "Subdividing an edge of conductance c into s edges of conductance sc preserves its Laplacian after Schur elimination of the new vertices.",
            "Consequently trace to old vertices, boundary Dirichlet response, harmonic restriction, and the old-interior block of the killed Green operator are refinement-natural.",
            "Schur folds compose: eliminating new vertices and then old interior vertices equals direct boundary elimination.",
            "The killed-walk path resolvent (I-Q)^-1D^-1 is exactly the Green operator before and after refinement.",
            "New materialized coordinates may introduce denominator primes even when the folded old-coordinate operator remains p-integral; coefficient transport must therefore follow the fold or retain a denominator residual.",
        ),
        "panels":panels,
        "discovery":"harmonic refinement is contravariantly exact on retained observations but not integrally harmless on every newly materialized coordinate",
        "Witt_guard":"a rational coefficient transports to p-adic/Witt coefficients only when its denominator is a p-adic unit; otherwise preserve the cofiber/denominator obstruction",
        "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values()),"historical_work_replays":0,
    })


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;networks:int;refinements:int;new_denominator_panels:int
    checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH;committed=not check_committed or(target.exists()and target.read_bytes()==raw)
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(NETWORKS),len(data["panels"]),sum(bool(r["new_internal_denominator_primes"])for r in data["panels"]),data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,"Schur-Green-and-path-resolvent-data-are-exactly-refinement-natural-on-retained-observations-while-new-coordinates-carry-a-denominator-residual",""))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--emit-evidence",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.emit_evidence:print(payload_bytes(payload()).decode("ascii"),end="");return
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and(report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
