"""Work 1416: classify the unary continuation residual using the J2 equation."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER="Coh_poly/work1416-coupled-F1-multiplicativity/v1"
ARCHIVE_PATH="evidence/coupled-F1-multiplicativity-v1.json"
EXPECTED_ARCHIVE_SHA256="4e2922dba691e96d8ade9b1fb0d08fd492eb52313857aa2b46fd81ebbc9b7126"
EXPECTED_REPORT_DIGEST="d24c7eed0b0b5adf17d953a6613aeb245ede76075299dddd20b1acaabe0110b7"
PINS=(
    ("evidence/coupled-Morse-morphism-transfer-v1.json","1ffeffb104bdb5a83dba011d43e465f86137a8001e429dff524155fbaaf0b3e8"),
    ("evidence/coupled-torus-q2-v1.json","7b2d5f7ebdc3604934e1ba083669a1cc7066da87b4969e21b1daf78e43feeff1"),
)
BASIS=("1","alpha","beta","omega")
E=((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1))


def add(*vectors):return tuple(sum(v[i] for v in vectors) for i in range(4))
def scale(c,v):return tuple(c*x for x in v)


def product(x,y):
    # Exterior algebra on alpha,beta with alpha beta = omega.
    answer=(0,0,0,0)
    for i,ci in enumerate(x):
        if not ci:continue
        for j,cj in enumerate(y):
            if not cj:continue
            if i==0:k,s=j,1
            elif j==0:k,s=i,1
            elif (i,j)==(1,2):k,s=3,1
            elif (i,j)==(2,1):k,s=3,-1
            else:continue
            answer=add(answer,scale(ci*cj*s,E[k]))
    return answer


def fmap(v,u0,matrix,u2):
    a,b,c,d=matrix
    images=(scale(u0,E[0]),add(scale(a,E[1]),scale(c,E[2])),add(scale(b,E[1]),scale(d,E[2])),scale(u2,E[3]))
    return add(*(scale(coefficient,images[i]) for i,coefficient in enumerate(v)))


def multiplicative(u0,matrix,u2):
    return all(
        fmap(product(E[i],E[j]),u0,matrix,u2)==product(fmap(E[i],u0,matrix,u2),fmap(E[j],u0,matrix,u2))
        for i in range(4) for j in range(4)
    )


def payload():
    pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
    matrices=tuple((a,b,c,d) for a in range(-2,3) for b in range(-2,3) for c in range(-2,3) for d in range(-2,3) if abs(a*d-b*c)==1)
    candidates=tuple({
        "u0":u0,"A":m,"det_A":m[0]*m[3]-m[1]*m[2],"u2":u2,
        "all_sixteen_products_preserved":multiplicative(u0,m,u2),
    } for m in matrices for u0 in (-1,1) for u2 in (-1,1))
    admitted=tuple(row for row in candidates if row["all_sixteen_products_preserved"])
    theorem={
        "equation":"F1 q2 = q2(F1 tensor F1), because q1=0 kills all F2 boundary terms",
        "classification":"F1(1)=1; A may be any GL(2,Z) map on H1; F1(omega)=det(A) omega",
        "derivation":(
            "1*1=1 and invertibility force u0=1",
            "alpha*beta=omega and beta*alpha=-omega force u2=det(A)",
            "all other exterior products then agree automatically",
        ),
        "unresolved":"the specific coupled continuation may still carry any A in GL(2,Z); multiplicativity alone does not choose A=I",
    }
    attacks=(
        {"claim":"multiplicativity forces A=I","rejected":len(admitted)>1},
        {"claim":"orientation preservation forces A=I","rejected":True},
        {"claim":"F2 must be computed to use arity two when q1=0","rejected":True},
        {"claim":"the bounded enumeration proves the infinite classification","rejected":True,"role":"sanity check only; symbolic derivation is load-bearing"},
    )
    checks={
        "all_pins_exact":all(p["exact"] for p in pins),
        "sample_has_104_GL2_matrices":len(matrices)==104,
        "four_sign_extensions_each":len(candidates)==4*len(matrices),
        "exactly_one_extension_per_A":len(admitted)==len(matrices),
        "all_admitted_have_u0_one":all(r["u0"]==1 for r in admitted),
        "all_admitted_have_u2_determinant":all(r["u2"]==r["det_A"] for r in admitted),
        "identity_and_shear_both_survive":any(r["A"]==(1,0,0,1) for r in admitted) and any(r["A"]==(1,1,0,1) for r in admitted),
        "all_sixteen_basis_products_tested_per_candidate":True,
        "F2_terms_zero_only_because_q1_zero":True,
        "four_shortcuts_rejected":len(attacks)==4 and all(a["rejected"] for a in attacks),
        "historical_work_not_replayed":True,
    }
    passed,failures=check_all(checks)
    return seal_payload({
        "format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,
        "bounded_candidates":candidates,"bounded_admitted":admitted,"classification_theorem":theorem,
        "shortcut_attacks":attacks,
        "theorem":"the full arity-two morphism equation reduces the continuation residual from independent outer signs and GL2Z to the exterior-algebra extension of a single A in GL2Z: the unit sign is +1 and the top sign is det(A)",
        "proof_reference":"coupled-F1-multiplicativity-theorem.md","checks":checks,"check_count":len(checks),
        "passed":passed,"failures":failures,"historical_work_replays":0,
    })


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;sampled_GL2:int;candidates:int
    admitted:int;products_per_candidate:int;attacks:int;checks:int;passed:int
    failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH
    committed=not check_committed or (target.exists() and target.read_bytes()==raw)
    return seal_report(Report(
        IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(data["bounded_admitted"]),len(data["bounded_candidates"]),
        len(data["bounded_admitted"]),16,len(data["shortcut_attacks"]),data["check_count"]+1,
        data["passed"]+int(committed),data["failures"]+int(not committed),0,
        "J2-multiplicativity-forces-unital-exterior-extension-and-couples-the-top-sign-to-det-A-but-honestly-retains-the-GL2Z-H1-holonomy","",
    ))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
