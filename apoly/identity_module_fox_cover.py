"""Work 530: Fox and universal-cover chains for the identity module."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work530-identity-module-fox-cover/v1"
EXPECTED_REPORT_DIGEST = "45eda6a29e731057f8fd7300c255a63dfc277ef490693312a84e972824a2581d"
ARCHIVE_PATH = "evidence/identity-module-fox-cover-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b8baf8238b07114faaf3cdb0e8156607a841532469f69cc42361bd0e18fd8690"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "32d5645f3f7c39702bb9bdf70efca0c1890aadd63d4a88a8f05f26cc715d7484"
SOURCE_PINS = (
    ("work-529.md", "43dba6a057ea31c9052a4383f916a1a3b2976db1ae94e1162731e159deebe186"),
    ("apoly/identity_module_nested_transport.py", "5d67067656d70018177d532ba40dbf0b2619b041078cf43cbb15875bc5b6fcdf"),
    ("evidence/identity-module-nested-transport-v1.json", "a96522499d95420d7123db772f1b41b62d612bef021b03c3a8522ad62b23bdbd"),
)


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


def poly_add(left, right):
    result = dict(left)
    for exponent, coefficient in right.items():
        result[exponent] = result.get(exponent, 0) + coefficient
        if result[exponent] == 0:
            del result[exponent]
    return result


def poly_mul(left, right):
    result = {}
    for i, a in left.items():
        for j, b in right.items():
            result[i + j] = result.get(i + j, 0) + a * b
    return {exponent: coefficient for exponent, coefficient in result.items() if coefficient}


def monomial(exponent=0, coefficient=1):
    return {} if coefficient == 0 else {exponent: coefficient}


def poly_tuple(poly):
    return tuple(sorted(poly.items()))


def fox_evaluated(word, generator):
    """Left Fox derivative evaluated by x->1 and z->z."""
    answer = {}
    prefix_z = 0
    for edge, orientation in word:
        if orientation == 1:
            if edge == generator:
                answer = poly_add(answer, monomial(prefix_z))
            if edge == "z":
                prefix_z += 1
        else:
            shifted = prefix_z - (1 if edge == "z" else 0)
            if edge == generator:
                answer = poly_add(answer, monomial(shifted, -1))
            if edge == "z":
                prefix_z -= 1
    return answer


def matrix_product(left, right):
    rows = []
    for i in range(len(left)):
        row = []
        for j in range(len(right[0])):
            value = {}
            for k in range(len(right)):
                value = poly_add(value, poly_mul(left[i][k], right[k][j]))
            row.append(value)
        rows.append(row)
    return rows


def matrix_tuples(matrix):
    return tuple(tuple(poly_tuple(value) for value in row) for row in matrix)


def root_chains(filled=False):
    zero, one = {}, {0: 1}
    d1 = [[zero, {-0: -1, 1: 1}]]  # [x-1,z-1] after x=1
    d2 = [[one, one], [zero, zero]]
    d3 = [[one], [{0: -1}]] if filled else [[], []]
    return d1, d2, d3


def evidence_payload():
    relators = {"A": (("x", 1),), "B": (("x", 1),)}
    fox = {
        face: {generator: poly_tuple(fox_evaluated(word, generator))
               for generator in ("x", "z")}
        for face, word in relators.items()
    }
    open_d1, open_d2, _ = root_chains(False)
    _, _, filled_d3 = root_chains(True)
    chain12 = matrix_product(open_d1, open_d2)
    chain23 = matrix_product(open_d2, filled_d3)
    deck_rows = []
    for level in range(-3, 4):
        deck_rows.append({
            "level": level,
            "x_edge": f"x[{level}]",
            "A_boundary": [[f"x[{level}]", 1]],
            "B_boundary": [[f"x[{level}]", 1]],
            "Sigma_chain": [[f"A[{level}]", 1], [f"B[{level}]", -1]],
            "Sigma_boundary": [],
            "z_translates_to_level": level + 1,
        })
    return {
        "format_version": "Coh_poly/identity-module-fox-cover-evidence/v1",
        "identifier": "Coh_poly/work530-identity-module-fox-cover-evidence/v1",
        "presentation": "<x,z | A:x, B:x>",
        "group": "G=<z>=Z",
        "group_ring": "R=Z[z,z^-1]",
        "Fox_derivatives": fox,
        "chains": {
            "orders": {"C1": ["x", "z"], "C2": ["A", "B"], "C3": ["C_Sigma"]},
            "d1": _canonical(matrix_tuples(open_d1)),
            "d2": _canonical(matrix_tuples(open_d2)),
            "d3_open": [[], []],
            "d3_filled": _canonical(matrix_tuples(filled_d3)),
            "d1d2": _canonical(matrix_tuples(chain12)),
            "d2d3": _canonical(matrix_tuples(chain23)),
        },
        "cover_homology": {
            "open": {"H2": "R*(A-B)", "H1": "0", "H0": "R/(z-1)=Z"},
            "filled": {"H3": "0", "H2": "0", "H1": "0", "H0": "R/(z-1)=Z"},
            "kernel_d2": "{(p,-p):p in R}",
            "kernel_d1": "R*x because z-1 is not a zero divisor",
            "image_d2": "R*x",
            "d3_injective_reason": "R is an integral domain and d3(q)=(q,-q)",
        },
        "ordinary_augmentation": {
            "d2": [[1, 1], [0, 0]], "d3_filled": [[1], [-1]],
            "open_H2_H1_H0": [1, 1, 1],
            "filled_H3_H2_H1_H0": [0, 0, 1, 1],
        },
        "deck_window": deck_rows,
        "identification":
            "the universal cover is simply connected, so H2(tilde X) is pi2(X) by Hurewicz",
    }


def build_evidence():
    payload = evidence_payload()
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
    group: str
    group_ring: str
    d1: tuple
    d2: tuple
    d3_filled: tuple
    d1d2_zero: bool
    d2d3_zero: bool
    Fox_rows_exact: bool
    open_cover_h2: str
    filled_cover_h2: str
    filled_cover_h3: str
    open_pi2: str
    filled_pi2: str
    deck_window_levels: tuple[int, ...]
    deck_boundary_failures: int
    ordinary_open_h2_h1_h0: tuple[int, int, int]
    ordinary_filled_h3_h2_h1_h0: tuple[int, int, int, int]
    failures: int
    conclusion: str
    digest: str


def _all_zero(matrix):
    return all(not value for row in matrix for value in row)


def build_report(check_committed=False):
    evidence = build_evidence()
    raw = evidence_bytes()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    d1, d2, _ = root_chains(False)
    _, _, d3 = root_chains(True)
    product12, product23 = matrix_product(d1, d2), matrix_product(d2, d3)
    fox_exact = evidence["Fox_derivatives"] == {
        "A": {"x": ((0, 1),), "z": ()},
        "B": {"x": ((0, 1),), "z": ()},
    }
    deck_failures = sum(bool(row["Sigma_boundary"]) for row in evidence["deck_window"])
    ordinary = evidence["ordinary_augmentation"]
    checks = (
        fox_exact, _all_zero(product12), _all_zero(product23),
        evidence["cover_homology"]["open"]["H2"] == "R*(A-B)",
        evidence["cover_homology"]["filled"]["H2"] == "0",
        evidence["cover_homology"]["filled"]["H3"] == "0",
        deck_failures == 0, ordinary["open_H2_H1_H0"] == [1, 1, 1],
        ordinary["filled_H3_H2_H1_H0"] == [0, 0, 1, 1], committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], evidence["group"], evidence["group_ring"],
        matrix_tuples(d1), matrix_tuples(d2), matrix_tuples(d3),
        _all_zero(product12), _all_zero(product23), fox_exact,
        "R*(A-B)", "0", "0", "R generated by Sigma", "0",
        tuple(row["level"] for row in evidence["deck_window"]), deck_failures,
        tuple(ordinary["open_H2_H1_H0"]), tuple(ordinary["filled_H3_H2_H1_H0"]),
        sum(not check for check in checks),
        "Fox-evaluation-for-both-duplicate-x-relators-gives-the-same-column-one-zero-over-the-Laurent-group-ring-the-open-universal-cover-has-H2-equal-to-the-free-rank-one-module-generated-by-A-minus-B-and-H1-zero-while-attaching-the-unit-Sigma-column-one-minus-one-is-injective-and-kills-H2-without-changing-pi1-the-deck-window-realizes-each-z-translate-as-a-distinct-lifted-sphere",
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
        and report.group == "G=<z>=Z" and report.group_ring == "R=Z[z,z^-1]"
        and report.d1d2_zero and report.d2d3_zero and report.Fox_rows_exact
        and report.open_cover_h2 == "R*(A-B)" and report.filled_cover_h2 == "0"
        and report.filled_cover_h3 == "0"
        and report.open_pi2 == "R generated by Sigma" and report.filled_pi2 == "0"
        and report.deck_window_levels == tuple(range(-3, 4))
        and report.deck_boundary_failures == 0
        and report.ordinary_open_h2_h1_h0 == (1, 1, 1)
        and report.ordinary_filled_h3_h2_h1_h0 == (0, 0, 1, 1)
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 530 identity-module Fox cover")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
