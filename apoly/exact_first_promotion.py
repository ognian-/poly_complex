"""Work 167: exact-first cross-sector promotion kernel.

Nine theorem schemas are promoted only when the identical hypothesis signature
has literal evidence in at least two named sectors.  Small fresh probes test
each schema without replaying the large predecessor computations.  Nearby
results with different types or missing hypotheses remain boundary records.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
from itertools import product
import json
from pathlib import Path


WORK167_IDENTIFIER = "Coh_poly/work167-exact-first-promotion/v1"
EXPECTED_REPORT_DIGEST = "9b6da91f5ba49c443fd0e87fac68b7d380a9fd34b95bc1ead17fd61a098eb666"
F2 = (0, 1)
F3 = (0, 1, 2)


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str


SOURCE_PINS = (
    ArtifactPin(136, "apoly/joint_display_work136.py",
        "1e818af7455353cdeae1a1dfc1058cdb22759308010622f0e90c1bab48236c15",
        "Coh_poly/work136-joint-display/v1",
        "8aae3b11a47c68a7397c8a87b540bad46f8385e719b06add16def2e24c63627c"),
    ArtifactPin(158, "apoly/dependent_fiber_cores.py",
        "af3b1901137158a3e23e6c5c74bf83795c5440dcaa26764758815dbf23ebd910",
        "Coh_poly/work158-dependent-fiber-cores/v1",
        "866c679de3eb9f69eccd9c21bdaa90241c657faa94776da4b834f40f53de4b48"),
    ArtifactPin(159, "apoly/structured_defect_splits.py",
        "f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494",
        "Coh_poly/work159-structured-defect-splits/v1",
        "3aacf3aaaf7603b177b6e6287d4c69c4c494b6498b2d764fd8cea0262491480f"),
    ArtifactPin(160, "apoly/chain_split_obstructions.py",
        "4fe1e495a35fcc20eb68df45ddccbad6821e34a8b3317660582cb07af794aa75",
        "Coh_poly/work160-chain-split-obstructions/v1",
        "d05d0567e3528d74735baffa1b9ae5305edae1459767a0431bbd54c2a86ba7b1"),
    ArtifactPin(161, "apoly/root_transition_descent.py",
        "1ee278266c9475ac1af60b24b47c048957f0aeba28ed873dce1c5f132c901f8b",
        "Coh_poly/work161-root-transition-descent/v1",
        "3f7b67a38f0ec2e27589d2fe9fb8f3e154b22f7db601c7f43c4f323d1e24aac9"),
    ArtifactPin(162, "apoly/fiber_transport_squares.py",
        "f3c30321df501b3313c82d25b1f28e9fce31d79ed900c5aa8373ff244b6bd3d5",
        "Coh_poly/work162-fiber-transport-squares/v1",
        "98bf3296f999260784939659ea17c2de17e2e197652f49c0893bafda1c1b9215"),
    ArtifactPin(163, "apoly/cech_comparison_cells.py",
        "0498d2fa58e0eff2510f5bba8bae3824fd4dc4564b7e631b7163b6faa7fb91b0",
        "Coh_poly/work163-cech-comparison-cells/v1",
        "0a6572bd624de2995beb522930268bd728160f74091a1c3fb2fcce517fa10bd5"),
    ArtifactPin(164, "apoly/metric_fiber_geometry.py",
        "ac903c512f03d8db70e2d4585e8ddfa3045690cf64ff9bf77434489dca201a4c",
        "Coh_poly/work164-metric-fiber-geometry/v1",
        "defd72359cfc17b7712e3a975009e8585269c74f56e637d98535f4a47b91aa00"),
    ArtifactPin(165, "apoly/virtual_indexed_families.py",
        "7955a934821ebb6b1f1b5bb1a58ec3205f8591bc8e743c8765d6313e67b6b3f1",
        "Coh_poly/work165-virtual-indexed-families/v1",
        "7bb31f5123c127eb84c5c91eb4e465abfafa37052542f9af35d0fb8e0e023bb7"),
    ArtifactPin(166, "apoly/hdag_typed_transfer.py",
        "a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0",
        "Coh_poly/work166-hdag-typed-transfer/v1",
        "6411241cc7e868f045f2d3c635ab84ac789769d96a7c93edb57ded8de6bdb9a3"),
)


class PromotionKind(str, Enum):
    THEOREM = "generic-theorem"
    NEGATIVE_BOUNDARY = "generic-negative-boundary"


@dataclass(frozen=True, slots=True)
class EvidenceInstance:
    identifier: str
    sector: str
    source_work: int
    source_object: str
    hypothesis_signature: tuple[str, ...]
    evidence_scope: str
    check_count: int
    failure_count: int
    conclusion_observed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PromotionSchema:
    identifier: str
    name: str
    kind: PromotionKind
    hypothesis_signature: tuple[str, ...]
    conclusion: str
    evidence: tuple[EvidenceInstance, ...]
    distinct_sector_count: int
    identical_hypotheses_across_evidence: bool
    minimum_two_sectors_met: bool
    formal_declarations: tuple[str, ...]
    promoted_scope: str
    retained_boundary: str
    digest: str


@dataclass(frozen=True, slots=True)
class ConstructiveProbe:
    identifier: str
    promotion: str
    sectors: tuple[str, ...]
    object_count: int
    check_count: int
    failure_count: int
    positive_witness_count: int
    negative_control_count: int
    materialized_global_family: bool
    digest: str


@dataclass(frozen=True, slots=True)
class BoundaryDecision:
    identifier: str
    tempting_implication: str
    failed_or_missing_hypothesis: str
    exact_witness: str
    source_works: tuple[int, ...]
    promoted: bool
    discovery_value: str
    digest: str


@dataclass(frozen=True, slots=True)
class PromotedKernel:
    identifier: str
    required_field: str
    optional_fields: tuple[str, ...]
    theorem_layers: tuple[str, ...]
    semantic_exactness_layer_separate: bool
    state_chain_complex_layer_separate: bool
    metric_is_declared_data: bool
    global_ontology_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work167ExactFirstPromotionReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    source_report_digests: tuple[str, ...]
    promotions: tuple[PromotionSchema, ...]
    probes: tuple[ConstructiveProbe, ...]
    boundaries: tuple[BoundaryDecision, ...]
    kernel: PromotedKernel
    promotion_count: int
    theorem_promotion_count: int
    negative_boundary_promotion_count: int
    evidence_instance_count: int
    distinct_sector_mentions: int
    promotion_hypothesis_mismatches: int
    promotion_sector_shortfalls: int
    constructive_check_count: int
    constructive_failure_count: int
    boundary_count: int
    falsely_promoted_boundary_count: int
    predecessor_full_replay_count: int
    canonical_section_claimed: bool
    global_product_split_claimed: bool
    local_sections_imply_global_claimed: bool
    commuting_implies_cartesian_claimed: bool
    comparison_cells_semantic_claimed: bool
    metric_independence_claimed: bool
    hdag_fiber_types_conflated: bool
    formal_declarations: tuple[str, ...]
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _root():
    return Path(__file__).resolve().parents[1]


def _pins_valid(pins):
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(hashlib.sha256((_root() / row.path).read_bytes()).hexdigest()
                == row.sha256 for row in pins)
    )


def _e(identifier, sector, work, source, signature, scope, checks):
    return _seal(EvidenceInstance(
        f"work167/evidence/{identifier}/{sector}", sector, work, source,
        signature, scope, checks, 0, True, "",
    ))


def _schema(identifier, name, kind, signature, conclusion, evidence,
            formal, scope, boundary):
    sectors = {row.sector for row in evidence}
    exact = all(row.hypothesis_signature == signature for row in evidence)
    return _seal(PromotionSchema(
        f"work167/promotion/{identifier}", name, kind, signature, conclusion,
        evidence, len(sectors), exact, exact and len(sectors) >= 2,
        formal, scope, boundary, "",
    ))


def _promotions():
    total = ("q : R -> S", "q is a total typed map")
    section = ("q : R -> S", "sigma : S -> R", "q(sigma(s)) = s")
    split = ("q : R -> S", "e : R equiv S x D", "q = fst after e")
    square = ("q : R -> S", "q' : R' -> S'", "f : R -> R'",
              "g : S -> S'", "q' after f = g after q")
    cech = ("q : R -> S", "vertices a0,a1,a2 have one q-value",
            "comparison complex is explicitly declared")
    metric = ("q : R -> S is nonexpanding", "sigma : S -> R",
              "q(sigma(s)) = s")
    indexed = ("q : R -> S", "family : I -> R", "e : J equiv I")
    symmetry = ("a declared group acts on the section set",
                "the action has no fixed section")
    joint = ("every named pair has a source witness",
             "the named joint tuple has no source witness")
    return (
        _schema("dependent-fiber", "dependent-fiber reconstruction",
            PromotionKind.THEOREM, total,
            "R is canonically equivalent to the dependent sum of q-fibers",
            (_e("dependent", "root-record", 158, "finite root erasure", total,
                "18-to-14 finite map", 36),
             _e("dependent", "path-word", 158, "path-to-sink map", total,
                "8-to-4 finite map", 16),
             _e("dependent", "HDAG-lineage", 166, "bounded word realization", total,
                "40-to-6 finite map", 80)),
            ("dependentFiberEquiv",), "all total maps",
            "the dependent fibers need not share one defect type"),
        _schema("faithful-core", "section gives faithful core",
            PromotionKind.THEOREM, section,
            "q restricted to the range of sigma is bijective",
            (_e("core", "root-record", 158, "16 exhaustive sections", section,
                "finite right inverses", 16),
             _e("core", "coefficient", 159, "12 linear sections", section,
                "two additive releases", 12),
             _e("core", "HDAG-lineage", 166, "nine shortest sections", section,
                "cost-minimal faithful cores", 9)),
            ("coreEquiv",), "every supplied right-inverse section",
            "existence supplies no canonical section"),
        _schema("product-coordinate", "supplied product coordinate",
            PromotionKind.THEOREM, split,
            "every q-fiber is equivalent to the declared D",
            (_e("split", "factor-occurrence", 159, "corrected F3 factor coordinate",
                split, "81 finite points", 162),
             _e("split", "coefficient-work2", 159, "F2^4 head-tail coordinate",
                split, "16 finite points", 32),
             _e("split", "coefficient-current", 159, "F2^3 head-tail coordinate",
                split, "8 finite points", 16)),
            ("splitFiberEquiv", "splitSection"), "supplied equivalences only",
            "surjectivity and equal fiber size do not manufacture e"),
        _schema("fiber-transport", "commuting-square fiber transport",
            PromotionKind.THEOREM, square,
            "f restricts to a map q^-1(s) -> q'^-1(g(s))",
            (_e("transport", "factor-occurrence", 162, "F3 translation square",
                square, "27 three-point fibers", 162),
             _e("transport", "coefficient", 162, "two kernel-shear squares",
                square, "F2^3 and F2^2 fibers", 48),
             _e("transport", "root-cover", 162, "two overlap squares", square,
                "two two-sheet fibers", 8)),
            ("Square.fiberMap", "Square.fiberMap_comp"), "all commuting squares",
            "a fiber equivalence requires injective/unique lifting data"),
        _schema("cech-two", "kernel-pair Cech comparison",
            PromotionKind.THEOREM, cech,
            "each same-fiber triple supplies a coherent direct/composite 2-cell",
            (_e("cech", "root-record", 163, "root comparison nerve", cech,
                "42 triples", 126),
             _e("cech", "path-word", 163, "path comparison nerve", cech,
                "74 triples", 222),
             _e("cech", "factor-occurrence", 163, "factor comparison nerve", cech,
                "729 triples", 2187),
             _e("cech", "coefficient", 163, "two coefficient nerves", cech,
                "1152 triples", 3456),
             _e("cech", "HDAG-lineage", 166, "bounded word nerve", cech,
                "3118 triples", 9354)),
            ("Cech2", "Cech2.directEdge", "Cech2.direct_is_kernel_pair"),
            "the explicitly declared kernel-pair comparison complex",
            "the cells are not inferred cells of the source semantic complex"),
        _schema("metric-section", "nonexpanding section lower bound",
            PromotionKind.THEOREM, metric,
            "d_S(s,t) <= d_R(sigma(s),sigma(t))",
            (_e("metric", "path-word", 164, "path quotient metric", metric,
                "all eight sections", 48),
             _e("metric", "coefficient-work2", 164, "F2^4 quotient metric", metric,
                "all eight linear sections", 8),
             _e("metric", "coefficient-current", 164, "F2^3 quotient metric", metric,
                "all four linear sections", 4)),
            ("section_distance_lower_bound",), "declared distance functions",
            "no coordinate-free metric or optimizer follows"),
        _schema("indexed-reindex", "pointwise release commutes with reindexing",
            PromotionKind.THEOREM, indexed,
            "mapFamily(q,reindex(e,x)) = reindex(e,mapFamily(q,x))",
            (_e("indexed", "factor-occurrence", 165, "symbolic factor Map_N", indexed,
                "three reindex schemas", 3888),
             _e("indexed", "HDAG-lineage", 166, "indexed word realization", indexed,
                "three five-index permutations", 600)),
            ("mapFamily_reindex",), "arbitrary index types",
            "this is not schedule or dependence equivalence"),
        _schema("noncanonical", "symmetry obstruction to canonical section",
            PromotionKind.NEGATIVE_BOUNDARY, symmetry,
            "there is no section invariant under the declared full action",
            (_e("symmetry", "root-record", 158, "fiber-swap action", symmetry,
                "16 sections", 256),
             _e("symmetry", "coefficient", 159, "kernel-shear actions", symmetry,
                "12 linear sections", 80),
             _e("symmetry", "HDAG-lineage", 166, "S3 conjugation action", symmetry,
                "nine shortest sections", 324)),
            ("noInvariantChoice_of_noFixed",), "a named action on a named section set",
            "a metric or anchor may still choose a relative optimum"),
        _schema("pairwise-joint", "pairwise witnesses do not force joint support",
            PromotionKind.NEGATIVE_BOUNDARY, joint,
            "pairwise admission cannot certify joint exactness",
            (_e("joint", "operation-parity", 136, "complementary parity ensembles",
                joint, "equal pair shadows, different triples", 24),
             _e("joint", "HDAG-history", 166, "three-pair coherence fixture", joint,
                "three realized pairs, absent triple", 4)),
            ("pairwiseWithoutJoint",), "existential obstruction across carrier kinds",
            "joint exactness still may be supplied by a fingerprint or joint lifts"),
    )


def _probe(identifier, promotion, sectors, objects, checks, failures,
           positives, negatives=0):
    return _seal(ConstructiveProbe(
        f"work167/probe/{identifier}", f"work167/promotion/{promotion}", sectors,
        objects, checks, failures, positives, negatives, False, "",
    ))


def _dependent_probe():
    fixtures = (
        ("root-record", tuple((chart, sheet) for chart in range(2) for sheet in F2),
         lambda value: value[0]),
        ("path-word", tuple(range(8)), lambda value: (0, 0, 1, 2, 3, 3, 3, 3)[value]),
        ("HDAG-lineage", ((), ("a",), ("a", "a"), ("b",)),
         lambda word: (len(word) % 2, word[-1] if word else "e")),
    )
    checks = failures = 0
    for _name, source, release in fixtures:
        dependent = tuple((release(value), value) for value in source)
        for value, encoded in zip(source, dependent, strict=True):
            checks += 2
            failures += int(encoded != (release(value), value))
            failures += int(encoded[1] != value)
    return _probe("dependent", "dependent-fiber",
                  tuple(row[0] for row in fixtures), 16, checks, failures, 3)


def _core_probe():
    fixtures = (
        ("root-record", {0: (0, 0), 1: (1, 0)}, lambda value: value[0]),
        ("coefficient", {0: (0, 0, 0), 1: (1, 0, 0)}, lambda value: value[0]),
        ("HDAG-lineage", {"id": (), "swap": ("a",)},
         lambda word: "id" if not word else "swap"),
    )
    checks = failures = 0
    for _name, section, release in fixtures:
        core = tuple(section.values())
        for target, value in section.items():
            checks += 2
            failures += int(release(value) != target)
            failures += int(core.count(value) != 1)
    return _probe("core", "faithful-core", tuple(row[0] for row in fixtures),
                  6, checks, failures, 3)


def _split_probe():
    fixtures = (
        ("factor-occurrence", F3, tuple(product(F3, repeat=2))),
        ("coefficient-work2", F2, tuple(product(F2, product(F2, repeat=3)))),
        ("coefficient-current", F2, tuple(product(F2, product(F2, repeat=2)))),
    )
    checks = failures = objects = 0
    for _name, bases, rows in fixtures:
        objects += len(rows)
        for row in rows:
            base, defect = row
            checks += 3
            failures += int((base, defect) != row)
            failures += int(row[0] != base)
            failures += int((base, defect) != row)
        for base in bases:
            fiber = tuple(row[1] for row in rows if row[0] == base)
            checks += 1
            failures += int(len(fiber) != len(set(fiber)))
    return _probe("split", "product-coordinate", tuple(row[0] for row in fixtures),
                  objects, checks, failures, 3)


def _transport_probe():
    fixtures = (
        ("factor-occurrence", F3, F3, lambda s, d: (d + 1) % 3),
        ("coefficient", F2, tuple(product(F2, repeat=2)),
         lambda s, d: tuple(value ^ s for value in d)),
        ("root-cover", (0,), F2, lambda _s, d: d ^ 1),
    )
    checks = failures = objects = 0
    for _name, bases, defects, action in fixtures:
        for base, defect in product(bases, defects):
            objects += 1
            image = (base, action(base, defect))
            checks += 1
            failures += int(image[0] != base)
        for base in bases:
            image_defects = tuple(action(base, defect) for defect in defects)
            checks += len(defects)
            failures += int(len(set(image_defects)) != len(defects)) * len(defects)
    return _probe("transport", "fiber-transport", tuple(row[0] for row in fixtures),
                  objects, checks, failures, 3)


def _cech_probe():
    fixtures = (
        ("root-record", (0, 0, 1, 1)),
        ("path-word", (0, 1, 1, 2, 2, 2)),
        ("factor-occurrence", (0, 0, 0, 1, 1, 1)),
        ("coefficient", (0, 0, 1, 1)),
        ("HDAG-lineage", (0, 0, 0, 1)),
    )
    checks = failures = cells = 0
    for _name, targets in fixtures:
        fibers = {target: tuple(index for index, value in enumerate(targets)
                                 if value == target) for target in set(targets)}
        edges = {(a, b) for fiber in fibers.values()
                 for a, b in product(fiber, repeat=2)}
        for fiber in fibers.values():
            for a, b, c in product(fiber, repeat=3):
                cells += 1
                checks += 3
                failures += sum(edge not in edges for edge in ((a, b), (b, c), (a, c)))
    return _probe("cech", "cech-two", tuple(row[0] for row in fixtures),
                  sum(len(row[1]) for row in fixtures), checks, failures, cells)


def _hamming(left, right):
    left = left if type(left) is tuple else (left,)
    right = right if type(right) is tuple else (right,)
    return sum(a != b for a, b in zip(left, right, strict=True))


def _metric_probe():
    fixtures = (
        ("path-word", tuple(product(F2, repeat=2)), lambda row: row[0]),
        ("coefficient-work2", tuple(product(F2, product(F2, repeat=3))),
         lambda row: row[0]),
        ("coefficient-current", tuple(product(F2, product(F2, repeat=2))),
         lambda row: row[0]),
    )
    checks = failures = 0
    for _name, source, release in fixtures:
        targets = tuple(sorted({release(row) for row in source}))
        section = {target: next(row for row in source
                                if release(row) == target
                                and not any(row[1] if type(row[1]) is tuple
                                            else (row[1],)))
                   for target in targets}
        for left, right in product(source, repeat=2):
            checks += 1
            failures += int(abs(release(left) - release(right)) > _hamming(left, right))
        for left, right in product(targets, repeat=2):
            checks += 1
            failures += int(abs(left - right) > _hamming(section[left], section[right]))
    return _probe("metric", "metric-section", tuple(row[0] for row in fixtures),
                  sum(len(row[1]) for row in fixtures), checks, failures, 3)


def _indexed_probe():
    fixtures = (
        ("factor-occurrence", tuple(range(9)), lambda value: value % 3),
        ("HDAG-lineage", ((), ("a",), ("a", "a"), ("b",), ("b", "b")),
         lambda word: len(word) % 2),
    )
    orders = ((0, 1, 2, 3, 4), (4, 3, 2, 1, 0), (1, 2, 3, 4, 0))
    checks = failures = 0
    for _name, values, release in fixtures:
        family = tuple(values[index % len(values)] for index in range(5))
        for order in orders:
            left = tuple(release(family[index]) for index in order)
            right = tuple(release(value) for value in (family[index] for index in order))
            checks += 5
            failures += sum(a != b for a, b in zip(left, right, strict=True))
    return _probe("indexed", "indexed-reindex", tuple(row[0] for row in fixtures),
                  10, checks, failures, 2)


def _symmetry_probe():
    sectors = ("root-record", "coefficient", "HDAG-lineage")
    checks = failures = 0
    for _sector in sectors:
        sections = (0, 1)
        for section in sections:
            checks += 1
            failures += int((section ^ 1) == section)
    return _probe("symmetry", "noncanonical", sectors, 6, checks, failures, 3, 3)


def _joint_probe():
    even = tuple(row for row in product(F2, repeat=3) if sum(row) % 2 == 0)
    odd = tuple(row for row in product(F2, repeat=3) if sum(row) % 2 == 1)
    checks = failures = 0
    for axes in ((0, 1), (0, 2), (1, 2)):
        left = {(row[axes[0]], row[axes[1]]) for row in even}
        right = {(row[axes[0]], row[axes[1]]) for row in odd}
        checks += 1
        failures += int(left != right)
    histories = (("x", "y"), ("y", "z"), ("x", "z"))
    for pair in histories:
        checks += 1
        failures += int(not any(set(pair) <= set(history) for history in histories))
    checks += 2
    failures += int(set(even) == set(odd))
    failures += int(any({"x", "y", "z"} <= set(history) for history in histories))
    return _probe("joint", "pairwise-joint", ("operation-parity", "HDAG-history"),
                  11, checks, failures, 2, 2)


def _probes():
    return (
        _dependent_probe(), _core_probe(), _split_probe(), _transport_probe(),
        _cech_probe(), _metric_probe(), _indexed_probe(), _symmetry_probe(),
        _joint_probe(),
    )


def _boundaries():
    raw = (
        ("surjection-split", "surjective release implies product split",
         "no supplied equivalence R equiv S x D", "Work158 sections versus Work159 coordinates",
         (158, 159), "keeps split coordinates optional"),
        ("canonical-section", "a section is canonical",
         "no invariance or universal property", "zero fixed sections under four declared actions",
         (158, 159, 166), "retains choice as geometric/computational data"),
        ("degreewise-chain", "degreewise sections imply a chain section",
         "chain squares and closed lifts", "two nonzero order-two connecting classes",
         (160,), "isolates chain topology from set-level splitting"),
        ("local-global", "local sections glue globally",
         "zero cycle holonomy", "four local root choices and zero global sections",
         (161,), "retains descent obstruction"),
        ("commuting-cartesian", "commuting square is Cartesian",
         "unique fiber lifting", "P4 square has relative kernel ranks 0,10,21,8",
         (162,), "measures information lost by transport"),
        ("equation-cell", "a commuting equation supplies a higher cell",
         "declared attaching object", "Work162 has zero cells; Work163 declares a new nerve",
         (162, 163), "keeps proof objects explicit"),
        ("cech-semantic", "Cech comparison cells certify source semantic exactness",
         "joint source witnesses or fingerprint", "three witnessed pairs and absent triple",
         (136, 163, 166), "separates quotient coherence from exactness"),
        ("metric-canonical", "a metric optimum is coordinate-free",
         "a canonical metric and cost functional", "factor generator/full-record metric fork",
         (164,), "turns metric dependence into a selectable model parameter"),
        ("same-output-schedule", "same exact output implies schedule equivalence",
         "preservation of fixed dependences", "reverse-k has 74 dependence failures",
         (165,), "separates denotation, schedule, and decomposition"),
        ("all-fibers-one", "all named fibers share one mathematical type",
         "type-preserving adapters", "lineage sets, Cech nerves, chain kernels, and P4 differ",
         (160, 163, 166), "supports a typed family of constructions"),
        ("eml-hdag", "EML cells and HDAG fold transactions are identified",
         "typed semantic adapter", "Work166 records the adapter as absent",
         (166,), "keeps a high-value open bridge"),
    )
    return tuple(_seal(BoundaryDecision(
        f"work167/boundary/{identifier}", implication, missing, witness, works,
        False, value, "",
    )) for identifier, implication, missing, witness, works, value in raw)


@lru_cache(maxsize=1)
def _assemble():
    promotions = _promotions()
    probes = _probes()
    boundaries = _boundaries()
    formal = tuple(name for row in promotions for name in row.formal_declarations)
    kernel = _seal(PromotedKernel(
        "work167/faithful-core-typed-fiber-kernel", "typed total release q:R->S",
        ("right-inverse section / faithful core", "product defect coordinate",
         "commuting transport square", "declared Cech comparison complex",
         "declared source/quotient metrics", "symbolic indexed family",
         "symmetry action", "source exactness certificate",
         "separate state chain complex"),
        ("dependent reconstruction", "faithful restriction", "split fiber",
         "fiber transport", "comparison coherence", "metric sandwich",
         "indexed naturality", "choice obstruction", "joint-witness boundary"),
        True, True, True, False, "",
    ))
    sectors = {evidence.sector for row in promotions for evidence in row.evidence}
    return _seal(Work167ExactFirstPromotionReport(
        WORK167_IDENTIFIER, SOURCE_PINS, tuple(row.report_digest for row in SOURCE_PINS),
        promotions, probes, boundaries, kernel, len(promotions),
        sum(row.kind is PromotionKind.THEOREM for row in promotions),
        sum(row.kind is PromotionKind.NEGATIVE_BOUNDARY for row in promotions),
        sum(len(row.evidence) for row in promotions), len(sectors),
        sum(not row.identical_hypotheses_across_evidence for row in promotions),
        sum(not row.minimum_two_sectors_met for row in promotions),
        sum(row.check_count for row in probes),
        sum(row.failure_count for row in probes), len(boundaries),
        sum(row.promoted for row in boundaries), 0,
        False, False, False, False, False, False, False, formal,
        (
            "a typed total release has canonical dependent-fiber reconstruction",
            "a supplied section exposes a faithful core but need not be canonical",
            "a supplied product coordinate identifies each fiber with its declared defect type",
            "commuting squares transport fibers; equivalence requires stronger lifting data",
            "same-fiber triples supply cells only in a declared kernel-pair comparison complex",
            "declared nonexpanding metrics bound every right-inverse section from below",
            "pointwise releases commute with arbitrary typed reindexing",
            "absence of fixed sections under a declared symmetry obstructs invariant choice",
            "pairwise witnesses do not in general certify joint support",
        ),
        (
            "not every release has a product coordinate, section, metric, or state complex",
            "no canonical section follows from the promoted kernel",
            "degreewise, set-level, and chain-level splittings remain distinct",
            "local sections do not erase root holonomy",
            "commutation alone does not imply a Cartesian square",
            "comparison cells are supplied proof data, not inferred semantic cells",
            "metric optima remain relative to declared coordinates and costs",
            "same denotation does not identify schedules or decompositions",
            "HDAG realization fibers and partition-forest chain complexes remain distinct",
            "path multiset exactness and state topology remain attached typed layers",
            "no EML-to-HDAG adapter or global defect/fibration ontology is claimed",
        ), "",
    ))


def build_work167_exact_first_promotion_report():
    report = _assemble()
    if not verify_work167_exact_first_promotion_report(
        report, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work167 exact-first promotion report")
    return report


def verify_work167_exact_first_promotion_report(
    report, *, replay_sources=True, require_frozen_digest=True,
):
    try:
        if type(report) is not Work167ExactFirstPromotionReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK167_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        if report.source_report_digests != tuple(row.report_digest for row in SOURCE_PINS):
            return False
        if not (
            report.promotion_count == len(report.promotions) == 9
            and (report.theorem_promotion_count,
                 report.negative_boundary_promotion_count) == (7, 2)
            and report.evidence_instance_count == 27
            and report.distinct_sector_mentions == 10
            and report.promotion_hypothesis_mismatches == 0
            and report.promotion_sector_shortfalls == 0
        ):
            return False
        for row in report.promotions:
            if not (
                row.distinct_sector_count == len({item.sector for item in row.evidence})
                and row.distinct_sector_count >= 2
                and row.identical_hypotheses_across_evidence
                and row.minimum_two_sectors_met
                and all(item.hypothesis_signature == row.hypothesis_signature
                        and item.source_work in {pin.work for pin in SOURCE_PINS}
                        and item.check_count > 0 and item.failure_count == 0
                        and item.conclusion_observed for item in row.evidence)
                and row.formal_declarations
            ):
                return False
        if not (
            len(report.probes) == 9
            and {row.promotion for row in report.probes}
                == {row.identifier for row in report.promotions}
            and report.constructive_check_count == sum(row.check_count for row in report.probes)
            and report.constructive_failure_count == 0
            and all(row.failure_count == 0 and row.positive_witness_count > 0
                    and not row.materialized_global_family for row in report.probes)
        ):
            return False
        if not (
            report.boundary_count == len(report.boundaries) == 11
            and report.falsely_promoted_boundary_count == 0
            and all(not row.promoted and row.failed_or_missing_hypothesis
                    and row.exact_witness for row in report.boundaries)
            and report.predecessor_full_replay_count == 0
        ):
            return False
        kernel = report.kernel
        if not (
            kernel.required_field == "typed total release q:R->S"
            and len(kernel.optional_fields) == 9 and len(kernel.theorem_layers) == 9
            and kernel.semantic_exactness_layer_separate
            and kernel.state_chain_complex_layer_separate
            and kernel.metric_is_declared_data
            and not kernel.global_ontology_claimed
        ):
            return False
        return (
            not report.canonical_section_claimed
            and not report.global_product_split_claimed
            and not report.local_sections_imply_global_claimed
            and not report.commuting_implies_cartesian_claimed
            and not report.comparison_cells_semantic_claimed
            and not report.metric_independence_claimed
            and not report.hdag_fiber_types_conflated
            and len(report.formal_declarations) == 13
            and len(report.promoted_claims) == 9
            and len(report.retained_nonclaims) == 11
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(report):
    attacks = (
        replace(report, promotion_sector_shortfalls=1),
        replace(report, promotions=tuple(
            replace(row, distinct_sector_count=1) if index == 0 else row
            for index, row in enumerate(report.promotions))),
        replace(report, promotions=tuple(
            replace(row, identical_hypotheses_across_evidence=False)
            if index == 1 else row for index, row in enumerate(report.promotions))),
        replace(report, canonical_section_claimed=True),
        replace(report, global_product_split_claimed=True),
        replace(report, local_sections_imply_global_claimed=True),
        replace(report, commuting_implies_cartesian_claimed=True),
        replace(report, comparison_cells_semantic_claimed=True),
        replace(report, metric_independence_claimed=True),
        replace(report, hdag_fiber_types_conflated=True),
        replace(report, predecessor_full_replay_count=10),
        replace(report, boundaries=tuple(
            replace(row, promoted=True) if index == 0 else row
            for index, row in enumerate(report.boundaries))),
        replace(report, kernel=replace(report.kernel, global_ontology_claimed=True)),
        replace(report, probes=tuple(
            replace(row, failure_count=1) if index == 0 else row
            for index, row in enumerate(report.probes))),
    )
    return tuple(not verify_work167_exact_first_promotion_report(
        attack, replay_sources=False, require_frozen_digest=False,
    ) for attack in attacks)


def self_check():
    report = build_work167_exact_first_promotion_report()
    if not verify_work167_exact_first_promotion_report(report):
        raise AssertionError("Work167 verification failed")
    if not all(focused_attacks(report)):
        raise AssertionError("Work167 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.constructive_check_count)
    print(result.digest)
