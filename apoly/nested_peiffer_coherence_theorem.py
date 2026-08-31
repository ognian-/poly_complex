"""Work 521: promotion of nested-relative and Peiffer transport theorems."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from nested_adapter_intersection import self_check as adapter_check
from nested_integral_chains import self_check as integral_check
from nested_peiffer_carrier import self_check as carrier_check
from nested_relative_quotient import self_check as quotient_check
from nested_twisted_three_chain import self_check as twisted_check
from peiffer_crossed_module import self_check as peiffer_check
from typed_coherence_complex_format import self_check as format_check


IDENTIFIER = "Coh_poly/work521-nested-peiffer-coherence-theorem/v1"
EXPECTED_REPORT_DIGEST = "248684a85ed8d0aa8220ba5263f26904f0c31214ba40c6ad5aa5a28caebb370b"
ARCHIVE_PATH = "evidence/nested-peiffer-coherence-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1a8c0ee67c1446ab52593e9d30f8aa18f1b15491393cd99f5b67fb6256ad8c96"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "2d3f52491157dabc205eea0a3a5d8b4d6d41233cb96a5028c3746391bfc9f63a"
SOURCE_PINS = (
    ("work-513.md", "3802c2fc0b8586dcc92c4298c10c3a4b3f2317dab2b820ed2a2a3ac8a27df7b9"),
    ("work-514.md", "ef2c2301eeaf6d4e81c2b77d6d1afee12b7f7c4b16b506fc8cdf9796e0c79156"),
    ("work-515.md", "e142e8a87c29797110c580061a32dc8dd9648f7b881fe208402eb86fddd55ab5"),
    ("work-516.md", "f40708e7e5aeef1389acaf741b803c76fdc6d3defdd09c2a9c4825fa13d19683"),
    ("work-517.md", "2585e43ec7094f1d71a162841847c1c5b4b99658f01793ccd8e4739ace697a93"),
    ("work-518.md", "3105dca932ff7a0a652b9cf29aad44e2afd5f0666fb633b706a100ea36e499e9"),
    ("work-519.md", "ccb7b27799376b1cdcb922d3c5a164c2120c908f799929f862bc76ce620194c7"),
    ("work-520.md", "730dfa5067474688feea3d1567d4936f526f49b6f15c49308bdb9f6faf13512c"),
    ("evidence/nested-adapter-intersection-v1.json", "2fc7cf223db5397d6b434dca2e8c22a7274f582205946af2b979fb918e36ef37"),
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


@dataclass(frozen=True, slots=True)
class Theorem:
    theorem_id: str
    name: str
    scope: str
    hypotheses: tuple[str, ...]
    conclusions: tuple[str, ...]
    proof_route: tuple[str, ...]
    forbidden_strengthening: str


THEOREMS = (
    Theorem(
        "NRC-1", "two-stage relative coherence transport",
        "finite v2 typed complexes with an ordered pair of acyclic relative forest stages",
        (
            "oriented path groupoid with rooted object map",
            "based face words and functorially pushed face bases",
            "literal shells or canonical Peiffer certificates with composable whiskers",
            "stage quotients preserve face and three-cell identifiers",
        ),
        (
            "q2 composed with q1 equals the direct full-forest quotient after canonical root identification",
            "the equality holds before reduction on paths, relators and expanded literal shells",
            "canonical Peiffer tokens commute with both staged and direct pushforward",
        ),
        (
            "forest collapse is a functor preserving path product and inverse",
            "literal expansion is assembled only from product, inverse and whiskering",
            "Peiffer naturality follows from q(boundary P)=boundary(qP) and q(^hQ)=^(qh)(qQ)",
        ),
        "does not cover cyclic folds, nonfunctorial deletion, or inferred unsupplied cells",
    ),
    Theorem(
        "NRC-2", "adjacent-shell interchange",
        "the R,S,D pattern with D equal to the reduced product of whiskered S followed by R",
        (
            "R transports a to b across f and S transports b to x across g",
            "D transports a directly to x across fg",
            "the three recorded literal shells have the Work-515 orientations and bases",
        ),
        (
            "D remains the composite relation at source, middle and root",
            "the direct shell A+D-X is the sum of the three supplied ordinary columns",
            "the two elementary integral contractions and homotopies compose to the direct contraction",
        ),
        (
            "free-reduce (f S f^-1)R to D",
            "add C_ab, C_bx and C_composite in the ordinary relation module",
            "use h_fg=h_f+i_f h_g q_f",
        ),
        "does not assert that every trio of syzygies admits this interchange pattern",
    ),
    Theorem(
        "NRC-3", "Peiffer transport through rooted presentation morphisms",
        "based presentation morphisms preserving relator generators, boundary and left action",
        (
            "P and Q are based positive relation occurrences",
            "the free pre-crossed module uses boundary(^wF)=w boundary(F) w^-1",
            "the target crossed module is the quotient by canonical Peiffer elements",
        ),
        (
            "q(<P,Q>)=<qP,qQ>",
            "q descends from free pre-crossed modules to their Peiffer quotients",
            "the law is equivariant under base-group action",
        ),
        (
            "expand q(P Q P^-1 (^{boundary P}Q)^-1)",
            "apply preservation of product, inverse, boundary and action",
            "identify the resulting canonical target Peiffer word",
        ),
        "does not claim completeness of a crossed resolution or nonzero pi2",
    ),
    Theorem(
        "NRC-4", "nested right-Fox shell composition",
        "the adjacent-shell pattern with a flat invertible local system in the frozen column/left-action/right-Fox convention",
        (
            "F and G are the transports on f and g",
            "all seven face holonomies are identity",
            "cell inputs remain based at u or m as recorded",
        ),
        (
            "the inner and outer negative whisker blocks are -F and -G",
            "C_direct=C_ab+C_bx composed with F+C_composite",
            "the direct X block is -GF and the staged/direct twisted chain maps compose",
        ),
        (
            "normalize both tree transports to identity at the root",
            "construct the root right-Fox complex and pull it back through degreewise frames",
            "cancel B,R,S blocks after transporting the m-based cell input by F",
        ),
        "does not cover nonflat, nonunit, approximate, or convention-switched coefficients",
    ),
)


BOUNDARIES = (
    "fold cycles require maximal-forest plus residual-holonomy data",
    "nonunit arrows require a directed relation/span semantics",
    "nonflat coefficients receive no local-system homology",
    "a zero ordinary or twisted column does not certify a Peiffer law",
    "the fixture does not present a complete homotopy 2-type",
    "derived cycles do not determine the typed fiber map that produced them",
    "left/right Fox conventions are not silently interchanged",
    "adapter agreement does not identify proof, deck, unit, root or action ontologies",
    "ordinary H3 of the typed shadow is not promoted to nonzero pi3 or pi2",
)


def _evidence_payload():
    reports = {
        "format": format_check(), "carrier": carrier_check(),
        "quotient": quotient_check(), "peiffer": peiffer_check(),
        "integral": integral_check(), "twisted": twisted_check(),
        "adapters": adapter_check(),
    }
    obligations = {
        "v2_lanes_separate": reports["format"].peiffer_reduced_face_tokens > 0
                             and reports["format"].peiffer_reduced_edge_steps == 0,
        "minimal_carrier_valid": reports["carrier"].failures == 0,
        "staged_direct_core_equal": reports["quotient"].staged_direct_core_equal,
        "literal_transport_exact": reports["quotient"].literal_transport_failures == 0,
        "peiffer_token_transport_exact": reports["quotient"].peiffer_transport_failures == 0,
        "peiffer_quotient_rewrite_exact": reports["peiffer"].peiffer_quotient_normal_lengths == (0, 0, 0),
        "naive_commutator_rejected": all(value > 0 for value in reports["peiffer"].naive_commutator_boundary_lengths),
        "integral_contractions_compose": reports["integral"].homotopy_composes,
        "literal_kernel_exhausted": reports["integral"].literal_rank == reports["integral"].relation_kernel_rank,
        "twisted_chain_maps_compose": reports["twisted"].quotient_composition_failures == 0,
        "twisted_GF_order_detected": not reports["twisted"].wrong_fold_order_chain_zero,
        "typed_middle_transport_required": not reports["twisted"].omitted_middle_transport_matches_direct,
        "adapter_nonreflection": not reports["adapters"].ordinary_linearization_distinguishes_peiffer,
        "no_common_ontology": not reports["adapters"].adapters_identified_as_common_ontology,
    }
    return {
        "format_version": "Coh_poly/nested-peiffer-coherence-theorem-evidence/v1",
        "identifier": "Coh_poly/work521-nested-peiffer-coherence-theorem-evidence/v1",
        "theorems": THEOREMS,
        "proof_obligations": obligations,
        "report_digests": tuple((name, report.digest) for name, report in reports.items()),
        "boundaries": BOUNDARIES,
        "promoted_theorems": len(THEOREMS),
        "unsupported_strengthenings_promoted": 0,
    }


def build_evidence_archive():
    payload = _canonical(_evidence_payload())
    payload["archive_digest"] = _digest(payload)
    return payload


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    archive_semantic_digest: str
    theorem_ids: tuple[str, ...]
    theorem_hypothesis_counts: tuple[int, ...]
    theorem_conclusion_counts: tuple[int, ...]
    proof_obligations: int
    proof_obligations_satisfied: int
    boundary_count: int
    staged_direct_promoted: bool
    adjacent_interchange_promoted: bool
    peiffer_transport_promoted: bool
    nested_twisted_composition_promoted: bool
    complete_crossed_resolution_promoted: bool
    nonzero_pi2_promoted: bool
    common_ontology_promoted: bool
    predecessor_failures: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence_archive()
    obligations = evidence["proof_obligations"]
    raw = (json.dumps(evidence, sort_keys=True, indent=2, ensure_ascii=True)
           + "\n").encode("ascii")
    sha = hashlib.sha256(raw).hexdigest()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    checks = (
        tuple(row.theorem_id for row in THEOREMS) == ("NRC-1", "NRC-2", "NRC-3", "NRC-4"),
        all(obligations.values()), len(BOUNDARIES) == 9,
        evidence["promoted_theorems"] == 4,
        evidence["unsupported_strengthenings_promoted"] == 0,
        committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, sha, evidence["archive_digest"],
        tuple(row.theorem_id for row in THEOREMS),
        tuple(len(row.hypotheses) for row in THEOREMS),
        tuple(len(row.conclusions) for row in THEOREMS),
        len(obligations), sum(obligations.values()), len(BOUNDARIES),
        True, True, True, True, False, False, False, 0,
        sum(not check for check in checks),
        "four-scoped-theorems-promote-strict-two-stage-transport-adjacent-shell-interchange-functorial-Peiffer-descent-and-nested-right-Fox-composition-their-common-proof-is-that-rooted-forest-morphisms-preserve-product-inverse-boundary-whiskering-and-action-while-the-twisted-form-requires-explicit-fiber-transport-and-none-of-the-results-promotes-cycles-nonunits-nonflatness-complete-crossed-resolutions-nonzero-pi2-or-a-common-adapter-ontology",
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
        and report.theorem_ids == ("NRC-1", "NRC-2", "NRC-3", "NRC-4")
        and report.proof_obligations == report.proof_obligations_satisfied == 14
        and report.boundary_count == 9 and report.staged_direct_promoted
        and report.adjacent_interchange_promoted and report.peiffer_transport_promoted
        and report.nested_twisted_composition_promoted
        and not report.complete_crossed_resolution_promoted
        and not report.nonzero_pi2_promoted and not report.common_ontology_promoted
        and report.predecessor_failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and expected_ok and committed_ok
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed=check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 521 nested Peiffer coherence theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
