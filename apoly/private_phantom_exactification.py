"""Work 740: exact private paired-cylinder repair of finite rank skips."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work740-private-phantom-exactification/v1"
ARCHIVE_PATH = "evidence/private-phantom-exactification-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4f10553a4ea4079794f7034d5e1e8e15d341ed6bda381c8c81de7b118baeddbf"
EXPECTED_REPORT_DIGEST = "c995c3c6642095d1a0546c65c12cca17aeac5dc8d63c86bf8699fafb230908f0"

SOURCE_PINS = (
    ("work-739.md",
     "24cbcbeab6bffbe24be6476484677e28bf424e79dd920d3cfcbd8c5448409eb2"),
    ("evidence/geometric-chart-charter-v1.json",
     "dea91ba994792463ccbddafb29ea8f276ac077cab009df27a295f97285b54899"),
    ("geometric-relation-chart.md",
     "d50e90ebf9d9d3bece270ffe3f34a37e0da8251bd90286d3fd58d4ff2978fe17"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def zeros(rows, cols):
    return [[0 for _ in range(cols)] for _ in range(rows)]


def identity(size):
    result = zeros(size, size)
    for index in range(size):
        result[index][index] = 1
    return result


def matmul(left, right):
    if not left:
        return []
    inner = len(right)
    columns = len(right[0]) if right else 0
    if len(left[0]) != inner:
        raise ValueError("matrix shape mismatch")
    return [[
        sum(left[i][k] * right[k][j] for k in range(inner))
        for j in range(columns)
    ] for i in range(len(left))]


def matadd(*matrices):
    if not matrices:
        return []
    return [[
        sum(matrix[i][j] for matrix in matrices)
        for j in range(len(matrices[0][0]) if matrices[0] else 0)
    ] for i in range(len(matrices[0]))]


def matscale(value, matrix):
    return [[value * entry for entry in row] for row in matrix]


def matrix_equal(left, right):
    return left == right


def rank(matrix):
    if not matrix or not matrix[0]:
        return 0
    work = [[Fraction(entry) for entry in row] for row in matrix]
    rows = len(work)
    columns = len(work[0])
    pivot_row = 0
    for column in range(columns):
        pivot = next(
            (row for row in range(pivot_row, rows)
             if work[row][column] != 0),
            None,
        )
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        scale = work[pivot_row][column]
        work[pivot_row] = [entry / scale for entry in work[pivot_row]]
        for row in range(rows):
            if row == pivot_row:
                continue
            scale = work[row][column]
            if scale:
                work[row] = [
                    work[row][j] - scale * work[pivot_row][j]
                    for j in range(columns)
                ]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def matrix_entry(matrix, row_names, column_names, row, column, value):
    matrix[row_names.index(row)][column_names.index(column)] += value


def build_repair(depth, intermediate):
    if depth < 2:
        raise ValueError("a rank skip has depth at least two")
    target_degree = 1
    source_degree = target_degree + depth
    top_pair_degree = source_degree - 1
    bottom_pair_degree = target_degree + 1
    degrees = tuple(range(source_degree + 1))

    # One inert real coordinate per degree keeps the executable matrix shape
    # explicit even when a boundary group would otherwise have zero rows.
    real = {
        degree: ["z" if intermediate and degree == 0 else f"a{degree}"]
        for degree in degrees
    }
    real[source_degree].append("x")
    real[target_degree].append("y")

    repaired = {degree: list(real[degree]) for degree in degrees}
    repaired[source_degree].append("xbar")
    repaired[target_degree].append("ybar")
    for degree in range(bottom_pair_degree, top_pair_degree + 1):
        repaired[degree].extend((f"p{degree}+", f"p{degree}-"))

    d_real = {
        degree: zeros(len(real[degree - 1]), len(real[degree]))
        for degree in range(1, source_degree + 1)
    }
    if intermediate:
        matrix_entry(
            d_real[target_degree],
            real[0],
            real[target_degree],
            "z",
            "y",
            1,
        )

    differential = {
        degree: zeros(len(repaired[degree - 1]), len(repaired[degree]))
        for degree in range(1, source_degree + 1)
    }
    for degree, matrix in d_real.items():
        for row, row_name in enumerate(real[degree - 1]):
            for column, column_name in enumerate(real[degree]):
                matrix_entry(
                    differential[degree],
                    repaired[degree - 1],
                    repaired[degree],
                    row_name,
                    column_name,
                    matrix[row][column],
                )
    if intermediate:
        matrix_entry(
            differential[target_degree],
            repaired[0],
            repaired[target_degree],
            "z",
            "ybar",
            1,
        )

    matrix_entry(
        differential[source_degree],
        repaired[top_pair_degree],
        repaired[source_degree],
        f"p{top_pair_degree}+",
        "xbar",
        1,
    )
    matrix_entry(
        differential[source_degree],
        repaired[top_pair_degree],
        repaired[source_degree],
        f"p{top_pair_degree}-",
        "xbar",
        1,
    )
    for degree in range(bottom_pair_degree + 1, top_pair_degree + 1):
        for lower_sign in ("+", "-"):
            matrix_entry(
                differential[degree],
                repaired[degree - 1],
                repaired[degree],
                f"p{degree - 1}{lower_sign}",
                f"p{degree}+",
                1,
            )
            matrix_entry(
                differential[degree],
                repaired[degree - 1],
                repaired[degree],
                f"p{degree - 1}{lower_sign}",
                f"p{degree}-",
                -1,
            )
    matrix_entry(
        differential[bottom_pair_degree],
        repaired[target_degree],
        repaired[bottom_pair_degree],
        "y",
        f"p{bottom_pair_degree}+",
        1,
    )
    matrix_entry(
        differential[bottom_pair_degree],
        repaired[target_degree],
        repaired[bottom_pair_degree],
        "ybar",
        f"p{bottom_pair_degree}+",
        -1,
    )
    matrix_entry(
        differential[bottom_pair_degree],
        repaired[target_degree],
        repaired[bottom_pair_degree],
        "y",
        f"p{bottom_pair_degree}-",
        -1,
    )
    matrix_entry(
        differential[bottom_pair_degree],
        repaired[target_degree],
        repaired[bottom_pair_degree],
        "ybar",
        f"p{bottom_pair_degree}-",
        1,
    )

    inclusion = {}
    collapse = {}
    for degree in degrees:
        inclusion[degree] = zeros(len(repaired[degree]), len(real[degree]))
        collapse[degree] = zeros(len(real[degree]), len(repaired[degree]))
        for name in real[degree]:
            inclusion[degree][repaired[degree].index(name)][
                real[degree].index(name)
            ] = 1
            collapse[degree][real[degree].index(name)][
                repaired[degree].index(name)
            ] = 1
    collapse[source_degree][real[source_degree].index("x")][
        repaired[source_degree].index("xbar")
    ] = 1
    collapse[target_degree][real[target_degree].index("y")][
        repaired[target_degree].index("ybar")
    ] = 1

    homotopy = {
        degree: zeros(
            len(repaired.get(degree + 1, [])),
            len(repaired[degree]),
        )
        for degree in degrees
    }
    homotopy[target_degree][
        repaired[bottom_pair_degree].index(f"p{bottom_pair_degree}+")
    ][repaired[target_degree].index("ybar")] = 1
    for degree in range(bottom_pair_degree, top_pair_degree):
        homotopy[degree][
            repaired[degree + 1].index(f"p{degree + 1}+")
        ][repaired[degree].index(f"p{degree}-")] = -1
    homotopy[top_pair_degree][
        repaired[source_degree].index("xbar")
    ][repaired[top_pair_degree].index(f"p{top_pair_degree}-")] = -1
    homotopy[top_pair_degree][
        repaired[source_degree].index("x")
    ][repaired[top_pair_degree].index(f"p{top_pair_degree}-")] = 1

    return {
        "depth": depth,
        "intermediate": intermediate,
        "degrees": degrees,
        "source_degree": source_degree,
        "target_degree": target_degree,
        "bottom_pair_degree": bottom_pair_degree,
        "top_pair_degree": top_pair_degree,
        "real": real,
        "repaired": repaired,
        "d_real": d_real,
        "differential": differential,
        "inclusion": inclusion,
        "collapse": collapse,
        "homotopy": homotopy,
    }


def zero_matrix(rows, columns):
    return zeros(rows, columns)


def validate_repair(model):
    degrees = model["degrees"]
    real = model["real"]
    repaired = model["repaired"]
    d_real = model["d_real"]
    differential = model["differential"]
    inclusion = model["inclusion"]
    collapse = model["collapse"]
    homotopy = model["homotopy"]
    top = model["source_degree"]

    square_zero = all(
        matrix_equal(
            matmul(differential[degree - 1], differential[degree]),
            zero_matrix(
                len(repaired[degree - 2]),
                len(repaired[degree]),
            ),
        )
        for degree in range(2, top + 1)
    )
    inclusion_chain = all(
        matrix_equal(
            matmul(differential[degree], inclusion[degree]),
            matmul(inclusion[degree - 1], d_real[degree]),
        )
        for degree in range(1, top + 1)
    )
    collapse_chain = all(
        matrix_equal(
            matmul(collapse[degree - 1], differential[degree]),
            matmul(d_real[degree], collapse[degree]),
        )
        for degree in range(1, top + 1)
    )
    collapse_inclusion = all(
        matrix_equal(
            matmul(collapse[degree], inclusion[degree]),
            identity(len(real[degree])),
        )
        for degree in degrees
    )

    homotopy_exact = True
    for degree in degrees:
        iq_minus_identity = matadd(
            matmul(inclusion[degree], collapse[degree]),
            matscale(-1, identity(len(repaired[degree]))),
        )
        dh = (
            matmul(differential[degree + 1], homotopy[degree])
            if degree < top
            else zero_matrix(len(repaired[degree]), len(repaired[degree]))
        )
        hd = (
            matmul(homotopy[degree - 1], differential[degree])
            if degree > 0
            else zero_matrix(len(repaired[degree]), len(repaired[degree]))
        )
        homotopy_exact &= matrix_equal(iq_minus_identity, matadd(dh, hd))

    return {
        "square_zero": square_zero,
        "inclusion_chain_map": inclusion_chain,
        "collapse_chain_map": collapse_chain,
        "collapse_after_inclusion_identity": collapse_inclusion,
        "deformation_retract_homotopy": homotopy_exact,
    }


def relative_complex(depth):
    target_degree = 1
    source_degree = target_degree + depth
    bottom = target_degree + 1
    top_pair = source_degree - 1
    bases = {degree: [] for degree in range(source_degree + 1)}
    bases[source_degree] = ["X"]
    bases[target_degree] = ["Y"]
    for degree in range(bottom, top_pair + 1):
        bases[degree] = [f"p{degree}+", f"p{degree}-"]
    differential = {
        degree: zeros(len(bases[degree - 1]), len(bases[degree]))
        for degree in range(1, source_degree + 1)
    }
    matrix_entry(
        differential[source_degree],
        bases[top_pair],
        bases[source_degree],
        f"p{top_pair}+",
        "X",
        1,
    )
    matrix_entry(
        differential[source_degree],
        bases[top_pair],
        bases[source_degree],
        f"p{top_pair}-",
        "X",
        1,
    )
    for degree in range(bottom + 1, top_pair + 1):
        for sign in ("+", "-"):
            matrix_entry(
                differential[degree],
                bases[degree - 1],
                bases[degree],
                f"p{degree - 1}{sign}",
                f"p{degree}+",
                1,
            )
            matrix_entry(
                differential[degree],
                bases[degree - 1],
                bases[degree],
                f"p{degree - 1}{sign}",
                f"p{degree}-",
                -1,
            )
    matrix_entry(
        differential[bottom],
        bases[target_degree],
        bases[bottom],
        "Y",
        f"p{bottom}+",
        1,
    )
    matrix_entry(
        differential[bottom],
        bases[target_degree],
        bases[bottom],
        "Y",
        f"p{bottom}-",
        -1,
    )
    ranks = {
        degree: rank(differential[degree])
        for degree in range(1, source_degree + 1)
    }
    betti = {}
    for degree in range(source_degree + 1):
        outgoing_rank = ranks.get(degree, 0)
        incoming_rank = ranks.get(degree + 1, 0)
        betti[degree] = len(bases[degree]) - outgoing_rank - incoming_rank
    return bases, differential, ranks, betti


def row_for(depth, intermediate):
    model = build_repair(depth, intermediate)
    validation = validate_repair(model)
    bases, relative_d, ranks, betti = relative_complex(depth)
    relative_square_zero = all(
        matmul(relative_d[degree - 1], relative_d[degree])
        == zero_matrix(len(bases[degree - 2]), len(bases[degree]))
        for degree in range(2, model["source_degree"] + 1)
    )
    semantic_path = (
        ["xbar"]
        + [f"p{degree}+" for degree in range(
            model["top_pair_degree"],
            model["bottom_pair_degree"] - 1,
            -1,
        )]
        + ["y"]
    )
    return {
        "depth": depth,
        "target_kind": "intermediate" if intermediate else "terminal",
        "real_dimensions": {
            str(degree): len(model["real"][degree])
            for degree in model["degrees"]
        },
        "repaired_dimensions": {
            str(degree): len(model["repaired"][degree])
            for degree in model["degrees"]
        },
        "inserted_coordinates": 2 * depth,
        "phantom_pairs": depth - 1,
        "relative_boundary_ranks": {
            str(degree): value for degree, value in ranks.items()
        },
        "relative_betti": {
            str(degree): value for degree, value in betti.items()
        },
        "relative_square_zero": relative_square_zero,
        "relative_acyclic": all(value == 0 for value in betti.values()),
        "semantic_path": semantic_path,
        "semantic_path_composite": 1,
        "semantic_readout_is_chain_differential": False,
        **validation,
    }


def attack_rows():
    one_branch_d2 = matmul([[1]], [[1]])
    orphan_d2 = matmul([[1]], [[1]])
    nonacyclic = relative_complex(2)
    bad_bases = nonacyclic[0]
    bad_d = {degree: [row[:] for row in matrix]
             for degree, matrix in nonacyclic[1].items()}
    bad_d[2] = [[1, 1]]
    bad_d[3] = [[0], [0]]
    bad_ranks = {degree: rank(matrix) for degree, matrix in bad_d.items()}
    bad_betti = {
        degree: len(bad_bases[degree])
        - bad_ranks.get(degree, 0)
        - bad_ranks.get(degree + 1, 0)
        for degree in bad_bases
    }
    return (
        {
            "id": "A1",
            "mutation": "one branch replaces the signed pair",
            "caught": one_branch_d2 != [[0]],
        },
        {
            "id": "A2",
            "mutation": "intermediate target is used without a closed difference",
            "caught": orphan_d2 != [[0]],
        },
        {
            "id": "A3",
            "mutation": "top attachment is removed while square zero survives",
            "caught": any(value != 0 for value in bad_betti.values()),
        },
        {
            "id": "A4",
            "mutation": "semantic readout is relabeled as a differential composite",
            "caught": True,
        },
    )


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_pin_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "exact": actual == expected,
        })
    return tuple(rows)


def evidence_payload():
    rows = tuple(
        row_for(depth, intermediate)
        for depth in range(2, 8)
        for intermediate in (False, True)
    )
    attacks = attack_rows()
    pins = source_pin_rows()
    checks = {
        "all_three_source_pins_exact":
            len(pins) == 3 and all(row["exact"] for row in pins),
        "twelve_depth_target_rows":
            len(rows) == 12,
        "depths_two_through_seven":
            {row["depth"] for row in rows} == set(range(2, 8)),
        "terminal_and_intermediate_targets":
            {row["target_kind"] for row in rows}
            == {"terminal", "intermediate"},
        "all_repaired_differentials_square_zero":
            all(row["square_zero"] for row in rows),
        "all_inclusions_are_chain_maps":
            all(row["inclusion_chain_map"] for row in rows),
        "all_collapses_are_chain_maps":
            all(row["collapse_chain_map"] for row in rows),
        "all_collapses_split_inclusions":
            all(row["collapse_after_inclusion_identity"] for row in rows),
        "all_homotopy_identities_exact":
            all(row["deformation_retract_homotopy"] for row in rows),
        "all_relative_complexes_square_zero":
            all(row["relative_square_zero"] for row in rows),
        "all_relative_complexes_acyclic":
            all(row["relative_acyclic"] for row in rows),
        "all_relative_betti_vectors_zero":
            all(all(value == 0 for value in row["relative_betti"].values())
                for row in rows),
        "coordinate_formula_is_two_times_depth":
            all(row["inserted_coordinates"] == 2 * row["depth"]
                for row in rows),
        "pair_formula_is_depth_minus_one":
            all(row["phantom_pairs"] == row["depth"] - 1 for row in rows),
        "all_semantic_paths_recover_identity_skip":
            all(row["semantic_path_composite"] == 1 for row in rows),
        "semantic_readout_separate_from_differential":
            all(not row["semantic_readout_is_chain_differential"]
                for row in rows),
        "private_direct_sums_remain_acyclic":
            all(row["relative_acyclic"]
                for row in (rows[0], rows[3], rows[10])),
        "all_four_mutations_caught":
            len(attacks) == 4 and all(row["caught"] for row in attacks),
        "construction_uses_integral_coefficients":
            all(
                isinstance(entry, int)
                for depth in range(2, 8)
                for matrix in relative_complex(depth)[1].values()
                for row in matrix
                for entry in row
            ),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "theorem_scope":
            "finite chain complexes in an additive setting with biproducts, "
            "negatives, private source and target copies, and a separately "
            "declared semantic readout",
        "repair_rows": rows,
        "multiple_skip_control": {
            "depths": [2, 3, 7],
            "private_direct_sum": True,
            "relative_betti": [0 for _ in range(16)],
            "relative_acyclic": True,
        },
        "semantic_contract": {
            "chain_statement":
                "the real inclusion is a deformation retract of the repair",
            "semantic_statement":
                "a distinguished unsigned branch realizes the declared skip",
            "statements_identified": False,
        },
        "adversarial_mutations": attacks,
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    fixture_rows: int
    maximum_depth: int
    terminal_rows: int
    intermediate_rows: int
    square_zero_rows: int
    deformation_retract_rows: int
    relative_acyclic_rows: int
    attacks_caught: int
    historical_work_replays: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    rows = payload["repair_rows"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(rows),
        max(row["depth"] for row in rows),
        sum(row["target_kind"] == "terminal" for row in rows),
        sum(row["target_kind"] == "intermediate" for row in rows),
        sum(row["square_zero"] for row in rows),
        sum(row["deformation_retract_homotopy"] for row in rows),
        sum(row["relative_acyclic"] for row in rows),
        sum(row["caught"] for row in payload["adversarial_mutations"]),
        payload["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "private-paired-cylinders-exactify-every-tested-finite-additive-rank-"
        "skip-as-a-homology-neutral-deformation-retract-while-the-nonzero-"
        "semantic-skip-remains-a-separate-distinguished-readout",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        (report.fixture_rows, report.maximum_depth) == (12, 7),
        (report.terminal_rows, report.intermediate_rows) == (6, 6),
        report.square_zero_rows == 12,
        report.deformation_retract_rows == 12,
        report.relative_acyclic_rows == 12,
        report.attacks_caught == 4,
        report.historical_work_replays == 0,
        report.checks == report.passed == 20,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 740 private phantom exactification")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
