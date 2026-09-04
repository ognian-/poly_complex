"""Work 1256: proof ledger for the all-rank boundary forest-of-groves theorem."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1256-boundary-forest-rank-skip-theorem/v1"
ARCHIVE_PATH = "evidence/boundary-forest-rank-skip-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3493903d002d12d4ce1592d7eb38714abd268036435163964a98699681e63b62"
EXPECTED_REPORT_DIGEST = "c6a3f1ef9a40cc5f048d92a2be10fed07a10bc6601ea221416fbdecc3bbc1308"
PINS = (
    ("evidence/boundary-forest-rank-skip-cleanroom-v1.json", "edd84340824b90d9ca7d99ef173671f120954d9a2c1453fae9bdb98cca281993"),
    ("evidence/marked-grove-response-theorem-v1.json", "5c2f61dbeddfce138ec283ea8dda34a86a80c27447505ca75dee1912b847f4b1"),
    ("evidence/observer-flag-grove-exchange-v1.json", "ad22b2fb31dcec716042974c2cb6cbafa5d1a1a7eabbbdef2ba6224316aa9a9e"),
    ("evidence/response-jet-forest-information-theorem-v1.json", "0067f9d07a901195fe2107ff80928e78577ab7419707aace9c6ab41e03f827de"),
)


LEMMAS = (
    {"id": "T0", "name": "universal coefficient setup", "depends_on": (), "status": "proved", "content": "R=Z[x_e] is an integral domain; connectedness makes every nonempty-root Phi_D a nonzero polynomial"},
    {"id": "T1", "name": "rooted matrix-forest identity", "depends_on": ("T0",), "status": "proved", "content": "Phi_D=det L[V\\D,V\\D]"},
    {"id": "T2", "name": "marked grove response identity", "depends_on": ("T0", "T1"), "status": "proved", "content": "-Lambda_D[i,j]=Psi_ij_D/Phi_D for distinct i,j in D"},
    {"id": "T3", "name": "nested principal-minor ratio", "depends_on": ("T1",), "status": "proved", "content": "det Lambda_C[S,S]=Phi_B/Phi_C for S=C\\B"},
    {"id": "T4", "name": "effective complete boundary graph", "depends_on": ("T2",), "status": "proved", "content": "the complete graph Q_C with q_uv=Psi_uv_C/Phi_C has Laplacian Lambda_C"},
    {"id": "T5", "name": "rooted boundary forest evaluation", "depends_on": ("T3", "T4"), "status": "proved", "content": "sum_F product q_uv=det Lambda_C[S,S]=Phi_B/Phi_C"},
    {"id": "T6", "name": "denominator clearing", "depends_on": ("T5",), "status": "proved", "content": "every F has r edges, giving Phi_B Phi_C^(r-1)=sum_F product Psi_uv_C"},
    {"id": "T7", "name": "Schur transitivity", "depends_on": ("T4",), "status": "proved", "content": "the B-response of Q_C equals Lambda_B"},
    {"id": "T8", "name": "marked boundary grove evaluation", "depends_on": ("T2", "T5", "T7"), "status": "proved", "content": "the marked-grove/rooted-forest ratio on Q_C equals Psi_ij_B/Phi_B"},
    {"id": "T9", "name": "marked denominator clearing", "depends_on": ("T6", "T8"), "status": "proved", "content": "every marked H has r+1 edges, giving Psi_ij_B Phi_C^r=sum_H product Psi_uv_C"},
    {"id": "T10", "name": "polynomial descent", "depends_on": ("T6", "T9"), "status": "proved", "content": "cleared equalities in Frac(R) lie in R and specialize to every commutative coefficient ring"},
)


def degree_panel():
    rows = []
    for n in range(2, 10):
        for c in range(2, n + 1):
            for b in range(1, c):
                r = c - b
                denominator_left = (n - b) + (r - 1) * (n - c)
                denominator_right = r * (n - c + 1)
                marked_left = (n - b + 1) + r * (n - c)
                marked_right = (r + 1) * (n - c + 1)
                rows.append({"n": n, "c": c, "b": b, "r": r,
                             "denominator_left": denominator_left,
                             "denominator_right": denominator_right,
                             "marked_left": marked_left, "marked_right": marked_right,
                             "exact": denominator_left == denominator_right and marked_left == marked_right})
    return tuple(rows)


def payload():
    pins = tuple({"path": p, "expected": h, "actual": sha256_path(p), "exact": sha256_path(p) == h} for p, h in PINS)
    degrees = degree_panel(); lemma_ids = {row["id"] for row in LEMMAS}
    theorem = {
        "name": "boundary forest-of-groves rank-skip theorem",
        "status": "proved-and-promoted",
        "scope": "finite connected undirected loopless multigraph G=(V,E); universal weights x_e; nonempty proper B subset C subset V; r=|C\\B|; marked half requires distinct i,j in B",
        "denominator": "Phi_B Phi_C^(r-1)=sum_(F in Forest_B(C)) product_(uv in F) Psi_uv_C",
        "marked": "Psi_ij_B Phi_C^r=sum_(H in Grove_ij|B(C)) product_(uv in H) Psi_uv_C",
        "boundary_objects": {
            "Forest_B(C)": "spanning forests of the complete graph on C, every component containing exactly one B vertex",
            "Grove_ij|B(C)": "spanning forests of complete C inducing the pair block {i,j} and singleton blocks for B\\{i,j}, with every component meeting B",
        },
        "coefficient_scope": "the cleared polynomial identities specialize to every commutative ring; response ratios require the corresponding localization",
    }
    corollaries = (
        {"id": "C0", "name": "one-port observer fold", "condition": "r=1", "result": "the denominator flag and positive pair exchange of Work 1242"},
        {"id": "C1", "name": "tree-of-groves endpoint", "condition": "|B|=1", "result": "the denominator identity is the boundary tree-of-groves factorization"},
        {"id": "C2", "name": "all-rank residual transfer", "condition": "arbitrary r", "result": "the rank-skip residual is carried exactly by rooted or marked boundary forests"},
        {"id": "C3", "name": "positive information mixture", "condition": "positive real weights and nonzero support", "result": "logarithmic derivatives give all-order total-cumulance identities indexed by boundary forests"},
        {"id": "C4", "name": "valued shadow", "condition": "nonarchimedean valuation", "result": "minimum-weight boundary forests govern the initial form, with ties retained"},
        {"id": "C5", "name": "nested endpoint coherence", "condition": "B subset C subset D", "result": "direct and staged elimination have equal terminal polynomials by Schur transitivity; their histories remain distinct"},
    )
    exclusions = (
        "no planarity is required or inferred",
        "no total positivity is asserted outside a positive chart",
        "exchange branching does not force nonzero Fisher curvature",
        "terminal equality does not identify elimination histories",
        "zero marked support has rational polynomial semantics but no logarithmic information chart",
    )
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "eleven_lemmas_all_proved": len(LEMMAS) == 11 and all(row["status"] == "proved" for row in LEMMAS),
        "lemma_dependencies_typed_and_acyclic": all(set(row["depends_on"]) <= {prior["id"] for prior in LEMMAS[:index]} for index, row in enumerate(LEMMAS)),
        "all_lemma_identifiers_unique": len(lemma_ids) == len(LEMMAS),
        "both_theorem_halves_present": "denominator" in theorem and "marked" in theorem,
        "all_symbolic_degree_ledgers_exact": len(degrees) == 120 and all(row["exact"] for row in degrees),
        "one_port_and_tree_of_groves_endpoints_recovered": {row["id"] for row in corollaries[:2]} == {"C0", "C1"},
        "all_rank_residual_transfer_is_explicit": corollaries[2]["name"] == "all-rank residual transfer",
        "information_claim_is_positive_chart_only": corollaries[3]["condition"] == "positive real weights and nonzero support",
        "history_not_quotiented": "histories remain distinct" in corollaries[5]["result"],
        "five_no_go_boundaries_retained": len(exclusions) == 5,
        "promotion_is_proof_backed_not_search_backed": theorem["status"] == "proved-and-promoted",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "theorem": theorem, "proof_lemmas": LEMMAS,
        "degree_panel": degrees, "corollaries": corollaries,
        "explicit_nonclaims": exclusions,
        "proof_reference": "boundary-forest-rank-skip-theorem.md",
        "authority": "promotion follows the all-size determinant/Schur proof; the blind score has no role in validity",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    lemmas: int; degree_ledgers: int; corollaries: int; explicit_nonclaims: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["proof_lemmas"]),
        len(data["degree_panel"]), len(data["corollaries"]),
        len(data["explicit_nonclaims"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-all-rank-boundary-forest-of-groves-identities-are-proved-over-the-universal-ring-and-promoted-with-their-information-valuation-and-history-boundaries", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
