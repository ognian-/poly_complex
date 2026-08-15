"""Typed contracts for Detour 1's external and internal object dictionary.

This module deliberately contains no Sage import and performs no network
access.  It records version-qualified primary-source pins, finite project
objects, and the *kind* of comparison justified between them.  Matching
counts never create a relation: every relation names either a replayed project
artifact, an imported theorem, a planned comparison, or a strict distinction.

The source pins are bibliographic inputs, not newly proved theorems.  Work 68
uses them to prevent the common primal/dual, positive/full tropical, and
``Mbar_(0,n)`` index conflations before later detour stages build any maps.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from enum import Enum
import hashlib
import json
import re
from typing import Iterable


__all__ = [
    "ObjectKind",
    "ObjectAspect",
    "RelationKind",
    "EvidenceKind",
    "DimensionSpec",
    "FaceCountSpec",
    "SourcePin",
    "SourceObligation",
    "ObjectRecord",
    "DictionaryRelation",
    "DetourStage",
    "DictionaryAudit",
    "source_manifest",
    "source_obligations",
    "object_manifest",
    "relation_manifest",
    "detour_stage_manifest",
    "audit_dictionary",
    "canonical_dictionary_digest",
]


class ObjectKind(str, Enum):
    FINITE_SET = "finite-set"
    GRAPH = "graph"
    POLYTOPE = "polytope"
    SIMPLICIAL_COMPLEX = "simplicial-complex"
    FAN = "fan"
    MODULI_SPACE = "moduli-space"
    CHAMBER = "chamber"
    QUOTIENT = "quotient"
    SURFACE = "surface"
    LOCAL_SYSTEM = "local-system"


class ObjectAspect(str, Enum):
    """The typed view of an object used by one comparison endpoint."""

    WHOLE_OBJECT = "whole-object"
    VERTEX_SET = "vertex-set"
    ONE_SKELETON = "one-skeleton"
    FACE_POSET = "face-poset"
    BOUNDARY_FACE_POSET = "boundary-face-poset"


class RelationKind(str, Enum):
    BIJECTION = "bijection"
    GRAPH_ISOMORPHISM = "graph-isomorphism"
    FACE_POSET_ISOMORPHISM = "face-poset-isomorphism"
    FACE_POSET_ANTI_ISOMORPHISM = "face-poset-anti-isomorphism"
    COMBINATORIAL_EQUIVALENCE = "combinatorial-equivalence"
    SUBFAN = "subfan"
    IMPORTED_ALGEBRAIC_ISOMORPHISM = "imported-algebraic-isomorphism"
    OPEN_SUBSPACE_ISOMORPHISM = "open-subspace-isomorphism"
    PLANNED_COMPARISON = "planned-comparison"
    STRICT_DISTINCTION = "strict-distinction"


class EvidenceKind(str, Enum):
    REPLAYED_PROJECT_COMPUTATION = "replayed-project-computation"
    IMPORTED_PRIMARY_THEOREM = "imported-primary-theorem"
    COMPOSITE_IMPORTED_AND_REPLAYED = "composite-imported-and-replayed"
    PLANNED_MAP = "planned-map"
    REJECTED_IDENTIFICATION = "rejected-identification"


def _nonempty(value: object, name: str) -> str:
    if type(value) is not str or not value.strip():
        raise TypeError(f"{name} must be a nonempty string")
    return value


def _string_tuple(value: object, name: str, *, nonempty: bool = True) -> tuple[str, ...]:
    if type(value) is not tuple or any(type(item) is not str or not item for item in value):
        raise TypeError(f"{name} must be a tuple of nonempty strings")
    if nonempty and not value:
        raise ValueError(f"{name} must be nonempty")
    if len(value) != len(set(value)):
        raise ValueError(f"{name} must not contain duplicates")
    return value


def _optional_nat(value: object, name: str) -> int | None:
    if value is None:
        return None
    if type(value) is not int or value < 0:
        raise TypeError(f"{name} must be a nonnegative integer or None")
    return value


@dataclass(frozen=True)
class DimensionSpec:
    """Dimensions with their ambient/lineality conventions kept explicit."""

    ambient_coordinates: int | None = None
    lineality: int | None = None
    reduced_ambient: int | None = None
    intrinsic: int | None = None
    link: int | None = None
    convention: str = "not applicable"

    def __post_init__(self) -> None:
        for field in (
            "ambient_coordinates", "lineality", "reduced_ambient",
            "intrinsic", "link",
        ):
            _optional_nat(getattr(self, field), field)
        _nonempty(self.convention, "dimension convention")
        if self.ambient_coordinates is not None and self.lineality is not None:
            if self.lineality > self.ambient_coordinates:
                raise ValueError("lineality cannot exceed ambient coordinates")
            if self.reduced_ambient is not None and (
                self.ambient_coordinates - self.lineality != self.reduced_ambient
            ):
                raise ValueError("reduced ambient dimension must subtract lineality")
        if self.intrinsic is not None and self.reduced_ambient is not None \
                and self.intrinsic > self.reduced_ambient:
            raise ValueError("intrinsic dimension cannot exceed reduced ambient dimension")
        if self.link is not None and self.intrinsic is not None \
                and self.link != max(self.intrinsic - 1, 0):
            raise ValueError("the recorded fan link must have dimension intrinsic-1")


@dataclass(frozen=True)
class FaceCountSpec:
    """A count tuple whose coordinate order is part of the data."""

    order: tuple[str, ...]
    values: tuple[int, ...]

    def __post_init__(self) -> None:
        _string_tuple(self.order, "face-count order")
        if type(self.values) is not tuple or any(
            type(item) is not int or item < 0 for item in self.values
        ):
            raise TypeError("face-count values must be a tuple of nonnegative integers")
        if len(self.order) != len(self.values):
            raise ValueError("face-count order and values must have equal length")


@dataclass(frozen=True)
class SourcePin:
    identifier: str
    authors: tuple[str, ...]
    title: str
    url: str
    locator: str
    imported_statement: str
    hypotheses: tuple[str, ...]
    explicit_nonclaim: str

    def __post_init__(self) -> None:
        _nonempty(self.identifier, "source identifier")
        _string_tuple(self.authors, "source authors")
        for field in ("title", "url", "locator", "imported_statement", "explicit_nonclaim"):
            _nonempty(getattr(self, field), field)
        _string_tuple(self.hypotheses, "source hypotheses")
        pinned_arxiv = re.fullmatch(
            r"https://arxiv\.org/abs/[^?#]+v[1-9][0-9]*", self.url
        ) is not None
        pinned_doi = self.url.startswith("https://doi.org/") \
            and len(self.url) > len("https://doi.org/")
        if not (pinned_arxiv or pinned_doi):
            raise ValueError(
                "source URL must be a version-qualified arXiv URL or DOI"
            )


@dataclass(frozen=True)
class SourceObligation:
    """A deliberately unfilled source slot; it cannot support a relation."""

    identifier: str
    owning_work: int
    required_topic: str

    def __post_init__(self) -> None:
        _nonempty(self.identifier, "source-obligation identifier")
        if type(self.owning_work) is not int or self.owning_work < 68:
            raise TypeError("source-obligation work must be an integer at least 68")
        _nonempty(self.required_topic, "required source topic")


@dataclass(frozen=True)
class ObjectRecord:
    identifier: str
    name: str
    kind: ObjectKind
    dimensions: DimensionSpec
    face_counts: tuple[FaceCountSpec, ...] = ()
    cardinality: int | None = None
    vertex_count: int | None = None
    edge_count: int | None = None
    maximal_cones: int | None = None
    chamber_count: int | None = None
    index_n: int | None = None
    convention: str = "intrinsic object, no K-index"
    source_ids: tuple[str, ...] = ()
    notes: str = "scope recorded by Work 68"

    def __post_init__(self) -> None:
        _nonempty(self.identifier, "object identifier")
        _nonempty(self.name, "object name")
        if type(self.kind) is not ObjectKind:
            raise TypeError("object kind must be an ObjectKind")
        if type(self.dimensions) is not DimensionSpec:
            raise TypeError("object dimensions must be a DimensionSpec")
        if type(self.face_counts) is not tuple or any(
            type(item) is not FaceCountSpec for item in self.face_counts
        ):
            raise TypeError("face counts must be a tuple of FaceCountSpec records")
        for field in (
            "cardinality", "vertex_count", "edge_count", "maximal_cones",
            "chamber_count", "index_n",
        ):
            _optional_nat(getattr(self, field), field)
        _nonempty(self.convention, "object convention")
        _string_tuple(self.source_ids, "object source IDs", nonempty=False)
        _nonempty(self.notes, "object notes")


@dataclass(frozen=True)
class DictionaryRelation:
    identifier: str
    source: str
    target: str
    kind: RelationKind
    evidence_kind: EvidenceKind
    statement: str
    source_aspect: ObjectAspect = ObjectAspect.WHOLE_OBJECT
    target_aspect: ObjectAspect = ObjectAspect.WHOLE_OBJECT
    source_ids: tuple[str, ...] = ()
    project_artifacts: tuple[str, ...] = ()
    explicit_nonclaim: str = "no stronger relation is asserted"

    def __post_init__(self) -> None:
        for field in ("identifier", "source", "target", "statement", "explicit_nonclaim"):
            _nonempty(getattr(self, field), field)
        if type(self.kind) is not RelationKind:
            raise TypeError("relation kind must be a RelationKind")
        if type(self.evidence_kind) is not EvidenceKind:
            raise TypeError("relation evidence must be an EvidenceKind")
        if type(self.source_aspect) is not ObjectAspect \
                or type(self.target_aspect) is not ObjectAspect:
            raise TypeError("relation endpoint aspects must be ObjectAspect values")
        _string_tuple(self.source_ids, "relation source IDs", nonempty=False)
        _string_tuple(self.project_artifacts, "relation artifacts", nonempty=False)
        if self.evidence_kind is EvidenceKind.IMPORTED_PRIMARY_THEOREM \
                and not self.source_ids:
            raise ValueError("an imported theorem relation needs a source pin")
        if self.evidence_kind is EvidenceKind.REPLAYED_PROJECT_COMPUTATION \
                and not self.project_artifacts:
            raise ValueError("a replayed relation needs a project artifact")
        if self.evidence_kind is EvidenceKind.COMPOSITE_IMPORTED_AND_REPLAYED \
                and (not self.source_ids or not self.project_artifacts):
            raise ValueError(
                "a composite relation needs source pins and project artifacts"
            )
        if self.kind is RelationKind.STRICT_DISTINCTION \
                and self.evidence_kind is not EvidenceKind.REJECTED_IDENTIFICATION:
            raise ValueError("a strict distinction must reject an identification")
        if self.kind is RelationKind.PLANNED_COMPARISON \
                and self.evidence_kind is not EvidenceKind.PLANNED_MAP:
            raise ValueError("a planned comparison must carry planned-map evidence")


@dataclass(frozen=True)
class DetourStage:
    work: int
    title: str
    experiment: str
    log: str
    claim_id: str
    required_artifacts: tuple[str, ...]

    def __post_init__(self) -> None:
        if type(self.work) is not int or not 68 <= self.work <= 78:
            raise TypeError("detour Work number must lie in 68..78")
        for field in ("title", "experiment", "log", "claim_id"):
            _nonempty(getattr(self, field), field)
        _string_tuple(self.required_artifacts, "stage artifacts")
        if not self.experiment.startswith(
            f"experiments/exp{self.work + 15:02d}_"
        ) or not self.experiment.endswith(".py"):
            raise ValueError("experiment number must be work+15")
        if self.log != f"work-{self.work}.md":
            raise ValueError("stage log must match its Work number")


@dataclass(frozen=True)
class DictionaryAudit:
    object_count: int
    relation_count: int
    source_count: int
    source_obligation_count: int
    stage_count: int
    digest: str
    errors: tuple[str, ...]

    @property
    def valid(self) -> bool:
        return not self.errors

    def verify(self) -> bool:
        replay = audit_dictionary()
        return self == replay and self.valid


def source_manifest() -> tuple[SourcePin, ...]:
    return (
        SourcePin(
            "bfs-secondary-1990",
            ("Louis J. Billera", "Paul Filliman", "Bernd Sturmfels"),
            "Constructions and complexity of secondary polytopes",
            "https://doi.org/10.1016/0001-8708(90)90077-Z",
            "abstract and secondary-polytope construction",
            "For a configuration of N points of affine rank d, the secondary polytope has dimension N-d and vertices indexed by regular triangulations.",
            ("the point configuration and affine-rank convention are fixed",),
            "This does not identify a secondary fan with a Pluecker Groebner fan.",
        ),
        SourcePin(
            "fz-cluster2-v2",
            ("Sergey Fomin", "Andrei Zelevinsky"),
            "Cluster algebras II: Finite type classification",
            "https://arxiv.org/abs/math/0208229v2",
            "Definition 1.2; Theorems 1.12-1.13; Section 12.2 and Proposition 12.7",
            "The type-A_n mutable cluster complex is the noncrossing-diagonal complex of an (n+3)-gon; clusters are triangulations and exchange edges are flips.",
            ("mutable variables are separated from frozen boundary coefficients",),
            "The simplicial cluster complex is dual to, not equal as a cell complex to, the primal simple associahedron.",
        ),
        SourcePin(
            "fz-ysystems-v1",
            ("Sergey Fomin", "Andrei Zelevinsky"),
            "Y-systems and generalized associahedra",
            "https://arxiv.org/abs/hep-th/0111053v1",
            "Section 3.5",
            "Type A produces the Stasheff associahedral face structure through polygon subdivisions.",
            ("the source's indexing convention is retained",),
            "The symbol K_m is not transported between incompatible indexing conventions.",
        ),
        SourcePin(
            "ss-tropical-grassmannian-v3",
            ("David Speyer", "Bernd Sturmfels"),
            "The Tropical Grassmannian",
            "https://arxiv.org/abs/math/0304218v3",
            "Theorem 2.1(c), Corollary 2.5, Theorem 3.4, and Example 4.1",
            "A tropical variety is supported on a subfan of the Groebner fan; the reduced tropical Gr(2,n) fan is labeled phylogenetic-tree space, and for n=6 its link has f-vector (25,105,105), hence 105 maximal three-dimensional cones.",
            ("the six-dimensional Pluecker lineality is quotiented",),
            "The full tropical fan is not the 14-cone positive associahedral fan.",
        ),
        SourcePin(
            "sw-positive-tropical-v1",
            ("David Speyer", "Lauren K. Williams"),
            "The tropical totally positive Grassmannian",
            "https://arxiv.org/abs/math/0312297v1",
            "Corollary 2.4; Theorem 5.1; Proposition 5.3",
            "The positive tropical Gr(2,n), after quotienting lineality, is combinatorially the fan dual to the type-A_(n-3) associahedron and is a subfan of both the full tropical variety and the Pluecker Groebner fan.",
            ("positive tropicalization and full tropicalization remain distinct",),
            "No coordinate-linear identification with the Work-55 GKZ normal fan is supplied.",
        ),
        SourcePin(
            "kapranov-chow-v1",
            ("Mikhail M. Kapranov",),
            "Chow quotients of Grassmannians I",
            "https://arxiv.org/abs/alg-geom/9210002v1",
            "Theorem 4.1.8, Corollary 4.1.9, and Sections 4.1.13-4.1.14",
            "The Chow quotients Gr(2,n)//H and (P1)^n//GL2 are isomorphic to Mbar_(0,n), with the same index n.",
            ("the cited proof imports the separate Veronese-curves Theorem 0.1",),
            "The theorem does not identify one secondary polytope with the whole Chow quotient.",
        ),
        SourcePin(
            "devadoss-mosaic-v2",
            ("Satyan L. Devadoss",),
            "Tessellations of moduli spaces and the mosaic operad",
            "https://arxiv.org/abs/math/9807010v2",
            "Definition 2.3.1; Proposition 2.3.2; Example 2.4.2; Theorem 3.1.3",
            "One closed chamber of Mbar_(0,n)(R) has the associahedral face poset, and (n-1)!/2 chambers tile the whole real moduli space; this source calls the hexagon object K5.",
            ("a chamber closure is distinguished from the whole tiled space",),
            "Mbar_(0,5)(R) is tiled by 12 pentagons and Mbar_(0,6)(R) by 60 three-dimensional hexagon associahedra; neither whole space is one chamber.",
        ),
        SourcePin(
            "sok-fdt-1994",
            ("Craig C. Squier", "Friedrich Otto", "Yuji Kobayashi"),
            "A finiteness condition for rewriting systems",
            "https://doi.org/10.1016/0304-3975(94)90175-9",
            "Theorems 5.2-5.3",
            "Generating confluences of a convergent monoid presentation form a homotopy basis; a finite convergent presentation therefore has finite derivation type.",
            ("the presentation is convergent", "finiteness is additionally required for FDT"),
            "Endpoint joinability alone is not a coherent homotopy-basis theorem, and the Work-52 modulo-equations system has not met these hypotheses.",
        ),
        SourcePin(
            "dupont-malbos-coherence-modulo-v3",
            ("Benjamin Dupont", "Philippe Malbos"),
            "Coherent confluence modulo relations and double groupoids",
            "https://arxiv.org/abs/1810.08184v3",
            "Theorems 5.1.5, 5.2.3, and 6.2.2; Corollary 6.2.4",
            "Under the stated termination, local/critical coherent-confluence, diconvergence, and normalization hypotheses, square extensions yield coherent confluence and coherent completion modulo equations.",
            ("all theorem-specific termination, normalization, and square-extension hypotheses are retained",),
            "The paper does not supply the missing Work-52 rewrite/equation square or prove the selected four-rule system coherent.",
        ),
        SourcePin(
            "fkpt-extended-formulations-v2",
            ("Samuel Fiorini", "Volker Kaibel", "Kanstantsin Pashkovich", "Dirk Oliver Theis"),
            "Combinatorial bounds on nonnegative rank and extended formulations",
            "https://arxiv.org/abs/1111.0444v2",
            "Theorems 2.5-2.6 and Proposition 5.9",
            "Extension complexity equals slack-matrix nonnegative rank for a nonempty non-point polytope, and every combinatorial d-cube has extension complexity 2d.",
            ("extension size counts inequalities/facets under the paper's convention",),
            "A polynomial evaluation DAG is not thereby an extended formulation or a slack factorization; Work 74 must construct any such map explicitly.",
        ),
        SourcePin(
            "lipshitz-sarkar-khovanov-spectrum-v6",
            ("Robert Lipshitz", "Sucharit Sarkar"),
            "A Khovanov stable homotopy type",
            "https://arxiv.org/abs/1112.3932v6",
            "Theorem 1.1 and Definition 5.5",
            "For an oriented link diagram, the constructed Khovanov spectrum has reduced cohomology equal to Khovanov homology and a stable homotopy type invariant under link isotopy.",
            ("the input is the paper's framed Khovanov flow-category construction",),
            "The theorem does not construct a spectrum from an arbitrary filtered complex or from the project's finite Phi-fiber data.",
        ),
        SourcePin(
            "fock-goncharov-local-systems-v4",
            ("Vladimir V. Fock", "Alexander B. Goncharov"),
            "Moduli spaces of local systems and higher Teichmuller theory",
            "https://arxiv.org/abs/math/0311149v4",
            "Sections 2, 6, and 9",
            "For a fixed decorated surface and split group, the X-space is a moduli space of framed local systems with positive coordinate atlases; for the stated type-A groups the A/X pair carries the cluster-ensemble structure.",
            ("the surface and structure group are fixed as part of the input",),
            "This fixed-surface local-system moduli space is not the moduli curve M_(0,4) of varying four-marked genus-zero curves.",
        ),
        SourcePin(
            "fst-surface-clusters-v3",
            ("Sergey Fomin", "Michael Shapiro", "Dylan Thurston"),
            "Cluster algebras and triangulated surfaces. Part I: Cluster complexes",
            "https://arxiv.org/abs/math/0608367v3",
            "Propositions 2.3 and 2.10; Example 6.6",
            "Cluster rank and arc combinatorics for a fixed punctured surface differ from those of an unpunctured hexagon.",
            ("the marked-surface construction, not M_(0,4) as a parameter curve, is used",),
            "A four-punctured-surface local-system cluster moduli space is not Work-65's cross-ratio base.",
        ),
        SourcePin(
            "rsw-rank2-modular-v4",
            ("Eric Rowell", "Richard Stong", "Zhenghan Wang"),
            "On Classification of Modular Tensor Categories",
            "https://arxiv.org/abs/0712.1377v4",
            "Theorem 3.1; Sections 5.3.1-5.3.2; Introduction",
            "The rank-two modular S-hat forms and the displayed semion and Fibonacci F/R/dimension/twist/S data are as stated; Yang-Lee is identified as the nonunitary Galois conjugate of Fibonacci.",
            (
                "the modular rows satisfy the source's rank-two and nondegeneracy hypotheses",
                "the gauge, chirality, pivotal, and root conventions are compared explicitly",
            ),
            "Numerical agreement does not construct a KZ connection, conformal-block space, monodromy tensor functor, or linear Fibonacci/Yang-Lee gauge equivalence.",
        ),
        SourcePin(
            "proudfoot-speyer-broken-circuit-v2",
            ("Nicholas Proudfoot", "David Speyer"),
            "A broken circuit ring",
            "https://arxiv.org/abs/math/0410069v2",
            "Theorem 4 and Proposition 7",
            "The circuit polynomials give the stated universal Groebner basis and broken-circuit degeneration, and the reciprocal-plane ring has the stated free linear-system-of-parameters and Hilbert behavior.",
            (
                "the represented subspace is not contained in a coordinate hyperplane",
                "the paper's circuit-polynomial, ordering, and reciprocal-ring conventions are retained",
            ),
            "The five Work-77 computations are finite instances, not a proof for arbitrary matroids; primitive circuit coefficients and embedded syzygies need not be matroid invariants.",
        ),
        SourcePin(
            "ahk-hodge-combinatorial-geometries-v2",
            ("Karim Adiprasito", "June Huh", "Eric Katz"),
            "Hodge theory for combinatorial geometries",
            "https://arxiv.org/abs/1511.02888v2",
            "Theorems 6.19 and 8.8",
            "The stated matroid Chow rings satisfy Poincare duality and, under the theorem's hypotheses, Hard Lefschetz and Hodge-Riemann relations.",
            (
                "the matroid is loopless",
                "the Chow-ring/order-filter and strictly convex class hypotheses of the cited statements are retained",
            ),
            "The rank-two one-by-one Work-77 controls do not prove the general Hodge theorems or a new log-concavity theorem.",
        ),
    )


def source_obligations() -> tuple[SourceObligation, ...]:
    return ()


def _fc(order: tuple[str, ...], values: tuple[int, ...]) -> FaceCountSpec:
    return FaceCountSpec(order, values)


def object_manifest() -> tuple[ObjectRecord, ...]:
    none = DimensionSpec(convention="finite combinatorial object")
    assoc_dim = DimensionSpec(
        ambient_coordinates=6, lineality=3, reduced_ambient=3, intrinsic=3,
        convention="GKZ height space modulo affine functions",
    )
    trop_dim = DimensionSpec(
        ambient_coordinates=15, lineality=6, reduced_ambient=9, intrinsic=3,
        link=2, convention="Pluecker weight space modulo w_ij=a_i+a_j",
    )
    groebner_dim = DimensionSpec(
        ambient_coordinates=15, lineality=6, reduced_ambient=9, intrinsic=9,
        convention="complete Pluecker Groebner fan modulo lineality",
    )
    return (
        ObjectRecord(
            "hexagon-triangulations", "triangulations of the labelled convex hexagon",
            ObjectKind.FINITE_SET, none, cardinality=14, index_n=6,
            source_ids=("bfs-secondary-1990", "fz-cluster2-v2"),
            notes="all triangulations are regular for the convex polygon",
        ),
        ObjectRecord(
            "hexagon-flip-graph", "labelled hexagon flip graph",
            ObjectKind.GRAPH, none, vertex_count=14, edge_count=21, index_n=6,
            source_ids=("fz-cluster2-v2",),
            notes="the Work-40/53/55 graph with stable occurrence-level edges",
        ),
        ObjectRecord(
            "hexagon-gkz-associahedron", "Work-55 primal GKZ hexagon associahedron",
            ObjectKind.POLYTOPE, assoc_dim,
            face_counts=(
                _fc(("vertices", "edges", "facets"), (14, 21, 9)),
                _fc(("empty", "vertices", "edges", "facets", "whole"),
                    (1, 14, 21, 9, 1)),
                _fc(("pentagonal_facets", "square_facets"), (6, 3)),
            ),
            vertex_count=14, edge_count=21, index_n=6,
            convention="primal simple polytope; no global K-index",
            source_ids=("bfs-secondary-1990",),
            notes="one exact GKZ realization, not a Groebner or Chow quotient",
        ),
        ObjectRecord(
            "hexagon-secondary-normal-fan", "normal fan of the Work-55 GKZ associahedron",
            ObjectKind.FAN, assoc_dim,
            face_counts=(_fc(("rays", "two_cones", "maximal_cones"), (9, 21, 14)),),
            maximal_cones=14, index_n=6,
            source_ids=("bfs-secondary-1990",),
            notes="GKZ height coordinates; only combinatorial comparison to positive tropical data is currently allowed",
        ),
        ObjectRecord(
            "a3-cluster-complex", "type-A3 mutable cluster complex",
            ObjectKind.SIMPLICIAL_COMPLEX,
            DimensionSpec(intrinsic=2, convention="simplicial boundary dimension"),
            face_counts=(_fc(("vertices", "edges", "triangles"), (9, 21, 14)),),
            vertex_count=9, edge_count=21, index_n=6,
            convention="boundary of the polar associahedron",
            source_ids=("fz-cluster2-v2", "fz-ysystems-v1"),
            notes="nine mutable diagonals; six polygon boundary Pluecker coordinates are frozen coefficients",
        ),
        ObjectRecord(
            "a3-exchange-graph", "type-A3 exchange graph",
            ObjectKind.GRAPH, none, vertex_count=14, edge_count=21, index_n=6,
            source_ids=("fz-cluster2-v2",),
            notes="clusters are vertices and single mutations are edges",
        ),
        ObjectRecord(
            "positive-trop-gr26", "reduced positive tropical Gr(2,6)",
            ObjectKind.FAN, trop_dim,
            face_counts=(_fc(("maximal_three_cones",), (14,)),),
            maximal_cones=14, index_n=6,
            source_ids=("sw-positive-tropical-v1",),
            notes="the 14 cones are the cyclic planar-tree cones, not all tropical initial ideals",
        ),
        ObjectRecord(
            "full-trop-gr26", "reduced full tropical Gr(2,6)",
            ObjectKind.FAN, trop_dim,
            face_counts=(_fc(("link_vertices", "link_edges", "link_triangles"),
                             (25, 105, 105)),),
            maximal_cones=105, index_n=6,
            source_ids=("ss-tropical-grassmannian-v3",),
            notes="the labeled phylogenetic-tree fan",
        ),
        ObjectRecord(
            "plucker-gr26-grobner-fan", "full Groebner fan of the Gr(2,6) Pluecker ideal",
            ObjectKind.FAN, groebner_dim, index_n=6,
            source_ids=("ss-tropical-grassmannian-v3", "sw-positive-tropical-v1"),
            notes="complete nine-dimensional quotient ambient fan; no 14-cone count is assigned",
        ),
        ObjectRecord(
            "chow-gr26-torus", "Kapranov Chow quotient Gr(2,6)//H",
            ObjectKind.QUOTIENT,
            DimensionSpec(intrinsic=3, convention="complex algebraic dimension"),
            index_n=6, source_ids=("kapranov-chow-v1",),
            notes="the index-six Chow quotient, not the Work-55 polytope",
        ),
        ObjectRecord(
            "mbar06-complex", "complex stable-curve moduli space Mbar_(0,6)(C)",
            ObjectKind.MODULI_SPACE,
            DimensionSpec(intrinsic=3, convention="complex algebraic dimension"),
            index_n=6, source_ids=("kapranov-chow-v1",),
            notes="the compact complex Chow-quotient target; its real locus is a separate object",
        ),
        ObjectRecord(
            "m06-complex", "open complex moduli space M_(0,6)(C)",
            ObjectKind.MODULI_SPACE,
            DimensionSpec(intrinsic=3, convention="complex algebraic dimension"),
            index_n=6, source_ids=("kapranov-chow-v1",),
            notes="the smooth six-marked-curve locus used by open forgetful maps",
        ),
        ObjectRecord(
            "mbar06-real-chamber", "one closed real chamber of Mbar_(0,6)",
            ObjectKind.CHAMBER,
            DimensionSpec(intrinsic=3, convention="real manifold-with-corners dimension"),
            face_counts=(_fc(("vertices", "edges", "facets"), (14, 21, 9)),),
            index_n=6, convention="K5 in Devadoss's convention",
            source_ids=("devadoss-mosaic-v2",),
            notes="one chamber closure with associahedral face poset",
        ),
        ObjectRecord(
            "mbar06-real", "whole real moduli space Mbar_(0,6)(R)",
            ObjectKind.MODULI_SPACE,
            DimensionSpec(intrinsic=3, convention="real dimension"),
            chamber_count=60, index_n=6, source_ids=("devadoss-mosaic-v2",),
            notes="tiled by 60 chamber closures with boundary identifications",
        ),
        ObjectRecord(
            "mbar05-real-chamber", "one closed real chamber of Mbar_(0,5)",
            ObjectKind.CHAMBER,
            DimensionSpec(intrinsic=2, convention="real manifold-with-corners dimension"),
            face_counts=(_fc(("vertices", "edges"), (5, 5)),),
            index_n=5, convention="K4 in Devadoss's convention",
            source_ids=("devadoss-mosaic-v2",),
            notes="one pentagonal chamber",
        ),
        ObjectRecord(
            "mbar05-real", "whole real moduli space Mbar_(0,5)(R)",
            ObjectKind.MODULI_SPACE,
            DimensionSpec(intrinsic=2, convention="real dimension"),
            chamber_count=12, index_n=5, source_ids=("devadoss-mosaic-v2",),
            notes="tiled by 12 pentagons and not itself one pentagon",
        ),
        ObjectRecord(
            "m04-complex", "ordered complex moduli space M_(0,4)(C)",
            ObjectKind.MODULI_SPACE,
            DimensionSpec(intrinsic=1, convention="complex algebraic dimension"),
            index_n=4, source_ids=("kapranov-chow-v1",),
            notes="P1(C) minus the cross-ratio values 0,1,infinity",
        ),
        ObjectRecord(
            "mbar04-complex", "complex compactification Mbar_(0,4)(C)",
            ObjectKind.MODULI_SPACE,
            DimensionSpec(intrinsic=1, convention="complex algebraic dimension"),
            index_n=4, source_ids=("kapranov-chow-v1",),
            notes="P1(C), with 0,1,infinity retained as boundary points",
        ),
        ObjectRecord(
            "m04-real", "ordered real moduli space M_(0,4)(R)",
            ObjectKind.MODULI_SPACE,
            DimensionSpec(intrinsic=1, convention="real dimension"),
            chamber_count=3, index_n=4, source_ids=("devadoss-mosaic-v2",),
            notes="three real cross-ratio intervals; not the complex thrice-punctured parameter sphere",
        ),
        ObjectRecord(
            "work65-u24-quotient", "Work-65 represented U_(2,4)/PGL2 quotient",
            ObjectKind.QUOTIENT,
            DimensionSpec(intrinsic=1, convention="complex algebraic dimension"),
            index_n=4, source_ids=("kapranov-chow-v1",),
            notes="the implemented ordered open quotient with cross-ratio coordinate",
        ),
        ObjectRecord(
            "fixed-four-punctured-surface", "a fixed topological four-punctured sphere",
            ObjectKind.SURFACE,
            DimensionSpec(intrinsic=2, convention="real topological dimension"),
            index_n=4, source_ids=("fst-surface-clusters-v3",),
            notes="a surface whose local systems can be parametrized; not the M_(0,4) parameter curve",
        ),
        ObjectRecord(
            "four-punctured-pgl2-x-moduli",
            "Fock-Goncharov PGL2 X-moduli on a fixed four-punctured sphere",
            ObjectKind.MODULI_SPACE,
            DimensionSpec(
                intrinsic=6,
                convention="six ideal-triangulation X-coordinates for the fixed surface",
            ),
            index_n=4,
            source_ids=(
                "fock-goncharov-local-systems-v4",
                "fst-surface-clusters-v3",
            ),
            notes="fixed-surface framed-local-system moduli with rank-six cluster charts and infinitely many arcs; not the one-dimensional cross-ratio base",
        ),
        ObjectRecord(
            "work65-legendre-h1-slopes", "Work-65 primitive Legendre H1 slopes modulo sign",
            ObjectKind.LOCAL_SYSTEM,
            DimensionSpec(
                convention=(
                    "fiber rank is recorded in the object notes, not as a "
                    "geometric dimension"
                )
            ),
            index_n=4,
            source_ids=(),
            notes="an infinite local-system fiber built from rank-two integral H1, not a rank-one local system",
        ),
    )


def relation_manifest() -> tuple[DictionaryRelation, ...]:
    work55 = ("work-55.md", "apoly/polytope_invariants.py")
    work65 = ("work-65.md", "apoly/realization_scheme.py")
    return (
        DictionaryRelation(
            "triangulations-to-gkz-vertices", "hexagon-triangulations",
            "hexagon-gkz-associahedron", RelationKind.BIJECTION,
            EvidenceKind.REPLAYED_PROJECT_COMPUTATION,
            "The 14 labelled triangulations index the 14 GKZ vertices.",
            target_aspect=ObjectAspect.VERTEX_SET,
            project_artifacts=work55,
        ),
        DictionaryRelation(
            "flips-to-gkz-one-skeleton", "hexagon-flip-graph",
            "hexagon-gkz-associahedron", RelationKind.GRAPH_ISOMORPHISM,
            EvidenceKind.REPLAYED_PROJECT_COMPUTATION,
            "The 21 flips are exactly the 21 edges of the Work-55 polytope.",
            target_aspect=ObjectAspect.ONE_SKELETON,
            project_artifacts=work55,
        ),
        DictionaryRelation(
            "cluster-polar-duality", "a3-cluster-complex",
            "hexagon-gkz-associahedron", RelationKind.FACE_POSET_ANTI_ISOMORPHISM,
            EvidenceKind.COMPOSITE_IMPORTED_AND_REPLAYED,
            "The cluster complex is the boundary complex of the polar associahedron.",
            source_aspect=ObjectAspect.FACE_POSET,
            target_aspect=ObjectAspect.BOUNDARY_FACE_POSET,
            source_ids=("fz-cluster2-v2", "fz-ysystems-v1"),
            project_artifacts=work55,
            explicit_nonclaim="The ordered f-vectors (9,21,14) and (14,21,9) belong to dual objects, not one object.",
        ),
        DictionaryRelation(
            "flip-to-exchange", "hexagon-flip-graph", "a3-exchange-graph",
            RelationKind.GRAPH_ISOMORPHISM,
            EvidenceKind.IMPORTED_PRIMARY_THEOREM,
            "Polygon flips agree with type-A3 cluster mutations.",
            source_ids=("fz-cluster2-v2",),
        ),
        DictionaryRelation(
            "positive-to-secondary-combinatorics", "positive-trop-gr26",
            "hexagon-secondary-normal-fan", RelationKind.COMBINATORIAL_EQUIVALENCE,
            EvidenceKind.COMPOSITE_IMPORTED_AND_REPLAYED,
            "Both reduced fans have the type-A3 associahedral fan combinatorics.",
            source_ids=("sw-positive-tropical-v1", "bfs-secondary-1990"),
            project_artifacts=work55,
            explicit_nonclaim="No coordinate-linear fan isomorphism between the 15 Pluecker weights and six GKZ heights is asserted.",
        ),
        DictionaryRelation(
            "positive-in-full-grobner", "positive-trop-gr26",
            "plucker-gr26-grobner-fan", RelationKind.SUBFAN,
            EvidenceKind.IMPORTED_PRIMARY_THEOREM,
            "The positive tropical fan is a subfan of the Pluecker Groebner fan.",
            source_ids=("sw-positive-tropical-v1",),
        ),
        DictionaryRelation(
            "full-tropical-in-full-grobner", "full-trop-gr26",
            "plucker-gr26-grobner-fan", RelationKind.SUBFAN,
            EvidenceKind.IMPORTED_PRIMARY_THEOREM,
            "The tropical variety is a subfan of the Pluecker Groebner fan.",
            source_ids=("ss-tropical-grassmannian-v3",),
        ),
        DictionaryRelation(
            "positive-in-full-tropical", "positive-trop-gr26",
            "full-trop-gr26", RelationKind.SUBFAN,
            EvidenceKind.IMPORTED_PRIMARY_THEOREM,
            "The positive tropical fan is a subfan of the full tropical variety for the same Pluecker ideal.",
            source_ids=("sw-positive-tropical-v1",),
            explicit_nonclaim="The inclusion is strict: 14 cyclic planar maximal cones are not all 105 labelled-tree cones.",
        ),
        DictionaryRelation(
            "positive-versus-full-tropical", "positive-trop-gr26",
            "full-trop-gr26", RelationKind.STRICT_DISTINCTION,
            EvidenceKind.REJECTED_IDENTIFICATION,
            "The positive fan has 14 planar maximal cones while the full fan has 105 labelled-tree maximal cones.",
            source_ids=("sw-positive-tropical-v1", "ss-tropical-grassmannian-v3"),
        ),
        DictionaryRelation(
            "mbar06-chamber-associahedron", "mbar06-real-chamber",
            "hexagon-gkz-associahedron", RelationKind.FACE_POSET_ISOMORPHISM,
            EvidenceKind.COMPOSITE_IMPORTED_AND_REPLAYED,
            "One real chamber closure and the primal hexagon associahedron have isomorphic face posets.",
            source_aspect=ObjectAspect.FACE_POSET,
            target_aspect=ObjectAspect.FACE_POSET,
            source_ids=("devadoss-mosaic-v2",),
            project_artifacts=work55,
            explicit_nonclaim="The chamber is not identified with the particular GKZ coordinates.",
        ),
        DictionaryRelation(
            "mbar06-chamber-versus-whole", "mbar06-real-chamber",
            "mbar06-real", RelationKind.STRICT_DISTINCTION,
            EvidenceKind.REJECTED_IDENTIFICATION,
            "The whole real moduli space is tiled by 60 chambers and is not one associahedron.",
            source_ids=("devadoss-mosaic-v2",),
        ),
        DictionaryRelation(
            "kapranov-index-six", "chow-gr26-torus", "mbar06-complex",
            RelationKind.IMPORTED_ALGEBRAIC_ISOMORPHISM,
            EvidenceKind.IMPORTED_PRIMARY_THEOREM,
            "Kapranov identifies the index-six complex Chow quotient with the complex stable-curve moduli space Mbar_(0,6).",
            source_ids=("kapranov-chow-v1",),
            explicit_nonclaim="This relation does not map the Work-55 GKZ polytope onto the Chow quotient.",
        ),
        DictionaryRelation(
            "work65-cross-ratio", "work65-u24-quotient", "m04-complex",
            RelationKind.OPEN_SUBSPACE_ISOMORPHISM,
            EvidenceKind.REPLAYED_PROJECT_COMPUTATION,
            "The represented all-minors-nonzero ordered quotient is the cross-ratio line with 0,1,infinity removed.",
            project_artifacts=work65,
        ),
        DictionaryRelation(
            "m04-versus-surface-x-moduli", "m04-complex",
            "four-punctured-pgl2-x-moduli", RelationKind.STRICT_DISTINCTION,
            EvidenceKind.REJECTED_IDENTIFICATION,
            "M_(0,4) parametrizes varying four-marked curves; it is not the Fock-Goncharov PGL2 X-moduli space of framed local systems on one fixed four-punctured sphere.",
            source_ids=(
                "fock-goncharov-local-systems-v4",
                "fst-surface-clusters-v3",
            ),
        ),
        DictionaryRelation(
            "work65-rank-two-fiber", "work65-legendre-h1-slopes",
            "m04-complex", RelationKind.PLANNED_COMPARISON,
            EvidenceKind.PLANNED_MAP,
            "Work 76 will compare the rank-two Legendre Gauss-Manin fiber and its monodromy with a hypergeometric local system over M_(0,4).",
            project_artifacts=("work-65.md",),
            explicit_nonclaim="The existing local system is not rank one.",
        ),
        DictionaryRelation(
            "forget-six-to-four-open", "m06-complex", "m04-complex",
            RelationKind.PLANNED_COMPARISON,
            EvidenceKind.PLANNED_MAP,
            "Work 71 will construct the complex open forgetful maps retaining four markings.",
            source_ids=("kapranov-chow-v1",),
            explicit_nonclaim="A real chamber alone cannot generate the complex F2 monodromy of M_(0,4)(C), and GKZ coordinates are not cross ratios.",
        ),
        DictionaryRelation(
            "forget-six-to-four-compact", "mbar06-complex", "mbar04-complex",
            RelationKind.PLANNED_COMPARISON,
            EvidenceKind.PLANNED_MAP,
            "Work 71 will replay the stable-curve extension of the four-mark forgetful morphism.",
            source_ids=("kapranov-chow-v1",),
            explicit_nonclaim="Boundary points 0,1,infinity are not in the open Work-65 local-system base.",
        ),
    )


_STAGES: tuple[tuple[int, str, str, tuple[str, ...]], ...] = (
    (68, "detour contracts", "detour.object-source-dictionary",
     ("apoly/detour_dictionary.py", "detour-1.md", "detour-1-coverage.md", "theorem-ledger.json")),
    (69, "associahedral comparison gap", "defect.associahedral-comparison-gap",
     ("apoly/associahedral_gap.py",)),
    (70, "adjacent polygon gap", "defect.polygon-family-gap",
     ("apoly/polygon_gap.py",)),
    (71, "cluster tropical moduli bridge", "geometry.cluster-tropical-moduli-bridge",
     ("apoly/cluster_moduli_bridge.py",)),
    (72, "missing square coherence", "rewrite.missing-square-coherence",
     ("apoly/coherence_modulo.py",)),
    (73, "cellular topology and FI", "rewrite.cellular-fi-functoriality",
     ("apoly/cellular_topology.py", "apoly/rewrite_functoriality.py")),
    (74, "shared DAG EF and PIT", "complexity.shared-dag-ef-pit",
     ("apoly/circuit_polyhedra.py",)),
    (75, "Phi fiber refinement", "categorification.phi-fiber-refinement",
     ("apoly/phi_fiber_types.py", "apoly/boundary_moduli.py")),
    (76, "rank-two correspondence", "category.rank-two-correspondence",
     ("apoly/rank2_bridge.py",)),
    (77, "matroid Hodge rigidity", "incidence.matroid-hodge-rigidity",
     ("apoly/matroid_hodge_bridge.py",)),
    (78, "cross-lane capstone", "detour.cross-lane-capstone",
     ("apoly/detour_capstone.py", "theory-1.md", "detour-1-coverage.md", "theorem-ledger.json")),
)


def detour_stage_manifest() -> tuple[DetourStage, ...]:
    stems = (
        "detour_contracts", "associahedral_gap", "polygon_gap",
        "cluster_moduli", "coherence_modulo", "cellular_fi",
        "sharing_ef_pit", "phi_fibers", "rank2_bridge",
        "matroid_hodge", "detour_capstone",
    )
    result = tuple(
        DetourStage(
            work,
            title,
            f"experiments/exp{work + 15:02d}_{stem}.py",
            f"work-{work}.md",
            claim,
            artifacts,
        )
        for (work, title, claim, artifacts), stem in zip(_STAGES, stems)
    )
    if tuple(stage.work for stage in result) != tuple(range(68, 79)):
        raise AssertionError("Detour-1 stages must be contiguous Work 68--78")
    return result


def _manifest_payload(items: Iterable[object]) -> object:
    def encode(value: object) -> object:
        if isinstance(value, Enum):
            return value.value
        if hasattr(value, "__dataclass_fields__"):
            return {key: encode(item) for key, item in asdict(value).items()}
        if isinstance(value, dict):
            return {str(key): encode(item) for key, item in value.items()}
        if isinstance(value, (tuple, list)):
            return [encode(item) for item in value]
        return value
    return [encode(item) for item in items]


def _digest(sources: tuple[SourcePin, ...],
            obligations: tuple[SourceObligation, ...],
            objects: tuple[ObjectRecord, ...],
            relations: tuple[DictionaryRelation, ...],
            stages: tuple[DetourStage, ...]) -> str:
    payload = {
        "sources": _manifest_payload(sources),
        "source_obligations": _manifest_payload(obligations),
        "objects": _manifest_payload(objects),
        "relations": _manifest_payload(relations),
        "stages": _manifest_payload(stages),
    }
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def _duplicates(values: Iterable[str]) -> tuple[str, ...]:
    values = tuple(values)
    return tuple(sorted({value for value in values if values.count(value) != 1}))


def audit_dictionary(
    *,
    sources: tuple[SourcePin, ...] | None = None,
    obligations: tuple[SourceObligation, ...] | None = None,
    objects: tuple[ObjectRecord, ...] | None = None,
    relations: tuple[DictionaryRelation, ...] | None = None,
    stages: tuple[DetourStage, ...] | None = None,
) -> DictionaryAudit:
    sources = source_manifest() if sources is None else sources
    obligations = source_obligations() if obligations is None else obligations
    objects = object_manifest() if objects is None else objects
    relations = relation_manifest() if relations is None else relations
    stages = detour_stage_manifest() if stages is None else stages
    for value, name, kind in (
        (sources, "sources", SourcePin),
        (obligations, "source obligations", SourceObligation),
        (objects, "objects", ObjectRecord),
        (relations, "relations", DictionaryRelation),
        (stages, "stages", DetourStage),
    ):
        if type(value) is not tuple or any(type(item) is not kind for item in value):
            raise TypeError(f"{name} must be a tuple of exact {kind.__name__} records")

    errors: list[str] = []
    source_map = {item.identifier: item for item in sources}
    object_map = {item.identifier: item for item in objects}
    relation_map = {item.identifier: item for item in relations}
    for label, identifiers in (
        ("source", tuple(item.identifier for item in sources)),
        ("source obligation", tuple(item.identifier for item in obligations)),
        ("object", tuple(item.identifier for item in objects)),
        ("relation", tuple(item.identifier for item in relations)),
        ("stage claim", tuple(item.claim_id for item in stages)),
    ):
        for duplicate in _duplicates(identifiers):
            errors.append(f"duplicate {label} identifier: {duplicate}")

    obligation_ids = {item.identifier for item in obligations}
    if set(source_map) & obligation_ids:
        errors.append("source pins and unresolved obligations must be disjoint")

    # This is the frozen live Detour contract, not an extensible schema
    # validator.  Work 68 deliberately carried one source obligation; its
    # specified Work-76/77 resolution updated the canonical source tuple and
    # digest.  Exact tuple equality ensures that removing a required record,
    # adding a contradictory edge, or changing an unchecked field cannot pass
    # merely because a small headline subset still agrees.
    for label, observed, canonical in (
        ("source", sources, source_manifest()),
        ("source obligation", obligations, source_obligations()),
        ("object", objects, object_manifest()),
        ("relation", relations, relation_manifest()),
        ("stage", stages, detour_stage_manifest()),
    ):
        if observed != canonical:
            errors.append(f"{label} manifest differs from the frozen Work-68 contract")
    for item in objects:
        for source_id in item.source_ids:
            if source_id not in source_map:
                errors.append(f"object {item.identifier} has unknown source {source_id}")
    for item in relations:
        if item.source not in object_map or item.target not in object_map:
            errors.append(f"relation {item.identifier} has an unknown endpoint")
        for source_id in item.source_ids:
            if source_id in obligation_ids:
                errors.append(f"relation {item.identifier} uses unresolved source obligation {source_id}")
            elif source_id not in source_map:
                errors.append(f"relation {item.identifier} has unknown source {source_id}")

    def view_category(item: ObjectRecord, aspect: ObjectAspect) -> str | None:
        if aspect is ObjectAspect.WHOLE_OBJECT:
            return {
                ObjectKind.FINITE_SET: "set",
                ObjectKind.GRAPH: "graph",
                ObjectKind.FAN: "fan",
                ObjectKind.POLYTOPE: "polytope",
                ObjectKind.SIMPLICIAL_COMPLEX: "simplicial-complex",
                ObjectKind.MODULI_SPACE: "moduli-space",
                ObjectKind.CHAMBER: "chamber",
                ObjectKind.QUOTIENT: "quotient",
                ObjectKind.SURFACE: "surface",
                ObjectKind.LOCAL_SYSTEM: "local-system",
            }[item.kind]
        if aspect is ObjectAspect.VERTEX_SET \
                and item.kind in {
                    ObjectKind.GRAPH, ObjectKind.POLYTOPE,
                    ObjectKind.SIMPLICIAL_COMPLEX,
                }:
            return "set"
        if aspect is ObjectAspect.ONE_SKELETON \
                and item.kind in {
                    ObjectKind.POLYTOPE, ObjectKind.SIMPLICIAL_COMPLEX,
                }:
            return "graph"
        if aspect is ObjectAspect.FACE_POSET \
                and item.kind in {
                    ObjectKind.POLYTOPE, ObjectKind.SIMPLICIAL_COMPLEX,
                    ObjectKind.CHAMBER,
                }:
            return "face-poset"
        if aspect is ObjectAspect.BOUNDARY_FACE_POSET \
                and item.kind is ObjectKind.POLYTOPE:
            return "face-poset"
        return None

    signature = {
        RelationKind.BIJECTION: ("set", "set"),
        RelationKind.GRAPH_ISOMORPHISM: ("graph", "graph"),
        RelationKind.FACE_POSET_ISOMORPHISM: ("face-poset", "face-poset"),
        RelationKind.FACE_POSET_ANTI_ISOMORPHISM: (
            "face-poset", "face-poset"
        ),
        RelationKind.COMBINATORIAL_EQUIVALENCE: ("fan", "fan"),
        RelationKind.SUBFAN: ("fan", "fan"),
    }
    for item in relations:
        source = object_map.get(item.source)
        target = object_map.get(item.target)
        if source is None or target is None:
            continue
        source_view = view_category(source, item.source_aspect)
        target_view = view_category(target, item.target_aspect)
        if source_view is None or target_view is None:
            errors.append(f"relation {item.identifier} uses an invalid endpoint aspect")
            continue
        expected_signature = signature.get(item.kind)
        if expected_signature is not None \
                and (source_view, target_view) != expected_signature:
            errors.append(
                f"relation {item.identifier} has view signature "
                f"{source_view}->{target_view}, expected "
                f"{expected_signature[0]}->{expected_signature[1]}"
            )
        if item.kind in {
            RelationKind.IMPORTED_ALGEBRAIC_ISOMORPHISM,
            RelationKind.OPEN_SUBSPACE_ISOMORPHISM,
            RelationKind.PLANNED_COMPARISON,
            RelationKind.STRICT_DISTINCTION,
        } and (
            item.source_aspect is not ObjectAspect.WHOLE_OBJECT
            or item.target_aspect is not ObjectAspect.WHOLE_OBJECT
        ):
            errors.append(
                f"relation {item.identifier} must compare whole typed objects"
            )

    def counts(identifier: str, order: tuple[str, ...]) -> tuple[int, ...] | None:
        item = object_map.get(identifier)
        if item is None:
            return None
        for spec in item.face_counts:
            if spec.order == order:
                return spec.values
        return None

    exact_requirements = (
        (counts("hexagon-gkz-associahedron", ("vertices", "edges", "facets"))
         == (14, 21, 9), "primal associahedron standard f-vector must be (14,21,9)"),
        (object_map.get("hexagon-gkz-associahedron", ObjectRecord)
         is not ObjectRecord
         and object_map["hexagon-gkz-associahedron"].vertex_count == 14
         and object_map["hexagon-gkz-associahedron"].edge_count == 21,
         "primal stored vertex/edge counts must agree with its f-vector"),
        (counts("hexagon-gkz-associahedron",
                ("empty", "vertices", "edges", "facets", "whole"))
         == (1, 14, 21, 9, 1), "primal augmented f-vector must match Work 55"),
        (counts("hexagon-gkz-associahedron",
                ("pentagonal_facets", "square_facets")) == (6, 3),
         "the primal polytope must retain six pentagons and three squares"),
        (counts("a3-cluster-complex", ("vertices", "edges", "triangles"))
         == (9, 21, 14), "the dual cluster complex f-vector must be (9,21,14)"),
        (object_map.get("positive-trop-gr26", ObjectRecord) is not ObjectRecord
         and object_map["positive-trop-gr26"].maximal_cones == 14,
         "positive tropical Gr(2,6) must have 14 maximal cones"),
        (object_map.get("full-trop-gr26", ObjectRecord) is not ObjectRecord
         and object_map["full-trop-gr26"].maximal_cones == 105,
         "full tropical Gr(2,6) must have 105 maximal cones"),
        (counts("full-trop-gr26", ("link_vertices", "link_edges", "link_triangles"))
         == (25, 105, 105), "the full tropical link f-vector must be (25,105,105)"),
        (object_map.get("mbar06-real", ObjectRecord) is not ObjectRecord
         and object_map["mbar06-real"].chamber_count == 60,
         "Mbar_(0,6)(R) must retain 60 chambers"),
        (object_map.get("mbar05-real", ObjectRecord) is not ObjectRecord
         and object_map["mbar05-real"].chamber_count == 12,
         "Mbar_(0,5)(R) must retain 12 chambers"),
        (object_map.get("mbar05-real-chamber", ObjectRecord) is not ObjectRecord
         and object_map["mbar05-real-chamber"].dimensions.intrinsic == 2
         and counts("mbar05-real-chamber", ("vertices", "edges")) == (5, 5)
         and object_map["mbar05-real-chamber"].index_n == 5
         and object_map["mbar05-real-chamber"].convention
         == "K4 in Devadoss's convention",
         "the Mbar_(0,5) chamber must remain a pentagonal K4"),
        (object_map.get("work65-legendre-h1-slopes", ObjectRecord) is not ObjectRecord
         and "rank-two" in object_map["work65-legendre-h1-slopes"].notes
         and "not as a geometric dimension"
         in object_map["work65-legendre-h1-slopes"].dimensions.convention,
         "Work-65 local-system fiber must retain rank-two H1"),
    )
    errors.extend(message for condition, message in exact_requirements if not condition)

    expected_relation_contracts = {
        "cluster-polar-duality": (
            "a3-cluster-complex", "hexagon-gkz-associahedron",
            RelationKind.FACE_POSET_ANTI_ISOMORPHISM,
        ),
        "positive-to-secondary-combinatorics": (
            "positive-trop-gr26", "hexagon-secondary-normal-fan",
            RelationKind.COMBINATORIAL_EQUIVALENCE,
        ),
        "positive-versus-full-tropical": (
            "positive-trop-gr26", "full-trop-gr26",
            RelationKind.STRICT_DISTINCTION,
        ),
        "positive-in-full-tropical": (
            "positive-trop-gr26", "full-trop-gr26",
            RelationKind.SUBFAN,
        ),
        "mbar06-chamber-versus-whole": (
            "mbar06-real-chamber", "mbar06-real",
            RelationKind.STRICT_DISTINCTION,
        ),
        "kapranov-index-six": (
            "chow-gr26-torus", "mbar06-complex",
            RelationKind.IMPORTED_ALGEBRAIC_ISOMORPHISM,
        ),
        "m04-versus-surface-x-moduli": (
            "m04-complex", "four-punctured-pgl2-x-moduli",
            RelationKind.STRICT_DISTINCTION,
        ),
        "forget-six-to-four-open": (
            "m06-complex", "m04-complex", RelationKind.PLANNED_COMPARISON,
        ),
        "forget-six-to-four-compact": (
            "mbar06-complex", "mbar04-complex",
            RelationKind.PLANNED_COMPARISON,
        ),
    }
    for identifier, (expected_source, expected_target, expected_kind) \
            in expected_relation_contracts.items():
        item = relation_map.get(identifier)
        if item is None or (
            item.source, item.target, item.kind
        ) != (expected_source, expected_target, expected_kind):
            errors.append(
                f"relation {identifier} must be {expected_source} -> "
                f"{expected_target} with kind {expected_kind.value}"
            )

    if tuple(stage.work for stage in stages) != tuple(range(68, 79)):
        errors.append("detour stage works must be the contiguous range 68..78")
    if tuple(stage.experiment for stage in stages) != tuple(
        f"experiments/exp{work + 15:02d}_{stem}.py"
        for work, stem in zip(range(68, 79), (
            "detour_contracts", "associahedral_gap", "polygon_gap",
            "cluster_moduli", "coherence_modulo", "cellular_fi",
            "sharing_ef_pit", "phi_fibers", "rank2_bridge",
            "matroid_hodge", "detour_capstone",
        ))
    ):
        errors.append("detour experiments must be exactly exp83..exp93")

    return DictionaryAudit(
        len(objects), len(relations), len(sources), len(obligations), len(stages),
        _digest(sources, obligations, objects, relations, stages),
        tuple(sorted(errors)),
    )


def canonical_dictionary_digest() -> str:
    report = audit_dictionary()
    if not report.valid:
        raise AssertionError("the canonical Detour-1 dictionary is invalid")
    return report.digest
