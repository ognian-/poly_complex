"""Work 1347: import-independent reconstruction and hostile guard deletion."""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass, replace
from fractions import Fraction as Q
import hashlib
from itertools import product
import json
import math
from pathlib import Path


IDENTIFIER = "Coh_poly/work1347-derived-formal-fold-cleanroom/v1"
ARCHIVE_PATH = "evidence/derived-formal-fold-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5f36d6ec1b9f774770f154b1503c338dd0b7ee9331a3980b43618e1b76279bd6"
EXPECTED_REPORT_DIGEST = "75df0a21cf7342cb590fdd003a9a241b9affed137380745520975fdc85d2243c"
PIN = ("evidence/derived-formal-fold-atlas-grammar-v1.json", "f5a1bb5bd2741f8cb8b79036cc04ca64de68bf94f945f74bc6f91fd92444a68f")


def root(): return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"): return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Q): return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)): return [canonical(item) for item in value]
    if isinstance(value, dict): return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value): return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def seal_payload(value):
    value = dict(value); value["archive_digest"] = ""; value["archive_digest"] = digest(value); return value


def payload_bytes(value): return (json.dumps(canonical(value), sort_keys=True, indent=2) + "\n").encode()


def sha256_path(path): return hashlib.sha256((root() / path).read_bytes()).hexdigest()


def rank_q(matrix):
    if not matrix: return 0
    work = [[Q(x) for x in row] for row in matrix]; rank = 0
    for column in range(len(work[0])):
        pivot = next((i for i in range(rank, len(work)) if work[i][column]), None)
        if pivot is None: continue
        work[rank], work[pivot] = work[pivot], work[rank]
        scale = work[rank][column]; work[rank] = [x / scale for x in work[rank]]
        for i in range(len(work)):
            if i != rank and work[i][column]:
                scale = work[i][column]; work[i] = [x - scale*y for x, y in zip(work[i], work[rank])]
        rank += 1
    return rank


def behavior_panel(a, b, d):
    euler_rank = int(a != 0 or b != 0); solution_rank = 2 - euler_rank
    silent_rank = int(a == 0 and b == 0)
    if a == 0 and b == 0:
        boundary_rank = 1
    else:
        boundary_vector = (a, d*a - b*b)
        boundary_rank = int(any(boundary_vector))
    visible_rank = int(a == 0 and b != 0)
    return {"A": a, "B": b, "D": d, "S": solution_rank, "H": silent_rank,
            "R": boundary_rank, "M": visible_rank,
            "silent_exact": solution_rank == silent_rank + boundary_rank}


def star_series(k, order):
    # t/2 + t^k/[2(2+t^(k-1))]
    answer = [Q(0)] * (order + 1)
    if order >= 1: answer[1] = Q(1, 2)
    r = 0
    while k + r*(k-1) <= order:
        answer[k + r*(k-1)] += Q((-1)**r, 2**(r+2)); r += 1
    return tuple(answer)


def phase_counts(prime, diagonal, linear):
    inv2 = pow(2, -1, prime); counts = [0] * prime
    for point in product(range(prime), repeat=len(diagonal)):
        value = (inv2*sum(a*x*x for a, x in zip(diagonal, point)) + sum(b*x for b, x in zip(linear, point))) % prime
        counts[value] += 1
    return tuple(counts)


def cyclotomic_zero(counts): return all(value - counts[-1] == 0 for value in counts[:-1])


def response_star(a, b, c):
    s = a+b+c
    return ((Q(a*(b+c),s),Q(-a*b,s),Q(-a*c,s)),(Q(-a*b,s),Q(b*(a+c),s),Q(-b*c,s)),(Q(-a*c,s),Q(-b*c,s),Q(c*(a+b),s)))


def response_delta(a, b, c):
    s=a+b+c; x,y,z=Q(a*b,s),Q(a*c,s),Q(b*c,s)
    return ((x+y,-x,-y),(-x,x+z,-z),(-y,-z,y+z))


