"""Defect-graded Pachner edges and the Work-54 collared wallet pilot.

The formal defect update ``w_target = w_source + Phi(source)-Phi(target)``
does not by itself construct geometry.  This module keeps that algebraic
category separate from six new inverse-closed *compound* relative-disk cells
which realize the three Work-54 flips and their reverses.

Each Work-54 hexagon disk is capped by a zero-labelled apex.  Stellar face
subdivisions in fixed cap sectors realize the wallets ``1-b`` and ``1-a``.
The changed macro-disk is the capped sphere minus one arbitrary unchanged
context disk, hence has one complete oriented triangular collar.  The lift is
the literal Work-80 cone sector replacement.  No elementary stellar substep
is claimed Phi-exact, and no generic arbitrary-defect wallet compiler is
constructed here.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
import itertools
import json
from pathlib import Path
from typing import Sequence

import sympy as sp

from . import arithmetic_macroball as am
from . import audit4_contracts as a4
from . import collared_zero_pachner as cz
from .proof_recognition import MacroballSnapshot
from .secondary import flip_graph


__all__ = [
    "DEFECT_WALLET_PRESENTATION_IDENTIFIER",
    "Poly4",
    "WalletProfile",
    "WalletAtom",
    "CorrectionWallet",
    "LiteralWalletContext",
    "DefectGradedCategoryCertificate",
    "DefectGradedPachnerEdge",
    "WalletCellKind",
    "WalletCompoundSchema",
    "AugmentedWalletState",
    "WalletGroundOccurrence",
    "CanonicalWalletConeLift",
    "CertifiedWalletPachnerStep",
    "TerminalWalletDischarge",
    "DefectWalletPath",
    "DefectWalletPresentation",
    "Work110Report",
    "canonical_wallet_context",
    "atom_whiskered_wallet_context",
    "instantiate_wallet_step",
    "instantiate_inverse",
    "compile_work54_wallet_path",
    "build_defect_wallet_presentation",
    "build_defect_category_certificate",
    "build_work110_report",
]


DEFECT_WALLET_PRESENTATION_IDENTIFIER = (
    "M_total/post-audit5/defect-wallet-pilot/v3.1"
)
WORK109_PRESENTATION_DIGEST = (
    "bdeb939ef14bd5889743ab37e9cbe432bc58e71758e6f88142f58de96172a2af"
)
WORK109_REPORT_DIGEST = (
    "bea1da4e7579d3f3d0debb8484ac132d065085cd0cf1ed9f3a8e718f454939be"
)
WORK54_DOCUMENT_SHA256 = (
    "16a0c933feb4b78296fa2a1eeb10941d452c039cf0231b784393ab488346d0b1"
)

_A = am.AtomicLabel.atom(0).polynomial()
_B = am.AtomicLabel.atom(1).polynomial()
_COMMON = sp.expand(1 + _A + _B + _A * _B)
_BASE_LABELS = (
    am.AtomicLabel.one(),
    am.AtomicLabel.atom(0),
    am.AtomicLabel.atom(1),
    am.AtomicLabel.one(),
    am.AtomicLabel.one(),
    am.AtomicLabel.one(),
)
_CAP_APEX = 10
_ANCHOR_FACE = 105
_ANCHOR_BOUNDARY = (0, 5, _CAP_APEX)
_SELECTED_BOUNDARY = (0, _CAP_APEX, 5)
_BASE_ROUTE = (0, 1, 3, 9)
_TRIANGLE_IDS = {
    triangle: index
    for index, triangle in enumerate(itertools.combinations(range(6), 3))
}
_SELECTED_FACE_IDENTIFIERS = frozenset(
    (*_TRIANGLE_IDS.values(), *range(100, 105), *range(200, 210))
)


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _srepr(value: sp.Expr) -> str:
    return sp.srepr(sp.expand(value))


def _edge_support(left: int, right: int) -> tuple[int, int]:
    return tuple(sorted((left, right)))


def _connected(nodes: set[int], adjacency: dict[int, set[int]]) -> bool:
    if not nodes:
        return False
    seen = {min(nodes)}
    queue = deque(seen)
    while queue:
        node = queue.popleft()
        for neighbor in adjacency.get(node, set()):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    return seen == nodes


def _disk_counts_and_boundary(
    faces: Sequence[am.SemanticFace],
) -> tuple[tuple[int, int, int], tuple[int, ...]]:
    if not faces or any(type(face) is not am.SemanticFace for face in faces):
        raise TypeError("a wallet context needs explicit semantic faces")
    if len({face.identifier for face in faces}) != len(faces):
        raise ValueError("a wallet context repeats a face identifier")
    edges: Counter[tuple[int, int]] = Counter(
        _edge_support(left, right)
        for face in faces for left, right in face.directed_edges
    )
    if any(count not in (1, 2) for count in edges.values()):
        raise ValueError("a wallet context is not a triangular pseudomanifold")
    vertices = {vertex for face in faces for vertex in face.cycle}
    if len(vertices) - len(edges) + len(faces) != 1:
        raise ValueError("a wallet context does not have disk Euler value")
    adjacency: dict[int, set[int]] = defaultdict(set)
    edge_faces: dict[tuple[int, int], list[int]] = defaultdict(list)
    for face in faces:
        for edge in face.undirected_edges:
            edge_faces[tuple(sorted(edge))].append(face.identifier)
    for rows in edge_faces.values():
        if len(rows) == 2:
            left, right = rows
            adjacency[left].add(right)
            adjacency[right].add(left)
    if not _connected({face.identifier for face in faces}, adjacency):
        raise ValueError("a wallet context is not face-connected")
    return (len(vertices), len(edges), len(faces)), cz._oriented_semantic_boundary(faces)


@dataclass(frozen=True, order=True)
class Poly4:
    """An exact element of ``ZZ[1,a,b,ab]`` for the Work-54 pilot."""

    constant: int
    a: int
    b: int
    ab: int

    def __post_init__(self) -> None:
        if any(type(value) is not int for value in self.coefficients):
            raise TypeError("Poly4 coefficients are exact integers")

    @property
    def coefficients(self) -> tuple[int, int, int, int]:
        return self.constant, self.a, self.b, self.ab

    @property
    def expression(self) -> sp.Expr:
        return sp.expand(
            self.constant + self.a * _A + self.b * _B + self.ab * _A * _B
        )

    @classmethod
    def from_expression(cls, value: sp.Expr) -> "Poly4":
        polynomial = sp.Poly(sp.expand(value), _A, _B, domain=sp.ZZ)
        if any(sum(monomial) > 2 or any(power > 1 for power in monomial)
               for monomial, _ in polynomial.terms()):
            raise ValueError("the Work-54 ring slice only retains 1,a,b,ab")
        allowed = {(0, 0), (1, 0), (0, 1), (1, 1)}
        if any(monomial not in allowed for monomial, _ in polynomial.terms()):
            raise ValueError("the expression lies outside the Work-54 Poly4 slice")
        return cls(
            int(polynomial.coeff_monomial(1)),
            int(polynomial.coeff_monomial(_A)),
            int(polynomial.coeff_monomial(_B)),
            int(polynomial.coeff_monomial(_A * _B)),
        )

    def __add__(self, other: "Poly4") -> "Poly4":
        if type(other) is not Poly4:
            return NotImplemented
        return Poly4(*(left + right for left, right in zip(
            self.coefficients, other.coefficients
        )))

    def __neg__(self) -> "Poly4":
        return Poly4(*(-value for value in self.coefficients))

    def __sub__(self, other: "Poly4") -> "Poly4":
        if type(other) is not Poly4:
            return NotImplemented
        return self + (-other)


POLY_ZERO = Poly4(0, 0, 0, 0)
POLY_COMMON = Poly4(1, 1, 1, 1)
POLY_ONE_MINUS_B = Poly4(1, 0, -1, 0)
POLY_ONE_MINUS_A = Poly4(1, -1, 0, 0)


class WalletProfile(str, Enum):
    EMPTY = "0"
    ONE_MINUS_B = "1-b"
    ONE_MINUS_A = "1-a"


@dataclass(frozen=True, order=True)
class WalletAtom:
    cap_edge_index: int
    sign: int
    vertex_identifier: int
    contribution: Poly4

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.cap_edge_index,
            self.sign,
            self.vertex_identifier,
            self.contribution.coefficients,
        )

    def verifies(self) -> bool:
        if (
            type(self.cap_edge_index) is not int
            or self.cap_edge_index not in range(5)
            or type(self.sign) is not int
            or self.sign not in (-1, 1)
            or type(self.vertex_identifier) is not int
            or self.vertex_identifier <= _CAP_APEX
        ):
            return False
        left = _BASE_LABELS[self.cap_edge_index].polynomial()
        right = _BASE_LABELS[(self.cap_edge_index + 1) % 6].polynomial()
        return self.contribution == Poly4.from_expression(self.sign * left * right)


_PLUS_ONE = WalletAtom(3, 1, 20, Poly4(1, 0, 0, 0))
_MINUS_B = WalletAtom(2, -1, 21, Poly4(0, 0, -1, 0))
_MINUS_A = WalletAtom(0, -1, 22, Poly4(0, -1, 0, 0))


def _profile_atoms(profile: WalletProfile) -> tuple[WalletAtom, ...]:
    return {
        WalletProfile.EMPTY: (),
        WalletProfile.ONE_MINUS_B: (_MINUS_B, _PLUS_ONE),
        WalletProfile.ONE_MINUS_A: (_MINUS_A, _PLUS_ONE),
    }[profile]


def _profile_polynomial(profile: WalletProfile) -> Poly4:
    return {
        WalletProfile.EMPTY: POLY_ZERO,
        WalletProfile.ONE_MINUS_B: POLY_ONE_MINUS_B,
        WalletProfile.ONE_MINUS_A: POLY_ONE_MINUS_A,
    }[profile]


@dataclass(frozen=True)
class CorrectionWallet:
    profile: WalletProfile
    atoms: tuple[WalletAtom, ...]
    polynomial: Poly4
    canonical_empty: bool
    wallet_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.profile.value,
            tuple(atom.canonical_payload for atom in self.atoms),
            self.polynomial.coefficients,
            self.canonical_empty,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        total = POLY_ZERO
        for atom in self.atoms:
            total = total + atom.contribution
        return (
            type(self.profile) is WalletProfile
            and self.atoms == _profile_atoms(self.profile)
            and all(atom.verifies() for atom in self.atoms)
            and len({atom.cap_edge_index for atom in self.atoms}) == len(self.atoms)
            and len({atom.vertex_identifier for atom in self.atoms}) == len(self.atoms)
            and self.polynomial == _profile_polynomial(self.profile) == total
            and self.canonical_empty is (self.profile is WalletProfile.EMPTY)
            and self.wallet_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=None)
def _build_wallet(profile: WalletProfile) -> CorrectionWallet:
    provisional = CorrectionWallet(
        profile,
        _profile_atoms(profile),
        _profile_polynomial(profile),
        profile is WalletProfile.EMPTY,
        "",
    )
    result = CorrectionWallet(
        provisional.profile,
        provisional.atoms,
        provisional.polynomial,
        provisional.canonical_empty,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("a Work-110 wallet failed replay")
    return result


@dataclass(frozen=True)
class LiteralWalletContext:
    extra_vertices: tuple[tuple[int, am.AtomicLabel], ...]
    faces: tuple[tuple[int, tuple[int, ...]], ...]
    oriented_boundary: tuple[int, int, int]
    disk_counts: tuple[int, int, int]
    value_srepr: str
    context_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            tuple((identifier, label.token()) for identifier, label in self.extra_vertices),
            self.faces,
            self.oriented_boundary,
            self.disk_counts,
            self.value_srepr,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        if (
            len({identifier for identifier, _ in self.extra_vertices})
            != len(self.extra_vertices)
            or any(identifier in {*range(6), _CAP_APEX, 20, 21, 22}
                   for identifier, _ in self.extra_vertices)
            or any(type(label) is not am.AtomicLabel for _, label in self.extra_vertices)
            or any(identifier in _SELECTED_FACE_IDENTIFIERS
                   for identifier, _ in self.faces)
        ):
            return False
        labels = {
            **{index: label for index, label in enumerate(_BASE_LABELS)},
            _CAP_APEX: am.AtomicLabel.zero(),
            **dict(self.extra_vertices),
        }
        try:
            semantic_faces = tuple(am.SemanticFace(identifier, cycle)
                                   for identifier, cycle in self.faces)
            counts, boundary = _disk_counts_and_boundary(semantic_faces)
            value = sum(
                sp.prod(labels[vertex].polynomial() for vertex in face.cycle)
                for face in semantic_faces
            )
            selected = _selected_faces(
                _BASE_ROUTE[0], _build_wallet(WalletProfile.EMPTY)
            )
            am.SemanticSphere(
                tuple(sorted(
                    (am.SemanticVertex(identifier, label)
                     for identifier, label in labels.items()),
                    key=lambda vertex: vertex.identifier,
                )),
                tuple(sorted(
                    (*selected, *semantic_faces),
                    key=lambda face: face.identifier,
                )),
                "work110-context-gluing-certification",
            )
        except (TypeError, ValueError, KeyError):
            return False
        face_vertices = {vertex for face in semantic_faces for vertex in face.cycle}
        return (
            set(_ANCHOR_BOUNDARY) <= face_vertices
            and (face_vertices - set(_ANCHOR_BOUNDARY))
            == {identifier for identifier, _ in self.extra_vertices}
            and self.oriented_boundary == boundary == _ANCHOR_BOUNDARY
            and self.disk_counts == counts
            and self.value_srepr == _srepr(value)
            and self.context_digest == _sha256(self.canonical_payload)
        )


def _build_context(
    extra_vertices: tuple[tuple[int, am.AtomicLabel], ...],
    faces: tuple[tuple[int, tuple[int, ...]], ...],
) -> LiteralWalletContext:
    semantic_faces = tuple(am.SemanticFace(identifier, cycle) for identifier, cycle in faces)
    counts, boundary = _disk_counts_and_boundary(semantic_faces)
    labels = {
        **{index: label for index, label in enumerate(_BASE_LABELS)},
        _CAP_APEX: am.AtomicLabel.zero(),
        **dict(extra_vertices),
    }
    value = sum(
        sp.prod(labels[vertex].polynomial() for vertex in face.cycle)
        for face in semantic_faces
    )
    provisional = LiteralWalletContext(
        extra_vertices,
        tuple((face.identifier, face.cycle) for face in semantic_faces),
        boundary,
        counts,
        _srepr(value),
        "",
    )
    result = LiteralWalletContext(
        provisional.extra_vertices,
        provisional.faces,
        provisional.oriented_boundary,
        provisional.disk_counts,
        provisional.value_srepr,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise ValueError("a Work-110 unchanged context failed certification")
    return result


@lru_cache(maxsize=1)
def canonical_wallet_context() -> LiteralWalletContext:
    return _build_context((), ((_ANCHOR_FACE, _ANCHOR_BOUNDARY),))


@lru_cache(maxsize=1)
def atom_whiskered_wallet_context() -> LiteralWalletContext:
    return _build_context(
        ((99, am.AtomicLabel.atom(2)),),
        (
            (_ANCHOR_FACE, (0, 5, 99)),
            (900, (5, _CAP_APEX, 99)),
            (901, (_CAP_APEX, 0, 99)),
        ),
    )


def _context_expression(context: LiteralWalletContext) -> sp.Expr:
    """Recompute the literal unchanged-context contribution from geometry."""
    labels = {
        **{index: label for index, label in enumerate(_BASE_LABELS)},
        _CAP_APEX: am.AtomicLabel.zero(),
        **dict(context.extra_vertices),
    }
    return sp.expand(sum(
        sp.prod(labels[vertex].polynomial() for vertex in cycle)
        for _, cycle in context.faces
    ))


@dataclass(frozen=True)
class DefectGradedCategoryCertificate:
    """Formal scope of the additive grading, separate from geometric cells."""

    identifier: str
    categorical_scope: str
    grade_convention: str
    proved_laws: tuple[str, ...]
    geometric_registration_scope: str
    lean_theorems: tuple[str, ...]
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.identifier,
            self.categorical_scope,
            self.grade_convention,
            self.proved_laws,
            self.geometric_registration_scope,
            self.lean_theorems,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        return (
            self.identifier == "defect-grading/category-cocycle/v3.1"
            and self.categorical_scope
            == "every category equipped with an object potential in an additive commutative group"
            and self.grade_convention == "D(f)=Phi(source(f))-Phi(target(f))"
            and self.proved_laws == (
                "identity has grade zero",
                "grade is additive under categorical composition",
                "an isomorphism inverse has the negative grade",
                "wallet transport preserves identities and composition",
                "potential plus transported wallet is invariant",
            )
            and self.geometric_registration_scope
            == "six bounded Work-54 compound cells and no other Pachner generators"
            and self.lean_theorems == (
                "categoryDefect_id",
                "categoryDefect_comp",
                "categoryDefect_iso_inverse",
                "transportWallet_id",
                "transportWallet_comp",
                "category_augmentedTotal_preserved",
            )
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_defect_category_certificate() -> DefectGradedCategoryCertificate:
    provisional = DefectGradedCategoryCertificate(
        "defect-grading/category-cocycle/v3.1",
        "every category equipped with an object potential in an additive commutative group",
        "D(f)=Phi(source(f))-Phi(target(f))",
        (
            "identity has grade zero",
            "grade is additive under categorical composition",
            "an isomorphism inverse has the negative grade",
            "wallet transport preserves identities and composition",
            "potential plus transported wallet is invariant",
        ),
        "six bounded Work-54 compound cells and no other Pachner generators",
        (
            "categoryDefect_id",
            "categoryDefect_comp",
            "categoryDefect_iso_inverse",
            "transportWallet_id",
            "transportWallet_comp",
            "category_augmentedTotal_preserved",
        ),
        "",
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-110 defect-category certificate failed replay")
    return result


class WalletCellKind(str, Enum):
    E01_FORWARD = "work54/e01/forward"
    E01_REVERSE = "work54/e01/reverse"
    E13_FORWARD = "work54/e13/forward"
    E13_REVERSE = "work54/e13/reverse"
    E39_FORWARD = "work54/e39/forward"
    E39_REVERSE = "work54/e39/reverse"


_FORWARD_SPECS = {
    WalletCellKind.E01_FORWARD: (0, 1, WalletProfile.EMPTY, WalletProfile.ONE_MINUS_B),
    WalletCellKind.E13_FORWARD: (1, 3, WalletProfile.ONE_MINUS_B, WalletProfile.ONE_MINUS_A),
    WalletCellKind.E39_FORWARD: (3, 9, WalletProfile.ONE_MINUS_A, WalletProfile.EMPTY),
}


def _inverse_kind(kind: WalletCellKind) -> WalletCellKind:
    return {
        WalletCellKind.E01_FORWARD: WalletCellKind.E01_REVERSE,
        WalletCellKind.E01_REVERSE: WalletCellKind.E01_FORWARD,
        WalletCellKind.E13_FORWARD: WalletCellKind.E13_REVERSE,
        WalletCellKind.E13_REVERSE: WalletCellKind.E13_FORWARD,
        WalletCellKind.E39_FORWARD: WalletCellKind.E39_REVERSE,
        WalletCellKind.E39_REVERSE: WalletCellKind.E39_FORWARD,
    }[kind]


def _kind_spec(
    kind: WalletCellKind,
) -> tuple[int, int, WalletProfile, WalletProfile]:
    if kind in _FORWARD_SPECS:
        return _FORWARD_SPECS[kind]
    forward = _inverse_kind(kind)
    source, target, source_wallet, target_wallet = _FORWARD_SPECS[forward]
    return target, source, target_wallet, source_wallet


def _base_triangles(index: int) -> tuple[tuple[int, int, int], ...]:
    triangulations = tuple(tuple(row) for row in flip_graph(6)["triangulations"])
    if type(index) is not int or index not in range(len(triangulations)):
        raise ValueError("a Work-110 base index is outside the hexagon flip graph")
    return triangulations[index]


def _base_value(index: int) -> Poly4:
    value = sum(
        sp.prod(_BASE_LABELS[vertex].polynomial() for vertex in triangle)
        for triangle in _base_triangles(index)
    )
    return Poly4.from_expression(value)


def _base_flip_data(
    source_index: int, target_index: int,
) -> tuple[tuple[tuple[int, int, int], ...], tuple[tuple[int, int, int], ...]]:
    source = set(_base_triangles(source_index))
    target = set(_base_triangles(target_index))
    removed = tuple(sorted(source - target))
    added = tuple(sorted(target - source))
    if len(removed) != len(added) or len(removed) != 2:
        raise ValueError("a Work-110 raw edge must be one hexagon 2--2 flip")
    return removed, added


@dataclass(frozen=True)
class DefectGradedPachnerEdge:
    identifier: str
    inverse_identifier: str
    source_index: int
    target_index: int
    removed_triangles: tuple[tuple[int, int, int], ...]
    added_triangles: tuple[tuple[int, int, int], ...]
    source_potential: Poly4
    target_potential: Poly4
    defect: Poly4
    source_wallet: Poly4
    target_wallet: Poly4
    raw_evidence_kind: a4.MoveClass
    corrected_evidence_kind: a4.MoveClass
    edge_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.identifier,
            self.inverse_identifier,
            self.source_index,
            self.target_index,
            self.removed_triangles,
            self.added_triangles,
            self.source_potential.coefficients,
            self.target_potential.coefficients,
            self.defect.coefficients,
            self.source_wallet.coefficients,
            self.target_wallet.coefficients,
            self.raw_evidence_kind.value,
            self.corrected_evidence_kind.value,
        )

    @lru_cache(maxsize=None)
    def verifies(self, kind: WalletCellKind) -> bool:
        source, target, source_profile, target_profile = _kind_spec(kind)
        removed, added = _base_flip_data(source, target)
        return (
            self.identifier == f"Mdebt/{kind.value}"
            and self.inverse_identifier == f"Mdebt/{_inverse_kind(kind).value}"
            and self.source_index == source
            and self.target_index == target
            and self.removed_triangles == removed
            and self.added_triangles == added
            and self.source_potential == _base_value(source)
            and self.target_potential == _base_value(target)
            and self.defect == self.source_potential - self.target_potential
            and self.source_wallet == _profile_polynomial(source_profile)
            and self.target_wallet == _profile_polynomial(target_profile)
            and self.target_wallet == self.source_wallet + self.defect
            and self.raw_evidence_kind is a4.MoveClass.DEBT
            and self.corrected_evidence_kind is a4.MoveClass.EXACT
            and self.edge_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=None)
def _build_defect_edge(kind: WalletCellKind) -> DefectGradedPachnerEdge:
    source, target, source_profile, target_profile = _kind_spec(kind)
    removed, added = _base_flip_data(source, target)
    source_value, target_value = _base_value(source), _base_value(target)
    provisional = DefectGradedPachnerEdge(
        f"Mdebt/{kind.value}",
        f"Mdebt/{_inverse_kind(kind).value}",
        source,
        target,
        removed,
        added,
        source_value,
        target_value,
        source_value - target_value,
        _profile_polynomial(source_profile),
        _profile_polynomial(target_profile),
        a4.MoveClass.DEBT,
        a4.MoveClass.EXACT,
        "",
    )
    result = DefectGradedPachnerEdge(
        provisional.identifier,
        provisional.inverse_identifier,
        provisional.source_index,
        provisional.target_index,
        provisional.removed_triangles,
        provisional.added_triangles,
        provisional.source_potential,
        provisional.target_potential,
        provisional.defect,
        provisional.source_wallet,
        provisional.target_wallet,
        provisional.raw_evidence_kind,
        provisional.corrected_evidence_kind,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(kind):
        raise AssertionError("a Work-110 defect-graded edge failed replay")
    return result


def _pattern_label(label: am.AtomicLabel) -> a4.LabelTerm:
    constants = {
        am.AtomicLabel.neg_one(): "-1",
        am.AtomicLabel.zero(): "0",
        am.AtomicLabel.one(): "1",
    }
    if label in constants:
        return a4.LabelTerm(a4.LabelTermKind.CONSTANT, constants[label])
    if label.kind is not am.LabelKind.ATOM:
        raise ValueError("a wallet schema encountered an unsupported label")
    token = {0: "a", 1: "b"}.get(label.atom_code, f"x{label.atom_code}")
    return a4.LabelTerm(a4.LabelTermKind.ATOM_VARIABLE, token)


def _edge_node_identifier(edge: tuple[int, int]) -> str:
    left, right = tuple(sorted(edge))
    return f"e{left}x{right}"


def _finite_wallet_pattern(
    faces: Sequence[am.SemanticFace],
    labels: dict[int, am.AtomicLabel],
) -> a4.FinitePatchPattern:
    """Encode one selected wallet disk as a closed Work-79 finite AST."""
    vertices = tuple(sorted({vertex for face in faces for vertex in face.cycle}))
    edges = tuple(sorted({
        _edge_support(left, right)
        for face in faces for left, right in face.directed_edges
    }))
    nodes = tuple(
        a4.PatchNode(
            f"v{vertex}",
            a4.PatchNodeSort.SEMANTIC_VERTEX,
            _pattern_label(labels[vertex]),
        )
        for vertex in vertices
    ) + tuple(
        a4.PatchNode(_edge_node_identifier(edge), a4.PatchNodeSort.EDGE, None)
        for edge in edges
    ) + tuple(
        a4.PatchNode(f"f{face.identifier}", a4.PatchNodeSort.FACE, None)
        for face in sorted(faces, key=lambda item: item.identifier)
    )
    incidences = []
    for left, right in edges:
        edge_node = _edge_node_identifier((left, right))
        incidences.extend((
            a4.PatchIncidence(f"v{left}", edge_node),
            a4.PatchIncidence(f"v{right}", edge_node),
        ))
    for face in faces:
        for edge in sorted(face.undirected_edges, key=lambda value: tuple(sorted(value))):
            incidences.append(a4.PatchIncidence(
                _edge_node_identifier(tuple(edge)), f"f{face.identifier}"
            ))
    return a4.FinitePatchPattern(
        nodes,
        tuple(sorted(incidences, key=lambda row: (row.lower, row.upper))),
        ("v0", "e0x10", "v10", "e5x10", "v5", "e0x5"),
    )


@lru_cache(maxsize=None)
def _wallet_pattern(
    base_index: int, profile: WalletProfile,
) -> a4.FinitePatchPattern:
    wallet = _build_wallet(profile)
    labels = {
        **{index: label for index, label in enumerate(_BASE_LABELS)},
        _CAP_APEX: am.AtomicLabel.zero(),
        **{
            atom.vertex_identifier: _wallet_vertex_label(atom)
            for atom in wallet.atoms
        },
    }
    return _finite_wallet_pattern(_selected_faces(base_index, wallet), labels)


def _selected_pattern_from_semantic(
    sphere: am.SemanticSphere,
    selected_face_ids: tuple[int, ...],
) -> a4.FinitePatchPattern:
    try:
        faces = tuple(sphere.face_map[identifier] for identifier in selected_face_ids)
    except KeyError as exc:
        raise ValueError("a wallet source is missing a selected face") from exc
    return _finite_wallet_pattern(faces, sphere.label_map)


@lru_cache(maxsize=None)
def _wallet_local_schema(kind: WalletCellKind) -> a4.LocalSchema:
    source, target, source_profile, target_profile = _kind_spec(kind)
    family = f"Mh/v3.1/defect-wallet/{kind.value.split('/')[1]}"
    return a4.LocalSchema(
        f"{family}/{kind.value}",
        family,
        a4.GeneratorLevel.SCHEMA,
        _wallet_pattern(source, source_profile),
        _wallet_pattern(target, target_profile),
        a4.BoundPolicy.PER_SCHEMA_UNIFORM_FINITE,
    )


@dataclass(frozen=True)
class WalletCompoundSchema:
    kind: WalletCellKind
    family_identifier: str
    local_schema: a4.LocalSchema
    inverse_identifier: str
    interface_vertices: tuple[int, int, int]
    interface_edges: tuple[tuple[int, int], ...]
    source_selected_face_bound: int
    target_selected_face_bound: int
    source_guard_facts: tuple[str, ...]
    schema_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.kind.value,
            self.family_identifier,
            a4._schema_payload_digest(self.local_schema),
            self.inverse_identifier,
            self.interface_vertices,
            self.interface_edges,
            self.source_selected_face_bound,
            self.target_selected_face_bound,
            self.source_guard_facts,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        source, target, source_profile, target_profile = _kind_spec(self.kind)
        expected_schema = _wallet_local_schema(self.kind)
        source_faces = 9 + 2 * len(_profile_atoms(source_profile))
        target_faces = 9 + 2 * len(_profile_atoms(target_profile))
        before_face_count = sum(
            node.sort is a4.PatchNodeSort.FACE
            for node in self.local_schema.before.nodes
        )
        after_face_count = sum(
            node.sort is a4.PatchNodeSort.FACE
            for node in self.local_schema.after.nodes
        )
        expected_guards = (
            "source is the exact oriented Work-54 base triangulation",
            "source wallet cap sectors equal the declared profile",
            "the three-edge collar is literal and complete",
            "the raw flip diagonal has exactly two incident base triangles",
            "all fresh or deleted wallet vertices are bounded signed units",
            "no requested target, Phi oracle, or unbounded-star metavariable",
        )
        return (
            type(self.kind) is WalletCellKind
            and self.family_identifier
            == f"Mh/v3.1/defect-wallet/{self.kind.value.split('/')[1]}"
            and self.local_schema == expected_schema
            and self.local_schema.family_identifier == self.family_identifier
            and self.local_schema.bound.policy
            is a4.BoundPolicy.PER_SCHEMA_UNIFORM_FINITE
            and self.local_schema.before.interface_nodes
            == self.local_schema.after.interface_nodes
            == ("v0", "e0x10", "v10", "e5x10", "v5", "e0x5")
            and self.inverse_identifier == _inverse_kind(self.kind).value
            and self.interface_vertices == _SELECTED_BOUNDARY
            and self.interface_edges == ((0, _CAP_APEX), (_CAP_APEX, 5), (5, 0))
            and self.source_selected_face_bound == source_faces
            and self.target_selected_face_bound == target_faces
            and before_face_count == source_faces
            and after_face_count == target_faces
            and self.source_guard_facts == expected_guards
            and self.schema_digest == _sha256(self.canonical_payload)
            and source != target
        )


@lru_cache(maxsize=None)
def _build_schema(kind: WalletCellKind) -> WalletCompoundSchema:
    source, target, source_profile, target_profile = _kind_spec(kind)
    provisional = WalletCompoundSchema(
        kind,
        f"Mh/v3.1/defect-wallet/{kind.value.split('/')[1]}",
        _wallet_local_schema(kind),
        _inverse_kind(kind).value,
        _SELECTED_BOUNDARY,
        ((0, _CAP_APEX), (_CAP_APEX, 5), (5, 0)),
        9 + 2 * len(_profile_atoms(source_profile)),
        9 + 2 * len(_profile_atoms(target_profile)),
        (
            "source is the exact oriented Work-54 base triangulation",
            "source wallet cap sectors equal the declared profile",
            "the three-edge collar is literal and complete",
            "the raw flip diagonal has exactly two incident base triangles",
            "all fresh or deleted wallet vertices are bounded signed units",
            "no requested target, Phi oracle, or unbounded-star metavariable",
        ),
        "",
    )
    result = WalletCompoundSchema(
        provisional.kind,
        provisional.family_identifier,
        provisional.local_schema,
        provisional.inverse_identifier,
        provisional.interface_vertices,
        provisional.interface_edges,
        provisional.source_selected_face_bound,
        provisional.target_selected_face_bound,
        provisional.source_guard_facts,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("a Work-110 compound schema failed replay")
    return result


def _wallet_vertex_label(atom: WalletAtom) -> am.AtomicLabel:
    return am.AtomicLabel.one() if atom.sign == 1 else am.AtomicLabel.neg_one()


def _selected_faces(
    base_index: int, wallet: CorrectionWallet,
) -> tuple[am.SemanticFace, ...]:
    faces = [
        am.SemanticFace(_TRIANGLE_IDS[triangle], triangle)
        for triangle in _base_triangles(base_index)
    ]
    atom_by_edge = {atom.cap_edge_index: atom for atom in wallet.atoms}
    for edge_index in range(5):
        cap = am.SemanticFace(
            100 + edge_index,
            ((edge_index + 1) % 6, edge_index, _CAP_APEX),
        )
        atom = atom_by_edge.get(edge_index)
        if atom is None:
            faces.append(cap)
            continue
        left, middle, right = cap.cycle
        vertex = atom.vertex_identifier
        faces.extend((
            am.SemanticFace(100 + edge_index, (left, middle, vertex)),
            am.SemanticFace(200 + 2 * edge_index, (middle, right, vertex)),
            am.SemanticFace(201 + 2 * edge_index, (right, left, vertex)),
        ))
    return tuple(sorted(faces, key=lambda face: face.identifier))


@lru_cache(maxsize=None)
def _construct_augmented_macroball(
    base_index: int,
    profile: WalletProfile,
    context: LiteralWalletContext,
) -> tuple[am.Macroball, tuple[int, ...], tuple[int, ...]]:
    if not context.verifies():
        raise ValueError("a Work-110 occurrence needs a verified literal context")
    wallet = _build_wallet(profile)
    vertices = [
        am.SemanticVertex(index, label)
        for index, label in enumerate(_BASE_LABELS)
    ]
    vertices.append(am.SemanticVertex(_CAP_APEX, am.AtomicLabel.zero()))
    vertices.extend(
        am.SemanticVertex(atom.vertex_identifier, _wallet_vertex_label(atom))
        for atom in wallet.atoms
    )
    vertices.extend(
        am.SemanticVertex(identifier, label)
        for identifier, label in context.extra_vertices
    )
    selected = _selected_faces(base_index, wallet)
    context_faces = tuple(am.SemanticFace(identifier, cycle)
                          for identifier, cycle in context.faces)
    sphere = am.SemanticSphere(
        tuple(sorted(vertices, key=lambda vertex: vertex.identifier)),
        tuple(sorted((*selected, *context_faces), key=lambda face: face.identifier)),
        "work110-defect-wallet-augmented-hexagon",
    )
    macroball = am.canonical_macroball(sphere)
    return (
        macroball,
        tuple(face.identifier for face in selected),
        tuple(face.identifier for face in context_faces),
    )


def _match_wallet_endpoint(
    macroball: am.Macroball,
    kind: WalletCellKind,
    context: LiteralWalletContext,
    *,
    target: bool,
) -> bool:
    """Match one bounded schema endpoint without evaluating ``Phi``."""
    if (
        type(macroball) is not am.Macroball
        or type(kind) is not WalletCellKind
        or type(context) is not LiteralWalletContext
        or type(target) is not bool
        or not context.verifies()
    ):
        return False
    source_index, target_index, source_profile, target_profile = _kind_spec(kind)
    schema = _build_schema(kind)
    base_index = target_index if target else source_index
    profile = target_profile if target else source_profile
    expected_pattern = (
        schema.local_schema.after if target else schema.local_schema.before
    )
    expected_face_bound = (
        schema.target_selected_face_bound
        if target else schema.source_selected_face_bound
    )
    wallet = _build_wallet(profile)
    expected_faces = _selected_faces(base_index, wallet)
    selected_ids = tuple(face.identifier for face in expected_faces)
    sphere = macroball.semantic
    try:
        actual_faces = tuple(sphere.face_map[identifier] for identifier in selected_ids)
        actual_pattern = _selected_pattern_from_semantic(sphere, selected_ids)
        disk = cz._build_disk(sphere, selected_ids)
    except (TypeError, ValueError, KeyError, AssertionError):
        return False
    actual_context = tuple(
        (identifier, sphere.face_map[identifier].cycle)
        for identifier, _ in context.faces
        if identifier in sphere.face_map
    )
    expected_vertex_labels = {
        identifier: label for identifier, label in context.extra_vertices
    }
    return (
        actual_pattern == expected_pattern
        and tuple((face.identifier, face.cycle) for face in actual_faces)
        == tuple((face.identifier, face.cycle) for face in expected_faces)
        and disk.boundary_cycle == _SELECTED_BOUNDARY
        and disk.boundary_edges
        == ((0, _CAP_APEX), (_CAP_APEX, 5), (5, 0))
        and disk.semantic_counts[2] == expected_face_bound
        and actual_context == context.faces
        and all(sphere.label_map.get(identifier) == label
                for identifier, label in expected_vertex_labels.items())
        and set(sphere.face_map) == set(selected_ids) | {
            identifier for identifier, _ in context.faces
        }
        and set(selected_ids).isdisjoint(
            identifier for identifier, _ in context.faces
        )
    )


def _match_wallet_source(
    source: am.Macroball,
    kind: WalletCellKind,
    context: LiteralWalletContext,
) -> bool:
    """Replay applicability from the bounded source patch, without ``Phi``.

    The arbitrary complement is supplied as a literal certificate and checked
    only for exact unchanged whiskering.  The changed part is matched against
    the closed finite AST registered by the schema.  No target construction or
    semantic evaluator is used here.
    """
    return _match_wallet_endpoint(
        source, kind, context, target=False,
    )


def _match_wallet_target(
    target: am.Macroball,
    kind: WalletCellKind,
    context: LiteralWalletContext,
) -> bool:
    """Replay the schema-determined bounded target endpoint without ``Phi``."""
    return _match_wallet_endpoint(
        target, kind, context, target=True,
    )


@dataclass(frozen=True)
class AugmentedWalletState:
    base_index: int
    wallet: CorrectionWallet
    context: LiteralWalletContext
    macroball: MacroballSnapshot
    selected_face_ids: tuple[int, ...]
    unchanged_context_face_ids: tuple[int, ...]
    base_potential: Poly4
    augmented_phi_srepr: str
    state_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.base_index,
            self.wallet.wallet_digest,
            self.context.context_digest,
            self.macroball.digest,
            self.selected_face_ids,
            self.unchanged_context_face_ids,
            self.base_potential.coefficients,
            self.augmented_phi_srepr,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        if not self.wallet.verifies() or not self.context.verifies():
            return False
        try:
            expected, selected, unchanged = _construct_augmented_macroball(
                self.base_index, self.wallet.profile, self.context
            )
            rebuilt = self.macroball.rebuild()
        except (TypeError, ValueError, AssertionError):
            return False
        actual_phi = am.phi_semantic(rebuilt)
        expected_phi = sp.expand(
            self.base_potential.expression
            + self.wallet.polynomial.expression
            + _context_expression(self.context)
        )
        return (
            self.macroball == MacroballSnapshot.from_macroball(expected)
            and self.selected_face_ids == selected
            and self.unchanged_context_face_ids == unchanged
            and set(selected).isdisjoint(unchanged)
            and set(selected) | set(unchanged) == set(rebuilt.semantic.face_map)
            and self.base_potential == _base_value(self.base_index)
            and self.augmented_phi_srepr == _srepr(actual_phi)
            and sp.expand(actual_phi - expected_phi) == 0
            and self.state_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=None)
def _build_state(
    base_index: int,
    profile: WalletProfile,
    context: LiteralWalletContext,
) -> AugmentedWalletState:
    wallet = _build_wallet(profile)
    macroball, selected, unchanged = _construct_augmented_macroball(
        base_index, profile, context
    )
    provisional = AugmentedWalletState(
        base_index,
        wallet,
        context,
        MacroballSnapshot.from_macroball(macroball),
        selected,
        unchanged,
        _base_value(base_index),
        _srepr(am.phi_semantic(macroball)),
        "",
    )
    result = AugmentedWalletState(
        provisional.base_index,
        provisional.wallet,
        provisional.context,
        provisional.macroball,
        provisional.selected_face_ids,
        provisional.unchanged_context_face_ids,
        provisional.base_potential,
        provisional.augmented_phi_srepr,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("a Work-110 augmented state failed replay")
    return result


@dataclass(frozen=True)
class WalletGroundOccurrence:
    kind: WalletCellKind
    schema_digest: str
    defect_edge: DefectGradedPachnerEdge
    source: AugmentedWalletState
    target: AugmentedWalletState
    source_disk: cz.CollaredSemanticDisk
    target_disk: cz.CollaredSemanticDisk
    unchanged_context_literal: bool
    bounded_source_guard_replayed: bool
    uses_requested_target: bool
    uses_phi_oracle: bool
    uses_unbounded_star_metavariable: bool
    exact_inverse_replay: bool
    occurrence_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.kind.value,
            self.schema_digest,
            self.defect_edge.edge_digest,
            self.source.state_digest,
            self.target.state_digest,
            self.source_disk.disk_digest,
            self.target_disk.disk_digest,
            self.unchanged_context_literal,
            self.bounded_source_guard_replayed,
            self.uses_requested_target,
            self.uses_phi_oracle,
            self.uses_unbounded_star_metavariable,
            self.exact_inverse_replay,
        )

    @lru_cache(maxsize=None)
    def _verifies(self, *, check_inverse: bool) -> bool:
        if (
            not self.source.verifies()
            or not self.target.verifies()
            or self.source.context != self.target.context
        ):
            return False
        source = self.source.macroball.rebuild()
        target = self.target.macroball.rebuild()
        source_context = tuple(
            (identifier, source.semantic.face_map[identifier].cycle)
            for identifier in self.source.unchanged_context_face_ids
        )
        target_context = tuple(
            (identifier, target.semantic.face_map[identifier].cycle)
            for identifier in self.target.unchanged_context_face_ids
        )
        return (
            self.schema_digest == _build_schema(self.kind).schema_digest
            and self.defect_edge == _build_defect_edge(self.kind)
            and self.defect_edge.verifies(self.kind)
            and self.source_disk.verifies(source.semantic)
            and self.target_disk.verifies(target.semantic)
            and self.source_disk.selected_face_ids == self.source.selected_face_ids
            and self.target_disk.selected_face_ids == self.target.selected_face_ids
            and self.source_disk.boundary_cycle
            == self.target_disk.boundary_cycle == _SELECTED_BOUNDARY
            and self.source_disk.boundary_edges == self.target_disk.boundary_edges
            and self.source_disk.all_vertices_zero is False
            and self.target_disk.all_vertices_zero is False
            and self.source.unchanged_context_face_ids
            == self.target.unchanged_context_face_ids
            and source_context == target_context
            and self.unchanged_context_literal is True
            and self.bounded_source_guard_replayed
            is _match_wallet_source(source, self.kind, self.source.context)
            is True
            and _match_wallet_target(target, self.kind, self.target.context)
            and self.uses_requested_target is False
            and self.uses_phi_oracle is False
            and self.uses_unbounded_star_metavariable is False
            and self.source.augmented_phi_srepr == self.target.augmented_phi_srepr
            and (not check_inverse or (
                self.exact_inverse_replay is True
                and _inverse_occurrence_replays(self)
            ))
            and self.occurrence_digest == _sha256(self.canonical_payload)
        )

    def verifies(self) -> bool:
        return self._verifies(check_inverse=True)


def _build_occurrence(
    kind: WalletCellKind,
    source_macroball: am.Macroball,
    context: LiteralWalletContext,
    *,
    check_inverse: bool,
) -> WalletGroundOccurrence:
    if not _match_wallet_source(source_macroball, kind, context):
        raise ValueError("the source fails the bounded wallet-schema guard")
    source_index, target_index, source_profile, target_profile = _kind_spec(kind)
    source = _build_state(source_index, source_profile, context)
    target = _build_state(target_index, target_profile, context)
    if MacroballSnapshot.from_macroball(source_macroball) != source.macroball:
        raise ValueError("the source does not match the declared compound-cell guard")
    source_disk = cz._build_disk(
        source_macroball.semantic, source.selected_face_ids
    )
    target_disk = cz._build_disk(
        target.macroball.rebuild().semantic, target.selected_face_ids
    )
    provisional = WalletGroundOccurrence(
        kind,
        _build_schema(kind).schema_digest,
        _build_defect_edge(kind),
        source,
        target,
        source_disk,
        target_disk,
        True,
        True,
        False,
        False,
        False,
        True,
        "",
    )
    result = WalletGroundOccurrence(
        provisional.kind,
        provisional.schema_digest,
        provisional.defect_edge,
        provisional.source,
        provisional.target,
        provisional.source_disk,
        provisional.target_disk,
        provisional.unchanged_context_literal,
        provisional.bounded_source_guard_replayed,
        provisional.uses_requested_target,
        provisional.uses_phi_oracle,
        provisional.uses_unbounded_star_metavariable,
        provisional.exact_inverse_replay,
        _sha256(provisional.canonical_payload),
    )
    if not result._verifies(check_inverse=check_inverse):
        raise AssertionError("a Work-110 wallet occurrence failed replay")
    return result


def _inverse_occurrence_replays(occurrence: WalletGroundOccurrence) -> bool:
    try:
        inverse = _build_occurrence(
            _inverse_kind(occurrence.kind),
            occurrence.target.macroball.rebuild(),
            occurrence.source.context,
            check_inverse=False,
        )
    except (TypeError, ValueError, AssertionError):
        return False
    return (
        inverse._verifies(check_inverse=False)
        and inverse.source == occurrence.target
        and inverse.target == occurrence.source
        and inverse.defect_edge.defect == -occurrence.defect_edge.defect
    )


@dataclass(frozen=True)
class CanonicalWalletConeLift:
    occurrence_digest: str
    source_sector: tuple[tuple[tuple[str, int], ...], ...]
    target_sector: tuple[tuple[tuple[str, int], ...], ...]
    source_complement: tuple[tuple[tuple[str, int], ...], ...]
    target_complement: tuple[tuple[tuple[str, int], ...], ...]
    common_frontier_cone: tuple[
        tuple[int, tuple[tuple[tuple[str, int], ...], ...]], ...
    ]
    source_intersection: tuple[
        tuple[int, tuple[tuple[tuple[str, int], ...], ...]], ...
    ]
    target_intersection: tuple[
        tuple[int, tuple[tuple[tuple[str, int], ...], ...]], ...
    ]
    source_sector_is_ball: bool
    target_sector_is_ball: bool
    unchanged_complement_literal: bool
    exact_carrier_replacement: bool
    arbitrary_literal_context: bool
    lift_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.occurrence_digest,
            self.source_sector,
            self.target_sector,
            self.source_complement,
            self.target_complement,
            self.common_frontier_cone,
            self.source_intersection,
            self.target_intersection,
            self.source_sector_is_ball,
            self.target_sector_is_ball,
            self.unchanged_complement_literal,
            self.exact_carrier_replacement,
            self.arbitrary_literal_context,
        )

    @lru_cache(maxsize=None)
    def verifies(self, occurrence: WalletGroundOccurrence) -> bool:
        if not occurrence.verifies():
            return False
        source = occurrence.source.macroball.rebuild()
        target = occurrence.target.macroball.rebuild()
        source_sector = cz._sector_tetrahedra(source, occurrence.source.selected_face_ids)
        target_sector = cz._sector_tetrahedra(target, occurrence.target.selected_face_ids)
        source_complement = cz._complement_tetrahedra(
            source, occurrence.source.selected_face_ids
        )
        target_complement = cz._complement_tetrahedra(
            target, occurrence.target.selected_face_ids
        )
        common = cz._frontier_cone_closure(occurrence.source_disk.boundary_cycle)
        source_intersection = cz._closure_intersection(source_sector, source_complement)
        target_intersection = cz._closure_intersection(target_sector, target_complement)
        replacement = tuple(sorted((*source_complement, *target_sector)))
        target_full = tuple(sorted(
            cz._tetrahedron_token(tetrahedron)
            for tetrahedron in target.carrier.tetrahedra
        ))
        return (
            self.occurrence_digest == occurrence.occurrence_digest
            and self.source_sector == source_sector
            and self.target_sector == target_sector
            and self.source_complement == source_complement
            and self.target_complement == target_complement
            and self.common_frontier_cone == common
            and self.source_intersection == source_intersection == common
            and self.target_intersection == target_intersection == common
            and self.source_sector_is_ball
            is cz._cone_sector_is_ball(occurrence.source_disk, source_sector)
            is True
            and self.target_sector_is_ball
            is cz._cone_sector_is_ball(occurrence.target_disk, target_sector)
            is True
            and self.unchanged_complement_literal
            is (source_complement == target_complement)
            is True
            and self.exact_carrier_replacement
            is (replacement == target_full)
            is True
            and self.arbitrary_literal_context
            is occurrence.source.context.verifies()
            is True
            and self.lift_digest == _sha256(self.canonical_payload)
        )


def _build_lift(occurrence: WalletGroundOccurrence) -> CanonicalWalletConeLift:
    source = occurrence.source.macroball.rebuild()
    target = occurrence.target.macroball.rebuild()
    source_sector = cz._sector_tetrahedra(source, occurrence.source.selected_face_ids)
    target_sector = cz._sector_tetrahedra(target, occurrence.target.selected_face_ids)
    source_complement = cz._complement_tetrahedra(
        source, occurrence.source.selected_face_ids
    )
    target_complement = cz._complement_tetrahedra(
        target, occurrence.target.selected_face_ids
    )
    common = cz._frontier_cone_closure(occurrence.source_disk.boundary_cycle)
    source_intersection = cz._closure_intersection(source_sector, source_complement)
    target_intersection = cz._closure_intersection(target_sector, target_complement)
    replacement = tuple(sorted((*source_complement, *target_sector)))
    target_full = tuple(sorted(
        cz._tetrahedron_token(tetrahedron) for tetrahedron in target.carrier.tetrahedra
    ))
    provisional = CanonicalWalletConeLift(
        occurrence.occurrence_digest,
        source_sector,
        target_sector,
        source_complement,
        target_complement,
        common,
        source_intersection,
        target_intersection,
        cz._cone_sector_is_ball(occurrence.source_disk, source_sector),
        cz._cone_sector_is_ball(occurrence.target_disk, target_sector),
        source_complement == target_complement,
        replacement == target_full,
        occurrence.source.context.verifies(),
        "",
    )
    result = CanonicalWalletConeLift(
        provisional.occurrence_digest,
        provisional.source_sector,
        provisional.target_sector,
        provisional.source_complement,
        provisional.target_complement,
        provisional.common_frontier_cone,
        provisional.source_intersection,
        provisional.target_intersection,
        provisional.source_sector_is_ball,
        provisional.target_sector_is_ball,
        provisional.unchanged_complement_literal,
        provisional.exact_carrier_replacement,
        provisional.arbitrary_literal_context,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(occurrence):
        raise AssertionError("a Work-110 cone-sector lift failed replay")
    return result


@dataclass(frozen=True)
class CertifiedWalletPachnerStep:
    occurrence: WalletGroundOccurrence
    lift: CanonicalWalletConeLift
    step_digest: str

    @property
    def source(self) -> MacroballSnapshot:
        return self.occurrence.source.macroball

    @property
    def target(self) -> MacroballSnapshot:
        return self.occurrence.target.macroball

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return self.occurrence.occurrence_digest, self.lift.lift_digest

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        return (
            self.occurrence.verifies()
            and self.lift.verifies(self.occurrence)
            and self.step_digest == _sha256(self.canonical_payload)
        )


def _certify_occurrence(
    occurrence: WalletGroundOccurrence,
) -> CertifiedWalletPachnerStep:
    lift = _build_lift(occurrence)
    provisional = CertifiedWalletPachnerStep(occurrence, lift, "")
    result = CertifiedWalletPachnerStep(
        provisional.occurrence,
        provisional.lift,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("a Work-110 certified step failed replay")
    return result


def instantiate_wallet_step(
    source: am.SemanticSphere | am.Macroball,
    kind: WalletCellKind,
    *,
    context: LiteralWalletContext | None = None,
) -> CertifiedWalletPachnerStep:
    if type(kind) is not WalletCellKind:
        raise TypeError("a Work-110 step needs one declared compound-cell kind")
    if type(source) not in (am.SemanticSphere, am.Macroball):
        raise TypeError("a Work-110 step needs one semantic sphere or macroball")
    if context is None:
        context = canonical_wallet_context()
    macroball = source if type(source) is am.Macroball else am.canonical_macroball(source)
    occurrence = _build_occurrence(kind, macroball, context, check_inverse=True)
    return _certify_occurrence(occurrence)


def instantiate_inverse(
    value: WalletGroundOccurrence | CertifiedWalletPachnerStep,
) -> CertifiedWalletPachnerStep:
    occurrence = value.occurrence if type(value) is CertifiedWalletPachnerStep else value
    if type(occurrence) is not WalletGroundOccurrence:
        raise TypeError("a Work-110 inverse needs one wallet occurrence")
    result = instantiate_wallet_step(
        occurrence.target.macroball.rebuild(),
        _inverse_kind(occurrence.kind),
        context=occurrence.source.context,
    )
    if result.source != occurrence.target.macroball or result.target != occurrence.source.macroball:
        raise AssertionError("the Work-110 inverse did not compose literally")
    return result


@dataclass(frozen=True)
class TerminalWalletDischarge:
    source_profile: WalletProfile
    target_profile: WalletProfile
    removed_wallet_vertices: tuple[int, ...]
    target_wallet_vertices: tuple[int, ...]
    target_cap_faces: tuple[tuple[int, tuple[int, ...]], ...]
    target_is_literal_empty_cap: bool
    discharge_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.source_profile.value,
            self.target_profile.value,
            self.removed_wallet_vertices,
            self.target_wallet_vertices,
            self.target_cap_faces,
            self.target_is_literal_empty_cap,
        )

    @lru_cache(maxsize=None)
    def verifies(self, final_step: CertifiedWalletPachnerStep) -> bool:
        if not final_step.verifies():
            return False
        source_wallet = final_step.occurrence.source.wallet
        target_wallet = final_step.occurrence.target.wallet
        target = final_step.target.rebuild()
        cap_faces = tuple(
            (identifier, target.semantic.face_map[identifier].cycle)
            for identifier in range(100, 105)
        )
        expected_cap = tuple(
            (100 + index, am.SemanticFace(
                100 + index, ((index + 1) % 6, index, _CAP_APEX)
            ).cycle)
            for index in range(5)
        )
        return (
            final_step.occurrence.kind is WalletCellKind.E39_FORWARD
            and self.source_profile is source_wallet.profile is WalletProfile.ONE_MINUS_A
            and self.target_profile is target_wallet.profile is WalletProfile.EMPTY
            and self.removed_wallet_vertices
            == tuple(atom.vertex_identifier for atom in source_wallet.atoms)
            and self.target_wallet_vertices == ()
            and all(identifier not in target.semantic.label_map
                    for identifier in self.removed_wallet_vertices)
            and self.target_cap_faces == cap_faces == expected_cap
            and self.target_is_literal_empty_cap is True
            and target_wallet.canonical_empty is True
            and self.discharge_digest == _sha256(self.canonical_payload)
        )


def _build_discharge(
    final_step: CertifiedWalletPachnerStep,
) -> TerminalWalletDischarge:
    source_wallet = final_step.occurrence.source.wallet
    target = final_step.target.rebuild()
    cap_faces = tuple(
        (identifier, target.semantic.face_map[identifier].cycle)
        for identifier in range(100, 105)
    )
    provisional = TerminalWalletDischarge(
        source_wallet.profile,
        final_step.occurrence.target.wallet.profile,
        tuple(atom.vertex_identifier for atom in source_wallet.atoms),
        (),
        cap_faces,
        True,
        "",
    )
    result = TerminalWalletDischarge(
        provisional.source_profile,
        provisional.target_profile,
        provisional.removed_wallet_vertices,
        provisional.target_wallet_vertices,
        provisional.target_cap_faces,
        provisional.target_is_literal_empty_cap,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(final_step):
        raise AssertionError("the Work-110 terminal discharge failed replay")
    return result


@dataclass(frozen=True)
class DefectWalletPath:
    context: LiteralWalletContext
    states: tuple[AugmentedWalletState, ...]
    steps: tuple[CertifiedWalletPachnerStep, ...]
    base_route: tuple[int, ...]
    wallet_profile: tuple[Poly4, ...]
    defect_profile: tuple[Poly4, ...]
    augmented_phi_profile: tuple[str, ...]
    terminal_discharge: TerminalWalletDischarge
    path_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.context.context_digest,
            tuple(state.state_digest for state in self.states),
            tuple(step.step_digest for step in self.steps),
            self.base_route,
            tuple(value.coefficients for value in self.wallet_profile),
            tuple(value.coefficients for value in self.defect_profile),
            self.augmented_phi_profile,
            self.terminal_discharge.discharge_digest,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        kinds = (
            WalletCellKind.E01_FORWARD,
            WalletCellKind.E13_FORWARD,
            WalletCellKind.E39_FORWARD,
        )
        if (
            not self.context.verifies()
            or len(self.states) != 4
            or len(self.steps) != 3
            or not all(state.verifies() for state in self.states)
            or not all(step.verifies() for step in self.steps)
        ):
            return False
        return (
            tuple(step.occurrence.kind for step in self.steps) == kinds
            and all(step.source == self.states[index].macroball
                    and step.target == self.states[index + 1].macroball
                    for index, step in enumerate(self.steps))
            and self.base_route == tuple(state.base_index for state in self.states)
            == _BASE_ROUTE
            and self.wallet_profile == tuple(
                state.wallet.polynomial for state in self.states
            ) == (POLY_ZERO, POLY_ONE_MINUS_B, POLY_ONE_MINUS_A, POLY_ZERO)
            and self.defect_profile == tuple(
                step.occurrence.defect_edge.defect for step in self.steps
            ) == (POLY_ONE_MINUS_B, Poly4(0, -1, 1, 0), Poly4(-1, 1, 0, 0))
            and sum((value for value in self.defect_profile), POLY_ZERO) == POLY_ZERO
            and self.augmented_phi_profile
            == tuple(state.augmented_phi_srepr for state in self.states)
            and len(set(self.augmented_phi_profile)) == 1
            and all(instantiate_inverse(step).verifies() for step in self.steps)
            and self.terminal_discharge.verifies(self.steps[-1])
            and self.states[0].wallet.canonical_empty
            and self.states[-1].wallet.canonical_empty
            and self.path_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=None)
def compile_work54_wallet_path(
    context: LiteralWalletContext | None = None,
) -> DefectWalletPath:
    if context is None:
        context = canonical_wallet_context()
    if not context.verifies():
        raise ValueError("the Work-54 wallet path needs a valid unchanged context")
    profiles = (
        WalletProfile.EMPTY,
        WalletProfile.ONE_MINUS_B,
        WalletProfile.ONE_MINUS_A,
        WalletProfile.EMPTY,
    )
    states = tuple(
        _build_state(index, profile, context)
        for index, profile in zip(_BASE_ROUTE, profiles)
    )
    kinds = (
        WalletCellKind.E01_FORWARD,
        WalletCellKind.E13_FORWARD,
        WalletCellKind.E39_FORWARD,
    )
    steps = tuple(
        instantiate_wallet_step(state.macroball.rebuild(), kind, context=context)
        for state, kind in zip(states, kinds)
    )
    defects = tuple(step.occurrence.defect_edge.defect for step in steps)
    provisional = DefectWalletPath(
        context,
        states,
        steps,
        _BASE_ROUTE,
        tuple(state.wallet.polynomial for state in states),
        defects,
        tuple(state.augmented_phi_srepr for state in states),
        _build_discharge(steps[-1]),
        "",
    )
    result = DefectWalletPath(
        provisional.context,
        provisional.states,
        provisional.steps,
        provisional.base_route,
        provisional.wallet_profile,
        provisional.defect_profile,
        provisional.augmented_phi_profile,
        provisional.terminal_discharge,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-110 defect-wallet path failed replay")
    return result


@dataclass(frozen=True)
class DefectWalletPresentation:
    identifier: str
    predecessor_identifier: str
    predecessor_presentation_digest: str
    predecessor_report_digest: str
    category_certificate: DefectGradedCategoryCertificate
    schemas: tuple[WalletCompoundSchema, ...]
    reversible_family_ids: tuple[str, ...]
    evidence_separation: tuple[str, str]
    arbitrary_context_interface: str
    presentation_digest: str
    nonclaims: tuple[str, ...]

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.identifier,
            self.predecessor_identifier,
            self.predecessor_presentation_digest,
            self.predecessor_report_digest,
            self.category_certificate.certificate_digest,
            tuple(schema.schema_digest for schema in self.schemas),
            self.reversible_family_ids,
            self.evidence_separation,
            self.arbitrary_context_interface,
            self.nonclaims,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        expected = tuple(_build_schema(kind) for kind in WalletCellKind)
        return (
            self.identifier == DEFECT_WALLET_PRESENTATION_IDENTIFIER
            and self.predecessor_identifier == cz.COLLARED_PRESENTATION_IDENTIFIER
            and self.predecessor_presentation_digest == WORK109_PRESENTATION_DIGEST
            and self.predecessor_report_digest == WORK109_REPORT_DIGEST
            and self.category_certificate == build_defect_category_certificate()
            and self.category_certificate.verifies()
            and self.schemas == expected
            and all(schema.verifies() for schema in self.schemas)
            and self.reversible_family_ids
            == ("Mh/v3.1/defect-wallet/e01", "Mh/v3.1/defect-wallet/e13",
                "Mh/v3.1/defect-wallet/e39")
            and {schema.family_identifier for schema in self.schemas}
            == set(self.reversible_family_ids)
            and all(
                next(other for other in self.schemas
                     if other.kind.value == schema.inverse_identifier)
                .inverse_identifier == schema.kind.value
                for schema in self.schemas
            )
            and self.evidence_separation
            == ("raw flips remain M_debt", "only whole compound cells enter M_exact")
            and self.arbitrary_context_interface
            == "closed six-node triangular collar plus a disjoint certified literal disk complement"
            and self.nonclaims == (
                "the six cells cover only the exact Work-54 three-flip pilot and reverses",
                "no uniform arbitrary-defect wallet compiler or collection-zero discharge theorem is proved",
                "the compound cells are not paths of individually Phi-exact elementary stellar moves",
                "Work-86 occurrence lifts, geometric-kernel completeness, coherence, and FDT remain open",
            )
            and self.presentation_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_defect_wallet_presentation() -> DefectWalletPresentation:
    schemas = tuple(_build_schema(kind) for kind in WalletCellKind)
    nonclaims = (
        "the six cells cover only the exact Work-54 three-flip pilot and reverses",
        "no uniform arbitrary-defect wallet compiler or collection-zero discharge theorem is proved",
        "the compound cells are not paths of individually Phi-exact elementary stellar moves",
        "Work-86 occurrence lifts, geometric-kernel completeness, coherence, and FDT remain open",
    )
    provisional = DefectWalletPresentation(
        DEFECT_WALLET_PRESENTATION_IDENTIFIER,
        cz.COLLARED_PRESENTATION_IDENTIFIER,
        WORK109_PRESENTATION_DIGEST,
        WORK109_REPORT_DIGEST,
        build_defect_category_certificate(),
        schemas,
        ("Mh/v3.1/defect-wallet/e01", "Mh/v3.1/defect-wallet/e13",
         "Mh/v3.1/defect-wallet/e39"),
        ("raw flips remain M_debt", "only whole compound cells enter M_exact"),
        "closed six-node triangular collar plus a disjoint certified literal disk complement",
        "",
        nonclaims,
    )
    result = DefectWalletPresentation(
        provisional.identifier,
        provisional.predecessor_identifier,
        provisional.predecessor_presentation_digest,
        provisional.predecessor_report_digest,
        provisional.category_certificate,
        provisional.schemas,
        provisional.reversible_family_ids,
        provisional.evidence_separation,
        provisional.arbitrary_context_interface,
        _sha256(provisional.canonical_payload),
        provisional.nonclaims,
    )
    if not result.verifies():
        raise AssertionError("the Work-110 presentation failed replay")
    return result


@dataclass(frozen=True)
class Work110Report:
    presentation: DefectWalletPresentation
    canonical_pilot: DefectWalletPath
    atom_context_pilot: DefectWalletPath
    work54_document_sha256: str
    lean_source_sha256: str
    lean_theorems: tuple[str, ...]
    disposition: str
    scope: str
    nonclaims: tuple[str, ...]
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.presentation.presentation_digest,
            self.canonical_pilot.path_digest,
            self.atom_context_pilot.path_digest,
            self.work54_document_sha256,
            self.lean_source_sha256,
            self.lean_theorems,
            self.disposition,
            self.scope,
            self.nonclaims,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        root = Path(__file__).resolve().parents[1]
        lean_path = root / "env-lean/EnvLean/DefectWallet.lean"
        canonical = compile_work54_wallet_path(canonical_wallet_context())
        atom_context = compile_work54_wallet_path(atom_whiskered_wallet_context())
        return (
            self.presentation == build_defect_wallet_presentation()
            and self.presentation.verifies()
            and self.canonical_pilot == canonical
            and self.atom_context_pilot == atom_context
            and self.canonical_pilot.verifies()
            and self.atom_context_pilot.verifies()
            and self.work54_document_sha256
            == hashlib.sha256((root / "work-54.md").read_bytes()).hexdigest()
            == WORK54_DOCUMENT_SHA256
            and self.lean_source_sha256
            == hashlib.sha256(lean_path.read_bytes()).hexdigest()
            and self.lean_theorems == (
                "edge_augmentedTotal_preserved",
                "defect_sum_telescopes",
                "wallet_telescopes",
                "path_augmentedTotal_preserved",
                "categoryDefect_id",
                "categoryDefect_comp",
                "categoryDefect_iso_inverse",
                "transportWallet_id",
                "transportWallet_comp",
                "category_augmentedTotal_preserved",
                "potential_coefficient_profile",
                "wallet_profile",
                "defect_profile",
                "augmented_total",
                "total_defect_zero",
                "augmented_path_total",
                "geometricPortNonclaim_exact",
            )
            and all(f"theorem {name}" in lean_path.read_text()
                    for name in self.lean_theorems)
            and all(name in self.lean_theorems
                    for name in self.presentation.category_certificate.lean_theorems)
            and self.disposition
            == "proved-exact-work54-collared-wallet-pilot-v3.1"
            and self.scope
            == "the exact T0-T1-T3-T9 Work-54 flips and their reverses, whiskered by every disjoint-ID certified literal disk complement on the declared triangular collar"
            and self.nonclaims == self.presentation.nonclaims
            and self.report_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_work110_report() -> Work110Report:
    root = Path(__file__).resolve().parents[1]
    lean_path = root / "env-lean/EnvLean/DefectWallet.lean"
    lean_theorems = (
        "edge_augmentedTotal_preserved",
        "defect_sum_telescopes",
        "wallet_telescopes",
        "path_augmentedTotal_preserved",
        "categoryDefect_id",
        "categoryDefect_comp",
        "categoryDefect_iso_inverse",
        "transportWallet_id",
        "transportWallet_comp",
        "category_augmentedTotal_preserved",
        "potential_coefficient_profile",
        "wallet_profile",
        "defect_profile",
        "augmented_total",
        "total_defect_zero",
        "augmented_path_total",
        "geometricPortNonclaim_exact",
    )
    provisional = Work110Report(
        build_defect_wallet_presentation(),
        compile_work54_wallet_path(canonical_wallet_context()),
        compile_work54_wallet_path(atom_whiskered_wallet_context()),
        hashlib.sha256((root / "work-54.md").read_bytes()).hexdigest(),
        hashlib.sha256(lean_path.read_bytes()).hexdigest(),
        lean_theorems,
        "proved-exact-work54-collared-wallet-pilot-v3.1",
        "the exact T0-T1-T3-T9 Work-54 flips and their reverses, whiskered by every disjoint-ID certified literal disk complement on the declared triangular collar",
        build_defect_wallet_presentation().nonclaims,
        "",
    )
    result = Work110Report(
        provisional.presentation,
        provisional.canonical_pilot,
        provisional.atom_context_pilot,
        provisional.work54_document_sha256,
        provisional.lean_source_sha256,
        provisional.lean_theorems,
        provisional.disposition,
        provisional.scope,
        provisional.nonclaims,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-110 report failed replay")
    return result
