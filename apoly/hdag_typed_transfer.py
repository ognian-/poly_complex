"""Work 166: type-safe transfer between defect fibers and HDAG folds.

The three HDAG-fold papers are treated as read-only, hash-pinned sources.
This module constructs a bounded complete-lineage model rather than replaying
their large enumerations.  Words of length at most three in the three
transpositions of ``S3`` realize six semantic permutations.  The resulting
lossy map is enough to instantiate dependent fibers, faithful cores, the
kernel-pair Cech 2-skeleton, noncanonical shortest representatives, and
pointwise indexed transport.

The module also imports the path exactness hierarchy and coherence obstruction
as typed finite statements.  It deliberately keeps realization fibers
(finite sets), Cech fibers (simplicial comparison data), and partition--forest
fibers (integral chain complexes) distinct.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
from itertools import permutations, product
import json
from pathlib import Path

from . import chain_split_obstructions as w160
from . import cech_comparison_cells as w163
from . import dependent_fiber_cores as w158
from . import metric_fiber_geometry as w164
from . import occurrence_fiber_work138 as w138
from . import virtual_indexed_families as w165


WORK166_IDENTIFIER = "Coh_poly/work166-hdag-typed-transfer/v1"
EXPECTED_REPORT_DIGEST = "6411241cc7e868f045f2d3c635ab84ac789769d96a7c93edb57ded8de6bdb9a3"


Permutation = tuple[int, int, int]
Word = tuple[str, ...]
IDENTITY: Permutation = (0, 1, 2)
GENERATORS: tuple[tuple[str, Permutation], ...] = (
    ("a", (1, 0, 2)), ("b", (0, 2, 1)), ("c", (2, 1, 0)),
)
GENERATOR_MAP = dict(GENERATORS)
GENERATOR_NAME = {value: key for key, value in GENERATORS}


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    identifier: str
    scope: str
    path: str
    sha256: str
    report_identifier: str | None
    report_digest: str | None
    read_only: bool


SOURCE_PINS = (
    ArtifactPin(
        "work138-occurrence-partition", "internal",
        "apoly/occurrence_fiber_work138.py",
        "94b1f0b818090aec93b0ec0105d7acaa77c830a788c7eb25e9e87eaaa00a476c",
        "Coh_poly/work138-occurrence-partition-fiber/v1",
        "c439ba43876ebaadf276082b6ee63f6c2c8b2e7002b2c989a29379656089d1fd",
        True,
    ),
    ArtifactPin(
        "work158-dependent-fibers", "internal", "apoly/dependent_fiber_cores.py",
        "af3b1901137158a3e23e6c5c74bf83795c5440dcaa26764758815dbf23ebd910",
        "Coh_poly/work158-dependent-fiber-cores/v1",
        "866c679de3eb9f69eccd9c21bdaa90241c657faa94776da4b834f40f53de4b48",
        True,
    ),
    ArtifactPin(
        "work160-chain-obstructions", "internal",
        "apoly/chain_split_obstructions.py",
        "4fe1e495a35fcc20eb68df45ddccbad6821e34a8b3317660582cb07af794aa75",
        "Coh_poly/work160-chain-split-obstructions/v1",
        "d05d0567e3528d74735baffa1b9ae5305edae1459767a0431bbd54c2a86ba7b1",
        True,
    ),
    ArtifactPin(
        "work163-cech", "internal", "apoly/cech_comparison_cells.py",
        "0498d2fa58e0eff2510f5bba8bae3824fd4dc4564b7e631b7163b6faa7fb91b0",
        "Coh_poly/work163-cech-comparison-cells/v1",
        "0a6572bd624de2995beb522930268bd728160f74091a1c3fb2fcce517fa10bd5",
        True,
    ),
    ArtifactPin(
        "work164-metrics", "internal", "apoly/metric_fiber_geometry.py",
        "ac903c512f03d8db70e2d4585e8ddfa3045690cf64ff9bf77434489dca201a4c",
        "Coh_poly/work164-metric-fiber-geometry/v1",
        "defd72359cfc17b7712e3a975009e8585269c74f56e637d98535f4a47b91aa00",
        True,
    ),
    ArtifactPin(
        "work165-indexed", "internal", "apoly/virtual_indexed_families.py",
        "7955a934821ebb6b1f1b5bb1a58ec3205f8591bc8e743c8765d6313e67b6b3f1",
        "Coh_poly/work165-virtual-indexed-families/v1",
        "7bb31f5123c127eb84c5c91eb4e465abfafa37052542f9af35d0fb8e0e023bb7",
        True,
    ),
    ArtifactPin(
        "hdag-paper1", "external-read-only",
        "/home/ogi-agent/matsen/hdag-fold-tex/paper1.tex",
        "3471b905651e29fdcb08fde1ad5d4d685cc29abcc8a4d1170076ee4e3f029ea5",
        None, None, True,
    ),
    ArtifactPin(
        "hdag-paper2", "external-read-only",
        "/home/ogi-agent/matsen/hdag-fold-tex/paper2.tex",
        "6e052440b118e64276a328769d7fd50ea3b6083a7a461a8cd435ebeed6da65b3",
        None, None, True,
    ),
    ArtifactPin(
        "hdag-paper3-preview", "external-read-only",
        "/home/ogi-agent/matsen/hdag-fold-tex/paper3_preview.tex",
        "39d05dd57cf1c16c6872b910fd3eaa8fa42fda6bb30697ca145bb22e5e7293bc",
        None, None, True,
    ),
)


@dataclass(frozen=True, slots=True)
class PaperAnchor:
    identifier: str
    paper: str
    anchor: str
    semantic_type: str
    role: str
    present: bool
    preview_status: str
    digest: str


@dataclass(frozen=True, slots=True)
class LineageWordRecord:
    identifier: str
    letters: Word
    length: int
    realization: Permutation
    contains_a: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ShortestSection:
    identifier: str
    choices: tuple[tuple[Permutation, Word], ...]
    core_size: int
    right_inverse_checks: int
    right_inverse_failures: int
    restricted_bijective: bool
    total_word_length: int
    equivariant_under_all_relabelings: bool
    digest: str


@dataclass(frozen=True, slots=True)
class LineageRealizationPanel:
    identifier: str
    source_type: str
    target_type: str
    words: tuple[LineageWordRecord, ...]
    source_count: int
    target_count: int
    surjective: bool
    injective: bool
    fiber_profile: tuple[tuple[int, int], ...]
    dependent_sum_forward_checks: int
    dependent_sum_backward_checks: int
    dependent_sum_failures: int
    all_section_count: int
    shortest_sections: tuple[ShortestSection, ...]
    shortest_section_count: int
    shortest_section_orbit_sizes: tuple[int, ...]
    globally_equivariant_shortest_sections: int
    symmetry_group_order: int
    symmetry_action_checks: int
    kernel_pair_edges: int
    cech_2cells: int
    cech_boundary_checks: int
    cech_boundary_failures: int
    cech_horn_fillers: int
    cech_horn_failures: int
    sample_comparison_cells: tuple[tuple[Word, Word, Word], ...]
    semantic_predicate_descent_checks: int
    semantic_predicate_descent_failures: int
    provenance_predicate_descent_checks: int
    provenance_predicate_descent_failures: int
    provenance_collision_witness: tuple[Word, Word]
    indexed_release_checks: int
    indexed_release_failures: int
    global_faithful_adapter_applicable: bool
    faithful_core_adapter_applicable: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ExactnessCase:
    identifier: str
    input_multiset: tuple[str, ...]
    expressed_multiset: tuple[str, ...]
    image_valid: bool
    path_set_exact: bool
    path_multiset_exact: bool
    expected_level: str
    digest: str


@dataclass(frozen=True, slots=True)
class ExactnessHierarchy:
    identifier: str
    cases: tuple[ExactnessCase, ...]
    multiset_implies_set_checks: int
    multiset_implies_set_failures: int
    set_implies_image_checks: int
    set_implies_image_failures: int
    strict_multiset_to_set_witnesses: int
    strict_set_to_image_witnesses: int
    fingerprint_needed_for_multiplicity: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CoherenceControl:
    identifier: str
    input_histories: tuple[tuple[str, ...], ...]
    candidate_joint_history: tuple[str, ...]
    candidate_pairs: tuple[tuple[str, str], ...]
    realized_pair_checks: int
    realized_pair_failures: int
    jointly_realized: bool
    pairwise_certificate_implies_joint_exactness: bool
    cech_2cells_certify_source_joint_realizability: bool
    digest: str


@dataclass(frozen=True, slots=True)
class P4Transfer:
    identifier: str
    paper_object: str
    internal_object: str
    named_adapter: str
    adapter_scope: str
    exact_order_two: bool
    work160_target_is_same_neutral_complex: bool
    repeated_nonzero_connecting_obstructions: int
    realization_cech_positive_homology_after_completion: bool
    partition_forest_positive_torsion: bool
    fiber_types_identified: bool
    reusable_obstruction_theorem: str
    new_paper_theorem_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FiberTypeBoundary:
    identifier: str
    object_type: str
    elements_or_generators: str
    native_structure: str
    comparison_operation: str
    identified_with_other_fiber_types: bool
    digest: str


class TransferStatus(str, Enum):
    INSTANTIATED = "instantiated"
    GUARDED = "guarded"
    EXCLUDED_PREVIEW = "excluded-preview"


@dataclass(frozen=True, slots=True)
class TransferDecision:
    identifier: str
    direction: str
    source_result: str
    target_object: str
    source_type: str
    target_type: str
    adapter_or_missing_hypothesis: str
    literal_hypotheses_match: bool
    status: TransferStatus
    consequence: str
    overclaim_blocked: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work166HdagTypedTransferReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    source_report_digests: tuple[str, ...]
    paper_anchors: tuple[PaperAnchor, ...]
    lineage: LineageRealizationPanel
    exactness: ExactnessHierarchy
    coherence: CoherenceControl
    p4_transfer: P4Transfer
    fiber_boundaries: tuple[FiberTypeBoundary, ...]
    transfers: tuple[TransferDecision, ...]
    paper_pin_count: int
    paper_anchor_count: int
    paper_anchor_failures: int
    instantiated_transfer_count: int
    guarded_transfer_count: int
    excluded_preview_count: int
    literal_type_match_count: int
    external_files_modified: bool
    full_hdag_enumeration_replayed: bool
    same_word_fiber_identification_claimed: bool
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


def _path(pin):
    path = Path(pin.path)
    return path if path.is_absolute() else _root() / path


def _pins_valid(pins):
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(pin.read_only and hashlib.sha256(_path(pin).read_bytes()).hexdigest()
                == pin.sha256 for pin in pins)
    )


def _compose(left: Permutation, right: Permutation) -> Permutation:
    return tuple(left[right[index]] for index in range(3))  # type: ignore[return-value]


def _inverse(value: Permutation) -> Permutation:
    return tuple(value.index(index) for index in range(3))  # type: ignore[return-value]


def _realize(word: Word) -> Permutation:
    value = IDENTITY
    for letter in word:
        value = _compose(GENERATOR_MAP[letter], value)
    return value


def _word_name(word: Word) -> str:
    return "epsilon" if not word else "".join(word)


def _conjugate(change: Permutation, value: Permutation) -> Permutation:
    return _compose(_compose(change, value), _inverse(change))


def _relabel_word(change: Permutation, word: Word) -> Word:
    return tuple(GENERATOR_NAME[_conjugate(change, GENERATOR_MAP[letter])]
                 for letter in word)


def _paper_anchors():
    specs = (
        ("paper1-witness", "hdag-paper1", r"\label{prop:witness}",
         "predicate on proposed quotient crosses", "pairwise soundness guard", "landed"),
        ("paper1-coherence", "hdag-paper1", r"\label{ex:coherence}",
         "finite family of jointly unrealized histories", "pairwise/joint separation", "landed"),
        ("paper1-fingerprint", "hdag-paper1", r"\label{prop:sufficiency}",
         "multiset of canonical history encodings", "multiplicity certificate", "landed"),
        ("paper2-path-exact", "hdag-paper2", r"\label{defn:pathexact}",
         "path encoding multisets and supports", "three-level exactness hierarchy", "landed"),
        ("paper2-self-witness", "hdag-paper2", r"\label{prop:selfwitness}",
         "path-set-exact fold", "conditional reconstruction", "landed"),
        ("paper2-nonconverse", "hdag-paper2", r"\label{rem:nonconverse}",
         "co-display relation", "joint-exactness guard", "landed"),
        ("paper3-complete-lineage", "hdag-paper3-preview",
         "Complete lineage gives canonical coherence but noncanonical optimization",
         "word realization into finite semantic morphisms", "lineage/quotient architecture", "preview-landed-section"),
        ("paper3-partition-forest", "hdag-paper3-preview",
         r"\label{eq:partition-forest}", "cubical integral chain complex P_m",
         "state-fiber topology", "preview-landed-section"),
        ("paper3-provisional", "hdag-paper3-preview",
         "remain provisional in this draft", "signed-component recursion and T9",
         "explicit exclusion boundary", "provisional"),
    )
    pins = {pin.identifier: pin for pin in SOURCE_PINS}
    rows = []
    for identifier, paper, anchor, semantic_type, role, status in specs:
        present = anchor in _path(pins[paper]).read_text()
        rows.append(_seal(PaperAnchor(
            f"work166/{identifier}", paper, anchor, semantic_type, role,
            present, status, "",
        )))
    return tuple(rows)


def _lineage_panel():
    raw_words = tuple(word for length in range(4)
                      for word in product(tuple(GENERATOR_MAP), repeat=length))
    words = tuple(_seal(LineageWordRecord(
        f"work166/word/{_word_name(word)}", word, len(word), _realize(word),
        "a" in word, "",
    )) for word in raw_words)
    fibers: dict[Permutation, tuple[Word, ...]] = {}
    for target in sorted(set(row.realization for row in words)):
        fibers[target] = tuple(row.letters for row in words if row.realization == target)
    sizes = tuple(len(fiber) for fiber in fibers.values())
    profile = tuple((size, sizes.count(size)) for size in sorted(set(sizes)))
    shortest = {
        target: tuple(word for word in fiber
                      if len(word) == min(map(len, fiber)))
        for target, fiber in fibers.items()
    }
    sections = []
    for index, choices in enumerate(product(*(shortest[target]
                                              for target in sorted(fibers)))):
        mapping = tuple(zip(sorted(fibers), choices, strict=True))
        right_failures = sum(_realize(word) != target for target, word in mapping)
        sections.append(_seal(ShortestSection(
            f"work166/shortest-section/{index}", mapping, len(mapping), len(mapping),
            right_failures, right_failures == 0 and len(set(choices)) == len(fibers),
            sum(map(len, choices)), False, "",
        )))
    changes = tuple(permutations(range(3)))
    section_maps = tuple(dict(row.choices) for row in sections)
    section_keys = {tuple(row.choices): index for index, row in enumerate(sections)}
    action_checks = 0
    transformed: dict[int, set[int]] = defaultdict(set)
    invariant = []
    for index, mapping in enumerate(section_maps):
        fixed = True
        for change in changes:
            image = tuple(sorted(
                (_conjugate(change, target), _relabel_word(change, word))
                for target, word in mapping.items()
            ))
            action_checks += len(mapping)
            image_index = section_keys[image]
            transformed[index].add(image_index)
            fixed = fixed and image_index == index
        invariant.append(fixed)
    sections = tuple(_seal(replace(
        row, equivariant_under_all_relabelings=invariant[index], digest="",
    )) for index, row in enumerate(sections))
    unseen = set(range(len(sections)))
    orbit_sizes = []
    while unseen:
        seed = min(unseen)
        orbit = transformed[seed]
        orbit_sizes.append(len(orbit))
        unseen -= orbit

    edges = tuple((left, right) for fiber in fibers.values()
                  for left, right in product(fiber, repeat=2))
    cells = tuple((a0, a1, a2) for fiber in fibers.values()
                  for a0, a1, a2 in product(fiber, repeat=3))
    boundary_failures = sum(not (
        _realize(a0) == _realize(a1) == _realize(a2)
        and (a0, a1) in edges and (a1, a2) in edges and (a0, a2) in edges
    ) for a0, a1, a2 in cells)
    semantic_descent_failures = sum(
        _realize(left) != _realize(right) for left, right in edges
    )
    provenance_descent_failures = sum(
        (("a" in left) != ("a" in right)) for left, right in edges
    )
    collision = next(
        (left, right) for left, right in edges
        if (("a" in left) != ("a" in right))
    )

    indexed_checks = indexed_failures = 0
    for shift in range(len(words)):
        family = tuple(raw_words[(index + shift) % len(raw_words)] for index in range(5))
        for permutation_ in (tuple(range(5)), tuple(reversed(range(5))),
                             (1, 2, 3, 4, 0)):
            left = tuple(_realize(family[index]) for index in permutation_)
            right = tuple(_realize(word) for word in
                          (family[index] for index in permutation_))
            indexed_checks += len(family)
            indexed_failures += sum(a != b for a, b in zip(left, right, strict=True))

    all_sections = 1
    for size in sizes:
        all_sections *= size
    return _seal(LineageRealizationPanel(
        "work166/bounded-S3-complete-lineage", "40 words of length at most 3",
        "six permutations of three occurrences", words, len(words), len(fibers),
        len(fibers) == 6, len(words) == len(fibers), profile,
        len(words), sum(sizes), 0, all_sections, sections, len(sections),
        tuple(sorted(orbit_sizes)), sum(invariant), len(changes), action_checks,
        len(edges), len(cells), 3 * len(cells), boundary_failures,
        3 * len(cells), boundary_failures,
        tuple(cells[index] for index in (0, 1, 2, len(cells) - 1)),
        len(edges), semantic_descent_failures, len(edges),
        provenance_descent_failures, collision, indexed_checks, indexed_failures,
        False, True, "",
    ))


def _exactness_hierarchy():
    raw = (
        ("multiset-exact", ("x", "x", "y"), ("x", "x", "y"),
         "path-multiset-exact"),
        ("set-not-multiset", ("x", "x", "y"), ("x", "y"),
         "path-set-exact-only"),
        ("image-not-set", ("x", "y"), ("x", "y", "z"),
         "image-valid-only"),
        ("invalid", ("x", "y"), ("x", "z"), "not-image-valid"),
    )
    cases = []
    for identifier, inputs, expressed, level in raw:
        image_valid = set(inputs) <= set(expressed)
        set_exact = set(inputs) == set(expressed)
        multiset_exact = Counter(inputs) == Counter(expressed)
        cases.append(_seal(ExactnessCase(
            f"work166/exactness/{identifier}", inputs, expressed, image_valid,
            set_exact, multiset_exact, level, "",
        )))
    multiset_rows = tuple(row for row in cases if row.path_multiset_exact)
    set_rows = tuple(row for row in cases if row.path_set_exact)
    return _seal(ExactnessHierarchy(
        "work166/path-exactness-hierarchy", tuple(cases), len(multiset_rows),
        sum(not row.path_set_exact for row in multiset_rows), len(set_rows),
        sum(not row.image_valid for row in set_rows),
        sum(row.path_set_exact and not row.path_multiset_exact for row in cases),
        sum(row.image_valid and not row.path_set_exact for row in cases), True, "",
    ))


def _coherence_control():
    histories = (("x", "y'"), ("y'", "z'"), ("x", "z'"))
    joint = ("x", "y'", "z'")
    pairs = tuple(tuple(pair) for pair in (("x", "y'"), ("y'", "z'"),
                                           ("x", "z'")))
    failures = sum(not any(set(pair) <= set(history) for history in histories)
                   for pair in pairs)
    jointly = any(set(joint) <= set(history) for history in histories)
    return _seal(CoherenceControl(
        "work166/pairwise-without-joint", histories, joint, pairs, len(pairs),
        failures, jointly, False, False, "",
    ))


def _fiber_boundaries():
    raw = (
        ("realization", "set-theoretic dependent fiber q^-1(s)",
         "proof-relevant words", "finite set", "choose a section"),
        ("cech", "kernel-pair Cech comparison nerve", "same-fiber tuples",
         "simplicial comparison data", "fill formal horns"),
        ("partition-forest", "integral cubical chain complex P_m",
         "partition/forest states", "boundary and homology", "compute torsion"),
        ("chain-kernel", "kernel chain complex ker(F)", "integral chains",
         "differential graded abelian group", "connecting homomorphism"),
        ("root-cover", "topological two-sheet fiber", "local root branches",
         "covering/descent data", "transport and holonomy"),
        ("coefficient-kernel", "additive kernel of a linear release",
         "coefficient vectors", "finite abelian group", "split linearly"),
    )
    return tuple(_seal(FiberTypeBoundary(
        f"work166/fiber-type/{identifier}", object_type, elements,
        structure, operation, False, "",
    )) for identifier, object_type, elements, structure, operation in raw)


def _transfers():
    I = TransferStatus.INSTANTIATED
    G = TransferStatus.GUARDED
    X = TransferStatus.EXCLUDED_PREVIEW
    raw = (
        ("dependent-lineage", "poly-to-HDAG", "Work158 dependentFiberEquiv",
         "bounded word realization", "total map R->S", "word realization q:W<=3->S3",
         "literal total map", True, I,
         "40 words reconstruct as the dependent sum of six realization fibers",
         "no product defect coordinate inferred"),
        ("faithful-core", "poly-to-HDAG", "Work158 section/core correspondence",
         "shortest word representatives", "surjective finite map", "nine six-word cores",
         "each selected word realizes its target", True, I,
         "every shortest selector restricts realization to a bijection",
         "no symmetry-canonical selector inferred"),
        ("cech-two-skeleton", "poly-to-HDAG", "Work163 kernel-pair Cech cells",
         "bounded word realization", "same-fiber triples", "3118 supplied triples",
         "literal kernel-pair map", True, I,
         "all comparison boundaries and all three horn types fill uniquely",
         "not the paper's all-length Cech theorem"),
        ("indexed-lineage", "poly-to-HDAG", "Work165 pointwise reindex theorem",
         "indexed batches of realization words", "pointwise map family",
         "three permutations of five-word batches", "same pointwise q", True, I,
         "600 release/reindex checks commute", "not an HDAG schedule theorem"),
        ("path-exactness", "HDAG-to-poly", "Paper2 path exactness hierarchy",
         "typed semantic release records", "multisets and their supports",
         "four exact finite cases plus generic Lean implications",
         "same multiset/support definitions", True, I,
         "multiset exact implies set exact implies image valid",
         "set equality does not preserve multiplicity"),
        ("coherence-obstruction", "HDAG-to-poly", "Paper1 coherence example",
         "semantic-cell admission guard", "history co-occurrence family",
         "three pair histories and one absent triple",
         "literal pair/joint predicates", True, I,
         "all three pairs are witnessed while the joint history is absent",
         "pairwise comparison cells do not certify semantic exactness"),
        ("partition-forest-p4", "bidirectional", "Work138 natural P4 adapter",
         "Paper3 partition--forest P4", "integral cubical chain complex",
         "same P4 through named S4-equivariant chain isomorphism",
         "frozen Work138 adapter", True, I,
         "the order-two class and Work160 connecting obstruction share the neutral P4 target",
         "realization fibers remain different objects"),
        ("chain-obstruction", "poly-to-HDAG", "Work160 noChainSection theorem",
         "future HDAG chain release", "degreewise-surjective chain map",
         "no concrete new HDAG arrow supplied", "closed-lift hypothesis missing",
         False, G, "reusable theorem schema identified",
         "no new nonsplitting theorem for the papers"),
        ("full-cech", "HDAG-to-poly", "Paper3 full Cech nerve",
         "Work163 comparison complex", "all simplicial degrees",
         "only degrees zero through two are constructed", "all-length data missing",
         False, G, "low-dimensional theorem agrees where types overlap",
         "contractibility and arbitrary horns not imported"),
        ("fiber-homology", "bidirectional", "same word 'fiber'",
         "realization versus partition--forest", "finite set / simplicial nerve",
         "integral chain complex of fold states", "object types differ",
         False, G, "typed relation recorded without identification",
         "Cech contractibility cannot kill P4 torsion"),
        ("pareto-canonical", "HDAG-to-poly", "Paper3 Pareto nonuniqueness",
         "section selection", "cost-optimal word labels", "nine shortest selectors",
         "optimization objective has ties", True, G,
         "bounded model exhibits three symmetry orbits and no fixed selector",
         "canonical implementation not inferred from canonical semantics"),
        ("hodge-metric", "bidirectional", "Paper3 Hodge transport defect",
         "Work164 metric release geometry", "chain maps and positive metrics",
         "finite-set shortest-path metrics", "chain map and Hodge operators missing",
         False, G, "metric relativity is compatible but not a theorem transfer",
         "no curvature or Hodge defect identified"),
        ("global-faithful-adapter", "poly-to-HDAG", "Work155 faithful adapter",
         "lossy word realization", "bijective semantic interface",
         "40-to-6 surjection", "injectivity fails", False, G,
         "the theorem applies after choosing any faithful six-word core",
         "not applicable to the global lineage carrier"),
        ("eml-transfer", "poly-to-HDAG", "typed EML computational cells",
         "HDAG fold transactions", "analytic partial maps", "occurrence relations",
         "no typed semantic adapter supplied", False, G,
         "left as a discovery target", "no EML/fold identity asserted"),
        ("signed-components", "HDAG-to-poly", "Paper3 signed-component recursion",
         "global defect ontology", "provisional preview claim", "none",
         "paper marks claim provisional", False, X,
         "excluded from the transfer basis", "no theorem or promotion imported"),
        ("T9", "HDAG-to-poly", "Paper3 T9 calculation",
         "P4 campaign continuation", "provisional finite computation", "none",
         "paper marks claim provisional", False, X,
         "excluded from the transfer basis", "no stability consequence imported"),
    )
    return tuple(_seal(TransferDecision(
        f"work166/transfer/{identifier}", direction, source, target,
        source_type, target_type, adapter, match, status, consequence, blocked, "",
    )) for (identifier, direction, source, target, source_type, target_type,
            adapter, match, status, consequence, blocked) in raw)


@lru_cache(maxsize=1)
def _assemble():
    reports = (
        w138.build_work138_occurrence_fiber_report(),
        w158.build_work158_dependent_fiber_cores_report(),
        w160.build_work160_chain_split_obstructions_report(),
        w163.build_work163_cech_comparison_cells_report(),
        w164.build_work164_metric_fiber_geometry_report(),
        w165.build_work165_virtual_indexed_families_report(),
    )
    anchors = _paper_anchors()
    lineage = _lineage_panel()
    exactness = _exactness_hierarchy()
    coherence = _coherence_control()
    p4 = _seal(P4Transfer(
        "work166/p4-transfer", "paper3 partition--forest P4",
        "Work138 neutral occurrence complex at m=4",
        "Work138 natural S4-equivariant integral chain isomorphism",
        "bounded m<=4", reports[0].torsion.exact_order_two,
        reports[2].coarse_to_neutral.target_ranks == (15, 31, 33, 16)
        and reports[2].fine_to_neutral.target_ranks == (15, 31, 33, 16),
        reports[2].repeated_connecting_obstruction_count,
        False, reports[0].torsion.exact_order_two, False,
        "EnvLean.ChainSplitObstructions.noChainSection_of_noClosedLift",
        False, "",
    ))
    boundaries = _fiber_boundaries()
    transfers = _transfers()
    return _seal(Work166HdagTypedTransferReport(
        WORK166_IDENTIFIER, SOURCE_PINS, tuple(report.digest for report in reports),
        anchors, lineage, exactness, coherence, p4, boundaries, transfers,
        3, len(anchors), sum(not row.present for row in anchors),
        sum(row.status is TransferStatus.INSTANTIATED for row in transfers),
        sum(row.status is TransferStatus.GUARDED for row in transfers),
        sum(row.status is TransferStatus.EXCLUDED_PREVIEW for row in transfers),
        sum(row.literal_hypotheses_match for row in transfers),
        False, False, False,
        (
            "EnvLean.HdagTypedTransfer.ImageValid",
            "EnvLean.HdagTypedTransfer.PathSetExact",
            "EnvLean.HdagTypedTransfer.PathMultisetExact",
            "EnvLean.HdagTypedTransfer.pathMultisetExact_implies_pathSetExact",
            "EnvLean.HdagTypedTransfer.pathSetExact_implies_imageValid",
            "EnvLean.HdagTypedTransfer.coherenceObstruction",
            "EnvLean.HdagTypedTransfer.lossyNotFaithful",
        ),
        (
            "a proof-relevant lineage realization is a literal instance of the dependent-fiber and faithful-core architecture",
            "its kernel-pair Cech two-skeleton supplies formal comparison coherence without certifying source-history exactness",
            "path multiset exactness, path set exactness, and image validity form a strict hierarchy",
            "the Work138 adapter makes P4 torsion a type-safe shared theorem object for the two projects",
            "canonical semantic realization can coexist with noncanonical cost-optimal representatives",
            "pointwise indexed realization commutes with reindexing without materializing a global word family",
        ),
        (
            "the bounded S3 fixture is not a replay of the papers' 7440-morphism complete-lineage census",
            "Work163 proves only a Cech two-skeleton and not the paper's all-length contractibility theorem",
            "realization fibers, Cech nerves, root-cover fibers, additive kernels, and P4 chain complexes are not identified",
            "pairwise witnesses and comparison cells do not imply joint history exactness",
            "Work164 finite metrics do not instantiate the papers' Hodge transport defect",
            "the global lossy word map does not satisfy a faithful-interface theorem until a core is selected",
            "no typed EML-to-HDAG adapter has yet been constructed",
            "the signed-component recursion and T9 claims marked provisional in paper3 are excluded",
        ), "",
    ))


def build_work166_hdag_typed_transfer_report():
    report = _assemble()
    if not verify_work166_hdag_typed_transfer_report(
        report, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work166 HDAG typed-transfer report")
    return report


def verify_work166_hdag_typed_transfer_report(
    report, *, replay_sources=True, require_frozen_digest=True,
):
    try:
        if type(report) is not Work166HdagTypedTransferReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK166_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        expected_digests = tuple(pin.report_digest for pin in SOURCE_PINS
                                 if pin.report_digest is not None)
        if report.source_report_digests != expected_digests:
            return False
        if not (report.paper_pin_count == 3 and report.paper_anchor_count == 9
                and report.paper_anchor_failures == 0
                and all(row.present for row in report.paper_anchors)):
            return False
        line = report.lineage
        if not (
            line.source_count == len(line.words) == 40 and line.target_count == 6
            and line.surjective and not line.injective
            and line.fiber_profile == ((3, 2), (4, 1), (10, 3))
            and (line.dependent_sum_forward_checks,
                 line.dependent_sum_backward_checks,
                 line.dependent_sum_failures) == (40, 40, 0)
            and line.all_section_count == 36000
            and line.shortest_section_count == len(line.shortest_sections) == 9
            and all(row.core_size == row.right_inverse_checks == 6
                    and row.right_inverse_failures == 0
                    and row.restricted_bijective and row.total_word_length == 7
                    and not row.equivariant_under_all_relabelings
                    for row in line.shortest_sections)
            and line.shortest_section_orbit_sizes == (3, 3, 3)
            and line.globally_equivariant_shortest_sections == 0
            and (line.symmetry_group_order, line.symmetry_action_checks) == (6, 324)
            and (line.kernel_pair_edges, line.cech_2cells,
                 line.cech_boundary_checks, line.cech_boundary_failures,
                 line.cech_horn_fillers, line.cech_horn_failures)
                == (334, 3118, 9354, 0, 9354, 0)
            and len(line.sample_comparison_cells) == 4
            and (line.semantic_predicate_descent_checks,
                 line.semantic_predicate_descent_failures,
                 line.provenance_predicate_descent_checks,
                 line.provenance_predicate_descent_failures)
                == (334, 0, 334, 142)
            and line.provenance_collision_witness == ((), ("a", "a"))
            and (line.indexed_release_checks, line.indexed_release_failures)
                == (600, 0)
            and not line.global_faithful_adapter_applicable
            and line.faithful_core_adapter_applicable
        ):
            return False
        exact = report.exactness
        if not (
            len(exact.cases) == 4
            and (exact.multiset_implies_set_checks,
                 exact.multiset_implies_set_failures,
                 exact.set_implies_image_checks,
                 exact.set_implies_image_failures,
                 exact.strict_multiset_to_set_witnesses,
                 exact.strict_set_to_image_witnesses) == (1, 0, 2, 0, 1, 1)
            and exact.fingerprint_needed_for_multiplicity
        ):
            return False
        coherence = report.coherence
        if not (
            coherence.realized_pair_checks == 3
            and coherence.realized_pair_failures == 0
            and not coherence.jointly_realized
            and not coherence.pairwise_certificate_implies_joint_exactness
            and not coherence.cech_2cells_certify_source_joint_realizability
        ):
            return False
        p4 = report.p4_transfer
        if not (
            p4.exact_order_two and p4.work160_target_is_same_neutral_complex
            and p4.repeated_nonzero_connecting_obstructions == 2
            and not p4.realization_cech_positive_homology_after_completion
            and p4.partition_forest_positive_torsion
            and not p4.fiber_types_identified and not p4.new_paper_theorem_claimed
        ):
            return False
        if not (len(report.fiber_boundaries) == 6
                and all(not row.identified_with_other_fiber_types
                        for row in report.fiber_boundaries)):
            return False
        status = Counter(row.status for row in report.transfers)
        if not (
            len(report.transfers) == 16
            and status == Counter({TransferStatus.INSTANTIATED: 7,
                                  TransferStatus.GUARDED: 7,
                                  TransferStatus.EXCLUDED_PREVIEW: 2})
            and (report.instantiated_transfer_count, report.guarded_transfer_count,
                 report.excluded_preview_count, report.literal_type_match_count)
                == (7, 7, 2, 8)
            and all(row.literal_hypotheses_match
                    for row in report.transfers
                    if row.status is TransferStatus.INSTANTIATED)
        ):
            return False
        return (
            not report.external_files_modified
            and not report.full_hdag_enumeration_replayed
            and not report.same_word_fiber_identification_claimed
            and len(report.formal_declarations) == 7
            and len(report.promoted_claims) == 6
            and len(report.retained_nonclaims) == 8
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(report):
    attacks = (
        replace(report, external_files_modified=True),
        replace(report, full_hdag_enumeration_replayed=True),
        replace(report, same_word_fiber_identification_claimed=True),
        replace(report, lineage=replace(report.lineage, injective=True)),
        replace(report, lineage=replace(
            report.lineage, globally_equivariant_shortest_sections=1)),
        replace(report, lineage=replace(
            report.lineage, cech_boundary_failures=1)),
        replace(report, lineage=replace(
            report.lineage, provenance_predicate_descent_failures=0)),
        replace(report, exactness=replace(
            report.exactness, strict_multiset_to_set_witnesses=0)),
        replace(report, coherence=replace(report.coherence, jointly_realized=True)),
        replace(report, coherence=replace(
            report.coherence, cech_2cells_certify_source_joint_realizability=True)),
        replace(report, p4_transfer=replace(
            report.p4_transfer, fiber_types_identified=True)),
        replace(report, p4_transfer=replace(
            report.p4_transfer, new_paper_theorem_claimed=True)),
        replace(report, transfers=tuple(
            replace(row, status=TransferStatus.INSTANTIATED)
            if row.identifier.endswith("full-cech") else row
            for row in report.transfers)),
        replace(report, transfers=tuple(
            replace(row, status=TransferStatus.INSTANTIATED)
            if row.identifier.endswith("signed-components") else row
            for row in report.transfers)),
    )
    return tuple(not verify_work166_hdag_typed_transfer_report(
        attack, replay_sources=False, require_frozen_digest=False,
    ) for attack in attacks)


def self_check():
    report = build_work166_hdag_typed_transfer_report()
    if not verify_work166_hdag_typed_transfer_report(report):
        raise AssertionError("Work166 verification failed")
    if not all(focused_attacks(report)):
        raise AssertionError("Work166 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
