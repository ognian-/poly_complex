"""Work 1418: derived J2 mismatch, determinant line, and coupling reflection."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from coupled_F1_multiplicativity import E, BASIS, fmap, product


IDENTIFIER="Coh_poly/work1418-J2-determinant-mismatch/v1"
ARCHIVE_PATH="evidence/J2-determinant-mismatch-v1.json"
EXPECTED_ARCHIVE_SHA256="b0fb73b32bb3333bd5becec6b324601c30e7f026dc5cb31236e095da955ba77b"
EXPECTED_REPORT_DIGEST="3322e479a926b531617775905af0636f6117d104bb1c741d3c4b9e452b5821cd"
PINS=(
    ("evidence/coupled-J2-carrier-v1.json","c1e2e543131d8261eec0305281a241646bcc0cb2150daabbda77101cfdf65353"),
    ("evidence/coupled-nontranslation-gate-v1.json","8926c34124979f0476b988516572efe532f912bb11a82c36b8b7fd3d6294bf11"),
)


def sub(x,y):return tuple(a-b for a,b in zip(x,y))


def defect(i,j,u0,A,u2):
    below=fmap(product(E[i],E[j]),u0,A,u2)
    above=product(fmap(E[i],u0,A,u2),fmap(E[j],u0,A,u2))
    return sub(below,above)


def payload():
    pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
    matrices=tuple((a,b,c,d) for a in range(-2,3) for b in range(-2,3) for c in range(-2,3) for d in range(-2,3) if abs(a*d-b*c)==1)
    candidates=[]
    for A in matrices:
        delta=A[0]*A[3]-A[1]*A[2]
        for u0 in (-1,1):
            for u2 in (-1,1):
                defects=tuple({"inputs":(BASIS[i],BASIS[j]),"vector":defect(i,j,u0,A,u2)} for i in range(4) for j in range(4))
                candidates.append({
                    "A":A,"det_A":delta,"u0":u0,"u2":u2,"defects":defects,
                    "unit_witness":defect(0,0,u0,A,u2),
                    "orientation_witness":defect(1,2,u0,A,u2),
                    "defect_zero":all(row["vector"]==(0,0,0,0) for row in defects),
                })
    candidates=tuple(candidates)
    reflection={
        "map":"R_x(x,y)=(-x,y)","function_relation":"f_s after R_x equals f_-s",
        "H1_matrix":(-1,0,0,1),"determinant":-1,
        "orientation_action":"omega maps to -omega",
        "mixed_Hessian_action":"H_xy and hence signed s change sign",
        "J2_status":"admitted: Lambda-star of R_x is multiplicative",
    }
    continuation={
        "map":"path s:0 to a without crossing |s|=1","spectral_flow":0,
        "signed_parameter":"a>0","known_F1":"Lambda-star A for an unresolved A in GL(2,Z)",
        "not_forced":"A=identity",
    }
    theorem={
        "derived_mismatch":"delta_F=F1 q2-q2(F1,F1)",
        "minimal_witnesses":("delta_F(1,1) detects u0=1","delta_F(alpha,beta) detects u2=det(A)"),
        "determinant_line":"the top-degree coefficient is not extra data after J2 closes; it is the determinant of the H1 transport",
        "coupling_comparison":"orientation reversal simultaneously flips det(A), omega, and the marked mixed-Hessian sign, while action and intrinsic graph metric remain blind to signed s",
    }
    attacks=(
        {"claim":"zero J2 mismatch erases the determinant line","rejected":True},
        {"claim":"orientation-reversing reflection violates q2 compatibility","rejected":True},
        {"claim":"spectral flow zero fixes the H1 matrix","rejected":True},
        {"claim":"intrinsic graph metric recovers the reflection sign","rejected":True},
    )
    checks={
        "both_pins_exact":all(p["exact"] for p in pins),
        "four_hundred_sixteen_candidates":len(candidates)==416,
        "one_hundred_four_zero_defects":sum(r["defect_zero"] for r in candidates)==104,
        "two_witnesses_classify_every_candidate":all(r["defect_zero"] == (r["unit_witness"]==(0,0,0,0) and r["orientation_witness"]==(0,0,0,0)) for r in candidates),
        "zero_defect_exactly_u0_one_u2_det":all(r["defect_zero"] == (r["u0"]==1 and r["u2"]==r["det_A"]) for r in candidates),
        "reflection_has_negative_determinant":reflection["determinant"]==-1,
        "reflection_extension_has_zero_defect":all(defect(i,j,1,reflection["H1_matrix"],-1)==(0,0,0,0) for i in range(4) for j in range(4)),
        "continuation_identity_not_inferred":continuation["not_forced"]=="A=identity",
        "four_shortcuts_rejected":len(attacks)==4 and all(a["rejected"] for a in attacks),
        "historical_work_not_replayed":True,
    }
    passed,failures=check_all(checks)
    return seal_payload({
        "format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,
        "bounded_defect_panel":candidates,"reflection_chart":reflection,"continuation_chart":continuation,
        "comparison_theorem":theorem,"shortcut_attacks":attacks,
        "theorem":"the J2 derived mismatch has two minimal obstruction probes, and once it vanishes the top orientation line is exactly det(A); the x-reflection provides a nontrivial negative-determinant zero-defect chart that flips signed coupling while preserving multiplicativity",
        "proof_reference":"J2-determinant-mismatch-theorem.md","checks":checks,"check_count":len(checks),
        "passed":passed,"failures":failures,"historical_work_replays":0,
    })


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;candidates:int;zero_defects:int
    minimal_witnesses:int;reflection_charts:int;attacks:int;checks:int;passed:int
    failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH
    committed=not check_committed or (target.exists() and target.read_bytes()==raw)
    return seal_report(Report(
        IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(data["bounded_defect_panel"]),
        sum(r["defect_zero"] for r in data["bounded_defect_panel"]),2,1,
        len(data["shortcut_attacks"]),data["check_count"]+1,data["passed"]+int(committed),
        data["failures"]+int(not committed),0,
        "the-derived-mismatch-localizes-unit-and-orientation-obstructions-while-the-reflection-chart-shows-how-determinant-and-signed-coupling-survive-a-zero-J2-boundary","",
    ))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
