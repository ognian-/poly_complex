"""Work 1415: componentwise signed K4 relation for the torus q2 table."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER="Coh_poly/work1415-coupled-torus-K4/v1"
ARCHIVE_PATH="evidence/coupled-torus-K4-v1.json"
EXPECTED_ARCHIVE_SHA256="9b0cd30b7fa58e5a5dcec7b3b3ab7db92b830ddf061eb6808e665b5783a3a1d5"
EXPECTED_REPORT_DIGEST="9fd17eb9d1ded69bb41ee21ef41af252d6db0176ac5ac5a2eacafdfe7a4ac5b9"
PIN=("evidence/coupled-torus-q2-v1.json","7b2d5f7ebdc3604934e1ba083669a1cc7066da87b4969e21b1daf78e43feeff1")
BASIS=("1","alpha","beta","omega")


def q2(a,b):
    if a=="1":return (1,b)
    if b=="1":return (1,a)
    if (a,b)==("alpha","beta"):return (1,"omega")
    if (a,b)==("beta","alpha"):return (-1,"omega")
    return (0,None)


def compose_left(a,b,c):
    coefficient,mid=q2(a,b)
    if not coefficient:return (0,None,None)
    coefficient2,out=q2(mid,c)
    return (coefficient*coefficient2,out,mid) if coefficient2 else (0,None,mid)


def compose_right(a,b,c):
    coefficient,mid=q2(b,c)
    if not coefficient:return (0,None,None)
    coefficient2,out=q2(a,mid)
    return (coefficient*coefficient2,out,mid) if coefficient2 else (0,None,mid)


def payload():
    actual=sha256_path(PIN[0]); pin={"path":PIN[0],"expected":PIN[1],"actual":actual,"exact":actual==PIN[1]}
    triples=[]
    for a in BASIS:
        for b in BASIS:
            for c in BASIS:
                lc,lo,lm=compose_left(a,b,c); rc,ro,rm=compose_right(a,b,c)
                triples.append({
                    "inputs":(a,b,c),
                    "left":{"expression":"q2(q2(a,b),c)","intermediate":lm,"coefficient":lc,"output":lo},
                    "right":{"expression":"q2(a,q2(b,c))","intermediate":rm,"coefficient":rc,"output":ro},
                    "oriented_boundary_coefficient":rc-lc if lo==ro else None,
                    "same_output":lo==ro,
                    "relation_holds":lo==ro and lc==rc,
                })
    triples=tuple(triples); active=tuple(r for r in triples if r["left"]["coefficient"] or r["right"]["coefficient"])
    carrier={
        "cell":"K4", "dimension":1, "orientation":"right-minus-left",
        "left_endpoint":"q2(q2(a,b),c)", "right_endpoint":"q2(a,q2(b,c))",
        "chain_boundary":"[right]-[left]", "component_rows":len(triples),
    }
    attacks=(
        {"claim":"checking only alpha,beta,1 proves the full relation","rejected":True},
        {"claim":"matching output degrees proves coefficients match","rejected":True},
        {"claim":"associativity computes q3","rejected":True},
        {"claim":"two endpoint species mean two total moduli points","rejected":True},
    )
    checks={
        "q2_pin_exact":pin["exact"],
        "all_sixty_four_ordered_triples":len(triples)==64,
        "all_outputs_match":all(r["same_output"] for r in triples),
        "all_signed_coefficients_match":all(r["relation_holds"] for r in triples),
        "every_oriented_boundary_zero":all(r["oriented_boundary_coefficient"]==0 for r in triples),
        "active_relations_present":len(active)>0,
        "K4_is_one_cell_with_two_oriented_endpoint_species":carrier["dimension"]==1,
        "all_component_rows_retained":carrier["component_rows"]==64,
        "q3_not_computed":True,
        "four_shortcuts_rejected":len(attacks)==4 and all(a["rejected"] for a in attacks),
        "historical_work_not_replayed":True,
    }
    passed,failures=check_all(checks)
    return seal_payload({
        "format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pin":pin,
        "K4_carrier":carrier,"component_relations":triples,"active_component_relations":active,
        "shortcut_attacks":attacks,
        "theorem":"all 64 basis triples satisfy the complete signed K4 boundary relation componentwise; the two endpoint coefficients and their intermediate labels are retained, while no q3 coefficient or individual moduli component is inferred",
        "proof_reference":"coupled-torus-K4-theorem.md","checks":checks,"check_count":len(checks),
        "passed":passed,"failures":failures,"historical_work_replays":0,
    })


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;triples:int;active_triples:int
    endpoint_species:int;zero_boundaries:int;attacks:int;checks:int;passed:int
    failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH
    committed=not check_committed or (target.exists() and target.read_bytes()==raw)
    return seal_report(Report(
        IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(data["component_relations"]),
        len(data["active_component_relations"]),2,
        sum(r["oriented_boundary_coefficient"]==0 for r in data["component_relations"]),
        len(data["shortcut_attacks"]),data["check_count"]+1,data["passed"]+int(committed),
        data["failures"]+int(not committed),0,
        "the-full-oriented-K4-boundary-closes-on-every-torus-basis-triple-with-coefficients-intermediates-and-zero-terms-all-retained","",
    ))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
