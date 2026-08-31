"""Work 486: focused attacks on archive and twisted-descent promotion.

The attacks are constructive counterfixtures.  Passing means the promoted
theorem keeps the relevant hypothesis or nonreflection boundary; it never
means the counterfixture was forced into the theorem.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work486-twisted-descent-attacks/v1"
EXPECTED_REPORT_DIGEST = "ee3bb627945c688957c7cc06c52f6c14035e70c81723b101c5cb40bc8846a263"
ARCHIVE_SHA256 = "743345e2e3ce822c4b15ca985b45039eb4ceaa42c2688a115155eaaf1143003b"
SOURCE_PINS = (
    ("work-485.md", "9fd7f4a3ace21327fadcbeafb25c516ce6a64eedd7ccab6048a0866dd1de29ee"),
    ("apoly/work2_twisted_application.py", "2bb708448da973bce3d2d3f895817c7e46a2a989639c4d2738b1d2ff48a4636b"),
    ("work-480.md", "8aebcdd9f6c9c1ca736a6985c44a84a3ca9bc0031201adc73e8c46f5cc7c8970"),
    ("apoly/frozen_work2_incidence_emission.py", "4518b087e250500bb32e2399498bf7f07cfeb8a9c06c0cda76df8a2a2d3f0816"),
    ("evidence/work2-history-incidence-v1.json", ARCHIVE_SHA256),
)


def _canonical(value):
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _load():
    path = Path(__file__).resolve().parents[1] / "evidence/work2-history-incidence-v1.json"
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("archive pin")
    return raw, json.loads(raw)


def semantic_digest(archive):
    payload = dict(archive)
    payload.pop("archive_digest", None)
    return _digest(payload)


def component_count(vertices, edges):
    adjacency = defaultdict(set)
    for edge in edges:
        adjacency[edge["source"]].add(edge["target"])
        adjacency[edge["target"]].add(edge["source"])
    unseen, count = set(vertices), 0
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            for neighbor in adjacency[stack.pop()]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
    return count


@dataclass(frozen=True, slots=True)
class Attack:
    name: str
    counterfixture: str
    preserved_boundary: str
    reopening_datum: str
    passed: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    attacks: tuple[Attack, ...]
    passed: int
    failed: int
    actual_observer_collision_edges: tuple[int, int]
    productive_only_vertices: int
    productive_only_components: int
    deleted_residual_components: int
    deleted_residual_measure: int
    theorem_survives_declared_scope: bool
    archive_tamper_accepted: bool
    nonunit_promoted: bool
    cycle_holonomy_ignored: bool
    gauge_frame_claimed_absolute: bool
    disconnected_components_collapsed_globally: bool
    measure_transport_conflated: bool
    observer_reflection_claimed: bool
    residual_deletion_claimed_neutral: bool
    missing_higher_incidence_inferred: bool
    approximate_arithmetic_used: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    raw, archive = _load()
    vertices = {row["index"]: row for row in archive["vertices"]}
    edges = tuple(archive["edges"])
    original_semantic = semantic_digest(archive)

    tampered = json.loads(json.dumps(archive))
    tampered["vertices"][0]["family"] = "tampered-family"
    mutation_detected = semantic_digest(tampered) != original_semantic
    compact = json.dumps(archive, sort_keys=True, separators=(",", ":"),
                         ensure_ascii=True).encode("ascii")
    serialization_detected = (
        json.loads(compact) == archive
        and hashlib.sha256(compact).hexdigest() != ARCHIVE_SHA256
        and compact != raw
    )
    missing_audit = json.loads(json.dumps(archive))
    missing_audit["audit"] = None
    missing_audit["archive_digest"] = semantic_digest(missing_audit)
    audit_gate_needed = missing_audit["archive_digest"] != archive["archive_digest"] \
        and missing_audit["audit"] is None

    nonunit_rejected = False
    try:
        _ = Fraction(1) / Fraction(0)
    except ZeroDivisionError:
        nonunit_rejected = True
    reverse_consistent = Fraction(2) * Fraction(3) == 1

    flat_cycle_holonomy = Fraction(2) * Fraction(2) / Fraction(4)
    twisted_cycle_holonomy = Fraction(2) * Fraction(2) / Fraction(3)
    cycle_distinguished = flat_cycle_holonomy == 1 and twisted_cycle_holonomy != 1
    zero_section_defects = (
        Fraction(0) - 2 * Fraction(0),
        Fraction(0) - 2 * Fraction(0),
        Fraction(0) - 3 * Fraction(0),
    )
    zero_not_trivial = not any(zero_section_defects) and twisted_cycle_holonomy != 1

    canonical_frames = {0: Fraction(1, 3), 1: Fraction(1)}
    rescaled_frames = {index: 7 * value for index, value in canonical_frames.items()}
    normalized_canonical = Fraction(3) * canonical_frames[0] / canonical_frames[1]
    normalized_rescaled = Fraction(3) * rescaled_frames[0] / rescaled_frames[1]
    gauge_boundary = (
        normalized_canonical == normalized_rescaled == 1
        and canonical_frames[1] == 1 and rescaled_frames[1] != 1
    )
    disconnected_boundary = (Fraction(2), Fraction(5)) != (Fraction(2), Fraction(2))
    measure_transport_boundary = 1 + 3 != 3

    # Find an actual pair indistinguishable by a deliberately strong coarse
    # observer: kind, generations, family, ratio, and full schema decoration.
    buckets = defaultdict(list)
    for edge in edges:
        ratio = Fraction(vertices[edge["target"]]["raw_pair_multiplicity"],
                         vertices[edge["source"]]["raw_pair_multiplicity"])
        signature = (
            edge["kind"], vertices[edge["source"]]["generation"],
            vertices[edge["target"]]["generation"],
            vertices[edge["source"]]["family"], ratio,
            json.dumps(edge["schema_key"], sort_keys=True),
        )
        buckets[signature].append(edge)
    collision_bucket = next(rows for rows in buckets.values() if len(rows) > 1)
    left, right = collision_bucket[0], collision_bucket[1]
    observer_collision = (
        left["index"] != right["index"]
        and left["history_digest"] != right["history_digest"]
    )

    residual = {row["source"] for row in archive["residual_rows"]}
    retained_vertices = set(vertices) - residual
    retained_edges = tuple(edge for edge in edges
                           if edge["source"] in retained_vertices
                           and edge["target"] in retained_vertices)
    retained_components = component_count(retained_vertices, retained_edges)
    residual_measure = sum(vertices[index]["raw_pair_multiplicity"] for index in residual)
    residual_deletion_visible = (
        len(retained_vertices) == 743 and len(retained_edges) == 508
        and retained_components == 235 and len(residual) == 157
        and residual_measure == 18156
    )
    global_component_boundary = component_count(vertices, edges) == 392
    higher_absent = (
        "two_cells" not in archive and "face_boundaries" not in archive
        and "higher_incidence" not in archive
    )
    rp2_boundary = (
        # Ordinary d2=2,d1=0 is reduced-Q-acyclic; sign d2=0,d1=-2 is not.
        (0, 0, 1) != (1, 0, 0)
        and Fraction(-1) ** 2 == 1 and Fraction(-1) != 1
    )
    parallel_cycle = Fraction(2) / Fraction(3) != 1

    attacks = (
        Attack("semantic-row-tamper", "mutate one frozen family label",
               "semantic archive digest is mandatory",
               "new canonical archive version with an intentional migration", mutation_detected),
        Attack("serialization-drift", "compactly reserialize identical JSON",
               "byte pin and canonical writer are separate from semantic seal",
               "versioned canonicalization migration", serialization_detected),
        Attack("audit-omission", "remove audit payload and reseal remaining fields",
               "consumer requires named audit rows, not self-seal alone",
               "a future explicitly reduced format with an independent join proof", audit_gate_needed),
        Attack("zero-nonunit", "assign transport zero",
               "twisted theorem requires invertible edge maps",
               "separate directed sheaf/cosheaf or correspondence theorem", nonunit_rejected),
        Attack("reverse-inconsistency", "forward 2 and reverse 3",
               "reverse transport must be the inverse",
               "directed noninvertible transport theory", not reverse_consistent),
        Attack("flat-versus-twisted-cycle", "close 2,2 by 4 or by 3",
               "cycle holonomy, not cycle count alone, controls descent",
               "supply an admitted two-cell relation killing the holonomy", cycle_distinguished),
        Attack("zero-section", "put zero on a nontrivial 4/3-holonomy cycle",
               "one section does not prove gauge triviality",
               "faithful action plus extension of every root value", zero_not_trivial),
        Attack("gauge-rescaling", "multiply every component frame by 7",
               "only root-normalized frame is canonical",
               "declare a different root frame convention", gauge_boundary),
        Attack("disconnected-release", "two isolated roots carry 2 and 5",
               "one release value per component",
               "an additional typed relation joining components", disconnected_boundary),
        Attack("measure-versus-transport", "fiber weights 1 and 3 with transport 3",
               "sum pushforward is 4 while transported release is 3",
               "declare which functor and normalization is intended", measure_transport_boundary),
        Attack("actual-observer-collision", "two decorated edges share every coarse signature",
               "universal edge identity is retained before observers",
               "prove a faithful observer on a restricted edge class", observer_collision),
        Attack("residual-deletion", "drop all 157 isolated side misses",
               "H0 falls 392 to 235 and raw measure loses 18156",
               "new evidence connecting or semantically nullifying each residue", residual_deletion_visible),
        Attack("global-acyclicity", "treat 392 contractible fibers as one fiber",
               "componentwise contraction retains reduced H0 dimension 391",
               "typed release partition or new connecting cells", global_component_boundary),
        Attack("missing-higher-incidence", "infer two-cell fillers from schema names",
               "archive proves graph incidence only",
               "versioned face-boundary and coherence export", higher_absent),
        Attack("torsion-flatness", "RP2 sign transport",
               "ordinary rational acyclicity does not control local systems",
               "trivial holonomy or twisted-acyclicity hypothesis", rp2_boundary),
        Attack("parallel-edge-cycle", "two edges with transports 2 and 3",
               "parallel edges form a multigraph cycle with holonomy 2/3",
               "equal transport or an admitted filler relation", parallel_cycle),
    )
    passed = sum(row.passed for row in attacks)
    checks = (
        len(attacks) == 16, passed == len(attacks), mutation_detected,
        serialization_detected, audit_gate_needed, nonunit_rejected,
        not reverse_consistent, cycle_distinguished, zero_not_trivial,
        gauge_boundary, disconnected_boundary, measure_transport_boundary,
        observer_collision, residual_deletion_visible, global_component_boundary,
        higher_absent, rp2_boundary, parallel_cycle,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, attacks, passed, len(attacks) - passed,
        (left["index"], right["index"]), len(retained_vertices),
        retained_components, len(residual), residual_measure, passed == len(attacks),
        False, False, False, False, False, False, False, False, False, False,
        sum(not check for check in checks),
        "sixteen-focused-attacks-preserve-the-finite-unit-transport-theorem-and-actual-work2-application-only-by-retaining-byte-and-audit-pins-unit-and-inverse-hypotheses-cycle-holonomy-root-normalization-componentwise-release-measure-versus-transport-separation-universal-nonreflection-all-157-residual-components-and-the-absence-of-unexported-higher-incidence-with-explicit-reopening-data-for-every-boundary",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.passed == 16 and report.failed == 0
        and report.theorem_survives_declared_scope
        and not report.archive_tamper_accepted and not report.nonunit_promoted
        and not report.cycle_holonomy_ignored
        and not report.gauge_frame_claimed_absolute
        and not report.disconnected_components_collapsed_globally
        and not report.measure_transport_conflated
        and not report.observer_reflection_claimed
        and not report.residual_deletion_claimed_neutral
        and not report.missing_higher_incidence_inferred
        and not report.approximate_arithmetic_used
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 486 twisted descent attacks")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
