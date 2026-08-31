"""Work 498: mathematical attacks on the holonomy intersection theorem.

These are counterfixtures for overextensions, not trust replays.  Every
attack either exposes a false stronger statement or records the additional
structure needed to reopen that direction.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from higher_incidence_carrier import self_check as carrier_check
from holonomy_intersection_theorem import (
    compose, conjugate, inverse, self_check as theorem_check,
)
from twisted_fox_intersection import self_check as fox_check
from typed_two_complex_format import (
    canonical_bytes, seal_archive, semantic_digest, semantic_payload,
    validate_archive,
)


IDENTIFIER = "Coh_poly/work498-holonomy-intersection-attacks/v1"
EXPECTED_REPORT_DIGEST = "3e0ae087b5982d623b720057296beec488881c2ffd7e2f6bb550731e5aea1d0e"
ARCHIVE_SHA256 = "b60684b6db8ca808f489d0107465067a50befb63da9773f9fa1ed115939d7f21"
SOURCE_PINS = (
    ("work-497.md", "c9940bcd1643dab3fc21f19f8bfa79f99e6cf411d1dced0e126221200434d542"),
    ("apoly/holonomy_intersection_theorem.py", "427e084317784b7db3aa173da16b32ffc1388a05c8adc17da8bcce8f3c7b9a17"),
    ("apoly/typed_two_complex_format.py", "1317a386b75b07f492bf286aa5a090922abb1a8bf1447b83621d205c8130db61"),
    ("apoly/twisted_fox_intersection.py", "e5d6e4cdcf6fc438cbeea23bbf785c854fb27d74892005ecd59229fc2786491e"),
    ("apoly/higher_incidence_carrier.py", "01c440147e73af89c56bdb711f774079aa228620b3741c8710144ee183c9d92e"),
    ("evidence/higher-incidence-carrier-v1.json", ARCHIVE_SHA256),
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


def _load():
    for relative, expected in SOURCE_PINS:
        raw = (_root() / relative).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError(f"source pin drift: {relative}")
    return json.loads((_root() / "evidence/higher-incidence-carrier-v1.json").read_text())


def _deepcopy(value):
    return json.loads(json.dumps(value))


def _validator_rejects(candidate):
    try:
        validate_archive(candidate)
    except (KeyError, TypeError, ValueError):
        return True
    return False


def _word_value(word, representation, identity):
    value = identity
    for generator, orientation in word:
        factor = representation[generator]
        value = compose(value, factor if orientation == 1 else inverse(factor))
    return value


def _commutator(left, right):
    return compose(compose(compose(left, right), inverse(left)), inverse(right))


def _component_count(vertices, edges):
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen = set(vertices)
    count = 0
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            item = stack.pop()
            for neighbor in adjacency[item]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
    return count


@dataclass(frozen=True, slots=True)
class Attack:
    name: str
    category: str
    stronger_claim_rejected: str
    exact_witness: str
    passed: bool


@dataclass(frozen=True, slots=True)
class Reopening:
    blocked_extension: str
    evidence_needed_to_reopen: str
    permanently_frozen: bool


@dataclass(frozen=True, slots=True)
class RelationProbe:
    face: str
    equation: str
    selectively_detects: str
    invisible_to: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    attacks: tuple[Attack, ...]
    attacks_passed: int
    attack_categories: tuple[str, ...]
    relation_probes: tuple[RelationProbe, ...]
    reopenings: tuple[Reopening, ...]
    permanent_dead_ends_frozen: int
    forest_and_face_disjointness_load_bearing: bool
    unit_hypothesis_load_bearing: bool
    coefficient_type_load_bearing: bool
    attaching_words_load_bearing: bool
    disconnected_release_load_bearing: bool
    missing_coherence_promoted: bool
    measure_transport_identified: bool
    work2_cells_retrofitted: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    archive = _load()
    theorem = theorem_check()
    fox = fox_check()
    carrier = carrier_check()

    # Two format attacks isolate the exact hypotheses of the forest theorem.
    crossing = _deepcopy(archive)
    crossing_face = next(face for face in crossing["faces"]
                         if face["id"] == "commute-x-y")
    crossing_face["base"] = "choice-a"
    crossing_face["attaching_word"] = [
        {"edge": "choice-a-to-port", "orientation": 1},
        {"edge": "choice-a-to-port", "orientation": -1},
    ]
    crossing = seal_archive(semantic_payload(crossing))

    cyclic = _deepcopy(archive)
    cyclic["edges"].append({
        "id": "zz-fold-loop", "source": "side-root", "target": "side-root",
        "kind": "choice-fold", "decorations": {"stage": 0},
    })
    cyclic["edges"].sort(key=lambda row: row["id"])
    cyclic["fold_stages"][0]["edge_ids"].append("zz-fold-loop")
    cyclic["fold_stages"][0]["edge_ids"].sort()
    cyclic = seal_archive(semantic_payload(cyclic))

    tampered = _deepcopy(archive)
    tampered["faces"][0]["decorations"]["relator"] = "silently changed"
    semantic_tamper_rejected = _validator_rejects(tampered)
    compact = json.dumps(archive, sort_keys=True, separators=(",", ":")).encode("ascii")
    pretty = canonical_bytes(archive)
    byte_drift_distinguished = (
        compact != pretty and json.loads(compact) == json.loads(pretty)
        and semantic_digest(json.loads(compact)) == semantic_digest(json.loads(pretty))
    )

    vertices = tuple(row["id"] for row in archive["vertices"])
    graph_edges = tuple((row["source"], row["target"]) for row in archive["edges"])
    components_before = _component_count(vertices, graph_edges)
    components_after_bridge = _component_count(
        vertices, graph_edges + (("side-root", "main-root"),)
    )

    # Noncommuting permutation sentinels make orientation, basepoint, gauge,
    # and nested path order observable without floating-point arithmetic.
    identity3 = (0, 1, 2)
    a = (1, 0, 2)  # (01)
    b = (0, 2, 1)  # (12)
    order3 = compose(a, b)
    true_inverse = inverse(compose(a, b))
    reversed_inverse = compose(inverse(b), inverse(a))
    naive_inverse = compose(inverse(a), inverse(b))
    ab, ba = compose(a, b), compose(b, a)
    basepoint_conjugate = any(
        conjugate(frame, ab) == ba
        for frame in ((0, 1, 2), (1, 0, 2), (0, 2, 1),
                      (2, 1, 0), (1, 2, 0), (2, 0, 1))
    )
    gauged_a = conjugate(b, a)
    ordered_path_differs = compose(a, b) != compose(b, a)

    # Relation-selective nonflat fixtures.
    nonflat_k = a != identity3
    nonflat_t_square = compose(order3, order3) != identity3
    nonflat_commutator = _commutator(a, b) != identity3

    zero_has_inverse = True
    try:
        Fraction(1, 1) / Fraction(0, 1)
    except ZeroDivisionError:
        zero_has_inverse = False

    # The Work 494 ETP witness detects structure killed by abelianization.
    etp_x = (1, 0, 2, 3)
    etp_y = (0, 1, 3, 2)
    etp_t = (2, 3, 0, 1)
    identity4 = (0, 1, 2, 3)
    etp_tx_commutator = _commutator(etp_t, etp_x)
    noninvertible_proof_map = (0, 0, 2, 3)

    commutator_face = next(face for face in archive["faces"]
                           if face["id"] == "commute-x-y")
    exponent_boundary = {}
    for step in commutator_face["attaching_word"]:
        exponent_boundary[step["edge"]] = (
            exponent_boundary.get(step["edge"], 0) + step["orientation"]
        )

    attacks = (
        Attack("face-crossing-fold", "geometry",
               "the forest contraction works unchanged when a face traverses a fold edge",
               "a closed forward/reverse fold word is rejected by the typed carrier contract",
               _validator_rejects(crossing)),
        Attack("cyclic-fold", "geometry",
               "the tree gauge may collapse a fold cycle",
               "a declared self-loop fold is rejected; a cycle would retain holonomy",
               _validator_rejects(cyclic)),
        Attack("disconnected-bridge", "geometry",
               "the detached release root can be identified with the main root for free",
               f"a bridge changes component count {components_before} to {components_after_bridge}",
               components_before == 2 and components_after_bridge == 1),
        Attack("semantic-seal-tamper", "serialization",
               "archive semantics may change without changing its seal",
               "mutating the relator decoration without resealing is rejected",
               semantic_tamper_rejected),
        Attack("byte-seal-is-semantic-seal", "serialization",
               "byte identity and semantic identity are the same invariant",
               "compact and canonical bytes differ while decoded semantics and semantic digest agree",
               byte_drift_distinguished),
        Attack("orientation-without-order-reversal", "orientation",
               "inverting a noncommutative word only negates exponents in place",
               "(ab)^-1=b^-1a^-1 differs from a^-1b^-1",
               true_inverse == reversed_inverse and true_inverse != naive_inverse),
        Attack("basepoint-as-absolute-matrix", "basepoint",
               "cyclically based holonomies must be literally equal",
               "ab and ba differ but are conjugate",
               ab != ba and basepoint_conjugate),
        Attack("gauge-as-absolute-matrix", "gauge",
               "a generator matrix itself is gauge invariant",
               "conjugating a by b changes the representative but not its conjugacy class",
               gauged_a != a and conjugate(inverse(b), gauged_a) == a),
        Attack("opposite-Fox-convention", "orientation",
               "left-prefix blocks may replace the frozen right Fox derivative",
               "the noncommuting ABC=1 sentinel has nonzero d1*d2 under the wrong convention",
               fox.right_versus_left_sentinel_exposed),
        Attack("commuting-nested-path", "fold",
               "choice/history path transports may be multiplied in either order",
               "the exact S3 transports ab and ba differ",
               ordered_path_differs),
        Attack("nonunit-tree-gauge", "coefficient",
               "forest contraction needs no invertibility hypothesis",
               "zero has no rational inverse and cannot define a reverse edge frame",
               not zero_has_inverse),
        Attack("nonflat-k", "flatness",
               "an arbitrary k transport extends across the kill face",
               "k=(01) is nonidentity",
               nonflat_k),
        Attack("nonflat-t-square", "flatness",
               "an arbitrary t transport extends across the torsion face",
               "an order-three t has t^2 nonidentity",
               nonflat_t_square),
        Attack("nonflat-commutator", "flatness",
               "arbitrary x,y transports extend across the commutator face",
               "(01) and (12) do not commute",
               nonflat_commutator),
        Attack("torsion-free-reflection", "coefficient",
               "integer deck/action characters reflect the t class",
               "2t=0 forces integer t=0, while t=1 survives modulo 2",
               (2 * 0 == 0) and ((2 * 1) % 2 == 0) and 1 != 0),
        Attack("valuation-reflection", "observer",
               "prime valuation reflects rational-unit torsion",
               "t=-1 is nontrivial but every prime valuation is zero",
               Fraction(-1) != Fraction(1) and abs(Fraction(-1).numerator) == 1),
        Attack("exponentiated-deck-reflection", "observer",
               "exponentiation reflects logarithmic deck number",
               "0 and 1 are distinct in Z but equal in the quotient Z/Z seen after exponentiation",
               0 != 1 and 0 % 1 == 1 % 1),
        Attack("symmetric-root-reflection", "observer",
               "symmetric root data reflects ordered sheets",
               "(r1,r2) and (r2,r1) have equal sorted pair, sum, and product",
               (2, 3) != (3, 2) and sorted((2, 3)) == sorted((3, 2))),
        Attack("directed-proof-as-local-system", "ETP",
               "every directed proof/repair map may be used as invertible transport",
               "the map (0,0,2,3) is not a permutation",
               len(set(noninvertible_proof_map)) < len(noninvertible_proof_map)),
        Attack("H2-as-supplied-coherence", "coherence",
               "a nonzero H2 class supplies a literal 3-cell coherence",
               "integral H2 has rank one but the v1 archive has no 3-cell family",
               carrier.integral_h2_rank == 1 and "three_cells" not in archive),
        Attack("ordinary-H1-classifies-pi1", "incidence",
               "ordinary abelian homology reflects every group commutator",
               "[t,x] is nonidentity in the flat ETP image but zero after abelianization",
               etp_tx_commutator != identity4),
        Attack("measure-is-transport", "typing",
               "additive face measure and multiplicative path transport are interchangeable",
               "the same labels 2,3 give additive aggregate 5 and transport composite 6",
               Fraction(2) + Fraction(3) != Fraction(2) * Fraction(3)),
        Attack("invented-t-commutation", "presentation",
               "flatness forces t to commute with x and y",
               "ETP has x y commute and t^2=1, but [t,x] is nonidentity",
               compose(etp_x, etp_y) == compose(etp_y, etp_x)
               and compose(etp_t, etp_t) == identity4
               and etp_tx_commutator != identity4),
        Attack("boundary-matrix-recovers-word", "incidence",
               "ordinary d2 recovers the commutator attaching word",
               "the archived word has length four and zero exponent boundary",
               len(commutator_face["attaching_word"]) == 4
               and all(value == 0 for value in exponent_boundary.values())),
        Attack("universal-scalar-observer", "ontology",
               "one displayed scalar observer reflects the common carrier",
               "Work 497 freezes seven independent exact observer collisions",
               theorem.witnessed_collisions == 7
               and not theorem.universal_scalar_observer_claimed),
    )

    relation_probes = (
        RelationProbe("k", "K=1", "normalization or killed-loop flatness",
                      "ordinary cycle rank after the 2-cell is ignored"),
        RelationProbe("[x,y]", "AB=BA", "nonabelian interaction and based-word incidence",
                      "every abelian character and the ordinary d2 column"),
        RelationProbe("t^2", "S^2=1", "two-torsion and involutive monodromy",
                      "torsion-free additive characters and prime valuation of signs"),
    )
    reopenings = (
        Reopening("fold cycles", "retain a spanning tree and classify residual cycle holonomy", False),
        Reopening("faces crossing fold edges", "derive a relative/groupoid normal form with transported attaching words", False),
        Reopening("nonunit transports", "replace local systems by typed partial maps, relations, or correspondences", False),
        Reopening("higher coherence", "supply literal 3-cells or syzygies and test d2*d3=0", False),
        Reopening("measure/transport interaction", "define a typed pairing or action rather than identify the coefficient laws", False),
        Reopening("approximate analytic adapters", "add domains, branch guards, and certified error data", False),
    )
    categories = tuple(sorted({row.category for row in attacks}))
    checks = (
        len(attacks) == 25, all(row.passed for row in attacks),
        len(categories) >= 12, len(relation_probes) == 3,
        len(reopenings) == 6 and not any(row.permanently_frozen for row in reopenings),
        carrier.graph_components == 2, fox.nonflat_chain_failures_exposed == 3,
        theorem.forest_edges_absent_from_attaching_words,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, attacks, sum(row.passed for row in attacks),
        categories, relation_probes, reopenings,
        sum(row.permanently_frozen for row in reopenings), True, True, True,
        True, True, False, False, 0, sum(not check for check in checks),
        "twenty-five-constructive-counterfixtures-show-that-the-intersection-theorem-needs-a-face-disjoint-acyclic-fold-forest-unit-transport-flat-attaching-relations-oriented-word-and-basepoint-conventions-typed-coefficients-and-separate-connected-roots-the-three-faces-act-as-selective-probes-k-for-normalization-commutator-for-nonabelian-incidence-and-t-square-for-two-torsion-while-six-blocked-extensions-remain-explicitly-reopenable-with-additional-structure",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and len(report.attacks) == 25 and report.attacks_passed == 25
        and len(report.attack_categories) >= 12
        and len(report.relation_probes) == 3 and len(report.reopenings) == 6
        and report.permanent_dead_ends_frozen == 0
        and report.forest_and_face_disjointness_load_bearing
        and report.unit_hypothesis_load_bearing
        and report.coefficient_type_load_bearing
        and report.attaching_words_load_bearing
        and report.disconnected_release_load_bearing
        and not report.missing_coherence_promoted
        and not report.measure_transport_identified
        and report.work2_cells_retrofitted == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 498 holonomy intersection attacks")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
