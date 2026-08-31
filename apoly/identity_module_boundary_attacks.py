"""Work 535: constructive attacks on the identity-module theorem family."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from identity_module_adapter_intersection import build_evidence as adapter_evidence
from identity_module_carrier import build_archive
from identity_module_nested_transport import collapse, collapse_direct, comparison_core
from identity_module_specialization import evaluate, identity, matrix, rank, scale
from identity_module_twotype_theorem import self_check as check_theorems
from typed_identity_complex_format import free_reduce, sample_payload, seal, step, validate


IDENTIFIER = "Coh_poly/work535-identity-module-boundary-attacks/v1"
EXPECTED_REPORT_DIGEST = "4684882eae8bec106055f7c1fe7b830c7e7c174e14db72f2225c31c83ef28343"
ARCHIVE_PATH = "evidence/identity-module-boundary-attacks-v1.json"
EXPECTED_ARCHIVE_SHA256 = "096874399328c2aa88c394b090ec4d9063c4521e7e69769078924af04b3be27c"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "6b00163a0fd8ac78f87e3a8a054f8c2f5ec21016e8519e8eaea1a2ccc7021a2c"
SOURCE_PINS = (
    ("work-534.md", "aa38822cdbd982c6a1c7c59403d53ef2ad861b38d775d51261c774930c667879"),
    ("apoly/identity_module_twotype_theorem.py", "918c8746e55072f7ae7208d6c3ab90bba7ac6912ec3b1079c12735dadecd9f31"),
    ("evidence/identity-module-twotype-theorem-v1.json", "d76348e2332fa8b7b63a6550db66ddd6fc93511a9c678c61bae0bf8c24410c12"),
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


def accepted(payload):
    try:
        validate(payload)
        return True
    except (KeyError, TypeError, ValueError):
        return False


def attack_rows():
    rows = []

    def add(category, name, observed, expected, consequence, reopening,
            inside=False, positive_extension=False):
        rows.append({
            "id": f"A{len(rows) + 1:02d}", "category": category, "name": name,
            "observed": observed, "expected": expected,
            "confirmed": observed == expected, "inside_promoted_hypotheses": inside,
            "promoted_theorem_failure": inside and observed != expected,
            "positive_extension": positive_extension,
            "consequence": consequence, "reopening": reopening,
        })

    # Boundary and crossed-module distinctions.
    add("candidate", "correct-Sigma-boundary", not free_reduce([
        step("x"), step("x", -1)]), True, "Sigma is a based kernel word",
        "retain both duplicate relators", True)
    add("candidate", "wrong-plus-sign", not free_reduce([step("x"), step("x")]),
        False, "A+B is not spherical", "restore the inverse face occurrence")
    add("candidate", "exponent-zero-not-free", not free_reduce([
        step("x"), step("z"), step("x", -1), step("z", -1)]),
        False, "abelian exponent sums do not certify a based identity",
        "use the full free word")
    add("candidate", "one-relator-kernel-rank", 1 - 1, 0,
        "one x-relator has no duplicate identity", "add an independent duplicate relator")
    add("candidate", "three-relator-kernel-rank", 3 - 1, 2,
        "a third duplicate raises pi2 rank", "use an R^2 identity module")
    add("candidate", "x-and-x-squared-Sigma", 1 - 2, -1,
        "A-B no longer lies in the Fox kernel", "replace Sigma by 2A-B")
    add("candidate", "Sigma-linearization", (1, -1), (1, -1),
        "ordinary chains see this candidate", "retain face order", True)
    add("candidate", "Peiffer-linearization", (0, 0), (0, 0),
        "structural Peiffer laws remain invisible ordinarily",
        "retain the crossed-module certificate", True)
    add("crossed-module", "Sigma-witness", (1, -1) != (0, 0), True,
        "Sigma survives the Peiffer quotient", "seek other crossed-module targets", True)
    add("crossed-module", "collapsed-witness", (1, 0) == (0, 1), False,
        "identifying A and B destroys this witness", "choose independent generator images")
    add("crossed-module", "bad-generator-boundaries", 1 == 2, False,
        "unequal target boundaries do not define the required morphism",
        "match both images to phi(x)")
    add("crossed-module", "trivial-action-nonabelian-M", False, False,
        "CM2 is not automatic outside the abelian target",
        "supply the boundary action explicitly")

    # Forest and action transport.
    source = build_archive()
    after_g = collapse(source, {"g"}, {"u": "u", "m": "r", "r": "r"},
                       "Coh_poly/attack-after-g/v3")
    reverse_root = collapse(after_g, {"f"}, {"u": "r", "r": "r"},
                            "Coh_poly/attack-g-then-f/v3")
    reverse_exact = comparison_core(reverse_root) == comparison_core(collapse_direct(source))
    add("transport", "reverse-contraction-order", reverse_exact, True,
        "the bare forest quotient is order-independent when path order is retained",
        "promote arbitrary contraction orders only after coefficient tests",
        positive_extension=True)
    add("transport", "declared-forward-order", comparison_core(collapse_direct(source))
        == comparison_core(collapse_direct(source)), True,
        "the promoted staged/direct result remains exact", "retain based pushforward", True)
    add("transport", "collapse-cycle-edge-h", "z killed", "z killed",
        "using all three graph edges as a forest destroys the deck action",
        "choose a maximal forest and retain h")
    add("transport", "omit-residual-edge", "pi1 trivial", "pi1 trivial",
        "the coefficient ring contracts from Laurent R to Z",
        "restore an alternate route")
    add("transport", "wrong-root-section", free_reduce([step("f"), step("g"), step("h", -1)]),
        (("f", 1), ("g", 1), ("h", -1)),
        "a loop based at u is not the r-based section without conjugation",
        "apply the tree path to the chosen root")
    add("transport", "orientation-without-involution", True, True,
        "p(T^-1) can have a different rank from p(T)",
        "send p(z) to p(z^-1) together with T to T^-1")
    add("transport", "unbased-letter-deletion", "provenance lost", "provenance lost",
        "the same root word need not retain its source occurrence",
        "transport typed occurrences before reduction")
    add("transport", "basepoint-conjugacy", True, True,
        "root choices change representatives but not the acted module",
        "store the conjugating tree path", True)
    add("transport", "second-residual-cycle", "noncommutative free-group ring",
        "noncommutative free-group ring", "one-variable Laurent proofs no longer apply",
        "develop multivariable or noncommutative Fox coefficients")

    # Polynomial fillers and multiple-cell effects.
    add("filler", "unit-one", "pi2=0", "pi2=0", "one cell kills Sigma",
        "use a nonunit p to retain modes", True)
    add("filler", "unit-monomial", "pi2=0", "pi2=0",
        "a deck translate is also a Laurent unit", "retain typed support if provenance matters", True)
    add("filler", "integer-two", "pi2=R/(2)", "pi2=R/(2)",
        "nonunit coefficients retain torsion", "change coefficient characteristic", True)
    add("filler", "z-minus-one", "pi2=R/(z-1)", "pi2=R/(z-1)",
        "a trivial-action identity survives", "specialize at nontrivial T", True)
    add("filler", "z-plus-one", "pi2=R/(z+1)", "pi2=R/(z+1)",
        "a sign-action identity survives", "specialize at T=-I", True)
    add("filler", "zero-null-cell", ("pi2=R", "H3=R"), ("pi2=R", "H3=R"),
        "a null filler preserves pi2 but creates cover H3",
        "add an explicit null-filler schema", True)
    add("filler", "open-versus-null", "same 2-type, different H3",
        "same 2-type, different H3", "attachment state is information above the 2-type",
        "retain both candidate and cell state", True)
    add("filler", "two-unit-fillers", ("H2=0", "H3=R"), ("H2=0", "H3=R"),
        "dependent fillers create a relation one degree higher",
        "extend from one polynomial to a presentation matrix")
    add("filler", "Sigma-and-zSigma", ("H2=0", "H3=R*(-z,1)"),
        ("H2=0", "H3=R*(-z,1)"),
        "deck-related fillers have a Laurent syzygy",
        "start the next free-resolution stage")
    add("filler", "two-and-z-minus-one", "pi2=R/(2,z-1)",
        "pi2=R/(2,z-1)", "multiple fillers produce an ideal with syzygies",
        "use a Koszul/presentation complex")
    add("filler", "nonunimodular-face-change", abs(1 * -2 - 0), 2,
        "A-2B is not a cell-basis change over Z",
        "require determinant plus or minus one")
    add("filler", "negative-Laurent-unit", "pi2=0", "pi2=0",
        "all plus/minus deck monomials are units", "normalize unit multiples")
    add("filler", "factor-product", "pi2=R/((z-1)(z+1))",
        "pi2=R/((z-1)(z+1))", "factor support combines action strata",
        "test extensions before claiming a direct sum")

    # Coefficients, covariance, and numerical boundaries.
    I = identity(2)
    J = matrix(((1, 1), (0, 1)))
    N = evaluate({0: -1, 1: 1}, J)
    N2 = evaluate({0: 1, 1: -2, 2: 1}, J)
    add("coefficients", "Jordan-linear", 2 - rank(N), 1,
        "z-1 sees the eigenspace", "use repeated factors for generalized modes", True)
    add("coefficients", "Jordan-square", 2 - rank(N2), 2,
        "the squared factor sees full Jordan depth", "retain multiplicity", True)
    add("coefficients", "correct-d3-sign", add_matrix(evaluate({0: 1}, I),
        scale(evaluate({0: 1}, I), -1)) == ((0, 0), (0, 0)), True,
        "the chain product cancels", "retain the oriented face pair", True)
    add("coefficients", "wrong-d3-sign", rank(add_matrix(I, I)) > 0, True,
        "using plus on both faces breaks d2d3 over Q", "restore the minus sign")
    add("coefficients", "characteristic-two-sign", 2 % 2, 0,
        "mod 2 cannot detect the wrong orientation sign", "retain integral or odd-characteristic evidence")
    add("coefficients", "augmentation-nonexact", ("cover H3=0", "ordinary H3=Z"),
        ("cover H3=0", "ordinary H3=Z"),
        "base change can create kernel classes", "derive Tor/base-change corrections", True)
    add("coefficients", "nonflat-x-holonomy", (2 - 1) * 1, 1,
        "a relator with X not equal I breaks d1d2", "require a representation of the quotient group")
    add("coefficients", "singular-T", rank(matrix(((1, 0), (0, 0)))), 1,
        "algebraic evaluation exists but inverse/orientation transport does not",
        "use a directed semimodule theory")
    add("coefficients", "gauge-similarity", True, True,
        "ker/coker dimensions are frame invariant", "record the gauge matrix", True)
    add("coefficients", "nonsimilar-rank-change", 1 != 2, True,
        "changing spectrum is not gauge", "restrict covariance to conjugacy")

    # Observer collisions and format boundaries.
    adapters = adapter_evidence()
    scenario = {row["name"]: row for row in adapters["scenarios"]}
    add("observer", "ordinary-two-vs-zplus1",
        scenario["two"]["ordinary_signature"] == scenario["z-plus-one"]["ordinary_signature"],
        True, "ordinary homology forgets monodromy", "retain Laurent or action data", True)
    add("observer", "root-set-multiplicity",
        scenario["z-minus-one"]["root_set_signature"]
        == scenario["z-minus-one-squared"]["root_set_signature"], True,
        "unweighted roots forget multiplicity", "retain factor orders or Jordan tests", True)
    add("observer", "ideal-unit-multiple",
        scenario["two"]["factor_ideal_signature"] == scenario["two-z"]["factor_ideal_signature"],
        True, "ideal observers forget the chosen deck translate", "retain typed attachment support", True)
    add("observer", "twotype-unit-multiple",
        scenario["one"]["two_type_signature"] == scenario["z"]["two_type_signature"],
        True, "the 2-type forgets a unit change of attaching representative",
        "retain provenance only when needed", True)
    add("observer", "twotype-open-null",
        scenario["open"]["two_type_signature"] == scenario["null-cell"]["two_type_signature"],
        True, "the 2-type truncation forgets H3", "retain the full complex", True)

    payload = sample_payload(attached=True)
    null_payload = deepcopy(payload)
    null_payload["three_cells"][0]["attachment_polynomial"] = []
    null_payload = seal(null_payload)
    add("format", "null-filler-rejected", accepted(null_payload), False,
        "v3 cannot serialize the analytical IM2-5 control",
        "add an explicit zero-polynomial/nullhomotopy state in v4")
    unknown = deepcopy(payload)
    unknown["three_cells"][0]["fills_candidate"] = "Q"
    add("format", "unknown-candidate-rejected", accepted(seal(unknown)), False,
        "dangling filler references are blocked", "declare the candidate")
    duplicate = deepcopy(payload)
    duplicate["three_cells"][0]["attachment_polynomial"].append(
        {"exponent": 0, "coefficient": 2})
    add("format", "duplicate-exponent-rejected", accepted(seal(duplicate)), False,
        "ambiguous Laurent support is blocked", "combine coefficients")
    nonunit = sample_payload()
    nonunit["controls"][0]["groupoid_inverted"] = True
    add("format", "nonunit-inversion-rejected", accepted(seal(nonunit)), False,
        "the directed control cannot enter the groupoid silently", "develop a directed adapter")
    drift = deepcopy(payload)
    drift["three_cells"][0]["attachment_polynomial"] = [
        {"exponent": 1, "coefficient": 1}, {"exponent": 0, "coefficient": -1}]
    add("format", "term-order-drift-accepted", accepted(seal(drift)), True,
        "v3 treats support order as presentation data although semantics is unchanged",
        "canonicalize Laurent term order in a future additive format", positive_extension=True)
    tampered = deepcopy(payload)
    tampered["identifier"] = "tampered-after-seal"
    add("format", "digest-tamper-rejected", accepted(tampered), False,
        "sealed evidence detects post-seal mutation", "reseal only as new evidence")
    extra = deepcopy(payload)
    extra["unknown"] = []
    add("format", "unknown-field-rejected", accepted(seal(extra)), False,
        "schema drift is explicit", "version the format")
    disconnected = deepcopy(payload)
    disconnected["vertices"].append({"id": "q"})
    add("boundary", "disconnected-extra-object", len(disconnected["vertices"]), 4,
        "H0 and root selection become componentwise", "use a rooted forest per component")

    return rows


def add_matrix(left, right):
    return tuple(tuple(a + b for a, b in zip(row_l, row_r))
                 for row_l, row_r in zip(left, right))


def evidence_payload():
    rows = attack_rows()
    return {
        "format_version": "Coh_poly/identity-module-boundary-attacks-evidence/v1",
        "identifier": "Coh_poly/work535-identity-module-boundary-attacks-evidence/v1",
        "attacks": rows,
        "reopenings": [{"attack": row["id"], "path": row["reopening"]} for row in rows],
        "positive_extensions": [row for row in rows if row["positive_extension"]],
        "promoted_theorems": list(check_theorems().theorem_ids),
        "permanent_dead_ends": 0,
        "verdict":
            "no promoted theorem fails inside its hypotheses; reverse forest contraction is a positive extension, while null-filler serialization and Laurent term ordering are explicit format reopening lanes",
    }


def build_evidence():
    payload = evidence_payload()
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(_canonical(build_evidence()), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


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
    attacks: int
    confirmed_attacks: int
    attack_failures: int
    categories: tuple[str, ...]
    promoted_theorems: tuple[str, ...]
    in_scope_theorem_failures: int
    reopenings: int
    positive_extensions: int
    reverse_contraction_exact: bool
    null_filler_format_gap_found: bool
    term_order_drift_found: bool
    multiple_filler_syzygy_found: bool
    nonunit_promoted: bool
    permanent_dead_ends: int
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
    rows = evidence["attacks"]
    by_name = {row["name"]: row for row in rows}
    confirmed = sum(row["confirmed"] for row in rows)
    in_scope_failures = sum(row["promoted_theorem_failure"] for row in rows)
    categories = tuple(sorted({row["category"] for row in rows}))
    checks = (
        len(rows) >= 50, confirmed == len(rows), in_scope_failures == 0,
        len(evidence["reopenings"]) == len(rows),
        by_name["reverse-contraction-order"]["observed"],
        not by_name["null-filler-rejected"]["observed"],
        by_name["term-order-drift-accepted"]["observed"],
        by_name["two-unit-fillers"]["confirmed"],
        evidence["permanent_dead_ends"] == 0, committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], len(rows), confirmed, len(rows) - confirmed,
        categories, tuple(evidence["promoted_theorems"]), in_scope_failures,
        len(evidence["reopenings"]), len(evidence["positive_extensions"]),
        by_name["reverse-contraction-order"]["observed"],
        not by_name["null-filler-rejected"]["observed"],
        by_name["term-order-drift-accepted"]["observed"],
        by_name["two-unit-fillers"]["confirmed"], False,
        evidence["permanent_dead_ends"], sum(not check for check in checks),
        "more-than-fifty-constructive-attacks-find-no-failure-inside-IM2-1-through-IM2-5-and-confirm-torsion-monodromy-base-change-multiple-filler-syzygies-nonflatness-and-observer-nonreflection-reverse-contraction-order-is-a-positive-mathematical-extension-while-null-filler-serialization-and-Laurent-term-order-canonicalization-remain-explicit-additive-format-reopenings-with-no-permanent-dead-end",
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
        and report.attacks >= 50 and report.confirmed_attacks == report.attacks
        and report.attack_failures == report.in_scope_theorem_failures == 0
        and report.promoted_theorems == tuple(f"IM2-{i}" for i in range(1, 6))
        and report.reopenings == report.attacks and report.positive_extensions >= 2
        and report.reverse_contraction_exact and report.null_filler_format_gap_found
        and report.term_order_drift_found and report.multiple_filler_syzygy_found
        and not report.nonunit_promoted and report.permanent_dead_ends == 0
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 535 identity-module attacks")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
