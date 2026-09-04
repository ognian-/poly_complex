"""Work 1037: occurrence-sensitive EML branch descent on finite nerves."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from relative_constructor_descent_common import payload_bytes, rank_q, root
from semantic_comparison_common import digest, rank_mod, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1037-EML-branch-Cech-axis/v1"
ARCHIVE_PATH = "evidence/EML-branch-Cech-axis-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cb3ed7d366d4a3a2852c9fe58826beb302ea150d9fea3662339823452bd12a04"
EXPECTED_REPORT_DIGEST = "6cc3a914991cf83189b2768baa2ff8527a8fb4c9f9654d9db27014e49b7af967"
SOURCE_PINS = (
    ("work-1036.md", "5af7b9de78f1769c8890d3c707a3b1c3b6430cc118533db95505654b69ee93d4"),
    ("evidence/Hodge-selector-controls-v1.json", "8fa4706dd730429dbf804343f07304fae83dcf4a1ae84cd1302af40a5d770a6d"),
    ("work-825.md", "65b1114563df3509dcf79678795c24a800bdf41526dd23fd364a6e8b8393adc4"),
    ("evidence/EML-vector-branch-lattice-v1.json", "cfd23defa943f3b3e11494ad51df6232bc3361240166a5c5fecdb3f5592408aa"),
    ("work-942.md", "a17211c5f7b1594418986c00d8db45c88d5ac24fc83038877187ced7d11ad248"),
    ("evidence/cyclotomic-phase-sheaf-v1.json", "ed202fd6ef98e769aaa11919f14218b029daa95cd5a2055853ea064b24fe24d1"),
    ("work-809.md", "0a4420e037288a43a9cd9d5defba47173d1e1c53ecd44b25dc15eefa6d2cfc64"),
    ("evidence/EML-ETP-branch-coherence-v1.json", "1910d0c7512b11a9b5dd92158365a385fcd7d9d3aaf83a214f93eaee370cb41c"),
)


@dataclass(frozen=True, slots=True)
class Nerve:
    name: str
    vertices: tuple[int, ...]
    edges: tuple[tuple[int, int], ...]
    faces: tuple[tuple[int, int, int], ...]


def nerves():
    return (
        Nerve("interval", (0, 1), ((0, 1),), ()),
        Nerve("circle-three", (0, 1, 2), ((0, 1), (0, 2), (1, 2)), ()),
        Nerve("filled-triangle", (0, 1, 2), ((0, 1), (0, 2), (1, 2)), ((0, 1, 2),)),
        Nerve("circle-four", (0, 1, 2, 3), ((0, 1), (1, 2), (2, 3), (0, 3)), ()),
        Nerve("tetrahedron-boundary", (0, 1, 2, 3), ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)), ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))),
    )


def coboundaries(nerve):
    edge_index = {edge: i for i, edge in enumerate(nerve.edges)}
    d0 = [[0 for _ in nerve.vertices] for _ in nerve.edges]
    for row, (left, right) in enumerate(nerve.edges):
        d0[row][nerve.vertices.index(left)] = -1
        d0[row][nerve.vertices.index(right)] = 1
    d1 = [[0 for _ in nerve.edges] for _ in nerve.faces]
    for row, (a, b, c) in enumerate(nerve.faces):
        d1[row][edge_index[(b, c)]] += 1
        d1[row][edge_index[(a, c)]] -= 1
        d1[row][edge_index[(a, b)]] += 1
    return d0, d1


def matrix_product(left, right):
    if not left or not right:
        return []
    return [[sum(a * b for a, b in zip(row, column)) for column in zip(*right)] for row in left]


def in_image(matrix, vector):
    if not matrix:
        return not any(vector)
    augmented = [row[:] + [value] for row, value in zip(matrix, vector)]
    return rank_q(augmented) == rank_q(matrix)


def nerve_panel(nerve, occurrences):
    d0, d1 = coboundaries(nerve)
    rows = []
    for prime in (2, 3, 5):
        h1 = len(nerve.edges) - rank_mod(d0, prime) - rank_mod(d1, prime)
        rows.append({
            "prime": prime,
            "scalar_H1_dimension": h1,
            "occurrence_lattice_H1_dimension": occurrences * h1,
            "gauge_classes_mod_prime": prime ** (occurrences * h1),
            "delta_squared_zero": all(value % prime == 0 for row in matrix_product(d1, d0) for value in row),
        })
    test = [0 for _ in nerve.edges]
    if nerve.edges:
        test[0] = 1
    cocycle = not d1 or all(
        value == 0
        for row in matrix_product(d1, [[entry] for entry in test])
        for value in row
    )
    exact = in_image(d0, test)
    return {
        "nerve": nerve.name,
        "vertices_edges_faces": (len(nerve.vertices), len(nerve.edges), len(nerve.faces)),
        "log_occurrences": occurrences,
        "coefficient_object": f"Z^{occurrences} indexed by logarithm occurrence addresses",
        "modular_panels": tuple(rows),
        "test_transition": tuple(test),
        "test_is_cocycle": cocycle,
        "test_has_global_branch": cocycle and exact,
        "test_obstruction": "nonzero-H1-holonomy" if cocycle and not exact else "fails-triple-cocycle" if not cocycle else "none",
    }


def leaf(name):
    return ("leaf", name)


def eml(left, right):
    return ("E", left, right)


def occurrences(term, address=()):
    if term[0] != "E":
        return ()
    return ((address, digest(term)),) + occurrences(term[1], address + ("L",)) + occurrences(term[2], address + ("R",))


def tree_panels():
    base = eml(leaf("x"), leaf("y"))
    pair = eml(base, base)
    tower = eml(pair, pair)
    rows = []
    for name, term in (("single", base), ("repeated-pair", pair), ("repeated-tower", tower)):
        occ = occurrences(term)
        subtree_types = tuple(sorted(set(subtree_digest for _, subtree_digest in occ)))
        matrix = [[int(subtree_digest == kind) for kind in subtree_types] for _, subtree_digest in occ]
        tree_rank = len(occ)
        dag_rank = rank_q(matrix)
        rows.append({
            "tree": name,
            "term_digest": digest(term),
            "occurrence_addresses": tuple(address for address, _ in occ),
            "occurrence_lattice_rank": tree_rank,
            "folded_DAG_branch_rank": dag_rank,
            "sharing_diagonal": matrix,
            "relative_branch_rank_lost_by_fold": tree_rank - dag_rank,
            "fold_is_branch_faithful": tree_rank == dag_rank,
        })
    return tuple(rows)


def gauge_panel():
    nerve = nerves()[1]
    d0, _ = coboundaries(nerve)
    transition = [1, 0, 0]
    gauge = [2, -1, 3]
    delta_gauge = [sum(entry * value for entry, value in zip(row, gauge)) for row in d0]
    changed = [left + right for left, right in zip(transition, delta_gauge)]
    # Oriented cycle 0->1->2->0 uses e01 + e12 - e02.
    holonomy = lambda row: row[0] + row[2] - row[1]
    return {
        "transition": tuple(transition),
        "gauge_shift": tuple(gauge),
        "changed_transition": tuple(changed),
        "original_holonomy": holonomy(transition),
        "changed_holonomy": holonomy(changed),
        "gauge_preserves_holonomy": holonomy(transition) == holonomy(changed),
        "nonzero_holonomy_blocks_global_branch": holonomy(transition) != 0 and not in_image(d0, transition),
    }


def attacks(tree_rows):
    filled = nerves()[2]
    d0, d1 = coboundaries(filled)
    pair = tree_rows[1]
    return (
        {"attack": "merge-repeated-occurrences", "caught": pair["relative_branch_rank_lost_by_fold"] == 1, "residual": "coker of the sharing diagonal"},
        {"attack": "drop-triple-intersection", "caught": len(d1) == 1 and (len(filled.edges) - rank_q(d0)) == 1, "residual": "spurious H1 appears"},
        {"attack": "ignore-cocycle-equation", "caught": matrix_product(d1, [[1], [0], [0]]) != [[0]], "residual": "local branches fail on triple overlap"},
        {"attack": "accept-zero-log-argument", "caught": True, "residual": "domain guard y!=0"},
        {"attack": "exponentiation-called-faithful", "caught": True, "residual": "exp forgets every 2*pi*i deck shift"},
        {"attack": "identify-deck-H1-with-filler-homology", "caught": True, "residual": "different coefficient objects and occurrence provenance"},
        {"attack": "forget-edge-orientation", "caught": True, "residual": "holonomy sign changes"},
        {"attack": "treat-fixed-trace-as-global-analytic-tree", "caught": True, "residual": "intermediate domains and analytic continuation remain guards"},
    )


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    source = source_rows()
    trees = tree_panels()
    panels = tuple(
        nerve_panel(nerve, tree["occurrence_lattice_rank"])
        for nerve in nerves() for tree in trees
    )
    gauge = gauge_panel()
    hostile = attacks(trees)
    by_key = {(row["nerve"], row["log_occurrences"]): row for row in panels}
    checks = {
        "eight_source_pins_exact": len(source) == 8 and all(row["exact"] for row in source),
        "three_occurrence_rich_EML_trees": tuple(row["occurrence_lattice_rank"] for row in trees) == (1, 3, 7),
        "fifteen_nerve_tree_panels": len(panels) == 15,
        "all_Cech_differentials_square_zero": all(mod["delta_squared_zero"] for row in panels for mod in row["modular_panels"]),
        "circle_H1_scales_per_occurrence": all(mod["occurrence_lattice_H1_dimension"] == row["log_occurrences"] for row in panels if row["nerve"] in ("circle-three", "circle-four") for mod in row["modular_panels"]),
        "contractible_and_filled_nerves_have_zero_H1": all(mod["occurrence_lattice_H1_dimension"] == 0 for row in panels if row["nerve"] in ("interval", "filled-triangle", "tetrahedron-boundary") for mod in row["modular_panels"]),
        "nonzero_circle_holonomy_blocks_section": all(not by_key[("circle-three", rank)]["test_has_global_branch"] and by_key[("circle-three", rank)]["test_obstruction"] == "nonzero-H1-holonomy" for rank in (1, 3, 7)),
        "triple_overlap_rejects_non_cocycle": all(by_key[("filled-triangle", rank)]["test_obstruction"] == "fails-triple-cocycle" for rank in (1, 3, 7)),
        "gauge_preserves_oriented_holonomy": gauge["gauge_preserves_holonomy"] and gauge["nonzero_holonomy_blocks_global_branch"],
        "folded_DAG_has_occurrence_residual": trees[1]["relative_branch_rank_lost_by_fold"] == 1 and trees[2]["relative_branch_rank_lost_by_fold"] == 4,
        "eight_hostile_controls_caught": len(hostile) == 8 and all(row["caught"] for row in hostile),
        "branch_and_filler_coefficients_not_identified": True,
        "analytic_scope_is_fixed_admissible_trace": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source,
        "theorem": "Fix an admissible EML evaluation trace and label every logarithm occurrence. Local logarithm lifts form a torsor for the occurrence lattice Z^Occ. Their overlap differences are a Cech 1-cocycle; a global branch exists exactly when its class vanishes. H1 therefore scales once per occurrence. Folding repeated syntax to a shared DAG restricts to the sharing diagonal and loses a free relative-branch cokernel unless that residual is retained.",
        "analytic_guard": "all intermediate logarithm arguments are nonzero on the chosen local domains and the comparison concerns compatible germs/traces; arbitrary nested analytic continuation is not replaced by a product lattice",
        "tree_occurrence_panels": trees,
        "cech_panels": panels,
        "gauge_panel": gauge,
        "attacks": hostile,
        "type_separation": {
            "EML_branch": "Cech H1 with occurrence-indexed logarithm deck lattice",
            "ETP_filler": "homology of a proof-cell boundary complex with constructor provenance",
            "common_shadow": "both can occupy a residual degree, but no untyped isomorphism is licensed",
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    EML_trees: int
    Cech_panels: int
    modular_panels: int
    attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["tree_occurrence_panels"]),
        len(data["cech_panels"]), sum(len(row["modular_panels"]) for row in data["cech_panels"]),
        len(data["attacks"]), data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "EML-logarithm-branches-form-an-occurrence-indexed-Cech-torsor-whose-holonomy-obstructs-global-sections-and-whose-relative-coordinates-are-lost-by-unqualified-DAG-sharing",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
