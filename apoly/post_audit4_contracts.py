"""Versioned minimal-generator campaign contract (Work 99).

Audit 4 ended with the exact presentation ``M_total/Work85/v1`` and a
certified pair ``K0, G(())`` which that presentation cannot connect.  This
module does not modify, reinterpret, or strengthen that result.  It opens a
new namespace and freezes one finite successor search problem.

The search objects are the eleven binary labellings of the fixed oriented
tetrahedral sphere having at most two ``1`` vertices.  Each has semantic
value zero.  The sixteen Hamming-adjacent pairs are reversible *ground*
horizontal-generator candidates.  A candidate presentation is any subset of
those sixteen generators, giving exactly ``2**16`` presentations.  The order
is generator cardinality followed by the lexicographic tuple of generator
identifiers.

Work 99 freezes only this universe and the downstream proof obligations.
Semantic preservation, certified-carrier soundness, connectivity, and
minimality are deliberately not accepted here; Works 100 and 101 must
recompute them independently before Work 102 may select a new presentation.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import itertools
import json
from pathlib import Path
from typing import Iterator

from . import arithmetic_macroball as am
from . import boundary_fibration as bf
from . import geometric_normalization as gn


__all__ = [
    "AUDIT4_COMMIT",
    "AUDIT4_PRESENTATION",
    "SUCCESSOR_PRESENTATION_FAMILY",
    "K0_BITS",
    "G_EMPTY_BITS",
    "TETRA_FACES",
    "FreezeMode",
    "FrozenArtifact",
    "FrozenAudit4Baseline",
    "BinaryTetraState",
    "GroundHorizontalGenerator",
    "CandidatePresentation",
    "CandidateUniverse",
    "CampaignStage",
    "PostAudit4CampaignContract",
    "tetra_macroball",
    "candidate_from_mask",
    "iter_presentations_by_mask",
    "iter_presentations_by_combinations",
    "build_frozen_audit4_baseline",
    "build_candidate_universe",
    "build_post_audit4_contract",
]


AUDIT4_COMMIT = "e573d89"
AUDIT4_PRESENTATION = "M_total/Work85/v1"
SUCCESSOR_PRESENTATION_FAMILY = "M_total/post-audit4/tetra-zero/v2"
K0_BITS = (0, 0, 0, 0)
G_EMPTY_BITS = (0, 0, 1, 1)
TETRA_FACES = (
    (1, 2, 3),
    (0, 3, 2),
    (0, 1, 3),
    (0, 2, 1),
)

_FROZEN_WORK84_CANDIDATE_DIGEST = (
    "3d303ba9ac4120c63d3aed3f9f33902147dbda2c834a55d0c96ac872e965f481"
)
_FROZEN_WORK85_HORIZONTAL_DIGEST = (
    "321c8f59cce8f0b7821d79a3f61868e813235aea83efc069c7d9b4bcc7d95b5d"
)
_FROZEN_WORK85_TOTAL_DIGEST = (
    "9c038e4f46702668735c22832a17e3d56844d2ab2ae570e46077dc1cd105eac8"
)
_K0_MACROBALL_DIGEST = (
    "09b4d3e2e656f0fff5f67efd24fa3ee0a7fcbc3942d073ffb8ad59abaaada51c"
)
_G_EMPTY_MACROBALL_DIGEST = (
    "178ae594e0ef0695f8cf53f88011bb71c17ded03ba963845c342743826d85632"
)
_COMMON_CARRIER_DIGEST = (
    "f5116c7b9d7279c9521431fb91999521c15dd4178af7275e0671c8cfc803ab70"
)


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _file_sha256(path: Path, limit: int | None = None) -> str:
    data = path.read_bytes()
    if limit is not None:
        data = data[:limit]
    return hashlib.sha256(data).hexdigest()


def _bits_token(bits: tuple[int, ...]) -> str:
    return "".join(str(bit) for bit in bits)


def _valid_bits(bits: object) -> bool:
    return (
        type(bits) is tuple
        and len(bits) == 4
        and all(type(bit) is int and bit in (0, 1) for bit in bits)
    )


def _state_identifier(bits: tuple[int, ...]) -> str:
    return f"T0/v1/{_bits_token(bits)}"


def _generator_identifier(lower: tuple[int, ...], upper: tuple[int, ...]) -> str:
    return f"H0/v1/{_bits_token(lower)}--{_bits_token(upper)}"


class FreezeMode(str, Enum):
    EXACT = "exact"
    PREFIX = "prefix"


@dataclass(frozen=True, order=True)
class FrozenArtifact:
    path: str
    byte_count: int
    sha256: str
    mode: FreezeMode

    def __post_init__(self) -> None:
        if type(self.path) is not str or not self.path or self.path.startswith("/"):
            raise ValueError("a frozen artifact uses one nonempty repository-relative path")
        if type(self.byte_count) is not int or self.byte_count <= 0:
            raise ValueError("a frozen artifact needs one positive byte count")
        if (
            type(self.sha256) is not str
            or len(self.sha256) != 64
            or any(character not in "0123456789abcdef" for character in self.sha256)
        ):
            raise ValueError("a frozen artifact needs one lowercase SHA-256 digest")
        if type(self.mode) is not FreezeMode:
            raise TypeError("a frozen artifact mode must be typed")

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return self.path, self.byte_count, self.sha256, self.mode.value

    def verifies(self, repository: Path) -> bool:
        path = repository / self.path
        if not path.is_file():
            return False
        size = path.stat().st_size
        if self.mode is FreezeMode.EXACT:
            return size == self.byte_count and _file_sha256(path) == self.sha256
        return size >= self.byte_count and _file_sha256(path, self.byte_count) == self.sha256


_FROZEN_ARTIFACT_ROWS = (
    # Production inputs to the Work-84--88 branch remain exact files.
    ("apoly/geometric_polygraph.py", 174152, "b6c0078949cd61b503c662874822cccb10e9de3749922e88910453d98a4c91d2", FreezeMode.EXACT),
    ("apoly/kernel_gadgets.py", 52095, "43e19591dd7bb1b8c01453fbeacac5044ee76245be1e0b3db592acb361f94614", FreezeMode.EXACT),
    ("apoly/geometric_normalization.py", 61094, "8e63d9cd1459ef9ceadb9905d14581a88c6b6e96d29d37df71f5ef1c447f1fb9", FreezeMode.EXACT),
    ("apoly/kernel_falsifier.py", 249182, "fb4398b21cdf67d4828e2b97754c5ee24df7e1774b701994be378e5a77b174c9", FreezeMode.EXACT),
    ("apoly/geometric_kernel_classification.py", 38929, "194ae2a258ca1c1eee2367fd4a28b00dd07f2eb53b1606982a44f75974d2b110", FreezeMode.EXACT),
    # Reviewed Work logs are immutable rather than extensible histories.
    ("work-84.md", 13401, "351963aafa02fce7ed74ec61e0ba52be5e63dfa5199640eab4071ac47c25d031", FreezeMode.EXACT),
    ("work-85.md", 16592, "ce6f1bead733da35b82b9dae1cb1fd3f9eda5b9c7df04b3a002c58a8fb7c747d", FreezeMode.EXACT),
    ("work-86.md", 18283, "22e6e5954538dff10fa4b52cb0f22b4400b93b49552a71a14f38e9cb62e0e57b", FreezeMode.EXACT),
    ("work-87.md", 16108, "087e440573d2e076f397f1eb53f4b97eb575b48103b08a4472739e8ed489ef96", FreezeMode.EXACT),
    ("work-88.md", 14891, "39507d4c028d669eee6f4661ea4b066e4754f8d346e5c0549819596208c9d784", FreezeMode.EXACT),
    ("work-98.md", 26432, "fd305eaa6e644141026bb8970f89e15f4321829c609ff370d5a217e4ce717589", FreezeMode.EXACT),
    ("audit-4.md", 90181, "b851826b80380658d2fbffed14778ffc40223e4a802b5d644791c8a4bed5fbae", FreezeMode.EXACT),
    ("audit-4-coverage.md", 75530, "7c4a2eb08b71646c1df57eaa2ecd45c44ef5082be1e9e560d60cf0f11168d4f3", FreezeMode.EXACT),
    # These are ancestry surfaces.  A successor may only append conceptually;
    # this campaign actually uses theory-2/ledger-2 so their prefixes stay put.
    ("theory-1.md", 148271, "87573fa697987250ffe7065641a933a3baaee4960264a1dd927f3c77539fc612", FreezeMode.PREFIX),
    ("theorem-ledger.json", 146919, "638d490697866d4b9a49cfe3197d8110764b9233c71728183a5a0a2bf0a47a2f", FreezeMode.PREFIX),
)


@dataclass(frozen=True)
class FrozenAudit4Baseline:
    commit: str
    accepted_presentation: str
    work84_candidate_digest: str
    work85_horizontal_digest: str
    work85_total_digest: str
    k0_macroball_digest: str
    g_empty_macroball_digest: str
    common_carrier_digest: str
    k0_constant_incidence_profile: tuple[int, int, int]
    g_empty_constant_incidence_profile: tuple[int, int, int]
    artifacts: tuple[FrozenArtifact, ...]
    baseline_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.commit,
            self.accepted_presentation,
            self.work84_candidate_digest,
            self.work85_horizontal_digest,
            self.work85_total_digest,
            self.k0_macroball_digest,
            self.g_empty_macroball_digest,
            self.common_carrier_digest,
            self.k0_constant_incidence_profile,
            self.g_empty_constant_incidence_profile,
            tuple(row.canonical_payload for row in self.artifacts),
        )

    def verifies(self) -> bool:
        repository = Path(__file__).resolve().parents[1]
        try:
            k0 = gn.all_zero_tetra_macroball()
            g_empty = am.G(())
            k0_carrier = bf.canonical_fibre_carrier(k0)
            g_empty_carrier = bf.canonical_fibre_carrier(g_empty)
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return (
            self.commit == AUDIT4_COMMIT
            and self.accepted_presentation == AUDIT4_PRESENTATION
            and self.work84_candidate_digest == _FROZEN_WORK84_CANDIDATE_DIGEST
            and self.work85_horizontal_digest == _FROZEN_WORK85_HORIZONTAL_DIGEST
            and self.work85_total_digest == _FROZEN_WORK85_TOTAL_DIGEST
            and self.k0_macroball_digest == k0.canonical_digest() == _K0_MACROBALL_DIGEST
            and self.g_empty_macroball_digest == g_empty.canonical_digest() == _G_EMPTY_MACROBALL_DIGEST
            and k0_carrier.verifies()
            and g_empty_carrier.verifies()
            and k0_carrier.carrier == g_empty_carrier.carrier
            and self.common_carrier_digest
            == k0_carrier.carrier.digest
            == g_empty_carrier.carrier.digest
            == _COMMON_CARRIER_DIGEST
            and self.k0_constant_incidence_profile
            == gn.semantic_boundary_invariant(k0).constant_incidence_profile
            == (12, 0, 0)
            and self.g_empty_constant_incidence_profile
            == gn.semantic_boundary_invariant(g_empty).constant_incidence_profile
            == (6, 6, 0)
            and self.artifacts
            == tuple(FrozenArtifact(*row) for row in _FROZEN_ARTIFACT_ROWS)
            and tuple(sorted(row.path for row in self.artifacts))
            == tuple(sorted({row.path for row in self.artifacts}))
            and all(row.verifies(repository) for row in self.artifacts)
            and self.baseline_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_frozen_audit4_baseline() -> FrozenAudit4Baseline:
    artifacts = tuple(FrozenArtifact(*row) for row in _FROZEN_ARTIFACT_ROWS)
    payload = (
        AUDIT4_COMMIT,
        AUDIT4_PRESENTATION,
        _FROZEN_WORK84_CANDIDATE_DIGEST,
        _FROZEN_WORK85_HORIZONTAL_DIGEST,
        _FROZEN_WORK85_TOTAL_DIGEST,
        _K0_MACROBALL_DIGEST,
        _G_EMPTY_MACROBALL_DIGEST,
        _COMMON_CARRIER_DIGEST,
        (12, 0, 0),
        (6, 6, 0),
        tuple(row.canonical_payload for row in artifacts),
    )
    result = FrozenAudit4Baseline(
        AUDIT4_COMMIT,
        AUDIT4_PRESENTATION,
        _FROZEN_WORK84_CANDIDATE_DIGEST,
        _FROZEN_WORK85_HORIZONTAL_DIGEST,
        _FROZEN_WORK85_TOTAL_DIGEST,
        _K0_MACROBALL_DIGEST,
        _G_EMPTY_MACROBALL_DIGEST,
        _COMMON_CARRIER_DIGEST,
        (12, 0, 0),
        (6, 6, 0),
        artifacts,
        _sha256(payload),
    )
    if not result.verifies():
        raise AssertionError("the frozen Audit-4 baseline failed exact replay")
    return result


def tetra_macroball(bits: tuple[int, int, int, int]) -> am.Macroball:
    """Build one fixed oriented tetrahedral binary-labelled macroball."""

    if not _valid_bits(bits) or sum(bits) > 2:
        raise ValueError("the Work-99 tetra universe has four bits and Hamming weight at most two")
    if bits == K0_BITS:
        name = "all-zero-tetrahedron"
        origin = am.ConeOrigin.DIRECT
    elif bits == G_EMPTY_BITS:
        name = "canonical-connected-zero"
        origin = am.ConeOrigin.OCCURRENCE_SECTION
    else:
        name = f"post-audit4-tetra-{_bits_token(bits)}"
        origin = am.ConeOrigin.DIRECT
    sphere = am.SemanticSphere(
        tuple(
            am.SemanticVertex(
                identifier,
                am.AtomicLabel.one() if bit else am.AtomicLabel.zero(),
            )
            for identifier, bit in enumerate(bits)
        ),
        tuple(
            am.SemanticFace(identifier, cycle)
            for identifier, cycle in enumerate(TETRA_FACES)
        ),
        name,
    )
    result = am.canonical_macroball(sphere, origin)
    if bits == K0_BITS and result != gn.all_zero_tetra_macroball():
        raise AssertionError("the Work-99 K0 state drifted from Work 86")
    if bits == G_EMPTY_BITS and result != am.G(()):
        raise AssertionError("the Work-99 target drifted from G(empty)")
    return result


@dataclass(frozen=True, order=True)
class BinaryTetraState:
    identifier: str
    bits: tuple[int, int, int, int]
    hamming_weight: int
    macroball_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return self.identifier, self.bits, self.hamming_weight, self.macroball_digest

    def verifies(self) -> bool:
        if not _valid_bits(self.bits) or sum(self.bits) > 2:
            return False
        try:
            macroball = tetra_macroball(self.bits)
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return (
            self.identifier == _state_identifier(self.bits)
            and self.hamming_weight == sum(self.bits)
            and self.macroball_digest == macroball.canonical_digest()
        )


def _build_state(bits: tuple[int, int, int, int]) -> BinaryTetraState:
    macroball = tetra_macroball(bits)
    result = BinaryTetraState(
        _state_identifier(bits), bits, sum(bits), macroball.canonical_digest()
    )
    if not result.verifies():
        raise AssertionError("a Work-99 binary tetra state failed replay")
    return result


@dataclass(frozen=True, order=True)
class GroundHorizontalGenerator:
    identifier: str
    lower_state_identifier: str
    upper_state_identifier: str
    lower_bits: tuple[int, int, int, int]
    upper_bits: tuple[int, int, int, int]
    changed_vertex: int
    changed_semantic_vertices: int
    inspected_semantic_vertices: int
    inspected_macrofaces: int
    changed_face_incidences: int
    inverse_closed: bool
    locality_contract: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.identifier,
            self.lower_state_identifier,
            self.upper_state_identifier,
            self.lower_bits,
            self.upper_bits,
            self.changed_vertex,
            self.changed_semantic_vertices,
            self.inspected_semantic_vertices,
            self.inspected_macrofaces,
            self.changed_face_incidences,
            self.inverse_closed,
            self.locality_contract,
        )

    def verifies(self) -> bool:
        if not _valid_bits(self.lower_bits) or not _valid_bits(self.upper_bits):
            return False
        changed = tuple(
            index
            for index, (left, right) in enumerate(zip(self.lower_bits, self.upper_bits))
            if left != right
        )
        return (
            len(changed) == 1
            and changed == (self.changed_vertex,)
            and self.lower_bits[self.changed_vertex] == 0
            and self.upper_bits[self.changed_vertex] == 1
            and sum(self.lower_bits) < sum(self.upper_bits) <= 2
            and self.identifier == _generator_identifier(self.lower_bits, self.upper_bits)
            and self.lower_state_identifier == _state_identifier(self.lower_bits)
            and self.upper_state_identifier == _state_identifier(self.upper_bits)
            and self.changed_semantic_vertices == 1
            and self.inspected_semantic_vertices == 4
            and self.inspected_macrofaces == 4
            and self.changed_face_incidences == 3
            and self.inverse_closed is True
            and self.locality_contract
            == "one fixed closed oriented tetrahedral sphere; relabel one vertex 0<->1 while both endpoint weights are at most two"
        )


def _build_generator(
    lower: tuple[int, int, int, int],
    upper: tuple[int, int, int, int],
) -> GroundHorizontalGenerator:
    changed = tuple(index for index in range(4) if lower[index] != upper[index])
    if len(changed) != 1:
        raise ValueError("a ground generator joins exactly one Hamming edge")
    result = GroundHorizontalGenerator(
        _generator_identifier(lower, upper),
        _state_identifier(lower),
        _state_identifier(upper),
        lower,
        upper,
        changed[0],
        1,
        4,
        4,
        3,
        True,
        "one fixed closed oriented tetrahedral sphere; relabel one vertex 0<->1 while both endpoint weights are at most two",
    )
    if not result.verifies():
        raise AssertionError("a Work-99 ground generator failed replay")
    return result


def _states_by_cartesian_product() -> tuple[tuple[int, int, int, int], ...]:
    return tuple(
        bits
        for bits in itertools.product((0, 1), repeat=4)
        if sum(bits) <= 2
    )


def _edges_by_unordered_pairs(
    states: tuple[tuple[int, int, int, int], ...],
) -> tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]:
    return tuple(
        (left, right)
        for left, right in itertools.combinations(states, 2)
        if sum(a != b for a, b in zip(left, right)) == 1
        and sum(left) < sum(right)
    )


def _edges_by_zero_toggles() -> tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]:
    rows = []
    for lower in _states_by_cartesian_product():
        if sum(lower) >= 2:
            continue
        for vertex, bit in enumerate(lower):
            if bit == 0:
                upper = lower[:vertex] + (1,) + lower[vertex + 1:]
                rows.append((lower, upper))
    return tuple(sorted(rows))


@dataclass(frozen=True)
class CandidatePresentation:
    mask: int
    generator_identifiers: tuple[str, ...]
    generator_count: int
    rank_key: tuple[int, tuple[str, ...]]
    universe_digest: str

    @property
    def identifier(self) -> str:
        return f"{SUCCESSOR_PRESENTATION_FAMILY}/candidate-{self.mask:04x}"

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.identifier,
            self.mask,
            self.generator_identifiers,
            self.generator_count,
            self.rank_key,
            self.universe_digest,
        )

    def verifies(self, universe: "CandidateUniverse") -> bool:
        if type(universe) is not CandidateUniverse or not universe.verifies():
            return False
        if type(self.mask) is not int or not 0 <= self.mask < universe.presentation_count:
            return False
        expected = tuple(
            row.identifier
            for index, row in enumerate(universe.generators)
            if self.mask & (1 << index)
        )
        return (
            self.generator_identifiers == expected
            and self.generator_count == self.mask.bit_count() == len(expected)
            and self.rank_key == (len(expected), expected)
            and self.universe_digest == universe.universe_digest
        )


@dataclass(frozen=True)
class CandidateUniverse:
    identifier: str
    baseline_digest: str
    states: tuple[BinaryTetraState, ...]
    generators: tuple[GroundHorizontalGenerator, ...]
    source_state_identifier: str
    target_state_identifier: str
    presentation_count: int
    minimality_order: tuple[str, str]
    downstream_obligations: tuple[str, ...]
    nonclaims: tuple[str, ...]
    universe_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.identifier,
            self.baseline_digest,
            tuple(row.canonical_payload for row in self.states),
            tuple(row.canonical_payload for row in self.generators),
            self.source_state_identifier,
            self.target_state_identifier,
            self.presentation_count,
            self.minimality_order,
            self.downstream_obligations,
            self.nonclaims,
        )

    def verifies(self) -> bool:
        expected_bits = _states_by_cartesian_product()
        pair_edges = _edges_by_unordered_pairs(expected_bits)
        toggle_edges = _edges_by_zero_toggles()
        expected_states = tuple(_build_state(bits) for bits in expected_bits)
        expected_generators = tuple(
            sorted(_build_generator(lower, upper) for lower, upper in pair_edges)
        )
        return (
            self.identifier == "post-audit4/tetra-zero-candidate-universe/v1"
            and self.baseline_digest == build_frozen_audit4_baseline().baseline_digest
            and pair_edges == toggle_edges
            and len(expected_bits) == 11
            and len(pair_edges) == 16
            and self.states == expected_states
            and self.generators == expected_generators
            and len({row.identifier for row in self.states}) == 11
            and len({row.identifier for row in self.generators}) == 16
            and all(row.verifies() for row in self.states)
            and all(row.verifies() for row in self.generators)
            and self.source_state_identifier == _state_identifier(K0_BITS)
            and self.target_state_identifier == _state_identifier(G_EMPTY_BITS)
            and self.states[0].bits == K0_BITS
            and next(row for row in self.states if row.bits == G_EMPTY_BITS).macroball_digest
            == _G_EMPTY_MACROBALL_DIGEST
            and self.presentation_count == 1 << len(self.generators) == 65536
            and self.minimality_order
            == ("generator-cardinality", "lexicographic-generator-identifiers")
            and self.downstream_obligations == (
                "Work100 independently decides exact Phi preservation for all sixteen generators",
                "Work100 independently decides certified-carrier soundness for all sixteen generators",
                "Work101 exhaustively decides K0-to-G(empty) connectivity for all 65536 candidate presentations",
                "Work101 proves the complete minimum rank and all co-minimal successes before selecting one canonical candidate",
            )
            and self.nonclaims == (
                "Work99 accepts no generator as semantically or geometrically sound",
                "the finite ground tetrahedral universe does not quantify over all finite local schema presentations",
                "repairing K0-to-G(empty) would not by itself prove universal normalization or kernel completeness",
                "no Audit-4 verdict or frozen presentation is mutated by this successor contract",
            )
            and self.universe_digest == _sha256(self.canonical_payload)
        )


def candidate_from_mask(
    mask: int,
    universe: CandidateUniverse | None = None,
) -> CandidatePresentation:
    if universe is None:
        universe = build_candidate_universe()
    # Full universe replay is intentionally performed at its builder and at
    # campaign gates, not once per item in a 65,536-row streaming census.
    if (
        type(universe) is not CandidateUniverse
        or universe.identifier != "post-audit4/tetra-zero-candidate-universe/v1"
        or type(universe.universe_digest) is not str
        or len(universe.universe_digest) != 64
        or len(universe.generators) != 16
        or universe.presentation_count != 65536
    ):
        raise TypeError("candidate construction needs the exact Work-99 universe")
    if type(mask) is not int or not 0 <= mask < universe.presentation_count:
        raise ValueError("a candidate mask must lie in the exact sixteen-bit range")
    identifiers = tuple(
        row.identifier
        for index, row in enumerate(universe.generators)
        if mask & (1 << index)
    )
    result = CandidatePresentation(
        mask,
        identifiers,
        len(identifiers),
        (len(identifiers), identifiers),
        universe.universe_digest,
    )
    # Avoid recursive universe verification through CandidatePresentation.verifies.
    if result.generator_count != mask.bit_count():
        raise AssertionError("candidate bit count failed exact replay")
    return result


def iter_presentations_by_mask(
    universe: CandidateUniverse | None = None,
) -> Iterator[CandidatePresentation]:
    """Independent enumerator A: sort all sixteen-bit masks by the rank key."""

    if universe is None:
        universe = build_candidate_universe()
    masks = range(universe.presentation_count)
    for mask in sorted(
        masks,
        key=lambda value: (
            value.bit_count(),
            tuple(
                row.identifier
                for index, row in enumerate(universe.generators)
                if value & (1 << index)
            ),
        ),
    ):
        yield candidate_from_mask(mask, universe)


def iter_presentations_by_combinations(
    universe: CandidateUniverse | None = None,
) -> Iterator[CandidatePresentation]:
    """Independent enumerator B: generate lexicographic combinations by size."""

    if universe is None:
        universe = build_candidate_universe()
    indices = tuple(range(len(universe.generators)))
    for size in range(len(indices) + 1):
        for selected in itertools.combinations(indices, size):
            mask = sum(1 << index for index in selected)
            yield candidate_from_mask(mask, universe)


@lru_cache(maxsize=1)
def build_candidate_universe() -> CandidateUniverse:
    baseline = build_frozen_audit4_baseline()
    bits = _states_by_cartesian_product()
    states = tuple(_build_state(row) for row in bits)
    pair_edges = _edges_by_unordered_pairs(bits)
    if pair_edges != _edges_by_zero_toggles():
        raise AssertionError("the independent Work-99 edge enumerators disagree")
    generators = tuple(sorted(
        _build_generator(lower, upper) for lower, upper in pair_edges
    ))
    obligations = (
        "Work100 independently decides exact Phi preservation for all sixteen generators",
        "Work100 independently decides certified-carrier soundness for all sixteen generators",
        "Work101 exhaustively decides K0-to-G(empty) connectivity for all 65536 candidate presentations",
        "Work101 proves the complete minimum rank and all co-minimal successes before selecting one canonical candidate",
    )
    nonclaims = (
        "Work99 accepts no generator as semantically or geometrically sound",
        "the finite ground tetrahedral universe does not quantify over all finite local schema presentations",
        "repairing K0-to-G(empty) would not by itself prove universal normalization or kernel completeness",
        "no Audit-4 verdict or frozen presentation is mutated by this successor contract",
    )
    provisional = CandidateUniverse(
        "post-audit4/tetra-zero-candidate-universe/v1",
        baseline.baseline_digest,
        states,
        generators,
        _state_identifier(K0_BITS),
        _state_identifier(G_EMPTY_BITS),
        1 << len(generators),
        ("generator-cardinality", "lexicographic-generator-identifiers"),
        obligations,
        nonclaims,
        "",
    )
    result = CandidateUniverse(
        provisional.identifier,
        provisional.baseline_digest,
        provisional.states,
        provisional.generators,
        provisional.source_state_identifier,
        provisional.target_state_identifier,
        provisional.presentation_count,
        provisional.minimality_order,
        provisional.downstream_obligations,
        provisional.nonclaims,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-99 candidate universe failed exact replay")
    return result


@dataclass(frozen=True, order=True)
class CampaignStage:
    work: int
    experiment: int
    identifier: str
    scope: str
    dependencies: tuple[int, ...]
    artifacts: tuple[str, ...]

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.work,
            self.experiment,
            self.identifier,
            self.scope,
            self.dependencies,
            self.artifacts,
        )

    def verifies(self) -> bool:
        return (
            type(self.work) is int
            and 99 <= self.work <= 108
            and self.experiment == self.work + 15
            and type(self.identifier) is str
            and self.identifier
            and type(self.scope) is str
            and self.scope
            and type(self.dependencies) is tuple
            and all(type(row) is int and 99 <= row < self.work for row in self.dependencies)
            and tuple(sorted(set(self.dependencies))) == self.dependencies
            and type(self.artifacts) is tuple
            and self.artifacts
            and all(type(row) is str and row for row in self.artifacts)
            and len(set(self.artifacts)) == len(self.artifacts)
            and self.artifacts[-1] == f"work-{self.work}.md"
        )


_STAGE_ROWS = (
    (99, 114, "contract", "freeze the version namespace, Audit-4 baseline, finite candidate universe, minimality order, and proof obligations", (), ("apoly/post_audit4_contracts.py", "audit-5.md", "audit-5-coverage.md", "experiments/exp114_post_audit4_contracts.py", "work-99.md")),
    (100, 115, "atomic-validation", "independently classify all generators for exact Phi preservation and certified-carrier soundness", (99,), ("apoly/tetra_generator_validation.py", "experiments/exp115_tetra_generator_validation.py", "work-100.md")),
    (101, 116, "minimal-search", "exhaustively classify all candidate presentations and prove the complete co-minimal frontier", (100,), ("apoly/minimal_generator_search.py", "experiments/exp116_minimal_generator_search.py", "work-101.md")),
    (102, 117, "versioned-presentation", "select the canonical minimum and build the versioned semantic, carrier-lift, and total-presentation objects", (101,), ("apoly/versioned_geometric_presentation.py", "experiments/exp117_versioned_geometric_presentation.py", "work-102.md")),
    (103, 118, "versioned-normalization", "replay occurrence normalization and decide the former K0 normalization obligation under the selected presentation", (102,), ("apoly/versioned_geometric_normalization.py", "experiments/exp118_versioned_geometric_normalization.py", "work-103.md")),
    (104, 119, "versioned-classification", "rebuild the invariant/falsifier/classification branch without reusing the frozen Work-88 verdict", (103,), ("apoly/versioned_kernel_classification.py", "experiments/exp119_versioned_kernel_classification.py", "work-104.md")),
    (105, 120, "versioned-paths", "propagate the selected branch through exact path objects and path bounds", (104,), ("apoly/versioned_kernel_paths.py", "experiments/exp120_versioned_kernel_paths.py", "work-105.md")),
    (106, 121, "versioned-coherence", "recompute double/globular coherence and finite-derivation-type obligations for the selected presentation", (102, 105), ("apoly/versioned_geometric_coherence.py", "experiments/exp121_versioned_geometric_coherence.py", "work-106.md")),
    (107, 122, "versioned-components", "recompute the induced component map and the exact status of the former noninjectivity witness", (104, 105, 106), ("apoly/versioned_geometric_uapoly.py", "experiments/exp122_versioned_geometric_uapoly.py", "work-107.md")),
    (108, 123, "capstone", "integrate versioned theory/ledger/coverage, independent reviews, and deterministic clean-cache replay", (99, 100, 101, 102, 103, 104, 105, 106, 107), ("apoly/post_audit4_capstone.py", "theory-2.md", "theorem-ledger-2.json", "experiments/exp123_post_audit4_capstone.py", "work-108.md")),
)


@dataclass(frozen=True)
class PostAudit4CampaignContract:
    identifier: str
    baseline: FrozenAudit4Baseline
    universe: CandidateUniverse
    frozen_presentation: str
    successor_presentation_family: str
    stages: tuple[CampaignStage, ...]
    lineage_surfaces: tuple[str, ...]
    contract_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.identifier,
            self.baseline.baseline_digest,
            self.universe.universe_digest,
            self.frozen_presentation,
            self.successor_presentation_family,
            tuple(row.canonical_payload for row in self.stages),
            self.lineage_surfaces,
        )

    def verifies(self) -> bool:
        expected_stages = tuple(CampaignStage(*row) for row in _STAGE_ROWS)
        all_artifacts = tuple(path for row in self.stages for path in row.artifacts)
        return (
            self.identifier == "post-audit4-minimal-generator-campaign/v1"
            and self.baseline.verifies()
            and self.universe.verifies()
            and self.universe.baseline_digest == self.baseline.baseline_digest
            and self.frozen_presentation == AUDIT4_PRESENTATION
            and self.successor_presentation_family == SUCCESSOR_PRESENTATION_FAMILY
            and self.stages == expected_stages
            and tuple(row.work for row in self.stages) == tuple(range(99, 109))
            and tuple(row.experiment for row in self.stages) == tuple(range(114, 124))
            and all(row.verifies() for row in self.stages)
            and len(all_artifacts) == len(set(all_artifacts))
            and self.lineage_surfaces == (
                "theory-1.md (frozen ancestry)",
                "theory-2.md (versioned extension)",
                "theorem-ledger.json (frozen ancestry)",
                "theorem-ledger-2.json (versioned extension)",
                "audit-5.md",
                "audit-5-coverage.md",
                "work-99.md through work-108.md",
            )
            and self.contract_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_post_audit4_contract() -> PostAudit4CampaignContract:
    baseline = build_frozen_audit4_baseline()
    universe = build_candidate_universe()
    stages = tuple(CampaignStage(*row) for row in _STAGE_ROWS)
    lineage = (
        "theory-1.md (frozen ancestry)",
        "theory-2.md (versioned extension)",
        "theorem-ledger.json (frozen ancestry)",
        "theorem-ledger-2.json (versioned extension)",
        "audit-5.md",
        "audit-5-coverage.md",
        "work-99.md through work-108.md",
    )
    provisional = PostAudit4CampaignContract(
        "post-audit4-minimal-generator-campaign/v1",
        baseline,
        universe,
        AUDIT4_PRESENTATION,
        SUCCESSOR_PRESENTATION_FAMILY,
        stages,
        lineage,
        "",
    )
    result = PostAudit4CampaignContract(
        provisional.identifier,
        provisional.baseline,
        provisional.universe,
        provisional.frozen_presentation,
        provisional.successor_presentation_family,
        provisional.stages,
        provisional.lineage_surfaces,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-99 campaign contract failed exact replay")
    return result
