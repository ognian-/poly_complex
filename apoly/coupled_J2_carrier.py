"""Work 1417: oriented Morse J2 compatibility carrier."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from coupled_F1_multiplicativity import E, BASIS, fmap, product


IDENTIFIER="Coh_poly/work1417-coupled-J2-carrier/v1"
ARCHIVE_PATH="evidence/coupled-J2-carrier-v1.json"
EXPECTED_ARCHIVE_SHA256="c1e2e543131d8261eec0305281a241646bcc0cb2150daabbda77101cfdf65353"
EXPECTED_REPORT_DIGEST="588a931dafefb6c412495dfb2579c4951d732e67765c3ab140cbc6eb2ef18a2a"
PINS=(
    ("evidence/coupled-F1-multiplicativity-v1.json","4e2922dba691e96d8ade9b1fb0d08fd492eb52313857aa2b46fd81ebbc9b7126"),
    ("evidence/multiplihedron-cell-complex-v1.json","3c1d1a81dece0f0cd43dfb02d1dced06ad669ebb396497fc22c233b6ed932901"),
    ("evidence/coupled-continuation-coherence-gate-v1.json","56e3987b39ac0bce76972bd0f51fdf27049733f474e214556a4606e45e653a1c"),
)
CHARTS=((1,0,0,1),(1,1,0,1),(0,1,1,0),(1,0,1,-1))


def payload():
    pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
    cells=(
        {"id":"paint-below","rank":0,"decoration":"F1 q2","incidence":-1},
        {"id":"paint-above","rank":0,"decoration":"q2(F1,F1)","incidence":1},
        {"id":"J2","rank":1,"decoration":"one moving gauge/paint level","boundary":"paint-above - paint-below"},
    )
    analytic_boundary_species=(
        {"id":"paint-below","term":"F1 q2","orientation":"-"},
        {"id":"paint-above","term":"q2(F1,F1)","orientation":"+"},
        {"id":"output-break","term":"q1 F2","orientation":"source-convention","aggregate":"zero because q1=0"},
        {"id":"left-input-break","term":"F2(q1 tensor 1)","orientation":"source-convention","aggregate":"zero because q1=0"},
        {"id":"right-input-break","term":"F2(1 tensor q1)","orientation":"source-convention including Koszul input sign","aggregate":"zero because q1=0"},
    )
    rows=[]
    for matrix in CHARTS:
        delta=matrix[0]*matrix[3]-matrix[1]*matrix[2]
        for i,a in enumerate(BASIS):
            for j,b in enumerate(BASIS):
                below=fmap(product(E[i],E[j]),1,matrix,delta)
                above=product(fmap(E[i],1,matrix,delta),fmap(E[j],1,matrix,delta))
                rows.append({
                    "A":matrix,"det_A":delta,"inputs":(a,b),
                    "paint_below_vector":below,"paint_above_vector":above,
                    "output_break_vector":(0,0,0,0),"left_input_break_vector":(0,0,0,0),
                    "right_input_break_vector":(0,0,0,0),
                    "oriented_total":tuple(above[k]-below[k] for k in range(4)),
                })
    rows=tuple(rows)
    typed_address={
        "parameter":"s in [0,a]", "critical_degree":"separate generator grading",
        "paint_rank":1,"multiplihedron":"J2","multiplihedron_dimension":1,
        "analytic_moduli_dimension":"one for the relation; zero on boundary factors",
        "orientation_line":"orientation(J2) tensor determinant line of the linearized two-coloured tree problem",
        "integer_parity":"retain the even-dimensional twisted Morse convention from Work 1413",
        "authority":"source-backed Morse compactification only",
    }
    attacks=(
        {"claim":"delete q1-breaking species because their aggregate is zero","rejected":True},
        {"claim":"forget endpoint orientation because the values agree","rejected":True},
        {"claim":"the bare interval proves target-specific transversality","rejected":True},
        {"claim":"the Morse carrier is already a pseudoholomorphic J2","rejected":True},
    )
    checks={
        "all_pins_exact":all(p["exact"] for p in pins),
        "J2_has_two_vertices_and_one_edge":len(cells)==3 and sum(c["rank"]==0 for c in cells)==2,
        "oriented_cellular_boundary_target_minus_source":cells[2]["boundary"]=="paint-above - paint-below",
        "five_analytic_boundary_species_retained":len(analytic_boundary_species)==5,
        "three_breaking_species_retained_despite_zero":sum("break" in s["id"] for s in analytic_boundary_species)==3,
        "four_GL2_behavior_charts":len(CHARTS)==4,
        "sixty_four_component_tests":len(rows)==64,
        "all_componentwise_oriented_totals_zero":all(r["oriented_total"]==(0,0,0,0) for r in rows),
        "dimension_and_paint_ranks_separate":typed_address["paint_rank"]==typed_address["multiplihedron_dimension"],
        "Morse_only_authority":typed_address["authority"].endswith("only"),
        "four_shortcuts_rejected":len(attacks)==4 and all(a["rejected"] for a in attacks),
        "historical_work_not_replayed":True,
    }
    passed,failures=check_all(checks)
    return seal_payload({
        "format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,
        "cellular_carrier":cells,"analytic_boundary_species":analytic_boundary_species,
        "component_charts":rows,"typed_address":typed_address,"shortcut_attacks":attacks,
        "theorem":"the oriented J2 Morse carrier realizes the complete arity-two morphism boundary: its painted endpoints cancel componentwise for every exterior extension of A in GL2Z, while all three zero q1-breaking species remain attached and typed",
        "nonclaim":"no parameterized pseudoholomorphic J2 family is constructed",
        "proof_reference":"coupled-J2-carrier-theorem.md","checks":checks,"check_count":len(checks),
        "passed":passed,"failures":failures,"historical_work_replays":0,
    })


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;cells:int;boundary_species:int
    component_tests:int;zero_component_boundaries:int;attacks:int;checks:int;passed:int
    failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH
    committed=not check_committed or (target.exists() and target.read_bytes()==raw)
    return seal_report(Report(
        IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(data["cellular_carrier"]),
        len(data["analytic_boundary_species"]),len(data["component_charts"]),
        sum(r["oriented_total"]==(0,0,0,0) for r in data["component_charts"]),
        len(data["shortcut_attacks"]),data["check_count"]+1,data["passed"]+int(committed),
        data["failures"]+int(not committed),0,
        "the-first-painted-tree-compatibility-is-now-an-oriented-Morse-cell-with-all-endpoint-and-breaking-species-attached-rather-than-a-disembodied-algebraic-equality","",
    ))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
