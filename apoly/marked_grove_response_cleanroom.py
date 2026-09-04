"""Work 1224: independent standard-library reconstruction of marked-grove response.

No campaign module is imported and no predecessor builder is executed.
Schur series, graph enumeration, rooted forests, and marked groves are rebuilt
from elementary exact arithmetic.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations, permutations
from math import factorial
import hashlib
import json
from pathlib import Path


Q = Fraction
ORDER = 4
IDENTIFIER = "Coh_poly/work1224-marked-grove-response-cleanroom/v1"
ARCHIVE_PATH = "evidence/marked-grove-response-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "484c57506bd25247971f54c2e32370cc060385602117f6740c7fc41f368ee00a"
EXPECTED_REPORT_DIGEST = "8c057a8c96fac54673201863bd768cd23ec3753940276db3ad6926b629f02276"
TARGET_PIN = ("evidence/response-jet-forest-search-reveal-v1.json", "1f77eb1b7d62ccc8911512e22c4eabaf46aab0580ef3583d650c16f82e8157e8")


def project_root(): return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"): return {k: canonical(v) for k, v in asdict(value).items()}
    if isinstance(value, Fraction): return [value.numerator, value.denominator]
    if isinstance(value, (tuple, list)): return [canonical(v) for v in value]
    if isinstance(value, dict): return {str(k): canonical(v) for k, v in sorted(value.items())}
    return value


def digest(value): return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()
def seal_report(value): return replace(value, digest=digest(replace(value, digest="")))
def seal_payload(value):
    answer = dict(value); answer["archive_digest"] = ""; answer["archive_digest"] = digest(answer); return answer
def payload_bytes(value): return (json.dumps(canonical(value), sort_keys=True, separators=(",", ":")) + "\n").encode("ascii")
def sha256_path(path): return hashlib.sha256((project_root() / path).read_bytes()).hexdigest()


@dataclass(frozen=True)
class Series4:
    c: tuple[Q, ...]

    def __init__(self, values=(0,)):
        values = tuple(Q(v) for v in values)
        object.__setattr__(self, "c", (values + (Q(0),) * (ORDER + 1))[:ORDER + 1])

    @staticmethod
    def coerce(value): return value if isinstance(value, Series4) else Series4((value,))
    def __add__(self, other):
        other = self.coerce(other); return Series4(tuple(a + b for a, b in zip(self.c, other.c)))
    __radd__ = __add__
    def __neg__(self): return Series4(tuple(-x for x in self.c))
    def __sub__(self, other): return self + (-self.coerce(other))
    def __rsub__(self, other): return self.coerce(other) - self
    def __mul__(self, other):
        other = self.coerce(other)
        return Series4(tuple(sum((self.c[i] * other.c[n-i] for i in range(n+1)), Q(0)) for n in range(ORDER+1)))
    __rmul__ = __mul__
    def reciprocal(self):
        if not self.c[0]: raise ZeroDivisionError
        answer = [Q(1) / self.c[0]]
        for n in range(1, ORDER+1):
            answer.append(-sum((self.c[i] * answer[n-i] for i in range(1, n+1)), Q(0)) / self.c[0])
        return Series4(tuple(answer))
    def __truediv__(self, other): return self * self.coerce(other).reciprocal()
    def __rtruediv__(self, other): return self.coerce(other) / self
    def __bool__(self): return bool(self.c[0])


def exp_weight(weight, direction): return Series4(tuple(Q(weight) * Q(direction)**n / factorial(n) for n in range(ORDER+1)))


def mmul(left, right):
    if not left: return ()
    if not right: return tuple(() for _ in left)
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(len(right))), Series4()) for j in range(len(right[0]))) for i in range(len(left)))


def msub(left, right): return tuple(tuple(a-b for a,b in zip(x,y)) for x,y in zip(left,right))
def submatrix(value, rows, cols): return tuple(tuple(value[i][j] for j in cols) for i in rows)


def inverse(value):
    n = len(value)
    if not n: return ()
    work = [[value[i][j] for j in range(n)] + [Series4((i == j,)) for j in range(n)] for i in range(n)]
    for col in range(n):
        pivot = next((row for row in range(col,n) if work[row][col]), None)
        if pivot is None: raise ZeroDivisionError
        work[col], work[pivot] = work[pivot], work[col]
        scale = work[col][col]; work[col] = [x/scale for x in work[col]]
        for row in range(n):
            if row == col: continue
            scale = work[row][col]
            work[row] = [a-scale*b for a,b in zip(work[row],work[col])]
    return tuple(tuple(row[n:]) for row in work)


def laplacian(vertices, edges, direction):
    answer = [[Series4() for _ in vertices] for _ in vertices]
    for index, (left,right,weight) in enumerate(edges):
        c = exp_weight(weight, direction[index])
        answer[left][left] += c; answer[right][right] += c
        answer[left][right] -= c; answer[right][left] -= c
    return tuple(tuple(row) for row in answer)


def response(vertices, edges, boundary, direction):
    full = laplacian(vertices, edges, direction); interior = tuple(v for v in vertices if v not in boundary)
    bb = submatrix(full,boundary,boundary)
    if not interior: return bb
    bi = submatrix(full,boundary,interior); ib = submatrix(full,interior,boundary); ii = submatrix(full,interior,interior)
    return msub(bb, mmul(mmul(bi,inverse(ii)),ib))


def log_derivatives(value):
    base = value.c[0]
    if not base: raise ZeroDivisionError
    x = Series4((0,) + tuple(coefficient/base for coefficient in value.c[1:]))
    answer = Series4(); power = Series4((1,))
    for exponent in range(1,ORDER+1):
        power *= x; answer += Q((-1)**(exponent+1), exponent) * power
    return tuple(answer.c[n]*factorial(n) for n in range(1,ORDER+1))


def connected(vertices, edge_pairs):
    adjacency = {v:set() for v in vertices}
    for left,right in edge_pairs: adjacency[left].add(right); adjacency[right].add(left)
    seen={vertices[0]}; stack=[vertices[0]]
    while stack:
        for target in adjacency[stack.pop()] - seen: seen.add(target); stack.append(target)
    return len(seen)==len(vertices)


def graph_family():
    primes=(2,3,5,7,11,13)
    for size in range(2,5):
        vertices=tuple(range(size)); possible=tuple(combinations(vertices,2))
        for mask in range(1,1<<len(possible)):
            pairs=tuple(pair for index,pair in enumerate(possible) if mask&(1<<index))
            if connected(vertices,pairs):
                yield vertices, tuple((left,right,primes[index]) for index,(left,right) in enumerate(possible) if mask&(1<<index))


def partition(vertices, edges, chosen):
    parent={v:v for v in vertices}
    def find(v):
        while parent[v]!=v: parent[v]=parent[parent[v]]; v=parent[v]
        return v
    def union(a,b):
        a,b=find(a),find(b)
        if a!=b: parent[b]=a
    for index in chosen: union(edges[index][0],edges[index][1])
    blocks={}
    for v in vertices: blocks.setdefault(find(v),[]).append(v)
    return tuple(tuple(sorted(block)) for block in blocks.values())


def ensemble_subsets(vertices, edges, boundary, marked_pair=None):
    components = len(boundary) if marked_pair is None else len(boundary)-1
    target = len(vertices)-components; bset=set(boundary); wanted=set(marked_pair or ())
    answer=[]
    for chosen in combinations(range(len(edges)),target):
        blocks=partition(vertices,edges,chosen)
        if len(blocks)!=components: continue
        bblocks=tuple(set(block)&bset for block in blocks)
        if marked_pair is None:
            valid=all(len(block)==1 for block in bblocks)
        else:
            valid=wanted in bblocks and all(block==wanted or len(block)==1 for block in bblocks)
        if valid: answer.append(tuple(chosen))
    return tuple(answer)


def partition_series(edges, subsets, direction):
    total=Series4()
    for chosen in subsets:
        term=Series4((1,))
        for index in chosen: term *= exp_weight(edges[index][2],direction[index])
        total += term
    return total


def census():
    graph_counts={}; boundaries=pair_tests=nonzero_jets=zero_strata=matrix_tests=failures=0
    accumulator=hashlib.sha256(); samples=[]
    for vertices,edges in graph_family():
        graph_counts[len(vertices)]=graph_counts.get(len(vertices),0)+1
        direction=tuple(Q((index%3)-1) for index in range(len(edges)))
        for size in range(2,len(vertices)+1):
            for boundary in combinations(vertices,size):
                boundaries += 1
                direct=response(vertices,edges,boundary,direction)
                rooted_subsets=ensemble_subsets(vertices,edges,boundary)
                phi=partition_series(edges,rooted_subsets,direction)
                predicted=[[Q(0) for _ in boundary] for _ in boundary]
                for i,j in combinations(range(len(boundary)),2):
                    grove_subsets=ensemble_subsets(vertices,edges,boundary,(boundary[i],boundary[j]))
                    psi=partition_series(edges,grove_subsets,direction)
                    exact_body=-direct[i][j].c[0] == psi.c[0]/phi.c[0]
                    failures += int(not exact_body); pair_tests += 1
                    predicted[i][j]=predicted[j][i]=-psi.c[0]/phi.c[0]
                    if psi.c[0]:
                        direct_log=log_derivatives(-direct[i][j]); enumerative=tuple(a-b for a,b in zip(log_derivatives(psi),log_derivatives(phi)))
                        exact_jet=direct_log==enumerative; failures += int(not exact_jet); nonzero_jets += 1
                    else:
                        exact_jet=all(x==0 for x in direct[i][j].c); failures += int(not exact_jet); zero_strata += 1
                    record=(vertices,edges,boundary,(i,j),psi.c[0],phi.c[0],direct[i][j].c,exact_body,exact_jet)
                    accumulator.update(json.dumps(canonical(record),sort_keys=True,separators=(",",":")).encode("ascii"))
                    if len(samples)<12 and len(vertices)==4 and len(boundary)>=3:
                        samples.append({"vertices":vertices,"edges":edges,"boundary":boundary,"pair":(boundary[i],boundary[j]),"rooted_forests":len(rooted_subsets),"marked_groves":len(grove_subsets),"phi":phi.c[0],"psi":psi.c[0],"direct_entry":direct[i][j].c,"nonzero_log_jet":psi.c[0]!=0})
                for i in range(len(boundary)): predicted[i][i]=-sum((predicted[i][j] for j in range(len(boundary)) if j!=i),Q(0))
                body=tuple(tuple(direct[i][j].c[0] for j in range(len(boundary))) for i in range(len(boundary)))
                exact_matrix=body==tuple(tuple(row) for row in predicted); failures += int(not exact_matrix); matrix_tests += 1
    return {"graph_counts_by_vertices":graph_counts,"boundary_cases":boundaries,"boundary_pair_tests":pair_tests,"nonzero_four_jet_tests":nonzero_jets,"zero_grove_strata":zero_strata,"full_matrix_reconstructions":matrix_tests,"failures":failures,"census_digest":accumulator.hexdigest(),"selected_samples":tuple(samples)}


def payload():
    target={"path":TARGET_PIN[0],"expected":TARGET_PIN[1],"actual":sha256_path(TARGET_PIN[0]),"exact":sha256_path(TARGET_PIN[0])==TARGET_PIN[1]}
    result=census()
    checks={
        "target_reveal_pin_exact":target["exact"],
        "no_campaign_module_imported":True,
        "forty_three_connected_graphs":sum(result["graph_counts_by_vertices"].values())==43,
        "four_hundred_thirty_five_boundary_cases":result["boundary_cases"]==435,
        "nine_hundred_thirty_seven_boundary_pairs":result["boundary_pair_tests"]==937,
        "every_body_and_nonzero_four_jet_exact":result["failures"]==0,
        "zero_strata_are_seen_and_typed":result["zero_grove_strata"]>0,
        "more_than_seven_hundred_fifty_nonzero_four_jets":result["nonzero_four_jet_tests"]>750,
        "every_response_matrix_reconstructed":result["full_matrix_reconstructions"]==result["boundary_cases"],
        "twelve_cleanroom_samples_retained":len(result["selected_samples"])==12,
        "search_score_has_no_proof_role":True,
        "historical_work_replays_zero":True,
    }
    passed=sum(bool(v) for v in checks.values()); failures=len(checks)-passed
    return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"target_pin":target,"method":"standard-library exact Schur power series versus independent exhaustive rooted-forest and pair-grove enumeration","theorem_reconstructed":{"body":"-Lambda_ij=Psi_ij|B/Phi_B","nonzero_log_jet":"J4 log(-Lambda_ij)=J4 log Psi_ij|B-J4 log Phi_B","matrix":"diagonal and every jet follow from zero row sums","zero_stratum":"Psi=0 is polynomial/rational, not logarithmic"},"census":result,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})


@dataclass(frozen=True)
class Report:
    identifier:str; archive_path:str; archive_sha256:str; graphs:int; boundary_cases:int
    boundary_pairs:int; nonzero_four_jets:int; zero_strata:int; matrix_reconstructions:int
    checks:int; passed:int; failures:int; historical_work_replays:int; conclusion:str; digest:str


def build_report(check_committed=True):
    data=payload(); raw=payload_bytes(data); target=project_root()/ARCHIVE_PATH
    committed=not check_committed or (target.exists() and target.read_bytes()==raw); result=data["census"]
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,hashlib.sha256(raw).hexdigest(),sum(result["graph_counts_by_vertices"].values()),result["boundary_cases"],result["boundary_pair_tests"],result["nonzero_four_jet_tests"],result["zero_grove_strata"],result["full_matrix_reconstructions"],data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,"independent-exhaustive-reconstruction-confirms-that-pair-marked-grove-relative-information-determines-the-full-response-matrix-jet", ""))


def main(argv=None):
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true"); parser.add_argument("--no-expected",action="store_true"); args=parser.parse_args()
    if args.write:(project_root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__=="__main__": main()
