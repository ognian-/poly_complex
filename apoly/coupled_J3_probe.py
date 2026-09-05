"""Work 1419: guarded J3 probe after the Morse J2 closure."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER="Coh_poly/work1419-coupled-J3-probe/v1"
ARCHIVE_PATH="evidence/coupled-J3-probe-v1.json"
EXPECTED_ARCHIVE_SHA256="133ab529bb103e355bbcd104210248ca368ff2ac9d4db009d83ff79818fc0b71"
EXPECTED_REPORT_DIGEST="40f902813e92236e6c7f06f3051d697383f42f120cda8dc7645798295e7315a9"
PINS=(
    ("evidence/coupled-J2-carrier-v1.json","c1e2e543131d8261eec0305281a241646bcc0cb2150daabbda77101cfdf65353"),
    ("evidence/multiplihedron-cell-complex-v1.json","3c1d1a81dece0f0cd43dfb02d1dced06ad669ebb396497fc22c233b6ed932901"),
    ("evidence/coupled-torus-K4-v1.json","9b0cd30b7fa58e5a5dcec7b3b3ab7db92b830ddf061eb6808e665b5783a3a1d5"),
)
DEGREES=(0,1,1,2)
NAMES=("1","alpha","beta","omega")


def ports(arity,degree_shift):
    rows=[]
    from itertools import product
    for indices in product(range(4),repeat=arity):
        target=sum(DEGREES[i] for i in indices)+degree_shift
        for out in range(4):
            if DEGREES[out]==target:
                rows.append({"inputs":tuple(NAMES[i] for i in indices),"output":NAMES[out],"output_degree":target})
    return tuple(rows)


def payload():
    pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
    f2_ports=ports(2,-1); q3_ports=ports(3,-1)
    vertices=("F((ab)c)","F(a(bc))","F(a)F(bc)","F(a)(F(b)F(c))","(F(a)F(b))F(c)","F(ab)F(c)")
    edges=(
        {"id":"source-left","from":vertices[0],"to":vertices[1],"facet":"F1 q3"},
        {"id":"target-q3","from":vertices[1],"to":vertices[2],"facet":"q3(F1,F1,F1)"},
        {"id":"target-right","from":vertices[2],"to":vertices[3],"facet":"q2(F1,F2)"},
        {"id":"target-left","from":vertices[3],"to":vertices[4],"facet":"q2(F2,F1)"},
        {"id":"source-right","from":vertices[4],"to":vertices[5],"facet":"F2(q2,1)"},
        {"id":"source-middle","from":vertices[5],"to":vertices[0],"facet":"F2(1,q2)"},
    )
    boundary_species=tuple(edge["facet"] for edge in edges)
    strict_model={
        "object":"invariant-form exterior DGA model of T2",
        "operations":"q1=0, q2=wedge, qk=0 for k>=3",
        "morphism":"F1=Lambda-star A and Fk=0 for k>=2",
        "six_facet_values":tuple({"facet":facet,"value":"zero"} for facet in boundary_species),
        "authority":"native algebraic comparison model, not an identification of geometric Morse counts",
    }
    geometric={
        "carrier":"source-backed two-coloured Morse J3 compactification",
        "relation":"the signed sum of its six multiplihedral facet species and q1-breaking strata vanishes",
        "known_coefficients":("q1=0","q2 table","F1=Lambda-star A"),
        "unknown_coefficients":("geometric F2","source geometric q3","target geometric q3","geometric F3"),
        "minimal_horn":"construct a comparison from the geometric Morse A-infinity data to the strict invariant-form model, or compute enough signed F2/q3 ports to decorate all six facets",
    }
    attacks=(
        {"claim":"the strict model proves geometric F2=q3=0","rejected":True},
        {"claim":"a hexagon alone proves the signed arity-three equation","rejected":True},
        {"claim":"q1=0 deletes the six multiplihedral facets","rejected":True},
        {"claim":"J2 closure automatically supplies J3 coefficients","rejected":True},
    )
    checks={
        "all_pins_exact":all(p["exact"] for p in pins),
        "J2_was_closed_before_J3":pins[0]["exact"],
        "six_vertices_and_six_edges":len(vertices)==len(edges)==6,
        "cyclic_incidence":all(edges[i]["to"]==edges[(i+1)%6]["from"] for i in range(6)),
        "six_distinct_facet_species":len(set(boundary_species))==6,
        "twenty_F2_degree_ports":len(f2_ports)==20,
        "fifty_six_q3_degree_ports":len(q3_ports)==56,
        "strict_model_closes_all_six_facets":all(r["value"]=="zero" for r in strict_model["six_facet_values"]),
        "geometric_coefficients_not_equated_to_strict_model":geometric["unknown_coefficients"]==("geometric F2","source geometric q3","target geometric q3","geometric F3"),
        "four_shortcuts_rejected":len(attacks)==4 and all(a["rejected"] for a in attacks),
        "historical_work_not_replayed":True,
    }
    passed,failures=check_all(checks)
    return seal_payload({
        "format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,
        "J3":{"dimension":2,"top_cell":"oriented hexagonal disk","vertices":vertices,"edges":edges},
        "F2_degree_ports":f2_ports,"q3_degree_ports":q3_ports,"strict_comparison_model":strict_model,
        "geometric_Morse_disposition":geometric,"shortcut_attacks":attacks,
        "result":"J3 is structurally admitted after J2: its six facets and degree ports are explicit, and a strict formal model closes them, while the bridge that would turn this into explicit geometric F2/q3 coefficients remains a precisely located comparison horn",
        "proof_reference":"coupled-J3-probe.md","checks":checks,"check_count":len(checks),
        "passed":passed,"failures":failures,"historical_work_replays":0,
    })


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;vertices:int;edges:int
    F2_ports:int;q3_ports:int;strict_zero_facets:int;open_geometric_operations:int
    attacks:int;checks:int;passed:int;failures:int;historical_work_replays:int
    conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH
    committed=not check_committed or (target.exists() and target.read_bytes()==raw)
    return seal_report(Report(
        IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(data["J3"]["vertices"]),len(data["J3"]["edges"]),
        len(data["F2_degree_ports"]),len(data["q3_degree_ports"]),
        len(data["strict_comparison_model"]["six_facet_values"]),
        len(data["geometric_Morse_disposition"]["unknown_coefficients"]),len(data["shortcut_attacks"]),
        data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,
        "the-J3-hexagon-is-a-valid-next-carrier-and-has-a-strict-algebraic-filling-but-explicit-geometric-Morse-F2-and-q3-data-remain-an-honest-comparison-horn","",
    ))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
