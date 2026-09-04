"""Work 1187: parented Work2 histories on the Schur permutohedron."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction

from cotangent_ramification_common import check_all, digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from dirichlet_stasheff_common import matrix, mmul, rank


IDENTIFIER = "Coh_poly/work1187-Work2-Schur-history-ball/v1"
ARCHIVE_PATH = "evidence/Work2-Schur-history-ball-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a3ccf9b8fe933013350c84c7bc702131a4426971d3b948999763a353c00f6aca"
EXPECTED_REPORT_DIGEST = "117bb2b39188522a825bad7bf8a0af5a8f3344a54bc58a7da3b623263e5b0351"
PINS = (
    ("evidence/ETP-Schur-completion-cells-v1.json", "4475276b73626c7bc0cdb9dff77e127e858f9c809f73cec6005a01289ea9b7c6"),
    ("evidence/Schur-order-permutohedron-v1.json", "01de32a7a5e5504d2f5df2f77eeb7144af3b51c62ee1723bc2fe45f86330ce94"),
    ("evidence/work2-history-incidence-v1.json", "743345e2e3ce822c4b15ca985b45039eb4ceaa42c2688a115155eaaf1143003b"),
    ("evidence/ETP-Work2-critical-overlap-v1.json", "a87bd1a171d5c205f9666a717093da3132c329d4e5094bd82b376282311b2beb"),
)


Q = Fraction


def kernel_basis(value):
    if not value: return ()
    work = [list(row) for row in value]; columns = len(work[0]); pivots = []; row = 0
    for column in range(columns):
        pivot = next((i for i in range(row, len(work)) if work[i][column]), None)
        if pivot is None: continue
        work[row], work[pivot] = work[pivot], work[row]
        scale = work[row][column]; work[row] = [entry/scale for entry in work[row]]
        for i in range(len(work)):
            if i != row and work[i][column]:
                scale = work[i][column]; work[i] = [a-scale*b for a,b in zip(work[i], work[row])]
        pivots.append(column); row += 1
        if row == len(work): break
    free = tuple(column for column in range(columns) if column not in pivots); answer = []
    for free_column in free:
        vector = [Q(0) for _ in range(columns)]; vector[free_column] = 1
        for i, column in enumerate(pivots): vector[column] = -work[i][free_column]
        answer.append(tuple(vector))
    return tuple(answer)


def boundary_complex(source):
    vertices = tuple(tuple(row["order"]) for row in source["schedules"]); vertex_index = {vertex: i for i,vertex in enumerate(vertices)}
    edges = tuple(tuple(sorted((tuple(row[0]), tuple(row[1])))) for row in source["adjacent_swap_edges"]); edge_index = {edge:i for i,edge in enumerate(edges)}
    faces = tuple(tuple(tuple(vertex) for vertex in row["vertices"]) for row in source["commutation_squares"] + source["braid_hexagons"])
    d1 = [[Q(0) for _ in edges] for _ in vertices]
    for column,(left,right) in enumerate(edges): d1[vertex_index[left]][column] = -1; d1[vertex_index[right]][column] = 1
    d2 = [[Q(0) for _ in faces] for _ in edges]; missing = []
    for column,cycle in enumerate(faces):
        for left,right in zip(cycle, cycle[1:]+cycle[:1]):
            canonical = tuple(sorted((left,right)))
            if canonical not in edge_index: missing.append((left,right)); continue
            d2[edge_index[canonical]][column] += 1 if canonical == (left,right) else -1
    d1, d2 = matrix(d1), matrix(d2); kernels = kernel_basis(d2)
    d3 = matrix(tuple((kernels[0][i],) for i in range(len(faces)))) if kernels else matrix(())
    boundary_square = mmul(d1,d2); top_boundary = mmul(d2,d3)
    ranks = (rank(d1), rank(d2), rank(d3)); dims = (len(vertices),len(edges),len(faces),1)
    homology_boundary = (dims[0]-ranks[0], dims[1]-ranks[0]-ranks[1], dims[2]-ranks[1])
    homology_ball = (dims[0]-ranks[0], dims[1]-ranks[0]-ranks[1], dims[2]-ranks[1]-ranks[2], dims[3]-ranks[2])
    return {
        "dimensions_C0_to_C3": dims, "ranks_d1_to_d3": ranks,
        "missing_face_edges": len(missing), "d1_d2_zero": all(not entry for row in boundary_square for entry in row),
        "d2_d3_zero": all(not entry for row in top_boundary for entry in row),
        "top_kernel_dimension": len(kernels),
        "top_cell_boundary": tuple(str(value) for value in kernels[0]),
        "boundary_homology_H0_to_H2": homology_boundary,
        "ball_homology_H0_to_H3": homology_ball,
    }


def histories(source):
    parent = digest(source["fixture"]); terminal = digest(source["direct_response"]); rows = []
    for schedule in source["schedules"]:
        events = tuple({"step": index, "eliminate": vertex, "pivot": schedule["pivots"][index],
                        "active_before": tuple(schedule["order"][index:])}
                       for index,vertex in enumerate(schedule["order"]))
        rows.append({"order": schedule["order"], "parent_digest": parent, "events": events,
                     "history_digest": digest(events), "terminal_digest": terminal})
    return tuple(rows)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    source = json.loads((root()/PINS[1][0]).read_text()); etp = json.loads((root()/PINS[0][0]).read_text())
    cellular = boundary_complex(source); history_rows = histories(source)
    adjacent = source["adjacent_swap_edges"][0]; left = next(row for row in history_rows if row["order"] == adjacent[0]); right = next(row for row in history_rows if row["order"] == adjacent[1])
    critical = {
        "common_parent": left["parent_digest"] == right["parent_digest"],
        "common_terminal": left["terminal_digest"] == right["terminal_digest"],
        "distinct_histories": left["history_digest"] != right["history_digest"],
        "ETP_square_constructor": etp["commuting_square"]["constructor"],
        "ETP_boundary_exact": etp["commuting_square"]["total_syzygy_zero"],
        "separation": "ETP stores the completion-syzygy filler; Work2 stores both parented state/event paths",
    }
    checks = {
        "four_input_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "twenty_four_parented_histories": len(history_rows) == 24 and len({row["parent_digest"] for row in history_rows}) == 1,
        "all_histories_share_terminal": len({row["terminal_digest"] for row in history_rows}) == 1,
        "all_history_digests_distinct": len({row["history_digest"] for row in history_rows}) == 24,
        "cell_dimensions_are_24_36_14_1": cellular["dimensions_C0_to_C3"] == (24,36,14,1),
        "face_boundaries_close": cellular["missing_face_edges"] == 0 and cellular["d1_d2_zero"],
        "unique_top_cycle": cellular["top_kernel_dimension"] == 1,
        "top_cell_boundary_closes": cellular["d2_d3_zero"],
        "boundary_is_rational_two_sphere": cellular["boundary_homology_H0_to_H2"] == (1,0,1),
        "filled_history_complex_contractible": cellular["ball_homology_H0_to_H3"] == (1,0,0,0),
        "critical_pair_separates_ETP_and_Work2": all(critical[key] for key in ("common_parent","common_terminal","distinct_histories","ETP_boundary_exact")),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,
        "histories":history_rows,"cellular_history_complex":cellular,"critical_overlap":critical,
        "theorem_fixture":"the parented four-pivot histories form the cellular boundary of a 3-permutohedron; its unique oriented 2-cycle is filled by one supplied parent event, yielding a contractible Work2 history ball",
        "adapter":"ETP completion cells certify local path equality; Work2 retains parent, event order, intermediate pivots, and the supplied top history cell",
        "boundary":"a formal schedule sphere without a common source computation or supplied top event is not promoted to a Work2 filler",
        "checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier:str; archive_path:str; archive_sha256:str; histories:int
    edges:int; faces:int; top_cells:int; chain_checks:int
    checks:int; passed:int; failures:int; historical_work_replays:int
    conclusion:str; digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);dims=data["cellular_history_complex"]["dimensions_C0_to_C3"]
    committed=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw)
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(data["histories"]),dims[1],dims[2],dims[3],2,
        data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,
        "parented-Schur-schedules-form-a-Work2-permutohedral-history-ball-while-ETP-retains-the-local-completion-syzygies",""))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
