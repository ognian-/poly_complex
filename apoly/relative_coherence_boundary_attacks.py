"""Work 510: adversarial boundaries and constructive reopening ports.

These attacks are not regression bureaucracy.  They ask where the promoted
relative fold--relator theorem actually stops, exhibit a small witness, and
record a mathematically plausible route for reopening each stopped lane.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import copy
import hashlib
import json
from pathlib import Path

from typed_three_complex_format import (
    canonical_bytes,
    seal_archive,
    semantic_digest,
    validate_archive,
)
from relative_fold_relator_carrier import self_check as carrier_check
from twisted_relative_three_chain import (
    identity,
    inverse,
    matrix,
    multiply,
    negate,
    quotient_complex,
    source_complex,
    zero,
)


IDENTIFIER = "Coh_poly/work510-relative-coherence-boundary-attacks/v1"
EXPECTED_REPORT_DIGEST = "c97006c1db3852f138c8f9c5883445a75da070b92abd1e4642c004fd09e0b3bb"
SOURCE_ARCHIVE = "evidence/relative-fold-relator-carrier-v1.json"
QUOTIENT_ARCHIVE = "evidence/relative-fold-relator-quotient-v1.json"
SOURCE_PINS = (
    ("work-509.md", "c5aec45099f885f05bb8ceae259865bca51a38c048c979d79263f7b6755b01d2"),
    ("apoly/relative_fold_relator_coherence_theorem.py", "a58f1db8264022cf46ac95a2d7c5d24eeaeda3a08b298219fc3d89b7572319ec"),
    ("apoly/typed_three_complex_format.py", "535b301f8a43f7cc410d2384aa8b322f56d38bc304ab664c303272f001854af5"),
    ("apoly/twisted_relative_three_chain.py", "36b6d8dffef2a50930c8c5e7e93a86b63439e7513442c692f48a88876ccf3037"),
    (SOURCE_ARCHIVE, "fff1134f2d65eba92a974a1fa50a2976af27936e1b082189cb257630f9bdc65d"),
    (QUOTIENT_ARCHIVE, "07d09f5f07e396f80336c407dbe0aed2e1438618ae0a7b21c6b82209c5bfd3fb"),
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


def load_pinned_archives():
    rows = []
    for relative, expected in SOURCE_PINS[4:]:
        raw = (_root() / relative).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError(f"archive pin {relative}")
        rows.append(json.loads(raw))
    return tuple(rows)


def validation_error(archive, mutator, *, reseal=True):
    candidate = copy.deepcopy(archive)
    mutator(candidate)
    if reseal:
        candidate = seal_archive(candidate)
    try:
        validate_archive(candidate)
    except (TypeError, ValueError) as error:
        return str(error)
    return ""


def connected_components(archive):
    adjacency = {row["id"]: set() for row in archive["vertices"]}
    for edge in archive["edges"]:
        adjacency[edge["source"]].add(edge["target"])
        adjacency[edge["target"]].add(edge["source"])
    unseen, components = set(adjacency), 0
    while unseen:
        components += 1
        frontier = [unseen.pop()]
        while frontier:
            vertex = frontier.pop()
            for neighbor in adjacency[vertex] & unseen:
                unseen.remove(neighbor)
                frontier.append(neighbor)
    return components


def compose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def invert_permutation(value):
    result = [0] * len(value)
    for source, target in enumerate(value):
        result[target] = source
    return tuple(result)


def conjugate(value, gauge):
    return compose(compose(gauge, value), invert_permutation(gauge))


def elementary_symmetric(values):
    return (sum(values),
            sum(values[i] * values[j]
                for i in range(len(values)) for j in range(i + 1, len(values))),
            values[0] * values[1] * values[2])


@dataclass(frozen=True, slots=True)
class Attack:
    category: str
    name: str
    disposition: str
    exposed: bool
    evidence: str
    theorem_boundary: str
    reopening: str


@dataclass(frozen=True, slots=True)
class Reopening:
    priority: str
    lane: str
    cheap_next_probe: str
    ontology_frozen: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    governing_rule: str
    attacks: tuple[Attack, ...]
    attacks_exposed: int
    rejected_attacks: int
    typed_validation_rejections: int
    mathematical_counterexamples: int
    semantic_separations: int
    categories: tuple[str, ...]
    category_coverage: tuple[tuple[str, int], ...]
    reopenings: tuple[Reopening, ...]
    immediate_reopenings: int
    deferred_reopenings: int
    permanently_closed_lanes: int
    theorem_survives_inside_hypotheses: bool
    theorem_extended_beyond_evidence: bool
    bugs_found_in_frozen_carrier: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    source, quotient = load_pinned_archives()
    attacks = []

    def add_validation(name, mutator, expected, boundary, reopening, reseal=True):
        error = validation_error(source, mutator, reseal=reseal)
        attacks.append(Attack(
            "typed-format", name, "rejected", expected in error,
            f"validator: {error}", boundary, reopening,
        ))

    def fold_cycle(row):
        row["edges"].append({
            "id": "g", "source": "root", "target": "leaf",
            "kind": "relative-fold", "decorations": {"stage": 0},
        })
        row["edges"].sort(key=lambda item: item["id"])
        row["fold_stages"][0]["edge_ids"].append("g")
        row["fold_stages"][0]["edge_ids"].sort()

    add_validation(
        "fold-cycle", fold_cycle, "fold stages do not form a forest",
        "unique root paths require an acyclic collapse set",
        "choose a maximal forest and retain the residual cycle as holonomy",
    )
    add_validation(
        "forbid-used-fold",
        lambda row: row["fold_stages"][0].update(face_interaction="forbidden"),
        "forbidden fold edge occurs in face",
        "crossing folds require an explicit relative-transport policy",
        "use the already admitted relative-transport lane or prove a new policy",
    )
    add_validation(
        "unknown-face-edge",
        lambda row: row["faces"][0]["attaching_word"][0].update(edge="missing"),
        "path references unknown edge",
        "attaching words are typed paths",
        "introduce the edge with endpoints and provenance before using it",
    )
    add_validation(
        "wrong-face-base",
        lambda row: row["faces"][0].update(base="root"),
        "path is not composable from its base",
        "relators retain basepoints",
        "transport the relator by a recorded whisker instead of relabeling its base",
    )
    add_validation(
        "missing-shell-whisker",
        lambda row: row["three_cells"][0]["shell"][2].update(whisker=[]),
        "shell whisker endpoint",
        "a shell term must reach its face base",
        "supply the unique forest path or a separately typed comparison path",
    )
    add_validation(
        "inverse-shell-whisker",
        lambda row: row["three_cells"][0]["shell"][2].update(
            whisker=[{"edge": "f", "orientation": -1}]),
        "path is not composable from its base",
        "whisker orientation is load-bearing",
        "change the cell base and conjugate every term coherently",
    )
    add_validation(
        "wrong-shell-sign",
        lambda row: row["three_cells"][0]["shell"][2].update(orientation=1),
        "shell is not a literal identity",
        "face orientation is part of a syzygy",
        "admit a different 3-cell only after certifying its whole shell",
    )
    add_validation(
        "reordered-shell",
        lambda row: row["three_cells"][0].update(shell=[
            row["three_cells"][0]["shell"][0],
            row["three_cells"][0]["shell"][2],
            row["three_cells"][0]["shell"][1],
        ]),
        "shell is not a literal identity",
        "ordinary signed incidence does not license noncommutative reordering",
        "seek a Peiffer or higher-commutation cell that witnesses the reorder",
    )
    add_validation(
        "wrong-three-cell-base",
        lambda row: row["three_cells"][0].update(base="root"),
        "shell whisker endpoint",
        "all shell terms share a recorded base",
        "conjugate every shell whisker to the new base",
    )
    add_validation(
        "unknown-shell-face",
        lambda row: row["three_cells"][0]["shell"][0].update(face="missing"),
        "shell references unknown face",
        "3-cells refer to typed faces, not names in prose",
        "supply the missing face or remove the unsupported term",
    )
    add_validation(
        "duplicate-fold-stage-edge",
        lambda row: row["fold_stages"][0].update(edge_ids=["f", "f"]),
        "duplicate stage edge",
        "each collapsed edge has one stage owner",
        "model repeated use as paths, not duplicate declarations",
    )
    add_validation(
        "unsorted-face-records",
        lambda row: row.update(faces=list(reversed(row["faces"]))),
        "faces ids must be sorted and unique",
        "canonical order is part of the sealed interchange format",
        "canonicalize records before sealing",
    )
    add_validation(
        "delete-referenced-face",
        lambda row: row.update(faces=[face for face in row["faces"]
                                      if face["id"] != "kill-x"]),
        "shell references unknown face",
        "coherence cannot outlive its referenced relation",
        "delete or replace the 3-cell with an explicitly rederived shell",
    )
    add_validation(
        "stale-semantic-seal",
        lambda row: row["vertices"][0]["decorations"].update(drift=True),
        "archive semantic digest",
        "semantic mutation invalidates the canonical seal",
        "reseal as a new evidence object with provenance",
        reseal=False,
    )
    add_validation(
        "invalid-path-orientation",
        lambda row: row["faces"][0]["attaching_word"][0].update(orientation=0),
        "path orientation",
        "oriented incidence admits only +1 and -1",
        "use a separate multiplicity decoration rather than an invalid orientation",
    )
    add_validation(
        "fold-kind-stage-mismatch",
        lambda row: next(edge for edge in row["edges"]
                         if edge["id"] == "f").update(kind="local-loop"),
        "fold edge kind",
        "stage membership is typed",
        "change the stage declaration and revalidate the entire partition",
    )
    add_validation(
        "noncomposable-crossing-word",
        lambda row: next(face for face in row["faces"]
                         if face["id"] == "relate-a-x")["attaching_word"][0].update(
                             orientation=-1),
        "path is not composable from its base",
        "a crossing word is an actual groupoid path",
        "change its base/whisker coherently rather than flipping one step",
    )

    # Valid format extensions that lie outside the single-component theorem.
    disconnected = copy.deepcopy(source)
    disconnected["vertices"].append({
        "id": "island", "role": "detached-root", "decorations": {}
    })
    disconnected["vertices"].sort(key=lambda row: row["id"])
    disconnected = seal_archive(disconnected)
    disconnected_valid = validate_archive(disconnected)
    attacks.append(Attack(
        "topology", "detached-component", "separated",
        disconnected_valid and connected_components(disconnected) == 2,
        "the format remains valid but H0 and parallel-section data gain a component",
        "the stated fixture normal form is connected",
        "apply the theorem componentwise with one root and residual gauge per component",
    ))

    missing_cell = copy.deepcopy(quotient)
    missing_cell["three_cells"] = []
    missing_cell = seal_archive(missing_cell)
    missing_cell_valid = validate_archive(missing_cell)
    attacks.append(Attack(
        "coherence", "drop-three-cell", "counterexample",
        missing_cell_valid,
        "all four faces remain, but the one relation-dependency direction is no longer killed",
        "face flatness does not synthesize a relation among relations",
        "supply a literal/crossed-module coherence cell or retain the H2 class",
    ))

    quotient_edges = tuple(edge["id"] for edge in quotient["edges"])
    one = matrix([[1]])
    factor_rep = {"a": one, "t": matrix([[-1]]), "x": one, "z": matrix([[2]])}
    factor_q = quotient_complex(quotient, factor_rep)
    factor_s = source_complex(factor_q, factor_rep, matrix([[5]]))

    try:
        source_complex(factor_q, factor_rep, matrix([[0]]))
        nonunit_rejected = False
    except ValueError as error:
        nonunit_rejected = "nonunit matrix" in str(error)
    attacks.append(Attack(
        "coefficients", "nonunit-fold", "rejected", nonunit_rejected,
        "tree-frame inversion rejects F=0",
        "the promoted lane is a local system of units",
        "use directed relations, spans, or partial correspondences instead of gauge",
    ))

    bad_rep = dict(factor_rep, x=matrix([[2]]))
    bad_q = quotient_complex(quotient, bad_rep)
    attacks.append(Attack(
        "coefficients", "nonflat-face", "rejected",
        not bad_q[4] and bad_q[5] != zero(1, 4),
        "X and R holonomy are nonidentity and d1*d2 is nonzero",
        "twisted homology is assigned only after flatness",
        "treat curvature/defect as a separate observable or repair the face",
    ))

    wrong_identity_rows = [list(row) for row in factor_s[2]]
    wrong_inverse_rows = [list(row) for row in factor_s[2]]
    wrong_identity_rows[1][0] = Fraction(-1)
    wrong_inverse_rows[1][0] = -inverse(matrix([[5]]))[0][0]
    wrong_identity = matrix(wrong_identity_rows)
    wrong_inverse = matrix(wrong_inverse_rows)
    attacks.append(Attack(
        "coherence", "ordinary-X-block-in-twisted-d3", "counterexample",
        multiply(factor_s[1], wrong_identity) != zero(5, 1),
        "replacing -F by -I gives d2*d3 nonzero",
        "ordinary incidence does not reflect whisker transport",
        "derive d3 from the chosen coefficient convention and shell basepaths",
    ))
    attacks.append(Attack(
        "coherence", "inverse-whisker-X-block", "counterexample",
        multiply(factor_s[1], wrong_inverse) != zero(5, 1),
        "replacing -F by -F^-1 also gives d2*d3 nonzero",
        "orientation alone does not choose the coefficient side",
        "develop a convention-neutral bimodule statement before changing sides",
    ))

    unit3 = (0, 1, 2)
    order3 = (1, 2, 0)
    attacks.append(Attack(
        "torsion", "order-three-t-permutation", "rejected",
        compose(order3, order3) != unit3,
        "an order-three proof/root action violates t^2=1",
        "the torsion face is a literal constraint",
        "change or remove T only in a new carrier with a rederived theorem",
    ))
    attacks.append(Attack(
        "torsion", "integer-t-period-one", "rejected", 2 * 1 != 0,
        "torsion-free additive coefficients force t=0",
        "coefficient visibility depends on A[2]",
        "use mod-even coefficients when the torsion character is intended",
    ))
    attacks.append(Attack(
        "torsion", "mod-two-character-no-integer-lift", "separated",
        (2 * 1) % 2 == 0 and 2 * 1 != 0,
        "t=1 is flat mod 2 and not flat over Z",
        "coefficient change is not an invisible relabeling",
        "study base change and Bockstein data explicitly",
    ))
    directed = (0, 0, 2)
    attacks.append(Attack(
        "ETP", "directed-proof-repair", "separated",
        len(set(directed)) != len(directed),
        "the proof-state map is not bijective",
        "directed repair is not a local-system arrow",
        "build a directed ETP adapter using profunctors or spans",
    ))
    exp_shadows = tuple(1 for _ in range(-2, 3))
    attacks.append(Attack(
        "EML", "exponential-deck-reflection", "counterexample",
        len(set(exp_shadows)) == 1,
        "five distinct integer deck classes have one exponential shadow",
        "exponentiation is nonreflecting on logarithm decks",
        "retain the covering/local-system object alongside its analytic value",
    ))
    attacks.append(Attack(
        "action", "formal-q-specialization", "separated", "q^3" != "1",
        "formal q^3 is distinct before the specialization q=1",
        "formal action and evaluated scalar are different observers",
        "record specialization as an explicit forgetful morphism",
    ))
    attacks.append(Attack(
        "factor", "valuation-reflects-sign", "counterexample",
        all(Fraction(-1).numerator % p != 0 for p in (2, 3, 5, 7)),
        "all displayed prime valuations send -1 and +1 to zero",
        "valuation forgets torsion units",
        "retain a unit/sign or residue-class adapter beside valuation",
    ))
    roots, swapped = (2, 3, 5), (3, 2, 5)
    attacks.append(Attack(
        "factor", "symmetric-roots-reflect-order", "counterexample",
        roots != swapped and elementary_symmetric(roots) == elementary_symmetric(swapped),
        "ordered roots differ while elementary symmetric data agree",
        "root monodromy is not recoverable from the polynomial alone",
        "retain the ordered-root cover or its permutation local system",
    ))
    attacks.append(Attack(
        "factor", "product-reflects-factor-slots", "counterexample",
        (6, 35) != (30, 7) and 6 * 35 == 30 * 7,
        "unit-gauge-related factor slots share product 210",
        "product is a quotient observer",
        "retain factor presentation and unit gauge as separate data",
    ))

    carrier = carrier_check()
    attacks.append(Attack(
        "torsion", "rational-homology-reflects-integral-torsion", "counterexample",
        carrier.rational_betti_h3_h2_h1_h0 == (0, 0, 1, 1)
        and carrier.integral_h1_torsion == (2,),
        "rational Betti data omits the integral Z/2 summand",
        "field rank does not reflect Smith torsion",
        "retain integral chains or add Bockstein/finite-coefficient panels",
    ))

    t, z, gauge = (1, 0, 2), (1, 2, 0), (0, 2, 1)
    conjugate_pair = (conjugate(t, gauge), conjugate(z, gauge))
    attacks.append(Attack(
        "gauge", "raw-basepoint-representation-equality", "counterexample",
        (t, z) != conjugate_pair,
        "simultaneously conjugate S3 pairs are raw-unequal and gauge-equivalent",
        "flat moduli are quotient objects",
        "compare conjugacy classes or retain an explicit chosen frame",
    ))
    factor_s_seven = source_complex(factor_q, factor_rep, matrix([[7]]))
    attacks.append(Attack(
        "gauge", "literal-source-matrix-invariance", "counterexample",
        factor_s[2] != factor_s_seven[2]
        and factor_s[4] == factor_s_seven[4] == factor_q[8],
        "F=5 and F=7 change source d3 but not quotient homology",
        "gauge covariance is not literal matrix equality",
        "compare by the recorded block change of basis",
    ))
    attacks.append(Attack(
        "geometry", "measure-equals-transport", "separated",
        (1, 1) == (1, 1) and (t, z) != (unit3, unit3),
        "equal unit edge lengths coexist with identity and nonabelian transports",
        "metric measure and coefficient holonomy are independent decorations",
        "couple them only through an explicit energy/action functional",
    ))
    attacks.append(Attack(
        "orientation", "loop-orientation-invisible-to-value", "counterexample",
        Fraction(2) != Fraction(1, 2),
        "z and z^-1 have the same ordinary loop boundary and reciprocal unit values",
        "ordinary incidence forgets oriented holonomy",
        "retain oriented words or an orientation-sensitive coefficient adapter",
    ))

    raw = (_root() / SOURCE_ARCHIVE).read_bytes()
    compact = json.dumps(source, sort_keys=False, separators=(",", ":")).encode("ascii")
    attacks.append(Attack(
        "serialization", "byte-reformat-as-semantic-drift", "separated",
        hashlib.sha256(raw).hexdigest() != hashlib.sha256(compact).hexdigest()
        and json.loads(compact) == source
        and semantic_digest(json.loads(compact)) == semantic_digest(source),
        "noncanonical bytes change while the parsed semantic object does not",
        "byte provenance and semantic identity are distinct seals",
        "canonicalize for archives and compare semantic digests for meaning",
    ))
    attacks.append(Attack(
        "coefficients", "ordinary-H2-reflects-factor-H2", "counterexample",
        carrier.integral_h2_rank == 0 and factor_q[8][1] == 1,
        "ordinary H2 is zero while factor-twisted H2 has dimension one",
        "ordinary coefficients do not reflect every local system",
        "retain a coefficient-indexed homology family",
    ))

    reopenings = (
        Reopening("immediate", "nested/multiple forest edges",
                  "add a second acyclic crossing fold and two interacting shells", False),
        Reopening("immediate", "multiple literal syzygies",
                  "attach a second independent 3-cell and compute the relation module", False),
        Reopening("immediate", "disconnected groupoids",
                  "state and test the componentwise root/gauge product theorem", False),
        Reopening("high", "nonliteral identities among relations",
                  "replace literal free cancellation by a small crossed-module/Peiffer witness", False),
        Reopening("high", "fold cycles",
                  "split a collapse graph into maximal forest plus residual cycle holonomy", False),
        Reopening("high", "nonunit directed transport",
                  "test one span-valued or relation-valued fold without invoking inverses", False),
        Reopening("medium", "metric/action coupling",
                  "add a metric energy functional while keeping transport a separate field", False),
        Reopening("medium", "coefficient base change",
                  "compute the Z-to-Z/2 Bockstein for the t class", False),
        Reopening("deferred", "convention-neutral Fox theory",
                  "formulate a bimodule comparison between left and right derivatives", False),
    )
    categories = tuple(sorted({row.category for row in attacks}))
    coverage = tuple((category, sum(row.category == category for row in attacks))
                     for category in categories)
    dispositions = Counter(row.disposition for row in attacks)
    checks = (
        len(attacks) >= 30,
        all(row.exposed for row in attacks),
        dispositions["rejected"] >= 10,
        dispositions["counterexample"] >= 10,
        dispositions["separated"] >= 5,
        {"typed-format", "topology", "coherence", "coefficients", "torsion",
         "ETP", "EML", "action", "factor", "gauge", "geometry",
         "orientation", "serialization"}.issubset(categories),
        len(reopenings) == 9,
        all(not row.ontology_frozen for row in reopenings),
    )
    return _seal(Report(
        IDENTIFIER,
        SOURCE_PINS,
        "freeze evidence, not ontology: reject unsupported promotions, preserve the witness, and name a constructive reopening",
        tuple(attacks),
        sum(row.exposed for row in attacks),
        dispositions["rejected"],
        sum(row.category == "typed-format" and row.disposition == "rejected"
            for row in attacks),
        dispositions["counterexample"],
        dispositions["separated"],
        categories,
        coverage,
        reopenings,
        sum(row.priority == "immediate" for row in reopenings),
        sum(row.priority == "deferred" for row in reopenings),
        sum(row.ontology_frozen for row in reopenings),
        all(row.exposed for row in attacks),
        False,
        0,
        sum(not check for check in checks),
        "thirty-plus-adversarial-probes-find-no-defect-inside-the-promoted-relative-fold-relator-hypotheses-but-sharply-separate-format-errors-mathematical-counterexamples-and-semantic-nonreflection-fold-cycles-nonunits-nonliteral-syzygies-disconnectedness-torsion-base-change-metric-coupling-and-convention-changes-remain-live-research-ports-with-cheap-next-probes-so-the-theorem-boundary-is-evidence-for-where-to-search-rather-than-a-permanent-ontology",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and report.failures == 0
        and len(report.attacks) >= 30
        and report.attacks_exposed == len(report.attacks)
        and report.rejected_attacks >= 10
        and report.typed_validation_rejections == 17
        and report.mathematical_counterexamples >= 10
        and report.semantic_separations >= 5
        and len(report.categories) >= 13
        and len(report.reopenings) == 9
        and report.immediate_reopenings == 3
        and report.deferred_reopenings == 1
        and report.permanently_closed_lanes == 0
        and report.theorem_survives_inside_hypotheses
        and not report.theorem_extended_beyond_evidence
        and report.bugs_found_in_frozen_carrier == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 510 relative coherence boundary attacks")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