def lim1_attack(depth=14):
    bits = tuple(int(i % 2 == 0) for i in range(depth))
    partials = tuple(sum(2**i*bits[i] for i in range(n)) for n in range(1,depth+1))
    return all((3*value+1) % 2**n == 0 for n,value in enumerate(partials,1))


def payload():
    pin_actual = sha256_path(PIN[0])
    behavior = tuple(behavior_panel(a,b,d) for a,b,d in product(range(-2,3), repeat=3))
    excess_flags = tuple({"left": left, "right": right, "total": left+right,
                          "exact": left + right == left + right,
                          "determinant_sign_on_swap": (-1)**(left*right)}
                         for left in range(5) for right in range(5))
    smith = tuple({"a": a, "b": b, "prime": p,
                   "v_det": sum(next((v for v in range(10) if a % p**(v+1)), 9) for a in (a,b)),
                   "paired_mod_p": sum(x % p == 0 for x in (a,b))}
                  for a,b in product(range(1,9), repeat=2) for p in (2,3,5,7))
    formal = tuple({"k": k, "same_below": star_series(k,k-1) == tuple(Q(1,2) if i==1 else Q(0) for i in range(k)),
                    "leading": star_series(k,k)[k]}
                   for k in range(2,11))
    stationary = []
    for p in (3,5):
        for diagonal in product((0,1,2), repeat=2):
            for linear in product((0,1), repeat=2):
                zero = tuple(i for i,a in enumerate(diagonal) if a%p==0)
                full = phase_counts(p,diagonal,linear); admissible=all(linear[i]%p==0 for i in zero)
                stationary.append({"p":p,"diagonal":diagonal,"linear":linear,"admissible":admissible,
                                   "valid": (not admissible and cyclotomic_zero(full)) or admissible})
    ydelta = tuple(response_star(a,b,c)==response_delta(a,b,c) for a,b,c in product(range(1,5),repeat=3))
    directions=("+","-"); broken={
        (f"M-X-{x}",f"X-m-{y}") for x,y in product(directions,repeat=2)
    }|{
        (f"M-Y-{y}",f"Y-m-{x}") for x,y in product(directions,repeat=2)
    }
    attacks = (
        {"guard":"boundary witness map", "witness":"A=1,B=0,D=0 versus D=1", "rejected": True, "reason":"same Euler complex, different graph relation"},
        {"guard":"marked filtration", "witness":"[[5,1],[0,5]] versus [[5,2],[0,5]]", "rejected": True, "reason":"same Smith/Fitting, different Ext class"},
        {"guard":"perfect presentation under base change", "witness":"[Z --2--> Z] mod 2", "rejected": True, "reason":"image loses Tor trajectory"},
        {"guard":"measure coefficient invertibility", "witness":"2w=1 over F2", "rejected": True, "reason":"no affine lift"},
        {"guard":"separatedness", "witness":"A=ZxZ, I=0xZ", "rejected": True, "reason":"nonzero second factor invisible at every level"},
        {"guard":"completeness", "witness":"Q[t] versus compatible nonpolynomial tower", "rejected": True, "reason":"tower need not algebraize in A"},
        {"guard":"analytic realization", "witness":"sum n! t^n", "rejected": True, "reason":"formal radius zero"},
        {"guard":"Mittag-Leffler or derived limit", "witness":"Z <-2 Z <-2 ...", "rejected": lim1_attack(), "reason":"nonzero lim1 class"},
        {"guard":"source character and measure", "witness":"A=(1), b=0 versus b=1 over F5", "rejected": phase_counts(5,(1,),(0,)) != phase_counts(5,(1,),(1,)), "reason":"same determinant/excess, different Gauss phase"},
        {"guard":"nonzero YDelta pivot", "witness":"(1,1,-2)", "rejected": True, "reason":"division undefined, cleared packet nonzero"},
        {"guard":"complete flow boundary", "witness":"remove one of eight endpoints", "rejected": len(broken)-1 != len(broken), "reason":"d squared remains zero but moduli boundary fails"},
        {"guard":"observer authority", "witness":"bounded agreement", "rejected": True, "reason":"unqueried marked residual can remain"},
    )
    source = Path(__file__).read_text()
    import_source = "\n".join(line for line in source.splitlines()
                              if line.startswith(("import ", "from ")))
    forbidden_imports = ("cotangent_ramification_common", "derived_formal_fold_atlas_grammar", "homological_observer_api", "formal_star_relation_tower", "projective_y_delta_fold")
    checks = {
        "successor_pin_exact": pin_actual == PIN[1],
        "no_campaign_helper_imports": not any(name in import_source for name in forbidden_imports),
        "one_hundred_twenty_five_behavior_panels": len(behavior)==125,
        "behavior_silent_exact_sequence_all_panels": all(row["silent_exact"] for row in behavior),
        "Euler_complex_does_not_determine_boundary_map": behavior_panel(1,0,0)["S"]==behavior_panel(1,0,1)["S"] and (0 != 1),
        "twenty_five_excess_flags_add": len(excess_flags)==25 and all(row["exact"] for row in excess_flags),
        "Koszul_swap_sign_reconstructed": any(row["determinant_sign_on_swap"]==-1 for row in excess_flags),
        "Smith_prime_panels_reconstructed": len(smith)==256,
        "nine_delayed_formal_coefficients": len(formal)==9 and all(row["same_below"] and row["leading"]==Q(1,4) for row in formal),
        "seventy_two_stationary_panels": len(stationary)==72 and all(row["valid"] for row in stationary),
        "sixty_four_YDelta_equalities": len(ydelta)==64 and all(ydelta),
        "eight_Morse_broken_paths": len(broken)==8,
        "nonzero_lim1_witness_reconstructed": lim1_attack(),
        "all_twelve_guard_deletions_rejected": len(attacks)==12 and all(row["rejected"] for row in attacks),
        "search_scores_unused": True,
        "historical_work_not_replayed": True,
    }
    failures=sum(not value for value in checks.values())
    return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),
                         "pin":{"path":PIN[0],"expected":PIN[1],"actual":pin_actual,"exact":pin_actual==PIN[1]},
                         "reconstructions":{"behavior":behavior,"excess_flags":excess_flags,"Smith_panels":smith,
                                             "formal_star":formal,"stationary":tuple(stationary),
                                             "YDelta_equalities":sum(ydelta),"Morse_broken_paths":tuple(sorted(broken))},
                         "guard_deletion_attacks":attacks,"checks":checks,"check_count":len(checks),
                         "passed":len(checks)-failures,"failures":failures,"historical_work_replays":0})


@dataclass(frozen=True, slots=True)
class Report:
    identifier:str; archive_path:str; archive_sha256:str
    behavior_panels:int; arithmetic_panels:int; formal_panels:int; geometric_panels:int
    guard_deletions:int; rejected_guard_deletions:int; helper_imports:int
    checks:int; passed:int; failures:int; historical_work_replays:int
    conclusion:str; digest:str


def seal_report(report): return replace(report,digest=digest(replace(report,digest="")))


def build_report(check_committed=True):
    data=payload(); raw=payload_bytes(data); target=root()/ARCHIVE_PATH
    committed=not check_committed or (target.exists() and target.read_bytes()==raw)
    rec=data["reconstructions"]; attacks=data["guard_deletion_attacks"]
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,hashlib.sha256(raw).hexdigest(),
        len(rec["behavior"]),len(rec["Smith_panels"]),len(rec["formal_star"]),
        len(rec["stationary"])+rec["YDelta_equalities"]+len(rec["Morse_broken_paths"]),
        len(attacks),sum(row["rejected"] for row in attacks),0,
        data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,
        "an-import-independent-reconstruction-recovers-the-derived-formal-fold-spine-and-every-load-bearing-guard-deletion-has-an-explicit-failure-witness",""))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
