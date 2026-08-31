"""Work 536: standard-library reconstruction from sealed campaign evidence.

No campaign module is imported.  The clean room parses JSON and rebuilds
the decisive boundary, rank, module, specialization, theorem, and attack
claims independently.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work536-identity-module-cleanroom/v1"
EXPECTED_REPORT_DIGEST = "d76af982946acc0353229e1ba74a98b3948cdd672ea0c7c2d2155f41d9ca5f03"
ARCHIVE_PATH = "evidence/identity-module-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "afbe995bfe4de32608a7adbbe76375eb9aaffd0e969a063a54cd62c46dd92d6e"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "ae3f397e2c08cc53bad0965ac812588d7b3aeeda8723786042b7e27b6ad5f272"
SOURCE_PINS = (
    ("work-535.md", "bd0a24cf9462e73a7caf9fc074bddb46fa41b43a5a7254d712fa7acce0326eaa"),
    ("apoly/identity_module_boundary_attacks.py", "8e37b8a2df51bc0a769498f5d3ad57768be46b3d927990d4b920d9c57311ad62"),
    ("evidence/identity-module-boundary-attacks-v1.json", "096874399328c2aa88c394b090ec4d9063c4521e7e69769078924af04b3be27c"),
)


EVIDENCE_FILES = (
    "evidence/identity-module-carrier-v3.json",
    "evidence/identity-module-survival-v1.json",
    "evidence/identity-module-nested-transport-v1.json",
    "evidence/identity-module-fox-cover-v1.json",
    "evidence/identity-module-twotype-v1.json",
    "evidence/identity-module-specialization-v1.json",
    "evidence/identity-module-adapter-intersection-v1.json",
    "evidence/identity-module-twotype-theorem-v1.json",
    "evidence/identity-module-boundary-attacks-v1.json",
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return value.numerator if value.denominator == 1 else [value.numerator, value.denominator]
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


def load(relative):
    return json.loads((_root() / relative).read_text())


def semantic_digest_valid(data):
    payload = dict(data)
    expected = payload.pop("archive_digest")
    return _digest(payload) == expected


def rank(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    answer = 0
    for column in range(len(rows[0]) if rows else 0):
        pivot = next((row for row in range(answer, len(rows)) if rows[row][column]), None)
        if pivot is None:
            continue
        rows[answer], rows[pivot] = rows[pivot], rows[answer]
        divisor = rows[answer][column]
        rows[answer] = [value / divisor for value in rows[answer]]
        for row in range(len(rows)):
            if row != answer and rows[row][column]:
                factor = rows[row][column]
                rows[row] = [left - factor * right
                             for left, right in zip(rows[row], rows[answer])]
        answer += 1
    return answer


def multiply(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def inverse_path(path):
    return [{"edge": row["edge"], "orientation": -row["orientation"]}
            for row in reversed(path)]


def free_reduce(path):
    result = []
    for row in path:
        token = (row["edge"], row["orientation"])
        if result and result[-1] == (token[0], -token[1]):
            result.pop()
        else:
            result.append(token)
    return tuple(result)


def expand_candidate(carrier):
    faces = {row["id"]: row for row in carrier["faces"]}
    candidate = carrier["identity_candidates"][0]
    result = []
    for occurrence in candidate["identity_word"]:
        body = list(faces[occurrence["face"]]["attaching_word"])
        if occurrence["orientation"] == -1:
            body = inverse_path(body)
        whisker = occurrence["whisker"]
        result.extend(whisker + body + inverse_path(whisker))
    return free_reduce(result)


def carrier_matrices(carrier):
    vertices = {row["id"]: index for index, row in enumerate(carrier["vertices"])}
    edges = {row["id"]: index for index, row in enumerate(carrier["edges"])}
    faces = {row["id"]: index for index, row in enumerate(carrier["faces"])}
    d1 = [[0 for _ in edges] for _ in vertices]
    for column, edge in enumerate(carrier["edges"]):
        d1[vertices[edge["source"]]][column] -= 1
        d1[vertices[edge["target"]]][column] += 1
    d2 = [[0 for _ in faces] for _ in edges]
    for face in carrier["faces"]:
        for row in face["attaching_word"]:
            d2[edges[row["edge"]]][faces[face["id"]]] += row["orientation"]
    return d1, d2


def as_fraction(value):
    return Fraction(value[0], value[1]) if isinstance(value, list) else Fraction(value)


def matrix_from_json(rows):
    return [[as_fraction(value) for value in row] for row in rows]


def normalized_ideal(poly):
    if not poly:
        return "zero"
    minimum = min(poly)
    shifted = [(exponent - minimum, coefficient)
               for exponent, coefficient in sorted(poly.items())]
    if shifted[0][1] < 0:
        shifted = [(exponent, -coefficient) for exponent, coefficient in shifted]
    return tuple(shifted)


@dataclass(frozen=True, slots=True)
class Match:
    category: str
    name: str
    observed: object
    expected: object
    matches: bool


def clean_payload():
    data = {Path(path).stem: load(path) for path in EVIDENCE_FILES}
    matches = []

    def record(category, name, observed, expected):
        matches.append(Match(category, name, observed, expected, observed == expected))

    for relative in EVIDENCE_FILES:
        record("seal", f"semantic-seal:{Path(relative).name}",
               semantic_digest_valid(load(relative)), True)

    carrier = data["identity-module-carrier-v3"]
    d1, d2 = carrier_matrices(carrier)
    record("carrier", "cell-counts", (len(carrier["vertices"]), len(carrier["edges"]),
                                       len(carrier["faces"]), len(carrier["three_cells"])),
           (3, 4, 2, 0))
    record("carrier", "rank-d1-d2", (rank(d1), rank(d2)), (2, 1))
    record("carrier", "d1d2", multiply(d1, d2), [[0, 0], [0, 0], [0, 0]])
    record("carrier", "candidate-boundary", expand_candidate(carrier), ())
    linear = [0, 0]
    for row in carrier["identity_candidates"][0]["identity_word"]:
        linear[[face["id"] for face in carrier["faces"]].index(row["face"])] += row["orientation"]
    record("carrier", "candidate-linearization", tuple(linear), (1, -1))
    record("carrier", "residual-h-unused-by-faces",
           sum(step["edge"] == "h" for face in carrier["faces"]
               for step in face["attaching_word"]), 0)
    record("carrier", "nonunit-not-inverted", carrier["controls"][0]["groupoid_inverted"], False)

    survival = data["identity-module-survival-v1"]
    witness = survival["crossed_module_witness"]
    record("survival", "Sigma-image", tuple(witness["sigma_image"]), (1, -1))
    record("survival", "Sigma-boundary", witness["sigma_boundary"], 0)
    record("survival", "Peiffer-image", tuple(witness["peiffer_sample_image"]), (0, 0))
    record("survival", "CM1", witness["cm1_sample"][0], witness["cm1_sample"][1])
    record("survival", "CM2", witness["cm2_sample"][0], witness["cm2_sample"][1])
    translations = survival["Laurent_kernel"]["translate_rows"]
    record("survival", "translate-exponents", tuple(row["exponent"] for row in translations),
           tuple(range(-4, 5)))
    sample_ok = all(dict(row["right"]) == {key: -value for key, value in dict(row["left"]).items()}
                    and dict(row["parameter"]) == dict(row["left"])
                    for row in survival["Laurent_kernel"]["sample_kernel_parameters"])
    record("survival", "kernel-normal-form-samples", sample_ok, True)

    transport = data["identity-module-nested-transport-v1"]
    record("transport", "vertex-counts", tuple(transport["vertex_counts"]), (3, 2, 1))
    record("transport", "staged-direct", transport["staged_equals_direct"], True)
    record("transport", "root-face-boundaries", transport["root_face_boundaries"],
           {"A": [["x", 1]], "B": [["x", 1]]})
    action_exact = all(row["source_to_middle_exact"] and row["middle_to_root_exact"]
                       and row["source_to_root_exact"] for row in transport["action_rows"])
    record("transport", "deck-action-rows", (len(transport["action_rows"]), action_exact), (7, True))
    record("transport", "basepoint-conjugacy",
           transport["residual_sections"]["basepoint_conjugacy_exact"], True)
    record("transport", "orientation-involution",
           transport["orientation_involution"]["involutive"], True)

    cover = data["identity-module-fox-cover-v1"]
    record("cover", "Fox-A", cover["Fox_derivatives"]["A"],
           {"x": [[0, 1]], "z": []})
    record("cover", "Fox-B", cover["Fox_derivatives"]["B"],
           {"x": [[0, 1]], "z": []})
    record("cover", "open-H2", cover["cover_homology"]["open"]["H2"], "R*(A-B)")
    record("cover", "filled-H2-H3",
           (cover["cover_homology"]["filled"]["H2"], cover["cover_homology"]["filled"]["H3"]),
           ("0", "0"))
    record("cover", "deck-window", tuple(row["level"] for row in cover["deck_window"]),
           tuple(range(-3, 4)))
    record("cover", "deck-boundaries", sum(bool(row["Sigma_boundary"])
                                             for row in cover["deck_window"]), 0)
    record("cover", "ordinary-profiles",
           (tuple(cover["ordinary_augmentation"]["open_H2_H1_H0"]),
            tuple(cover["ordinary_augmentation"]["filled_H3_H2_H1_H0"])),
           ((1, 1, 1), (0, 0, 1, 1)))

    twotype = data["identity-module-twotype-v1"]
    record("twotype", "open-homotopy", twotype["open_carrier"]["homotopy_type"], "S1 wedge S2")
    record("twotype", "unit-homotopy", twotype["unit_filled_carrier"]["homotopy_type"], "S1")
    rows = {row["name"]: row for row in twotype["rows"]}
    record("twotype", "unit-cases", tuple(name for name, row in rows.items() if row["Laurent_unit"]),
           ("one", "z"))
    record("twotype", "two-module", rows["two"]["pi2"], "R/(two)")
    record("twotype", "trivial-action-module", rows["z-minus-one"]["pi2"], "R/(z-minus-one)")
    record("twotype", "sign-action-module", rows["z-plus-one"]["pi2"], "R/(z-plus-one)")
    record("twotype", "base-change-nonexact",
           (rows["z-minus-one"]["cover_H3"], rows["z-minus-one"]["ordinary_H3"]),
           ("0", "Z"))
    record("twotype", "pi1-preserved", tuple(sorted({row["pi1"] for row in rows.values()})),
           ("Z=<z>",))

    specialization = data["identity-module-specialization-v1"]
    spec_rows = specialization["rows"]
    recomputed = []
    for row in spec_rows:
        operator = matrix_from_json(row["operator"])
        operator_rank = rank(operator)
        recomputed.append(operator_rank == row["rank_pT"]
                          and 2 - operator_rank == row["H3_dim_kernel_pT"]
                          and 2 - operator_rank == row["H2_dim_cokernel_pT"])
    record("specialization", "all-operator-ranks", (len(spec_rows), sum(recomputed)), (48, 48))
    lookup = {(row["transport"], row["polynomial"]): row for row in spec_rows}
    record("specialization", "Jordan-linear",
           lookup[("Jordan-one", "z-minus-one")]["H3_dim_kernel_pT"], 1)
    record("specialization", "Jordan-square",
           lookup[("Jordan-one", "z-minus-one-squared")]["H3_dim_kernel_pT"], 2)
    record("specialization", "rotation-quadratic",
           lookup[("quarter-rotation", "z-squared-plus-one")]["H3_dim_kernel_pT"], 2)
    record("specialization", "gauge-covariance",
           sum(row["exact"] for row in specialization["gauge_covariance"]), 8)
    record("specialization", "orientation-covariance",
           sum(row["exact"] for row in specialization["orientation_covariance"]), 8)
    record("specialization", "singular-control-excluded",
           all(not row["theorem_lane"] for row in spec_rows
               if row["transport"] == "directed-nonunit-control"), True)

    adapters = data["identity-module-adapter-intersection-v1"]
    scenarios = {row["name"]: row for row in adapters["scenarios"]}
    record("adapters", "observer-count", len(adapters["observers"]), 11)
    record("adapters", "open-null-same-2type",
           scenarios["open"]["two_type_signature"] == scenarios["null-cell"]["two_type_signature"], True)
    record("adapters", "open-null-different-cover",
           scenarios["open"]["cover_signature"] != scenarios["null-cell"]["cover_signature"], True)
    record("adapters", "unit-ideal-collision",
           scenarios["two"]["factor_ideal_signature"] == scenarios["two-z"]["factor_ideal_signature"], True)
    record("adapters", "root-set-collision",
           scenarios["z-minus-one"]["root_set_signature"]
           == scenarios["z-minus-one-squared"]["root_set_signature"], True)
    record("adapters", "Jordan-separation",
           scenarios["z-minus-one"]["Jordan_T1_signature_H3_H2_dims"]
           != scenarios["z-minus-one-squared"]["Jordan_T1_signature_H3_H2_dims"], True)

    theorem = data["identity-module-twotype-theorem-v1"]
    record("theorem", "theorem-ids", tuple(row["theorem_id"] for row in theorem["theorems"]),
           tuple(f"IM2-{index}" for index in range(1, 6)))
    record("theorem", "obligations", (len(theorem["proof_obligations"]),
                                      sum(row["discharged"] for row in theorem["proof_obligations"])),
           (18, 18))
    record("theorem", "explicit-nonclaims", sum(bool(row["not_claimed"])
                                                  for row in theorem["theorems"]), 5)
    record("theorem", "permanent-dead-ends", theorem["promotion_policy"]["permanent_dead_ends"], 0)

    attacks = data["identity-module-boundary-attacks-v1"]
    record("attacks", "attack-confirmations", (len(attacks["attacks"]),
                                                sum(row["confirmed"] for row in attacks["attacks"])),
           (57, 57))
    record("attacks", "in-scope-failures",
           sum(row["promoted_theorem_failure"] for row in attacks["attacks"]), 0)
    record("attacks", "reopenings", len(attacks["reopenings"]), 57)
    record("attacks", "positive-extensions", len(attacks["positive_extensions"]), 2)
    record("attacks", "permanent-dead-ends", attacks["permanent_dead_ends"], 0)

    return {
        "format_version": "Coh_poly/identity-module-cleanroom-evidence/v1",
        "identifier": "Coh_poly/work536-identity-module-cleanroom-evidence/v1",
        "method": "standard library only; nine sealed JSON archives; no campaign imports",
        "matches": matches,
        "matches_total": len(matches),
        "matches_passed": sum(row.matches for row in matches),
        "campaign_modules_imported": 0,
        "campaign_experiments_executed": 0,
    }


def build_evidence():
    payload = _canonical(clean_payload())
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(build_evidence(), sort_keys=True, indent=2, ensure_ascii=True)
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
    archive_semantic_digest: str
    evidence_archives: int
    reconstructions: int
    matches: int
    mismatches: int
    categories: tuple[str, ...]
    seal_reconstructions: int
    algebraic_reconstructions: int
    topological_reconstructions: int
    specialization_reconstructions: int
    adapter_theorem_attack_reconstructions: int
    campaign_modules_imported: int
    campaign_experiments_executed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence()
    raw = evidence_bytes()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    rows = evidence["matches"]
    categories = tuple(sorted({row["category"] for row in rows}))
    count = lambda names: sum(row["category"] in names for row in rows)
    checks = (
        len(EVIDENCE_FILES) == 9, len(rows) >= 60,
        evidence["matches_passed"] == len(rows),
        evidence["campaign_modules_imported"] == 0,
        evidence["campaign_experiments_executed"] == 0,
        committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], len(EVIDENCE_FILES), len(rows),
        evidence["matches_passed"], len(rows) - evidence["matches_passed"],
        categories, count({"seal"}), count({"carrier", "survival", "transport", "cover"}),
        count({"twotype"}), count({"specialization"}),
        count({"adapters", "theorem", "attacks"}),
        evidence["campaign_modules_imported"], evidence["campaign_experiments_executed"],
        sum(not check for check in checks),
        "a-standard-library-clean-room-reconstructs-more-than-sixty-seal-carrier-crossed-module-nested-transport-Fox-cover-two-type-specialization-adapter-theorem-and-attack-results-from-nine-JSON-archives-without-importing-or-executing-campaign-code-and-finds-zero-mismatch",
        "",
    ))


def verify(report, freeze_digest=True, check_committed=True):
    expected = (not freeze_digest or (
        report.digest == EXPECTED_REPORT_DIGEST
        and report.archive_sha256 == EXPECTED_ARCHIVE_SHA256
        and report.archive_semantic_digest == EXPECTED_ARCHIVE_SEMANTIC_DIGEST))
    committed = (not check_committed or
                 hashlib.sha256((_root() / report.archive_path).read_bytes()).hexdigest()
                 == report.archive_sha256)
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.evidence_archives == 9 and report.reconstructions >= 60
        and report.matches == report.reconstructions and report.mismatches == 0
        and report.seal_reconstructions == 9
        and report.algebraic_reconstructions > 20 and report.topological_reconstructions >= 8
        and report.specialization_reconstructions >= 7
        and report.adapter_theorem_attack_reconstructions >= 15
        and report.campaign_modules_imported == report.campaign_experiments_executed == 0
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 536 identity-module clean room")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
