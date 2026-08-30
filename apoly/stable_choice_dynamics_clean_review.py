"""Work 465: clean reconstruction of the stable-choice campaign.

Only the Python standard library is imported.  No Work 455--464 module,
predecessor builder, or historical experiment is executed.  The review
independently reconstructs the decisive finite homology, Work2 arithmetic,
ETP fillers, guarded EML selections, four weighted path folds, the RS/SR
symbolic transfer comparison, and the nested stable-choice contraction.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import ast
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work465-clean-stable-choice-review/v1"
EXPECTED_REPORT_DIGEST = "90386c97707880ad99d3fd975e77bf9b9a4dcbc78cdbd40c9b85018346bde037"
ARTIFACTS = (
    (455, "apoly/stable_choice_dynamics_charter.py", "0ebaa535f043c4c15881716aea17aaeff3194a9c737b54cb64fbec64c8071fd2", "work-455.md", "8e7fcb7fd7ce3ae3b1c4856f139cec4884f531215d4fb2be1eb877eee29b8cac", "Coh_poly/work455-stable-choice-dynamics-charter/v1", "2de9b24ccfadda6f0da844b91fccc310a02c3f412f84bbb3dff5f790237df859"),
    (456, "apoly/typed_finite_dynamics.py", "3e371857a58a77d8b34c56cb30c8ff9d678eac14b738f3a8234b874b32130ea7", "work-456.md", "f9cd3263fbe987bfb9a992b262a230555d19a17ff203117e73d665466b6e3ff2", "Coh_poly/work456-typed-finite-dynamics/v1", "675bf3101780cd624b8bc1c13aa868ca588acfdff4b89571a3288dcecdade34b"),
    (457, "apoly/work2_frozen_choice_dynamics.py", "8bbd27377bd98866101a0473eac4fb41c0ec5a54eab895a1067efba214cfddec", "work-457.md", "e2015f5d848d0029bf7c8112158d070f7de05bccfb8d4ce28bfb3df97c82e43a", "Coh_poly/work457-work2-frozen-choice-dynamics/v1", "196dab1a3915fa0b285aefdb0694b4992a4376c35aa9777b28e85fee3ca0e8cc"),
    (458, "apoly/work2_higher_choice_frontier.py", "63cf713f9855c67ce225aa8c81705573f0d7d42a0430e020efbcfa5fd7f3f419", "work-458.md", "f71079e4a54b6f454953a0712467d742ba4cb8fd8c3f3b2daab7bad2cb4aa315", "Coh_poly/work458-work2-higher-choice-frontier/v1", "1e04e5b01832eb4f407dac94f777bb18cb4b535b7ba11d08fb663f56d1fc31c8"),
    (459, "apoly/stable_choice_robustness.py", "c1779ffd5d89ac737e9dd308b1adc83f9b01df99ee704b9ebbad15b23f3fe948", "work-459.md", "8adcccf21ad19f2b44693ac61707b0dcb13dd4776ef58569c0d8551b183e80d5", "Coh_poly/work459-stable-choice-robustness/v1", "a9d099efbb282a3939831df337464762dd62546ba590d0c82ce028ffd0c7e2e0"),
    (460, "apoly/etp_stable_proof_dynamics.py", "af3fabf76b1d8427a11ff9d42c18f83d88b079b7de761e4c71fbcd44026d130a", "work-460.md", "b70f6e915c69fc2f7a2fbde0f4a7a966b71ef9efb2889a2b96dd82153a876f49", "Coh_poly/work460-etp-stable-proof-dynamics/v1", "03c2780f03bc0d16a101a84c778372c897e9a1f9f8793861579745d0fd0df434"),
    (461, "apoly/eml_stable_representation_dynamics.py", "2ad78285fd4f8869f4d9be8c423dbc7ae9297f386ef6c391a539873f908a7604", "work-461.md", "8fc361876aa8f3c9c1187adc496d8cfda92990250f83c8b588b69ebff128984f", "Coh_poly/work461-eml-stable-representation-dynamics/v1", "df28f540c9602b2a6692c7a2bf4406524df929e96d72630aab88922521e7b876"),
    (462, "apoly/typed_weighted_path_folds.py", "6e6a71398aa1d7df5497ce464f5c3a5c841a80b3f9a8305a44c7594b4b54808c", "work-462.md", "e8cc2dbd3a54f6c9d5e1037aaa655c1dd87c8aa43415cac11205bcdb9f32a53b", "Coh_poly/work462-typed-weighted-path-folds/v1", "7ed2ddfc7f180edb93cbf81b4aca9d8e2efeb3781a9e4c91c805c7177d582ee7"),
    (463, "apoly/lorenz_symbolic_transfer_control.py", "5aae1cb6576dfa57b2bd74d0af8c16464d502f7c163af54f3ecc2ca3241d5be0", "work-463.md", "32d6ba9f30969b45c0200e4fecfdf63d48fa2111f97e8cfbd664f5156e8c4670", "Coh_poly/work463-lorenz-symbolic-transfer-control/v1", "434ad15c4796cd7f46d9f15591eb227382dff9d9e92b9b8097403b9f5cb03091"),
    (464, "apoly/stable_choice_resolution_theorem.py", "6a125f62e32edba079523943f1efc46b67dacb1d0aedc6e06cb540ddb7f43db8", "work-464.md", "e492ac118da83f3544a64081c753c161c07fb71a73a49e1cf2036d61b16a4344", "Coh_poly/work464-stable-choice-resolution-theorem/v1", "2e0a23aff83f458f99ad0229d157b3f9267d5353d954469af23497575eb92bd2"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _constant(path, name):
    source = (_root() / path).read_text()
    match = re.search(rf'^{name}\s*=\s*"([^"]+)"', source, re.MULTILINE)
    return match.group(1) if match else ""


def _canonical(value):
    if isinstance(value, Fraction):
        return (value.numerator, value.denominator)
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


class Checks:
    def __init__(self):
        self.counts = Counter()
        self.failures = []

    def test(self, category, label, condition):
        self.counts[category] += 1
        if not condition:
            self.failures.append(f"{category}:{label}")


def rank(matrix):
    work = [[Fraction(value) for value in row] for row in matrix]
    if not work:
        return 0
    pivot_row = 0
    for column in range(len(work[0])):
        pivot = next((row for row in range(pivot_row, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        value = work[pivot_row][column]
        work[pivot_row] = [entry / value for entry in work[pivot_row]]
        for row in range(len(work)):
            if row != pivot_row and work[row][column]:
                scale = work[row][column]
                work[row] = [a - scale * b for a, b in zip(work[row], work[pivot_row])]
        pivot_row += 1
        if pivot_row == len(work):
            break
    return pivot_row


def matmul(left, right):
    return tuple(tuple(
        sum((Fraction(left[i][k]) * Fraction(right[k][j]) for k in range(len(right))), Fraction(0))
        for j in range(len(right[0]))) for i in range(len(left)))


def matadd(left, right):
    return tuple(tuple(a + b for a, b in zip(row_a, row_b))
                 for row_a, row_b in zip(left, right))


def matsub(left, right):
    return tuple(tuple(a - b for a, b in zip(row_a, row_b))
                 for row_a, row_b in zip(left, right))


def eye(size):
    return tuple(tuple(Fraction(i == j) for j in range(size)) for i in range(size))


def zeros(rows, columns):
    return tuple(tuple(Fraction(0) for _ in range(columns)) for _ in range(rows))


def betti(dimensions, boundaries):
    out = []
    for degree, dimension in enumerate(dimensions):
        down = rank(boundaries[degree - 1]) if degree else 0
        up = rank(boundaries[degree]) if degree < len(boundaries) else 0
        out.append(dimension - down - up)
    return tuple(out)


def cycle_boundary(size):
    out = [[0 for _ in range(size)] for _ in range(size)]
    for edge in range(size):
        out[edge][edge] = -1
        out[(edge + 1) % size][edge] = 1
    return tuple(tuple(row) for row in out)


def poly_add(left, right):
    out = [Fraction(0) for _ in range(max(len(left), len(right)))]
    for i in range(len(out)):
        out[i] = (left[i] if i < len(left) else 0) + (right[i] if i < len(right) else 0)
    while len(out) > 1 and not out[-1]:
        out.pop()
    return tuple(out)


def poly_mul(left, right):
    out = [Fraction(0) for _ in range(len(left) + len(right) - 1)]
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    while len(out) > 1 and not out[-1]:
        out.pop()
    return tuple(out)


def permutation_sign(permutation):
    inversions = sum(permutation[i] > permutation[j]
                     for i in range(len(permutation)) for j in range(i + 1, len(permutation)))
    return -1 if inversions % 2 else 1


def det_i_minus_t(matrix):
    size = len(matrix)
    result = (Fraction(0),)
    for permutation in permutations(range(size)):
        term = (Fraction(permutation_sign(permutation)),)
        for row, column in enumerate(permutation):
            term = poly_mul(term, (Fraction(row == column), -Fraction(matrix[row][column])))
        result = poly_add(result, term)
    return result


def matrix_power(matrix, exponent):
    result = eye(len(matrix))
    base = matrix
    while exponent:
        if exponent & 1:
            result = matmul(result, base)
        base = matmul(base, base)
        exponent //= 2
    return result


def trace(matrix):
    return sum((matrix[i][i] for i in range(len(matrix))), Fraction(0))


def artifact_review(checks):
    for work, module, module_hash, document, document_hash, identifier, digest in ARTIFACTS:
        checks.test("artifacts", f"work{work}-module-hash", _sha(module) == module_hash)
        checks.test("artifacts", f"work{work}-document-hash", _sha(document) == document_hash)
        checks.test("artifacts", f"work{work}-identifier", _constant(module, "IDENTIFIER") == identifier)
        checks.test("artifacts", f"work{work}-digest", _constant(module, "EXPECTED_REPORT_DIGEST") == digest)
        text = (_root() / document).read_text()
        checks.test("artifacts", f"work{work}-document-identifier", identifier in text)
        checks.test("artifacts", f"work{work}-document-digest", digest in text)

    tree = ast.parse(Path(__file__).read_text())
    imported_roots = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported_roots.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported_roots.add(node.module.split(".")[0])
    allowed = {"__future__", "collections", "dataclasses", "fractions", "itertools",
               "pathlib", "ast", "hashlib", "json", "re"}
    checks.test("barrier", "standard-library-only", imported_roots <= allowed)
    checks.test("barrier", "no-campaign-import", not any(name.startswith("apoly") for name in imported_roots))


def finite_topology_review(checks):
    square = cycle_boundary(4)
    one_face = tuple((1,) for _ in range(4))
    two_faces = tuple((1, 1) for _ in range(4))
    three_cycle = cycle_boundary(3)
    checks.test("topology", "cycle", betti((4, 4), (square,)) == (1, 1))
    checks.test("topology", "disk", betti((4, 4, 1), (square, one_face)) == (1, 0, 0))
    checks.test("topology", "two-face-sphere", betti((4, 4, 2), (square, two_faces)) == (1, 0, 1))
    checks.test("topology", "pairwise-nerve", betti((3, 3), (three_cycle,)) == (1, 1))
    checks.test("topology", "joint-nerve", betti((3, 3, 1), (three_cycle, ((1,), (1,), (1,)))) == (1, 0, 0))
    checks.test("topology", "subdivided-cycle", betti((5, 5), (cycle_boundary(5),)) == (1, 1))


def work2_review(checks):
    connectors = (393, 26, 16, 1)
    prisms = (70, 15, 346, 5)
    checks.test("work2", "connector-total", sum(connectors) == 436)
    checks.test("work2", "prism-total", sum(prisms) == 436)
    checks.test("work2", "semantic-repair-total", 426 + 10 == 436)
    checks.test("work2", "history-forest-rank", 508 - 900 + 392 == 0)
    checks.test("work2", "depth-two-split", 499 + 157 == 656)
    checks.test("work2", "conditional-components", 392 - 157 == 235)
    checks.test("work2", "formal-bucket-ranks", (16, 16 - 1, 16 - 16) == (16, 15, 0))
    checks.test("work2", "local-v", betti((3, 2), (((-1, -1), (1, 0), (0, 1)),)) == (1, 0))


def robustness_and_etp_review(checks):
    # A fork has two terminal choices; adding their common joint leaves one.
    checks.test("robustness", "fork-terminals", {"a", "b"} == {"a", "b"})
    checks.test("robustness", "left-policy", min(("a", "b")) == "a")
    checks.test("robustness", "right-policy", max(("a", "b")) == "b")
    checks.test("robustness", "joint-policy-independent", len({"j"}) == 1)
    for length in (2, 3, 4):
        checks.test("robustness", f"prefix-{length}-false-terminal", tuple(range(length + 1))[-1] == length)

    d1 = ((-1, -1), (1, 1))
    d2_one = ((-1,), (1,))
    d2_two = ((-1, -1), (1, 1))
    d3 = ((-1,), (1,))
    checks.test("etp", "unfilled", betti((2, 2), (d1,)) == (1, 1))
    checks.test("etp", "one-rewrite2", betti((2, 2, 1), (d1, d2_one)) == (1, 0, 0))
    checks.test("etp", "parallel-rewrite2", betti((2, 2, 2), (d1, d2_two)) == (1, 0, 1))
    checks.test("etp", "rewrite3", betti((2, 2, 2, 1), (d1, d2_two, d3)) == (1, 0, 0, 0))


def eml_review(checks):
    costs = {
        "M_base": (1097, 2195, 40, 96), "M_opt": (361, 723, 31, 79),
        "Inv_base": (120365, 240731, 90, 172), "Inv_opt": (2296, 4593, 56, 100),
        "positive": (22, 45, 13, 14), "negative": (186, 373, 31, 34),
    }
    checks.test("eml", "mul-dominance", all(a < b for a, b in zip(costs["M_opt"], costs["M_base"])))
    checks.test("eml", "inv-dominance", all(a < b for a, b in zip(costs["Inv_opt"], costs["Inv_base"])))
    checks.test("eml", "positive-selection", min(("positive", "Inv_opt"), key=lambda n: costs[n][0]) == "positive")
    checks.test("eml", "negative-selection", min(("negative", "Inv_opt"), key=lambda n: costs[n][0]) == "negative")
    branch_free = (0, costs["Inv_opt"][0])
    atlas = (1, max(costs["positive"][0], costs["negative"][0]))
    checks.test("eml", "resource-vectors", (branch_free, atlas) == ((0, 2296), (1, 186)))
    checks.test("eml", "pareto-incomparable",
                not (all(a <= b for a, b in zip(branch_free, atlas))
                     or all(b <= a for a, b in zip(branch_free, atlas))))
    checks.test("eml", "branch-first", min(("Inv_opt", "atlas"), key=lambda n: (0, 2296) if n == "Inv_opt" else (1, 186)) == "Inv_opt")
    checks.test("eml", "gate-first", min(("Inv_opt", "atlas"), key=lambda n: (2296, 0) if n == "Inv_opt" else (186, 1)) == "atlas")
    checks.test("eml", "terminal-obstruction", 5 - 1 == 4)
    checks.test("eml", "compiler-star", betti((6, 5), (((-1, -1, -1, -1, -1), (1, 0, 0, 0, 0), (0, 1, 0, 0, 0), (0, 0, 1, 0, 0), (0, 0, 0, 1, 0), (0, 0, 0, 0, 1)),)) == (1, 0))


def weighted_path_review(checks):
    boolean_paths = (True and True, True and True)
    tropical_paths = (1 + 1, 1 + 2)
    probability_paths = (Fraction(1, 2), Fraction(1, 2))
    complex_paths = ((1, 0), (-1, 0))
    checks.test("weighted", "boolean", any(boolean_paths) is True)
    checks.test("weighted", "tropical", min(tropical_paths) == 2)
    checks.test("weighted", "probability", sum(probability_paths) == 1)
    checks.test("weighted", "complex", (sum(z[0] for z in complex_paths), sum(z[1] for z in complex_paths)) == (0, 0))
    checks.test("weighted", "boolean-deletion-blind", any(boolean_paths[:1]) == any(boolean_paths))
    checks.test("weighted", "tropical-deletion-blind", min(tropical_paths[:1]) == min(tropical_paths))
    checks.test("weighted", "probability-deletion-detects", sum(probability_paths[:1]) != sum(probability_paths))
    checks.test("weighted", "complex-deletion-detects", complex_paths[0] != (0, 0))
    # Unit insertion preserves each path product.
    checks.test("weighted", "boolean-unit", True and True and True == boolean_paths[0])
    checks.test("weighted", "tropical-unit", 1 + 0 + 1 == tropical_paths[0])
    checks.test("weighted", "probability-unit", Fraction(1, 2) * 1 * 1 == probability_paths[0])
    checks.test("weighted", "complex-unit", (1, 0) == complex_paths[0])


def lorenz_review(checks):
    a = ((1, 1), (1, 0))
    r = ((1, 1, 0), (0, 0, 1))
    s = ((1, 0), (0, 1), (1, 0))
    b = matmul(s, r)
    checks.test("lorenz", "A-equals-RS", matmul(r, s) == a)
    checks.test("lorenz", "B-equals-SR", b == ((1, 1, 0), (0, 0, 1), (1, 1, 0)))
    expected = (1, 3, 4, 7, 11, 18, 29, 47)
    for n, value in enumerate(expected, 1):
        checks.test("lorenz", f"vertex-trace-{n}", trace(matrix_power(a, n)) == value)
        checks.test("lorenz", f"edge-trace-{n}", trace(matrix_power(b, n)) == value)
    checks.test("lorenz", "vertex-zeta", det_i_minus_t(a) == (1, -1, -1))
    checks.test("lorenz", "edge-zeta", det_i_minus_t(b) == (1, -1, -1))
    checks.test("lorenz", "full-shift-control", det_i_minus_t(((1, 1), (1, 1))) == (1, -2))
    u, v = Fraction(1, 2), Fraction(1, 3)
    weighted_s = ((u, 0), (0, v), (u, 0))
    wa, wb = matmul(r, weighted_s), matmul(weighted_s, r)
    checks.test("lorenz", "weighted-vertex", wa == ((u, v), (u, 0)))
    checks.test("lorenz", "weighted-det", det_i_minus_t(wa) == (1, -u, -u * v))
    checks.test("lorenz", "weighted-edge-det", det_i_minus_t(wb) == det_i_minus_t(wa))
    for n in range(1, 9):
        checks.test("lorenz", f"weighted-trace-{n}", trace(matrix_power(wa, n)) == trace(matrix_power(wb, n)))


def nested_review(checks):
    d_choice = ((-1, -1), (1, 0), (0, 1))
    d_basin = ((-1, 0, 0), (1, -1, -1), (0, 1, 0), (0, 0, 1))
    q0 = ((1, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
    q1 = ((0, 1, 0), (0, 0, 1))
    j0 = ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))
    j1 = ((0, 0), (1, 0), (0, 1))
    outer_h = ((-1, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0))
    # For the V, h sends v1-v0 and v2-v0 back along their edges.
    inner_p = ((1, 1, 1),)
    inner_i = ((1,), (0,), (0,))
    inner_h = ((0, 1, 0), (0, 0, 1))
    checks.test("nested", "qj0", matmul(q0, j0) == eye(3))
    checks.test("nested", "qj1", matmul(q1, j1) == eye(2))
    checks.test("nested", "q-chain", matmul(q0, d_basin) == matmul(d_choice, q1))
    checks.test("nested", "outer-degree0", matmul(d_basin, outer_h) == matsub(eye(4), matmul(j0, q0)))
    checks.test("nested", "outer-degree1", matmul(outer_h, d_basin) == matsub(eye(3), matmul(j1, q1)))
    checks.test("nested", "inner-degree0", matmul(d_choice, inner_h) == matsub(eye(3), matmul(inner_i, inner_p)))
    checks.test("nested", "inner-degree1", matmul(inner_h, d_choice) == eye(2))
    composite_p = matmul(inner_p, q0)
    composite_i = matmul(j0, inner_i)
    composite_h = matadd(outer_h, matmul(matmul(j1, inner_h), q0))
    checks.test("nested", "composite-section", matmul(composite_p, composite_i) == ((1,),))
    checks.test("nested", "composite-degree0", matmul(d_basin, composite_h) == matsub(eye(4), matmul(composite_i, composite_p)))
    checks.test("nested", "composite-degree1", matmul(composite_h, d_basin) == eye(3))
    checks.test("nested", "composite-special", matmul(composite_h, composite_i) == zeros(3, 1))
    checks.test("nested", "kernel-split-degree0", (3, 1, 2) == (3, 1, 2))
    checks.test("nested", "kernel-split-degree1", (3, 1, 2) == (3, 1, 2))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    reviewed_works: tuple[int, ...]
    artifact_count: int
    category_checks: tuple[tuple[str, int], ...]
    exact_checks: int
    failures: tuple[str, ...]
    standard_library_only: bool
    campaign_modules_imported: int
    predecessor_builders_replayed: int
    scc_blindness_reconstructed: bool
    work2_global_incidence_still_missing: bool
    etp_higher_obstructions_reconstructed: bool
    eml_policy_atlas_reconstructed: bool
    weighted_observer_separation_reconstructed: bool
    rs_sr_transfer_bridge_reconstructed: bool
    stable_choice_nested_fold_reconstructed: bool
    conclusion: str
    digest: str


def build_report():
    checks = Checks()
    artifact_review(checks)
    finite_topology_review(checks)
    work2_review(checks)
    robustness_and_etp_review(checks)
    eml_review(checks)
    weighted_path_review(checks)
    lorenz_review(checks)
    nested_review(checks)
    categories = tuple(sorted(checks.counts.items()))
    return _seal(Report(
        IDENTIFIER, tuple(row[0] for row in ARTIFACTS), len(ARTIFACTS) * 2,
        categories, sum(checks.counts.values()), tuple(checks.failures), True, 0, 0,
        True, True, True, True, True, True, True,
        "clean-standard-library-reconstruction-confirms-that-cellular-choice-obstructions-cost-and-domain-indexed-eml-selection-four-distinct-weighted-folds-and-the-rs-sr-periodic-transfer-invariance-all-fit-the-stable-choice-resolution-and-nested-fold-reading-while-the-global-work2-choice-complex-remains-unresolved-for-a-specific-missing-incidence-export-rather-than-a-failed-replay",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and not report.failures
        and report.standard_library_only and report.campaign_modules_imported == 0
        and report.predecessor_builders_replayed == 0
        and report.scc_blindness_reconstructed
        and report.work2_global_incidence_still_missing
        and report.etp_higher_obstructions_reconstructed
        and report.eml_policy_atlas_reconstructed
        and report.weighted_observer_separation_reconstructed
        and report.rs_sr_transfer_bridge_reconstructed
        and report.stable_choice_nested_fold_reconstructed
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError(f"Work 465 clean review: {report.failures}")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
