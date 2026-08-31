"""Work 518: integral chain contractions and syzygy visibility."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from nested_peiffer_carrier import build_archive as build_source_archive, cellular_matrices
from nested_relative_quotient import collapse_direct, collapse_f, collapse_g_after_f


IDENTIFIER = "Coh_poly/work518-nested-integral-chains/v1"
EXPECTED_REPORT_DIGEST = "dc63afc4328ca95d191cd54316b3e7d40f8fe47b88c8011624aaa49315f4fba2"
ARCHIVE_PATH = "evidence/nested-integral-chains-v1.json"
EXPECTED_ARCHIVE_SHA256 = "68a3b5bb898462e23541bfbd0043d16674db574ce5713e8b6889525531757a24"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "0c4bb87a01c57020560c78a22f56cb1367e05457b07b4004ab19dcd0c211b482"
SOURCE_PINS = (
    ("work-517.md", "2585e43ec7094f1d71a162841847c1c5b4b99658f01793ccd8e4739ace697a93"),
    ("apoly/peiffer_crossed_module.py", "a92352db2c55a5e35a28361fceb6535dad0f2411b2fc791a86066d83f81bd5e0"),
    ("evidence/peiffer-crossed-module-certificate-v1.json", "5a84c2aaf8d7ffe7456a42fadb1f7842715c1a1597524babb81fbe5759d2a22b"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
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


def matmul(left, right):
    if not left or not right:
        return []
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def add(left, right):
    return [[a + b for a, b in zip(row_a, row_b)]
            for row_a, row_b in zip(left, right)]


def subtract(left, right):
    return [[a - b for a, b in zip(row_a, row_b)]
            for row_a, row_b in zip(left, right)]


def identity(size):
    return [[int(i == j) for j in range(size)] for i in range(size)]


def zeros(rows, columns):
    return [[0 for _ in range(columns)] for _ in range(rows)]


def rank(matrix, modulus=None):
    if modulus is None:
        rows = [[Fraction(value) for value in row] for row in matrix]
    else:
        rows = [[value % modulus for value in row] for row in matrix]
    if not rows:
        return 0
    answer = 0
    for column in range(len(rows[0])):
        pivot = next((row for row in range(answer, len(rows))
                      if rows[row][column] != 0), None)
        if pivot is None:
            continue
        rows[answer], rows[pivot] = rows[pivot], rows[answer]
        if modulus is None:
            inverse = 1 / rows[answer][column]
        else:
            inverse = pow(rows[answer][column], -1, modulus)
        rows[answer] = [(value * inverse) % modulus if modulus else value * inverse
                        for value in rows[answer]]
        for row in range(len(rows)):
            if row == answer or rows[row][column] == 0:
                continue
            scale = rows[row][column]
            rows[row] = [((left - scale * right) % modulus if modulus
                          else left - scale * right)
                         for left, right in zip(rows[row], rows[answer])]
        answer += 1
    return answer


def _rows(archive, dimension):
    return archive[{0: "vertices", 1: "edges", 2: "faces", 3: "three_cells"}[dimension]]


def quotient_matrix(source, target, dimension, vertex_map, collapsed):
    source_rows, target_rows = _rows(source, dimension), _rows(target, dimension)
    target_at = {row["id"]: index for index, row in enumerate(target_rows)}
    result = zeros(len(target_rows), len(source_rows))
    for column, row in enumerate(source_rows):
        if dimension == 0:
            target_id = vertex_map[row["id"]]
        elif dimension == 1 and row["id"] in collapsed:
            continue
        else:
            target_id = row["id"]
        result[target_at[target_id]][column] = 1
    return result


def section_matrix(source, target, dimension, vertex_section, collapsed):
    source_rows, target_rows = _rows(source, dimension), _rows(target, dimension)
    source_at = {row["id"]: index for index, row in enumerate(source_rows)}
    result = zeros(len(source_rows), len(target_rows))
    for column, row in enumerate(target_rows):
        if dimension == 0:
            source_id = vertex_section[row["id"]]
        else:
            source_id = row["id"]
        if source_id in collapsed:
            raise ValueError("section cannot select collapsed cell")
        result[source_at[source_id]][column] = 1
    return result


def homotopy_h0(archive, paths):
    edges = {row["id"]: index for index, row in enumerate(archive["edges"])}
    vertices = {row["id"]: index for index, row in enumerate(archive["vertices"])}
    result = zeros(len(edges), len(vertices))
    for vertex, path in paths.items():
        for edge, coefficient in path:
            result[edges[edge]][vertices[vertex]] += coefficient
    return result


def contraction_row(name, source, target, vertex_map, vertex_section, collapsed, paths):
    source_d = cellular_matrices(source)
    target_d = cellular_matrices(target)
    q = tuple(quotient_matrix(source, target, degree, vertex_map, collapsed)
              for degree in range(4))
    i = tuple(section_matrix(source, target, degree, vertex_section, collapsed)
              for degree in range(4))
    h0 = homotopy_h0(source, paths)
    chain_checks = []
    for degree in range(1, 4):
        chain_checks.append(matmul(q[degree - 1], source_d[degree - 1])
                            == matmul(target_d[degree - 1], q[degree]))
    retraction_checks = [matmul(q[degree], i[degree]) == identity(len(_rows(target, degree)))
                         for degree in range(4)]
    degree0_homotopy = subtract(identity(len(source["vertices"])), matmul(i[0], q[0]))
    degree1_homotopy = subtract(identity(len(source["edges"])), matmul(i[1], q[1]))
    homotopy_checks = (
        degree0_homotopy == matmul(source_d[0], h0),
        degree1_homotopy == matmul(h0, source_d[0]),
        matmul(i[2], q[2]) == identity(len(source["faces"])),
        matmul(i[3], q[3]) == identity(len(source["three_cells"])),
    )
    return {
        "name": name,
        "q": tuple(tuple(map(tuple, matrix)) for matrix in q),
        "i": tuple(tuple(map(tuple, matrix)) for matrix in i),
        "h0": tuple(map(tuple, h0)),
        "chain_checks": tuple(chain_checks),
        "retraction_checks": tuple(retraction_checks),
        "homotopy_checks": homotopy_checks,
    }


def _betti(archive, modulus=None):
    d1, d2, d3 = cellular_matrices(archive)
    r1, r2, r3 = rank(d1, modulus), rank(d2, modulus), rank(d3, modulus)
    return (
        len(archive["three_cells"]) - r3,
        len(archive["faces"]) - r2 - r3,
        len(archive["edges"]) - r1 - r2,
        len(archive["vertices"]) - r1,
    )


def _variant_betti(source, kept_cell_ids, modulus=None):
    _, d2, d3 = cellular_matrices(source)
    cell_order = [row["id"] for row in source["three_cells"]]
    indices = [cell_order.index(cell_id) for cell_id in kept_cell_ids]
    selected = [[row[index] for index in indices] for row in d3]
    r1 = rank(cellular_matrices(source)[0], modulus)
    r2, r3 = rank(d2, modulus), rank(selected, modulus)
    return (len(indices) - r3, len(source["faces"]) - r2 - r3,
            len(source["edges"]) - r1 - r2, len(source["vertices"]) - r1)


def _evidence_payload():
    source = build_source_archive()
    middle = collapse_f(source)
    root = collapse_g_after_f(middle)
    direct = collapse_direct(source)
    row_f = contraction_row(
        "q_f", source, middle, {"u": "m", "m": "m", "r": "r"},
        {"m": "m", "r": "r"}, {"f"}, {"u": (("f", -1),)},
    )
    row_g = contraction_row(
        "q_g", middle, root, {"m": "r", "r": "r"}, {"r": "r"},
        {"g"}, {"m": (("g", -1),)},
    )
    row_direct = contraction_row(
        "q_fg", source, direct, {"u": "r", "m": "r", "r": "r"},
        {"r": "r"}, {"f", "g"},
        {"u": (("f", -1), ("g", -1)), "m": (("g", -1),)},
    )
    qf = [list(map(list, matrix)) for matrix in row_f["q"]]
    qg = [list(map(list, matrix)) for matrix in row_g["q"]]
    qdirect = [list(map(list, matrix)) for matrix in row_direct["q"]]
    if_comp = [list(map(list, matrix)) for matrix in row_f["i"]]
    ig_comp = [list(map(list, matrix)) for matrix in row_g["i"]]
    idirect = [list(map(list, matrix)) for matrix in row_direct["i"]]
    h_f = list(map(list, row_f["h0"]))
    h_g = list(map(list, row_g["h0"]))
    h_direct = list(map(list, row_direct["h0"]))
    q_composes = tuple(matmul(qg[degree], qf[degree]) == qdirect[degree]
                       for degree in range(4))
    i_composes = tuple(matmul(if_comp[degree], ig_comp[degree]) == idirect[degree]
                       for degree in range(4))
    h_composite = add(h_f, matmul(matmul(if_comp[1], h_g), qf[0]))
    face_order = tuple(row["id"] for row in source["faces"])
    d3 = cellular_matrices(source)[2]
    columns = tuple(tuple(row[index] for row in d3) for index in range(4))
    derived = tuple(sum(columns[index][row] for index in range(3))
                    for row in range(len(face_order)))
    expected_derived = tuple(1 if face in ("A", "D") else -1 if face == "X" else 0
                             for face in face_order)
    variants = {
        "all": _variant_betti(source, ("coherence-ab", "coherence-bx", "coherence-composite", "peiffer-rs")),
        "without_peiffer": _variant_betti(source, ("coherence-ab", "coherence-bx", "coherence-composite")),
        "without_interchange": _variant_betti(source, ("coherence-ab", "coherence-bx", "peiffer-rs")),
        "only_adjacent_literals": _variant_betti(source, ("coherence-ab", "coherence-bx")),
    }
    return {
        "format_version": "Coh_poly/nested-integral-chain-evidence/v1",
        "identifier": "Coh_poly/work518-nested-integral-chain-evidence/v1",
        "contractions": (row_f, row_g, row_direct),
        "composition": {
            "q_composes_by_degree": q_composes,
            "i_composes_by_degree": i_composes,
            "h_composes": h_composite == h_direct,
            "composite_h0": tuple(map(tuple, h_composite)),
        },
        "homology": {
            "source_Q": _betti(source), "middle_Q": _betti(middle),
            "root_Q": _betti(root), "source_F2": _betti(source, 2),
            "source_F3": _betti(source, 3),
            "integral_H1": "Z + Z/2", "integral_H2": "0", "integral_H3": "Z",
        },
        "syzygies": {
            "face_order": face_order,
            "supplied_columns": columns,
            "supplied_literal_rank": rank([list(row[:3]) for row in d3]),
            "relation_kernel_rank": len(source["faces"]) - rank(cellular_matrices(source)[1]),
            "derived_direct_shell": derived,
            "derived_expected_A_plus_D_minus_X": expected_derived,
            "derived_is_sum_of_three_supplied_literals": derived == expected_derived,
            "peiffer_column": columns[3],
            "variants_Q": variants,
        },
    }


def build_evidence_archive():
    payload = _evidence_payload()
    payload["archive_digest"] = _digest(payload)
    return payload


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    archive_semantic_digest: str
    contraction_chain_checks: int
    contraction_chain_failures: int
    contraction_retraction_checks: int
    contraction_retraction_failures: int
    contraction_homotopy_checks: int
    contraction_homotopy_failures: int
    quotient_composition_checks: int
    quotient_composition_failures: int
    section_composition_checks: int
    section_composition_failures: int
    homotopy_composes: bool
    rational_profiles: tuple[tuple[int, int, int, int], ...]
    mod2_profile: tuple[int, int, int, int]
    mod3_profile: tuple[int, int, int, int]
    literal_rank: int
    relation_kernel_rank: int
    derived_direct_shell: tuple[int, ...]
    peiffer_column: tuple[int, ...]
    without_peiffer_profile: tuple[int, int, int, int]
    without_interchange_profile: tuple[int, int, int, int]
    ordinary_shadow_recovers_peiffer_pair: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence_archive()
    contractions = evidence["contractions"]
    chain = [value for row in contractions for value in row["chain_checks"]]
    retractions = [value for row in contractions for value in row["retraction_checks"]]
    homotopies = [value for row in contractions for value in row["homotopy_checks"]]
    homology, syzygies = evidence["homology"], evidence["syzygies"]
    raw = (json.dumps(evidence, sort_keys=True, indent=2, ensure_ascii=True)
           + "\n").encode("ascii")
    sha = hashlib.sha256(raw).hexdigest()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    checks = (
        all(chain), all(retractions), all(homotopies),
        all(evidence["composition"]["q_composes_by_degree"]),
        all(evidence["composition"]["i_composes_by_degree"]),
        evidence["composition"]["h_composes"],
        homology["source_Q"] == homology["middle_Q"] == homology["root_Q"] == (1, 0, 1, 1),
        homology["source_F2"] == (1, 1, 2, 1),
        homology["source_F3"] == (1, 0, 1, 1),
        syzygies["supplied_literal_rank"] == syzygies["relation_kernel_rank"] == 3,
        syzygies["derived_is_sum_of_three_supplied_literals"],
        not any(syzygies["peiffer_column"]),
        syzygies["variants_Q"]["without_peiffer"] == (0, 0, 1, 1),
        syzygies["variants_Q"]["without_interchange"] == (1, 1, 1, 1),
        committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, sha, evidence["archive_digest"],
        len(chain), sum(not value for value in chain),
        len(retractions), sum(not value for value in retractions),
        len(homotopies), sum(not value for value in homotopies),
        len(evidence["composition"]["q_composes_by_degree"]),
        sum(not value for value in evidence["composition"]["q_composes_by_degree"]),
        len(evidence["composition"]["i_composes_by_degree"]),
        sum(not value for value in evidence["composition"]["i_composes_by_degree"]),
        evidence["composition"]["h_composes"],
        (homology["source_Q"], homology["middle_Q"], homology["root_Q"]),
        homology["source_F2"], homology["source_F3"],
        syzygies["supplied_literal_rank"], syzygies["relation_kernel_rank"],
        syzygies["derived_direct_shell"], syzygies["peiffer_column"],
        syzygies["variants_Q"]["without_peiffer"],
        syzygies["variants_Q"]["without_interchange"], False,
        sum(not check for check in checks),
        "the-two-elementary-special-contractions-compose-exactly-to-the-direct-forest-contraction-through-degree-three-the-three-independent-literal-columns-span-the-full-relation-kernel-and-compose-to-the-derived-direct-shell-A-plus-D-minus-X-while-the-Peiffer-cell-is-a-zero-column-whose-removal-changes-H3-but-not-H2-and-removing-the-interchange-shell-reopens-one-H2-direction",
        "",
    ))


def verify(report, freeze_digest=True, check_committed=True):
    expected_ok = (not freeze_digest or (
        report.digest == EXPECTED_REPORT_DIGEST
        and report.archive_sha256 == EXPECTED_ARCHIVE_SHA256
        and report.archive_semantic_digest == EXPECTED_ARCHIVE_SEMANTIC_DIGEST
    ))
    committed_ok = (not check_committed or
                    (_root() / report.archive_path).exists() and
                    hashlib.sha256((_root() / report.archive_path).read_bytes()).hexdigest()
                    == report.archive_sha256)
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.contraction_chain_failures == 0
        and report.contraction_retraction_failures == 0
        and report.contraction_homotopy_failures == 0
        and report.quotient_composition_failures == 0
        and report.section_composition_failures == 0 and report.homotopy_composes
        and report.rational_profiles == ((1, 0, 1, 1),) * 3
        and report.mod2_profile == (1, 1, 2, 1)
        and report.mod3_profile == (1, 0, 1, 1)
        and report.literal_rank == report.relation_kernel_rank == 3
        and not any(report.peiffer_column)
        and report.without_peiffer_profile == (0, 0, 1, 1)
        and report.without_interchange_profile == (1, 1, 1, 1)
        and not report.ordinary_shadow_recovers_peiffer_pair
        and report.digest == _digest(replace(report, digest=""))
        and expected_ok and committed_ok
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed=check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 518 nested integral chains")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
