"""Work 618: property-only tournament on the frozen cyclic metric census.

Two phenomena are extracted after enumeration: the exact residual path-
reflection isometry of the presentation, and the earliest pair of distinct
signed module classes whose torsion and all unit trace vectors collide across
every frozen cover degree but whose second Hodge moments separate.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from collections import defaultdict
import hashlib
import itertools
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work618-cyclic-metric-tournament/v1"
EXPECTED_REPORT_DIGEST = "171045056045ed0df407211b4a1dbe97fb1ea795179a42f3727e3eb1bd446ae1"
ARCHIVE_PATH = "evidence/cyclic-metric-tournament-v1.json"
EXPECTED_ARCHIVE_SHA256 = "eb6dcd7915ee31fda178cd1d8baf26847e270ff14ea200614f7c5318536af884"
SOURCE_PINS = (
    ("work-617.md", "ff1b68f80258c3ab203aefd2be82fcf2182a7de7e756f75bd7a354933803b974"),
    ("apoly/cyclic_metric_census.py", "c63aa09d0fa865d1c6f1425fc849706718808841223c6058a2f3b346c1d06d32"),
    ("evidence/cyclic-metric-census-v1.json", "795331b55ec7d9fb57d468e0112f7d962578cd350cc74f61185ab74a32c6b698"),
    ("apoly/finite_cyclic_cover.py", "8db7720da3ceece6144935263c7ec7bbf64296ef621973aad8f271ce5cc7c46c"),
)


def root():
    return Path(__file__).resolve().parents[1]


def load_finite_hodge():
    finite = runpy.run_path(str(root() / "apoly/finite_cyclic_cover.py"),
                            run_name="metric_tournament_finite_dependency")
    hodge = runpy.run_path(str(root() / "apoly/cyclic_hodge_geometry.py"),
                           run_name="metric_tournament_hodge_dependency")
    return finite, hodge


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def identity(size):
    return tuple(tuple(int(i == j) for j in range(size)) for i in range(size))


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix)))
                 for j in range(len(matrix[0])))


def matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def kronecker(left, right):
    return tuple(tuple(
        left[i // len(right)][j // len(right[0])]
        * right[i % len(right)][j % len(right[0])]
        for j in range(len(left[0]) * len(right[0]))
    ) for i in range(len(left) * len(right)))


def reversal(size):
    return tuple(tuple(int(i + j == size - 1) for j in range(size))
                 for i in range(size))


def scalar(value, matrix):
    return tuple(tuple(value * entry for entry in row) for row in matrix)


def block_diagonal(blocks):
    offsets = []
    total = 0
    for block in blocks:
        offsets.append(total)
        total += len(block)
    return tuple(tuple(
        next((block[i - offset][j - offset]
              for block, offset in zip(blocks, offsets)
              if offset <= i < offset + len(block)
              and offset <= j < offset + len(block)), 0)
        for j in range(total)
    ) for i in range(total))


def reverse_action(action):
    unit = reversal(len(action))
    return matmul(matmul(unit, action), unit)


def path_chain_maps(dimension, cover_degree):
    cover_unit = identity(cover_degree)
    dimension_reversal = kronecker(reversal(dimension), cover_unit)
    return (
        cover_unit,
        block_diagonal((scalar(-1, cover_unit), cover_unit)),
        scalar(-1, kronecker(reversal(dimension + 1), cover_unit)),
        block_diagonal((dimension_reversal, dimension_reversal)),
        dimension_reversal,
    )


def flatten(matrix):
    return tuple(value for row in matrix for value in row)


def unflatten(values):
    return (tuple(values[:2]), tuple(values[2:]))


def negated(values, modulus):
    return tuple((-value) % modulus for value in values)


def matrix_invariants(action):
    gram = ((2, -1), (-1, 2))
    action_transpose = transpose(action)
    return {
        "Frobenius_square": sum(value * value for row in action for value in row),
        "trace": action[0][0] + action[1][1],
        "trace_GA": sum(matmul(gram, action)[i][i] for i in range(2)),
        "trace_AtGA": sum(matmul(matmul(action_transpose, gram), action)[i][i]
                          for i in range(2)),
        "determinant_mod_3": (action[0][0] * action[1][1]
                              - action[0][1] * action[1][0]) % 3,
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 618 source pin changed")
    census = json.loads((root() / "evidence/cyclic-metric-census-v1.json").read_text())
    records = census["discovery_records"]
    finite, hodge = load_finite_hodge()

    path_records = []
    for modulus in (2, 3, 4, 6, 12):
        for dimension in (1, 2, 3, 4, 5):
            action = finite["action_fixture"](modulus, dimension)
            target_action = reverse_action(action)
            for cover_degree in (2, 3, 4):
                source = finite["cyclic_boundaries"](modulus, action, cover_degree)
                target = finite["cyclic_boundaries"](
                    modulus, target_action, cover_degree,
                )
                maps = path_chain_maps(dimension, cover_degree)
                chain_squares = tuple(
                    matmul(target[index], maps[index + 1])
                    == matmul(maps[index], source[index])
                    for index in range(4)
                )
                orthogonal = tuple(
                    matmul(matrix, transpose(matrix)) == identity(len(matrix))
                    for matrix in maps
                )
                source_hodge = hodge["unit_laplacians"](source)
                target_hodge = hodge["unit_laplacians"](target)
                Hodge_squares = tuple(
                    matmul(target_hodge[index], maps[index])
                    == matmul(maps[index], source_hodge[index])
                    for index in range(5)
                )
                path_records.append({
                    "modulus": modulus,
                    "dimension": dimension,
                    "cover_degree": cover_degree,
                    "chain_squares": chain_squares,
                    "orthogonal": orthogonal,
                    "Hodge_squares": Hodge_squares,
                })

    collision_records = []
    persistent_path_pairs = {}
    for modulus in (2, 3):
        per_degree = []
        for cover_degree in range(2, 9):
            rows = [row for row in records
                    if row["lane"] == "rank-two"
                    and row["modulus"] == modulus
                    and row["cover_degree"] == cover_degree]
            groups = defaultdict(list)
            for row in rows:
                groups[row["signature_digest"]].append(row)
            collisions = [group for group in groups.values() if len(group) > 1]
            exact_path_orbits = []
            for group in collisions:
                actions = {flatten(row["action"]) for row in group}
                seed = min(actions)
                path_orbit = {seed, flatten(reverse_action(unflatten(seed)))}
                exact_path_orbits.append(actions == path_orbit)
            pairs = {tuple(sorted(flatten(row["action"]) for row in group))
                     for group in collisions}
            per_degree.append(pairs)
            collision_records.append({
                "modulus": modulus,
                "cover_degree": cover_degree,
                "raw_actions": len(rows),
                "signature_classes": len(groups),
                "collision_groups": len(collisions),
                "maximum_fibre": max((len(group) for group in collisions), default=1),
                "all_collisions_exact_path_orbits": all(exact_path_orbits),
            })
        persistent_path_pairs[modulus] = len(set.intersection(*per_degree))

    rows_by_modulus_action_degree = {}
    representatives = {}
    actions_by_modulus = {}
    for row in records:
        if row["lane"] != "rank-two":
            continue
        modulus = row["modulus"]
        action = flatten(row["action"])
        rows_by_modulus_action_degree[modulus, action, row["cover_degree"]] = row
        representatives[modulus, action] = flatten(
            row["source_annotation"]["similarity_representative"]
        )
        actions_by_modulus.setdefault(modulus, set()).add(action)

    eligible = []
    for modulus in (2, 3):
        for left, right in itertools.combinations(sorted(actions_by_modulus[modulus]), 2):
            left_signed = {
                representatives[modulus, left],
                representatives[modulus, negated(left, modulus)],
            }
            if representatives[modulus, right] in left_signed:
                continue
            rows = tuple((rows_by_modulus_action_degree[modulus, left, degree],
                          rows_by_modulus_action_degree[modulus, right, degree])
                         for degree in range(2, 9))
            trace_torsion_collision = all(
                first["trace_vector"] == second["trace_vector"]
                and first["H2_H3_torsion_order"] == second["H2_H3_torsion_order"]
                for first, second in rows
            )
            higher_separation = any(first["moment_signature"] != second["moment_signature"]
                                    for first, second in rows)
            if trace_torsion_collision and higher_separation:
                eligible.append((modulus, left, right))
    winner_modulus, winner_left_flat, winner_right_flat = min(eligible)
    winner_left = unflatten(winner_left_flat)
    winner_right = unflatten(winner_right_flat)
    winner_rows = tuple(
        (rows_by_modulus_action_degree[winner_modulus, winner_left_flat, degree],
         rows_by_modulus_action_degree[winner_modulus, winner_right_flat, degree])
        for degree in range(2, 9)
    )
    first_separator = next(
        (degree, chain_degree, moment)
        for degree, (left, right) in zip(range(2, 9), winner_rows)
        for chain_degree in range(5)
        for moment in range(1, 4)
        if left["moment_signature"][chain_degree][moment]
        != right["moment_signature"][chain_degree][moment]
    )
    selected = {
        "rule": (
            "lexicographically first raw rank-two pair after the frozen census "
            "that is not signed-similar, has equal H2/H3 torsion order and equal "
            "unit Hodge trace vector for every m=2..8, and differs in a higher moment"
        ),
        "eligible_pairs": len(eligible),
        "modulus": winner_modulus,
        "left": winner_left,
        "right": winner_right,
        "left_similarity_representative": representatives[winner_modulus, winner_left_flat],
        "right_similarity_representative": representatives[winner_modulus, winner_right_flat],
        "left_invariants": matrix_invariants(winner_left),
        "right_invariants": matrix_invariants(winner_right),
        "cover_rows": tuple({
            "cover_degree": degree,
            "torsion_order": left["H2_H3_torsion_order"],
            "trace_vector": left["trace_vector"],
            "left_second_moments": tuple(row[1] for row in left["moment_signature"]),
            "right_second_moments": tuple(row[1] for row in right["moment_signature"]),
        } for degree, (left, right) in zip(range(2, 9), winner_rows)),
        "first_separator": {
            "cover_degree": first_separator[0],
            "chain_degree": first_separator[1],
            "moment_order": first_separator[2] + 1,
        },
    }
    theorem = {
        "path_symmetry": "for J_d the path reversal, C(A) and C(J_d A J_d) are orthogonally chain-isomorphic in every cyclic cover",
        "chain_map": "(I,diag(-I,I),-J_(d+1),diag(J_d,J_d),J_d), tensored with I_m",
        "bounded_fibres": "every full four-moment collision in the F2/F3 rank-two census is exactly a path-reversal orbit",
        "trace_classifier": "unit trace vectors depend only on ||A||_F^2, tr(A), tr(GA), and tr(A^T G A) at fixed N,d,m>1",
        "selected_collision": "two nonsigned-similar F3 actions share those four contractions and all finite-cover torsion/trace observations",
        "selected_separator": "the second Hodge moment separates them, hence their unit spectra differ",
        "scope": "bounded collision classification is not promoted as a global completeness theorem",
    }
    checks = {
        "seventy_five_path_controls": len(path_records) == 75,
        "all_path_chain_squares": all(all(row["chain_squares"]) for row in path_records),
        "all_path_maps_orthogonal": all(all(row["orthogonal"]) for row in path_records),
        "all_path_Hodge_squares": all(all(row["Hodge_squares"]) for row in path_records),
        "fourteen_collision_panels": len(collision_records) == 14,
        "all_bounded_collisions_path_orbits": all(row["all_collisions_exact_path_orbits"]
                                                    for row in collision_records),
        "F2_six_persistent_path_pairs": persistent_path_pairs[2] == 6,
        "F3_thirty_six_persistent_path_pairs": persistent_path_pairs[3] == 36,
        "four_property_eligible_pairs": len(eligible) == 4,
        "winner_is_F3": winner_modulus == 3,
        "winner_is_nonsigned_similar": selected["left_similarity_representative"]
        not in (selected["right_similarity_representative"],
                representatives[3, negated(winner_right_flat, 3)]),
        "winner_contractions_equal": all(
            selected["left_invariants"][key] == selected["right_invariants"][key]
            for key in ("Frobenius_square", "trace", "trace_GA", "trace_AtGA")
        ),
        "winner_determinants_differ": selected["left_invariants"]["determinant_mod_3"]
        != selected["right_invariants"]["determinant_mod_3"],
        "all_winner_torsion_trace_rows_collide": all(
            left["H2_H3_torsion_order"] == right["H2_H3_torsion_order"]
            and left["trace_vector"] == right["trace_vector"]
            for left, right in winner_rows
        ),
        "first_separator_second_moment": selected["first_separator"]
        == {"cover_degree": 2, "chain_degree": 2, "moment_order": 2},
        "candidate_selected_only_after_property": census["grammar"]["candidate"] is None
        and selected["rule"].startswith("lexicographically first"),
        "bounded_completeness_not_claimed": theorem["scope"].startswith("bounded"),
    }
    payload = {
        "format_version": "Coh_poly/cyclic-metric-tournament/v1",
        "identifier": "Coh_poly/work618-cyclic-metric-tournament-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem": theorem,
        "path_controls": path_records,
        "collision_records": collision_records,
        "persistent_path_pairs": persistent_path_pairs,
        "selected": selected,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    path_controls: int
    collision_panels: int
    eligible_pairs: int
    checks: int
    passed: int
    failures: int
    path_reversal_isometric: bool
    all_bounded_collisions_explained: bool
    winner_modulus: int
    winner_trace_collides_all_covers: bool
    winner_second_moment_separates: bool
    global_completeness_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    checks, selected = payload["checks"], payload["selected"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["path_controls"]), len(payload["collision_records"]),
        selected["eligible_pairs"], payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed),
        checks["all_path_chain_squares"] and checks["all_path_Hodge_squares"],
        checks["all_bounded_collisions_path_orbits"], selected["modulus"],
        checks["all_winner_torsion_trace_rows_collide"],
        checks["first_separator_second_moment"], False,
        "path-reversal-is-an-all-rank-orthogonal-symmetry-of-the-standard-presentation-and-explains-every-full-moment-collision-in-the-bounded-rank-two-panel-while-the-property-selected-F3-pair-proves-that-finite-cover-torsion-and-all-unit-traces-can-collide-between-distinct-orientation-free-types-before-the-second-Hodge-moment-separates-them",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.path_controls == 75,
        report.collision_panels == 14,
        report.eligible_pairs == 4,
        report.checks == report.passed == 17,
        report.path_reversal_isometric,
        report.all_bounded_collisions_explained,
        report.winner_modulus == 3,
        report.winner_trace_collides_all_covers,
        report.winner_second_moment_separates,
        not report.global_completeness_claimed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 618 cyclic metric tournament")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
