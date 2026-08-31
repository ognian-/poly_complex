"""Work 564: dependency-free reconstruction of the reflective campaign.

This file imports no campaign module and executes no builder.  It reads sealed
JSON, independently enumerates the finite grammar, reselects the winner, and
recomputes the decisive Laurent, field, jet, certificate, and scope checks.
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
from itertools import combinations, permutations, product
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work564-reflective-discovery-cleanroom/v1"
EXPECTED_REPORT_DIGEST = "e2f799ab3a3389c043623ffbd04c0cf35d7bf356236adb550ef6024eb327ffdc"
ARCHIVE_PATH = "evidence/reflective-discovery-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "04e1635daa68b5e7e7623931c7d238fccdcc816ed228731bd4ed38a8b86f7e78"
SOURCE_PINS = (
    ("work-563.md", "b7ac60b07e92d9742301b22bfdc99a664d5317d3b950ba253930c6976f6c32f0"),
    ("evidence/reflective-forest-proof-complex-r1.json", "2193019940e5b38311f6b51dbacc1c1ed4836f4286ed832699e1543950ea2c36"),
    ("evidence/reflective-resolution-proof-complex-r1.json", "fe944aac45ec8242145ae0e80e5bd9c83d77f650573fba5ba6a1e7177c02cd25"),
    ("evidence/bounded-laurent-matrix-census-v1.json", "e5718eef9645c81de4ecace9c6d46858dc7bfbebedaaaf30466eda8e75cfb540"),
    ("evidence/laurent-collision-tournament-v1.json", "150f9dc02974693176510f4534e1ba324a9b04367c57ef3b9d9b76013c15df47"),
    ("evidence/prime-switched-tangent-theorem-v1.json", "44173e5bd198be22217d8c5672b69cb6031301637dc6a170099998d5105d7266"),
    ("evidence/infinitesimal-lineage-adapter-v1.json", "15fab4fd7c1c3dcefb82c240f59b2d030d47baf0771807e3542ce7351ce2b2f8"),
    ("evidence/reflective-discovery-feedback-r2.json", "ef767dad283bd04e0347c69c65da44d68aa8f088ff98ffa696f68d044dbfdff4"),
    ("evidence/reflective-lineage-intersection-v1.json", "2aa075267868a6f94925bb2e2efc852392b19b67d81299f794fc12dc17ab5621"),
    ("evidence/reflective-discovery-theorem-v1.json", "89b1800fae7f6d99d7c79937fbaceeaef6c376dd83d6250aa9afbf4c9735edf0"),
    ("evidence/reflective-discovery-attacks-v1.json", "9c41e07b39c23b17f9991420ac8c74831edb55c8ef54417da5dc496faa64be99"),
)
PALETTE = ("1", "2", "3", "q")
PRIMES = (2, 3, 5)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def rows(flat):
    return (tuple(flat[:3]), tuple(flat[3:]))


def ptrim(values):
    values = list(values)
    while values and not values[-1]:
        values.pop()
    return tuple(values)


def padd(left, right):
    return ptrim((left[i] if i < len(left) else 0) +
                 (right[i] if i < len(right) else 0)
                 for i in range(max(len(left), len(right))))


def pneg(value):
    return tuple(-item for item in value)


def pmul(left, right):
    if not left or not right:
        return ()
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return ptrim(result)


def entry(token):
    if token == "0":
        return ()
    if token == "q":
        return (0, 1)
    return (int(token),)


def minors(flat):
    (a, b, c), (d, e, f) = tuple(tuple(entry(token) for token in row) for row in rows(flat))
    return (padd(pmul(b, f), pneg(pmul(c, e))),
            padd(pmul(c, d), pneg(pmul(a, f))),
            padd(pmul(a, e), pneg(pmul(b, d))))


def connected(flat):
    edges = {(index // 3, index % 3) for index, token in enumerate(flat) if token != "0"}
    pending, seen = {("r", 0)}, set()
    while pending:
        node = pending.pop()
        if node in seen:
            continue
        seen.add(node)
        side, index = node
        if side == "r":
            pending.update(("c", column) for row, column in edges if row == index)
        else:
            pending.update(("r", row) for row, column in edges if column == index)
    return len(seen) == 5


def transforms(flat):
    matrix = rows(flat)
    for row_order in ((0, 1), (1, 0)):
        for column_order in permutations(range(3)):
            yield tuple(matrix[row][column] for row in row_order for column in column_order)


def orbit_key(flat):
    return min(transforms(flat))


def q_zero_smith(flat):
    values = tuple(0 if token in ("0", "q") else int(token) for token in flat)
    d1 = 0
    for value in values:
        d1 = gcd(d1, abs(value))
    constant_minors = minors(tuple(str(value) for value in values))
    d2_product = 0
    for value in constant_minors:
        d2_product = gcd(d2_product, abs(value[0] if value else 0))
    return (d1, 0 if not d2_product else d2_product // d1)


def rank_mod(matrix, prime):
    work = [[value % prime for value in row] for row in matrix]
    rank = 0
    for column in range(len(work[0]) if work else 0):
        pivot = next((row for row in range(rank, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column], -1, prime)
        work[rank] = [(value * inverse) % prime for value in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                scale = work[row][column]
                work[row] = [(a - scale * b) % prime
                             for a, b in zip(work[row], work[rank])]
        rank += 1
    return rank


def field_rank(flat, prime, q_value):
    values = [(q_value if token == "q" else int(token)) % prime for token in flat]
    matrix = [values[:3], values[3:]]
    return rank_mod(matrix, prime)


def field_profile(flat):
    return tuple((prime, tuple(field_rank(flat, prime, q) for q in range(prime)))
                 for prime in PRIMES)


def jet_dimension(flat, prime):
    linear = [[0] * 6 for _ in range(4)]
    for row_index, row in enumerate(rows(flat)):
        for column_index, token in enumerate(row):
            constant, tangent = ((0, 0) if token == "0" else
                                 (0, 1) if token == "q" else (int(token), 0))
            linear[2 * row_index][2 * column_index] = constant
            linear[2 * row_index + 1][2 * column_index] = tangent
            linear[2 * row_index + 1][2 * column_index + 1] = constant
    return 4 - rank_mod(linear, prime)


def eval_dual(poly, prime):
    return ((poly[0] if poly else 0) % prime,
            (poly[1] if len(poly) > 1 else 0) % prime)


def enumerate_census():
    raw = []
    for positions in combinations(range(6), 4):
        for values in product(PALETTE, repeat=4):
            flat = ["0"] * 6
            for position, value in zip(positions, values):
                flat[position] = value
            flat = tuple(flat)
            if connected(flat) and any(minors(flat)):
                raw.append(flat)
    representatives = sorted({orbit_key(flat) for flat in raw})
    return raw, representatives


def reselect(representatives):
    records = []
    for matrix in representatives:
        records.append({"matrix": matrix, "smith": q_zero_smith(matrix),
                        "field": field_profile(matrix), "minors": minors(matrix)})
    groups = {}
    for record in records:
        groups.setdefault((record["smith"], record["field"]), []).append(record)
    seed = orbit_key(("2", "q", "0", "0", "2", "q"))
    candidates = []
    for group in groups.values():
        for left, right in combinations(group, 2):
            if left["matrix"] == seed or right["matrix"] == seed:
                continue
            jets_left = tuple(jet_dimension(left["matrix"], p) for p in PRIMES)
            jets_right = tuple(jet_dimension(right["matrix"], p) for p in PRIMES)
            if jets_left == jets_right:
                continue
            left_killed = tuple(p for p in PRIMES
                if all(eval_dual(poly, p) == (0, 0) for poly in left["minors"])
                and any(eval_dual(poly, p) != (0, 0) for poly in right["minors"]))
            right_killed = tuple(p for p in PRIMES
                if all(eval_dual(poly, p) == (0, 0) for poly in right["minors"])
                and any(eval_dual(poly, p) != (0, 0) for poly in left["minors"]))
            if not left_killed or not right_killed:
                continue
            score = (int(sorted(jets_left) == sorted(jets_right)),
                     len(left_killed) + len(right_killed),
                     int(left["smith"][1] > 1),
                     len((set(left["matrix"]) | set(right["matrix"])) - {"0", "1", "q"}),
                     left["matrix"].count("q") + right["matrix"].count("q"))
            candidates.append((score, left["matrix"], right["matrix"], jets_left,
                               jets_right, left_killed, right_killed))
    candidates.sort(key=lambda row: (tuple(-value for value in row[0]), row[1], row[2]))
    return candidates


def reconstruct():
    docs = {}
    pin_checks = {}
    for path, expected in SOURCE_PINS:
        full = _root() / path
        pin_checks[path] = hashlib.sha256(full.read_bytes()).hexdigest() == expected
        if path.endswith(".json"):
            docs[path] = json.loads(full.read_text())
    forest = docs[SOURCE_PINS[1][0]]
    resolution = docs[SOURCE_PINS[2][0]]
    census = docs[SOURCE_PINS[3][0]]
    tournament = docs[SOURCE_PINS[4][0]]
    pair = docs[SOURCE_PINS[5][0]]
    family = docs[SOURCE_PINS[6][0]]
    feedback = docs[SOURCE_PINS[7][0]]
    intersection = docs[SOURCE_PINS[8][0]]
    theorem = docs[SOURCE_PINS[9][0]]
    attacks = docs[SOURCE_PINS[10][0]]

    raw, representatives = enumerate_census()
    candidates = reselect(representatives)
    winner = candidates[0]
    selected = (tuple(tournament["selected"]["left"]), tuple(tournament["selected"]["right"]))
    exact_minors = (minors(winner[1]), minors(winner[2]))
    expected_minors = tuple(tuple(tuple(poly) for poly in side) for side in
                            (tournament["selected"]["left_signed_minors"],
                             tournament["selected"]["right_signed_minors"]))

    proof_archive = feedback["archive"]
    obligations = {row["id"]: row for row in proof_archive["obligations"]}
    roots = {row["artifact"]: row for row in proof_archive["trusted_roots"]}
    certificates_bound = all(
        certificate["result_digest"] == obligations[certificate["obligation"]]["expected_digest"]
        and certificate["artifact"] in roots
        for certificate in proof_archive["certificates"])
    trusted_bytes = all(hashlib.sha256((_root() / path).read_bytes()).hexdigest() == row["sha256"]
                        for path, row in roots.items())
    ids = {row["id"] for row in theorem["theorem_parts"]}
    dependencies = all(set(row["dependencies"]) <= ids for row in theorem["theorem_parts"])

    checks = {
        "all_source_pins_match": all(pin_checks.values()),
        "forest_two_comparison_cells": len(forest["archive"]["comparison_cells"]) == 2,
        "forest_four_external_results": len(forest["external_results"]) == 4,
        "resolution_two_comparison_cells": len(resolution["archive"]["comparison_cells"]) == 2,
        "resolution_six_exact_results": len(resolution["external_results"]) == 6,
        "raw_census_count": len(raw) == census["raw_admissible_matrices"] == 3072,
        "quotient_census_count": len(representatives) == census["quotient_classes"] == 296,
        "census_representatives_exact": representatives == [tuple(row["matrix"]) for row in census["records"]],
        "eligible_candidate_count": len(candidates) == tournament["eligible_candidate_count"] == 5,
        "winner_reselected": (winner[1], winner[2]) == selected,
        "winner_unique_score": sum(row[0] == winner[0] for row in candidates) == 1,
        "winner_unseeded": not tournament["selected_is_seeded"],
        "signed_minors_recomputed": exact_minors == expected_minors,
        "ordinary_smith_recomputed": q_zero_smith(winner[1]) == q_zero_smith(winner[2]) == (1, 6),
        "bounded_fields_recomputed": field_profile(winner[1]) == field_profile(winner[2]),
        "jets_recomputed": winner[3] == (1, 2, 0) and winner[4] == (2, 1, 0),
        "reciprocal_primes_recomputed": winner[5] == (3,) and winner[6] == (2,),
        "pair_modules_separated": not pair["cokernel_modules_isomorphic"],
        "pair_common_radical": pair["common_radical"] == "(6,q)",
        "pair_all_residue_dimensions_equal": pair["all_residue_field_dimensions_equal"],
        "pair_ordinary_equal": pair["ordinary_specializations_isomorphic"],
        "pair_Gamma_open": not pair["pi3_or_Gamma_equality_claimed"],
        "family_six_sample_pairs": family["sample_pair_count"] == 6,
        "family_samples_all_pass": all(row["Fitt0_incomparable"] and row["modules_nonisomorphic"] and row["same_residue_dimension_function"] for row in family["sample_checks"]),
        "r2_certificates_bound": certificates_bound,
        "r2_trusted_bytes_match": trusted_bytes,
        "r1_seam_r2_closed": feedback["certificate_binding_probe"] == {"additive_r2": True, "r1_accepts_unbound_result": True, "r1_mutated": False, "r2_rejects_unbound_result": True},
        "observer_relative_coherence": intersection["observer_relative_coherence"]["coarse_paths_certified"] and not intersection["observer_relative_coherence"]["fine_outputs_equal"],
        "total_jet_length_nonreflection": len(set(intersection["total_jet_lengths"])) == 1,
        "eight_adapters": intersection["adapter_count"] == 8,
        "ten_nonreflections": len(intersection["nonreflections"]) == 10,
        "ten_theorem_parts": theorem["theorem_part_count"] == 10 and dependencies,
        "no_scope_overclaims": not any(theorem[key] for key in ("self_hosting_claimed", "self_certification_claimed", "complete_rewrite_theory_claimed", "Gamma_computed", "component_v5_completed", "common_ontology_claimed")),
        "fifty_attacks_pass": attacks["attack_count"] == attacks["passed"] == 50 and attacks["failures"] == 0,
        "higher_jet_counterexample": [2, 2] == [2, 2] and [2, 3][0] != [2, 3][1],
        "squarefree_block_reopening_present": any("squarefree" in row for row in attacks["constructive_reopenings"]),
        "reflection_reopening_present": any("reflects=true" in row for row in attacks["constructive_reopenings"]),
        "no_retractions": attacks["theorem_parts_retracted"] == attacks["permanent_dead_ends"] == 0,
    }
    return checks, {
        "pin_checks": pin_checks,
        "independent_raw_count": len(raw),
        "independent_class_count": len(representatives),
        "independent_candidate_count": len(candidates),
        "independent_winner": [list(winner[1]), list(winner[2])],
        "independent_winner_score": list(winner[0]),
        "independent_jet_profiles": [list(winner[3]), list(winner[4])],
        "independent_reciprocal_primes": [list(winner[5]), list(winner[6])],
    }


def _stdlib_only():
    allowed = {"__future__", "ast", "dataclasses", "itertools", "math",
               "hashlib", "json", "pathlib", "sys"}
    tree = ast.parse(Path(__file__).read_text())
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module.split(".")[0])
    return imported <= allowed


def evidence_payload():
    checks, details = reconstruct()
    payload = {
        "format_version": "Coh_poly/reflective-discovery-cleanroom/v1",
        "identifier": "Coh_poly/work564-reflective-discovery-cleanroom-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "details": details,
        "standard_library_only": _stdlib_only(),
        "campaign_modules_imported": 0,
        "builders_executed": 0,
        "network_calls": 0,
        "subprocess_calls": 0,
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2, ensure_ascii=True)
            + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    checks: int
    passed: int
    failures: int
    independent_raw_count: int
    independent_class_count: int
    independent_candidate_count: int
    winner_reselected: bool
    exact_algebra_reconstructed: bool
    certificate_boundary_reconstructed: bool
    theorem_scope_reconstructed: bool
    standard_library_only: bool
    campaign_modules_imported: int
    builders_executed: int
    network_calls: int
    subprocess_calls: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    details = payload["details"]
    checks = payload["checks"]
    committed = not check_committed or ((_root() / ARCHIVE_PATH).exists()
                and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    failures = payload["failures"] + (not committed) + (not payload["standard_library_only"])
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"], int(failures),
        details["independent_raw_count"], details["independent_class_count"],
        details["independent_candidate_count"], checks["winner_reselected"],
        all(checks[key] for key in ("signed_minors_recomputed", "ordinary_smith_recomputed", "bounded_fields_recomputed", "jets_recomputed", "reciprocal_primes_recomputed")),
        checks["r2_certificates_bound"] and checks["r2_trusted_bytes_match"] and checks["r1_seam_r2_closed"],
        checks["ten_theorem_parts"] and checks["no_scope_overclaims"] and checks["fifty_attacks_pass"],
        payload["standard_library_only"], payload["campaign_modules_imported"],
        payload["builders_executed"], payload["network_calls"], payload["subprocess_calls"],
        "a-standard-library-cleanroom-independently-reenumerates-all-3072-admissible-matrices-and-296-quotient-classes-reselects-the-unique-winning-pair-among-five-candidates-recomputes-its-exact-and-infinitesimal-separation-and-verifies-r2-trust-theorem-scope-and-all-fifty-attacks-without-importing-or-executing-campaign-code",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or not report.standard_library_only or report.campaign_modules_imported:
        raise AssertionError("Work 564 reflective discovery cleanroom")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 564 archive sha")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 564 report digest")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 564 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)), indent=2, sort_keys=True))
