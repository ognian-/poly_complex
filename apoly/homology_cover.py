"""The mod-2 homology cover of a certified surface fixture (charter P3).

For a closed surface fixture ``X`` with certified exact ``F_2`` homology
(``apoly.homology_labels``), this module constructs the cover belonging to
the subgroup ``ker(pi_1(X) -> H_1(X; F_2))`` — the *mod-2 homology cover* —
combinatorially, and certifies it as replayable data:

* **classifying labelling** — a deterministic spanning tree (BFS or DFS,
  frozen vertex order) turns every edge into a ``pi_1`` generator or a
  tree edge; the labelling ``lambda: E -> H_1(X; F_2)`` sends each
  non-tree edge to the certified class of the loop it closes (tree edges
  to zero).  Flatness (face sums vanish) is a *gate*, and the classifying
  property ``<lambda, z> = [z]`` is measured — exhaustively over the full
  cycle space by the experiment.
* **the cover** — sheets are ``H_1(X; F_2)`` elements; an edge ``e`` lifts
  from sheet ``s`` to sheet ``s + lambda(e)``; face lifts are genuine
  triangles *because* ``lambda`` is flat.  The cover is built as an honest
  ``SimplicialSurfaceFixture`` (closed-surface and circle-link screens run
  fail-closed), with every base simplex having exactly one lift per sheet.
* **the deck action** — sheet translations ``(v, s) -> (v, s + g)``: a
  freely-transitive regular action of ``(Z/2)^b1``, commuting with the
  projection; ``a``-edges switch ``g -> g + a`` (charter section 4).
* **the pullback labelling** — on the cover, ``lambda`` becomes exact with
  the sheet coordinate as potential (measured), while on the base it is
  non-exact with an explicit pairing witness — the resolution of the
  Work-2-2 section 4 finding, as data.

Work-26/29 supply the method precedent (2-complex covers from monodromy
data); Work-73 supplies the functoriality obligation, met here by explicit
transported labellings under basis change (verified, never silently
identified).  No ``Phi``, no move schema, no polynomial-equality oracle is
consulted anywhere in this module.
"""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from itertools import product
from typing import Sequence
import json

from apoly import homology_labels as hl
from apoly import homology_rewrite as hr

#: Frozen exhaustive scope: the cover has ``2^b1`` sheets.
MAX_SHEETS = 64


class HomologyCoverError(ValueError):
    """Fail-closed guard for every constructor and replay in this module."""


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

def require_sheet_scope(betti1: int) -> None:
    """Fail closed above the frozen ``2^MAX_SHEETS`` sheet scope."""
    if not isinstance(betti1, int) or betti1 < 0:
        raise HomologyCoverError("betti1 must be a nonnegative integer")
    if 1 << betti1 > MAX_SHEETS:
        raise HomologyCoverError(
            f"2^{betti1} sheets exceed the frozen scope 2^"
            f"{MAX_SHEETS.bit_length() - 1}"
        )


def _digest(payload: object) -> str:
    return sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()


def _xor_coords(a: Sequence[int], b: Sequence[int]) -> tuple[int, ...]:
    if len(a) != len(b):
        raise HomologyCoverError("coordinate tuples of different bases")
    return tuple(x ^ y for x, y in zip(a, b))


def dual_masks(
    fixture: hl.SimplicialSurfaceFixture, dual: hr.DualCocycles
) -> tuple[int, ...]:
    """Dual cocycles as edge bitmasks (fast coordinate pairing)."""
    if dual.fixture_name != fixture.name:
        raise HomologyCoverError("dual cocycles belong to a different fixture")
    return tuple(
        sum(1 << i for i, bit in enumerate(gamma) if bit) for gamma in dual.cocycles
    )


def coordinates_from_masks(masks: Sequence[int], cycle_mask: int) -> tuple[int, ...]:
    return tuple((g & cycle_mask).bit_count() & 1 for g in masks)


def spanning_parents(
    fixture: hl.SimplicialSurfaceFixture, mode: str = "bfs"
) -> tuple[int, ...]:
    """Deterministic spanning-tree parent table (root = smallest vertex).

    ``bfs`` explores the neighbor queue in ascending vertex order; ``dfs``
    commits the deepest discovery first with the same frozen order.  Both
    are spanning trees of the 1-skeleton; the labelling built on either
    one classifies the same cover (measured by the experiment via graph
    isomorphism of the two covers).
    """
    if mode not in ("bfs", "dfs"):
        raise HomologyCoverError(f"unknown tree mode {mode!r}")
    adjacency: dict[int, list[int]] = {v: [] for v in fixture.vertices}
    for a, b in fixture.edges:
        adjacency[a].append(b)
        adjacency[b].append(a)
    for v in adjacency:
        adjacency[v].sort()
    root = fixture.vertices[0]
    parents = [-1] * len(fixture.vertices)
    parents[root] = root
    frontier = [root]
    seen = {root}
    while frontier:
        if mode == "bfs":
            v = frontier.pop(0)
            order = frontier
        else:
            v = frontier.pop()
            order = frontier
        for w in adjacency[v]:
            if w not in seen:
                seen.add(w)
                parents[w] = v
                order.append(w)
    if len(seen) != len(fixture.vertices):
        raise HomologyCoverError("the 1-skeleton is disconnected")
    return tuple(parents)


# ---------------------------------------------------------------------------
# the classifying labelling
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class ClassifyingLabelling:
    """``lambda: E -> H_1(X; F_2)`` sending each edge to its monodromy.

    Tree edges (``parents`` replay) carry zero; each non-tree edge carries
    the certified ``H_1`` class of the fundamental-group generator loop it
    closes.  The labelling is *flat by measurement* (gate below), and is
    the classifying labelling in the measured sense that pairing it with
    any cycle returns that cycle's own class coordinates (the experiment
    measures this on the full cycle space).
    """

    fixture_name: str
    basis_names: tuple[str, ...]
    mode: str
    parents: tuple[int, ...]
    lambda_table: tuple[tuple[tuple[int, int], tuple[int, ...]], ...]
    tree_edges: tuple[tuple[int, int], ...]
    generator_edges: tuple[tuple[int, int], ...]
    digest: str

    # -- structure ---------------------------------------------------------
    def edge_set(self) -> tuple[tuple[int, int], ...]:
        return tuple(sorted(tuple(sorted(e)) for e, _ in self.lambda_table))

    def lam(self, edge: tuple[int, int]) -> tuple[int, ...]:
        table = {tuple(sorted(e)): value for e, value in self.lambda_table}
        key = tuple(sorted(edge))
        if key not in table:
            raise HomologyCoverError(f"lambda not defined on edge {key}")
        return table[key]

    def lambda_masks(
        self, fixture: hl.SimplicialSurfaceFixture
    ) -> tuple[int, ...]:
        """One edge bitmask per coordinate of ``lambda``."""
        if fixture.name != self.fixture_name:
            raise HomologyCoverError("labelling belongs to a different fixture")
        index = {edge: i for i, edge in enumerate(fixture.edges)}
        masks = [0] * len(self.basis_names)
        for edge, value in self.lambda_table:
            key = tuple(sorted(edge))
            for c, bit in enumerate(value):
                if bit:
                    masks[c] |= 1 << index[key]
        return tuple(masks)

    def pairing_with_mask(self, masks: Sequence[int], cycle_mask: int) -> tuple[int, ...]:
        return coordinates_from_masks(masks, cycle_mask)

    # -- gates -------------------------------------------------------------
    def flatness_faces(
        self, fixture: hl.SimplicialSurfaceFixture
    ) -> tuple[tuple[tuple[int, int, int], tuple[int, ...]], ...]:
        """Face-by-face sums; a nonempty offender list fails the gate."""
        bad: list[tuple[int, int, int]] = []
        sums: list[tuple[tuple[int, int, int], tuple[int, ...]]] = []
        for face in fixture.triangles:
            total: tuple[int, ...] = (0,) * len(self.basis_names)
            for a, b in ((face[0], face[1]), (face[1], face[2]), (face[0], face[2])):
                total = _xor_coords(total, self.lam((a, b)))
            sums.append((face, total))
            if any(total):
                bad.append(face)
        if bad:
            raise HomologyCoverError(
                f"flatness failed on faces {bad}: a non-flat labelling cannot "
                "define a cover (anti-forgery gate P3-G1)"
            )
        return tuple(sums)

    def as_edge_labelling(
        self, fixture: hl.SimplicialSurfaceFixture
    ) -> hl.EdgeLambdaLabelling:
        """The same labelling as a Work-2-2 ``EdgeLambdaLabelling`` object.

        Reuses that module's flatness gate and exactness certificate (an
        independent in-lineage engine).  Fails closed for ``b1 = 0``
        fixtures, where the trivial basis cannot be named.
        """
        if not self.basis_names:
            raise HomologyCoverError(
                "b1 = 0 fixtures have no named basis; the labelling is the "
                "empty one and is replayed in-place"
            )
        basis = hl.F2Basis(self.basis_names, f"H_1({fixture.name}; F_2)")
        return hl.EdgeLambdaLabelling(
            basis=basis,
            vertices=tuple((v, hl.VertexKind.SEMANTIC) for v in fixture.vertices),
            edges=tuple(fixture.edges),
            faces=tuple(fixture.triangles),
            lambda_values=tuple(
                (edge, value) for edge, value in sorted(self.lambda_table)
            ),
            name=f"classifying labelling of {fixture.name}",
        )

    # -- replay ------------------------------------------------------------
    def verifies(
        self,
        fixture: hl.SimplicialSurfaceFixture,
        dual: hr.DualCocycles,
    ) -> bool:
        if fixture.name != self.fixture_name:
            return False
        if len(self.parents) != len(fixture.vertices):
            return False
        if self.edge_set() != fixture.edges:
            return False
        masks = dual_masks(fixture, dual)
        index = {edge: i for i, edge in enumerate(fixture.edges)}
        # replay the spanning tree
        tree = []
        for v, p in enumerate(self.parents):
            if v == fixture.vertices[0]:
                if p != v:
                    return False
                continue
            key = tuple(sorted((v, p)))
            if key not in index:
                return False
            tree.append(key)
        if len(set(tree)) != len(fixture.vertices) - 1:
            return False
        if set(tree) != {tuple(sorted(e)) for e in self.tree_edges}:
            return False
        # replay path masks from the frozen parent table
        def path_mask(v: int) -> int:
            mask = 0
            root = fixture.vertices[0]
            while v != root:
                p = self.parents[v]
                mask ^= 1 << index[tuple(sorted((v, p)))]
                v = p
            return mask

        for edge, value in self.lambda_table:
            key = tuple(sorted(edge))
            if key in {tuple(sorted(e)) for e in self.tree_edges}:
                if any(value):
                    return False
                continue
            z_mask = path_mask(edge[0]) ^ path_mask(edge[1]) ^ (1 << index[key])
            if tuple((g & z_mask).bit_count() & 1 for g in masks) != tuple(value):
                return False
        try:
            self.flatness_faces(fixture)
        except HomologyCoverError:
            return False
        if set(map(tuple, map(sorted, self.generator_edges))) != (
            set(fixture.edges) - {tuple(sorted(e)) for e in self.tree_edges}
        ):
            return False
        payload = (
            self.fixture_name,
            self.basis_names,
            self.mode,
            self.parents,
            tuple(sorted(self.lambda_table)),
            tuple(sorted(map(tuple, map(sorted, self.tree_edges)))),
            tuple(sorted(map(tuple, map(sorted, self.generator_edges)))),
        )
        return _digest(payload) == self.digest


def classify_labelling(
    fixture: hl.SimplicialSurfaceFixture,
    homology: hl.F2HomologyCertificate,
    dual: hr.DualCocycles,
    mode: str = "bfs",
) -> ClassifyingLabelling:
    """Build the classifying labelling on a deterministic spanning tree."""
    if not homology.verifies(fixture):
        raise HomologyCoverError("the homology certificate does not replay")
    if dual.fixture_name != fixture.name:
        raise HomologyCoverError("dual cocycles belong to a different fixture")
    basis_names = tuple(name for name, _ in homology.basis_cycles)
    require_sheet_scope(len(basis_names))
    parents = spanning_parents(fixture, mode)
    index = {edge: i for i, edge in enumerate(fixture.edges)}
    root = fixture.vertices[0]

    def path_mask(v: int) -> int:
        mask = 0
        while v != root:
            p = parents[v]
            mask ^= 1 << index[tuple(sorted((v, p)))]
            v = p
        return mask

    masks = dual_masks(fixture, dual)
    tree_edges: set[tuple[int, int]] = set()
    for v, p in enumerate(parents):
        if v != root:
            tree_edges.add(tuple(sorted((v, p))))
    table: list[tuple[tuple[int, int], tuple[int, ...]]] = []
    generators: list[tuple[int, int]] = []
    for edge in fixture.edges:
        key = tuple(sorted(edge))
        if key in tree_edges:
            table.append((key, (0,) * len(basis_names)))
            continue
        z_mask = path_mask(edge[0]) ^ path_mask(edge[1]) ^ (1 << index[key])
        value = tuple((g & z_mask).bit_count() & 1 for g in masks)
        table.append((key, value))
        generators.append(key)
    labelling = ClassifyingLabelling(
        fixture_name=fixture.name,
        basis_names=basis_names,
        mode=mode,
        parents=parents,
        lambda_table=tuple(sorted(table)),
        tree_edges=tuple(sorted(tree_edges)),
        generator_edges=tuple(sorted(generators)),
        digest="",
    )
    payload = (
        labelling.fixture_name,
        labelling.basis_names,
        labelling.mode,
        labelling.parents,
        tuple(sorted(labelling.lambda_table)),
        tuple(sorted(map(tuple, map(sorted, labelling.tree_edges)))),
        tuple(sorted(map(tuple, map(sorted, labelling.generator_edges)))),
    )
    object.__setattr__(labelling, "digest", _digest(payload))
    labelling.flatness_faces(fixture)  # gate P3-G1: no cover from a non-flat lambda
    if not labelling.verifies(fixture, dual):
        raise HomologyCoverError("the classifying labelling failed replay")
    return labelling


# ---------------------------------------------------------------------------
# the cover
# ---------------------------------------------------------------------------

def sheet_space(basis_names: Sequence[str]) -> tuple[tuple[int, ...], ...]:
    """All ``H_1(X; F_2)`` elements as sorted coordinate tuples (sheets)."""
    require_sheet_scope(len(basis_names))
    return tuple(sorted(product((0, 1), repeat=len(basis_names))))


@dataclass(frozen=True)
class HomologyCoverData:
    """The mod-2 homology cover as a certified cell-lifted surface fixture."""

    base_name: str
    n_sheets: int
    sheets: tuple[tuple[int, ...], ...]
    cover: hl.SimplicialSurfaceFixture
    vertex_sheets: tuple[tuple[int, int], ...]  # cover vid -> (base vid, sheet idx)
    edge_lifts: tuple[tuple[int, int, tuple[int, int]], ...]  # (base idx, sheet, edge)
    face_lifts: tuple[tuple[int, int, tuple[int, int, int]], ...]
    digests: tuple[str, ...]

    # -- projection --------------------------------------------------------
    def base_vertex(self, cover_vid: int) -> int:
        return self.vertex_sheets[cover_vid][0]

    def base_edge(self, cover_edge: tuple[int, int]) -> tuple[int, int]:
        key = tuple(sorted(cover_edge))
        a, b = key
        return tuple(sorted((self.base_vertex(a), self.base_vertex(b))))

    def base_face(self, cover_face: tuple[int, int, int]) -> tuple[int, int, int]:
        return tuple(sorted(self.base_vertex(v) for v in cover_face))

    # -- structure ---------------------------------------------------------
    def sheet_coordinates(self, cover_vid: int) -> tuple[int, ...]:
        return self.sheets[self.vertex_sheets[cover_vid][1]]

    # -- replay ------------------------------------------------------------
    def verifies(
        self,
        fixture: hl.SimplicialSurfaceFixture,
        labelling: ClassifyingLabelling,
    ) -> bool:
        if fixture.name != self.base_name:
            return False
        sheets = sheet_space(labelling.basis_names)
        if sheets != self.sheets or len(sheets) != self.n_sheets:
            return False
        sheet_index = {s: i for i, s in enumerate(sheets)}
        root = fixture.vertices[0]
        # replay vertices
        if self.vertex_sheets != tuple(
            (v, sheet_index[s]) for v in fixture.vertices for s in sheets
        ):
            return False
        if self.vertex_sheets and self.vertex_sheets[0][0] != root:
            return False
        # replay edge lifts from lambda
        expected_edges: list[tuple[int, int, tuple[int, int]]] = []
        for i, (a, b) in enumerate(fixture.edges):
            value = labelling.lam((a, b))
            for s in sheets:
                t = _xor_coords(s, value)
                x = a * self.n_sheets + sheet_index[s]
                y = b * self.n_sheets + sheet_index[t]
                expected_edges.append((i, sheet_index[s], tuple(sorted((x, y)))))
        if tuple(sorted(expected_edges)) != tuple(sorted(self.edge_lifts)):
            return False
        # replay face lifts from lambda (genuine triangles iff lambda is flat)
        expected_faces: list[tuple[int, int, tuple[int, int, int]]] = []
        for k, (x, y, z) in enumerate(fixture.triangles):
            for s in sheets:
                sx = sheet_index[s]
                sy = sheet_index[_xor_coords(s, labelling.lam((x, y)))]
                sz = sheet_index[_xor_coords(s, labelling.lam((x, z)))]
                expected_faces.append(
                    (k, sx, tuple(sorted((
                        x * self.n_sheets + sx,
                        y * self.n_sheets + sy,
                        z * self.n_sheets + sz,
                    ))))
                )
        if tuple(sorted(expected_faces)) != tuple(sorted(self.face_lifts)):
            return False
        # the cover fixture is an honest closed surface, cell counts multiply
        if not (self.cover.is_closed_surface() and self.cover.all_links_circles()):
            return False
        if len(self.cover.vertices) != self.n_sheets * len(fixture.vertices):
            return False
        if len(self.cover.edges) != self.n_sheets * len(fixture.edges):
            return False
        if len(self.cover.triangles) != self.n_sheets * len(fixture.triangles):
            return False
        if self.cover.euler_characteristic() != self.n_sheets * (
            fixture.euler_characteristic()
        ):
            return False
        # every base simplex has exactly n_sheets lifts (covering replay)
        edge_count: dict[tuple[int, int], int] = {}
        for _, _, edge in self.edge_lifts:
            edge_count[self.base_edge(edge)] = edge_count.get(self.base_edge(edge), 0) + 1
        if any(edge_count.get(e, 0) != self.n_sheets for e in fixture.edges):
            return False
        face_count: dict[tuple[int, int, int], int] = {}
        for _, _, face in self.face_lifts:
            face_count[self.base_face(face)] = face_count.get(self.base_face(face), 0) + 1
        if any(face_count.get(f, 0) != self.n_sheets for f in fixture.triangles):
            return False
        digests = (
            _digest(self.cover.vertices),
            _digest(self.cover.edges),
            _digest(self.cover.triangles),
            _digest(tuple(sorted(self.edge_lifts))),
            _digest(tuple(sorted(self.face_lifts))),
        )
        return digests == self.digests


def build_homology_cover(
    fixture: hl.SimplicialSurfaceFixture,
    labelling: ClassifyingLabelling,
) -> HomologyCoverData:
    """Construct the cover; every screen runs fail-closed."""
    if labelling.fixture_name != fixture.name:
        raise HomologyCoverError("the labelling belongs to a different fixture")
    # gate P3-G1: a non-flat labelling has no cover (face lifts would fail
    # to close); refuse before constructing any cells
    labelling.flatness_faces(fixture)
    sheets = sheet_space(labelling.basis_names)
    n = len(sheets)
    sheet_index = {s: i for i, s in enumerate(sheets)}
    vertex_sheets = tuple((v, sheet_index[s]) for v in fixture.vertices for s in sheets)
    edges: list[tuple[int, int]] = []
    edge_lifts: list[tuple[int, int, tuple[int, int]]] = []
    for i, (a, b) in enumerate(fixture.edges):
        value = labelling.lam((a, b))
        for s in sheets:
            t = _xor_coords(s, value)
            x = a * n + sheet_index[s]
            y = b * n + sheet_index[t]
            key = tuple(sorted((x, y)))
            if key in {(tuple(sorted(e))) for e in edges}:
                raise HomologyCoverError(
                    f"edge lift collision on base edge {(a, b)}: the cover is "
                    "not a simplicial complex"
                )
            edges.append(key)
            edge_lifts.append((i, sheet_index[s], key))
    faces: list[tuple[int, int, int]] = []
    face_lifts: list[tuple[int, int, tuple[int, int, int]]] = []
    for k, (x, y, z) in enumerate(fixture.triangles):
        for s in sheets:
            sx = sheet_index[s]
            sy = sheet_index[_xor_coords(s, labelling.lam((x, y)))]
            sz = sheet_index[_xor_coords(s, labelling.lam((x, z)))]
            lift = tuple(sorted((
                x * n + sx,
                y * n + sy,
                z * n + sz,
            )))
            if len(set(lift)) != 3:
                raise HomologyCoverError(
                    f"face lift degenerated on base face {(x, y, z)}: the "
                    "labelling is not flat (gate P3-G1)"
                )
            if lift in faces:
                raise HomologyCoverError(
                    f"face lift collision on base face {(x, y, z)}"
                )
            faces.append(lift)
            face_lifts.append((k, sx, lift))
    cover = hl.SimplicialSurfaceFixture(
        name=f"{fixture.name} -- mod-2 homology cover ({n} sheets)",
        vertices=tuple(range(len(vertex_sheets))),
        edges=tuple(sorted(edges)),
        triangles=tuple(sorted(faces)),
    )
    if not (cover.is_closed_surface() and cover.all_links_circles()):
        raise HomologyCoverError("the constructed cover failed its surface screens")
    if cover.euler_characteristic() != n * fixture.euler_characteristic():
        raise HomologyCoverError("Euler characteristic does not multiply")
    data = HomologyCoverData(
        base_name=fixture.name,
        n_sheets=n,
        sheets=sheets,
        cover=cover,
        vertex_sheets=vertex_sheets,
        edge_lifts=tuple(sorted(edge_lifts)),
        face_lifts=tuple(sorted(face_lifts)),
        digests=(),
    )
    digests = (
        _digest(data.cover.vertices),
        _digest(data.cover.edges),
        _digest(data.cover.triangles),
        _digest(tuple(sorted(data.edge_lifts))),
        _digest(tuple(sorted(data.face_lifts))),
    )
    object.__setattr__(data, "digests", digests)
    if not data.verifies(fixture, labelling):
        raise HomologyCoverError("the constructed cover failed replay")
    return data


# ---------------------------------------------------------------------------
# the deck action
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class DeckAction:
    """Sheet translations ``(v, s) -> (v, s + g)`` as vertex permutations."""

    fixture_name: str
    n_sheets: int
    permutations: tuple[tuple[int, ...], ...]  # per deck element, cover vids
    digest: str

    def verifies(self, cover: HomologyCoverData) -> bool:
        if cover.base_name != self.fixture_name:
            return False
        n = cover.n_sheets
        if len(self.permutations) != n:
            return False
        sheet_index = {s: i for i, s in enumerate(cover.sheets)}
        # each permutation is the vertex map (v, s) -> (v, s + g) for its g
        for gi, perm in enumerate(self.permutations):
            if sorted(perm) != list(range(len(perm))):
                return False
            g = cover.sheets[gi]
            for vid, (v, si) in enumerate(cover.vertex_sheets):
                t = _xor_coords(cover.sheets[si], g)
                if perm[vid] != v * n + sheet_index[t]:
                    return False
        # free: no nonidentity deck element fixes any vertex
        for gi, perm in enumerate(self.permutations):
            if gi != 0 and any(perm[vid] == vid for vid in range(len(perm))):
                return False
        # transitive on every fiber {v} x sheets
        root_base = cover.vertex_sheets[0][0]
        fiber = [vid for vid, (v, _) in enumerate(cover.vertex_sheets) if v == root_base]
        if len(fiber) != n:
            return False
        # transitive: the full deck group carries any sheet of the fiber to
        # every other (a single permutation has order <= 2, so orbits of one
        # element are NOT the right test for n > 2)
        orbit = {perm[fiber[0]] for perm in self.permutations}
        if orbit != set(fiber):
            return False
        # group law: sigma_g . sigma_h = sigma_{g + h}
        for gi, pg in enumerate(self.permutations):
            for hj, ph in enumerate(self.permutations):
                target = _xor_coords(cover.sheets[gi], cover.sheets[hj])
                ti = sheet_index[target]
                composed = tuple(pg[ph[vid]] for vid in range(len(pg)))
                if composed != self.permutations[ti]:
                    return False
        payload = (
            self.fixture_name,
            self.n_sheets,
            self.permutations,
        )
        return _digest(payload) == self.digest


def deck_action(cover: HomologyCoverData) -> DeckAction:
    sheet_index = {s: i for i, s in enumerate(cover.sheets)}
    n = cover.n_sheets
    permutations = []
    for g in cover.sheets:
        perm = [0] * len(cover.vertex_sheets)
        for vid, (v, si) in enumerate(cover.vertex_sheets):
            t = _xor_coords(cover.sheets[si], g)
            perm[vid] = v * n + sheet_index[t]
        permutations.append(tuple(perm))
    action = DeckAction(
        fixture_name=cover.base_name,
        n_sheets=n,
        permutations=tuple(permutations),
        digest="",
    )
    object.__setattr__(
        action, "digest", _digest((action.fixture_name, action.n_sheets, action.permutations))
    )
    if not action.verifies(cover):
        raise HomologyCoverError("the deck action failed replay")
    return action


def deck_preserves_cells(
    cover: HomologyCoverData, action: DeckAction
) -> bool:
    """The deck action is a simplicial automorphism commuting with the cover.

    Measured content: every deck element maps cover edges to cover edges and
    faces to faces, and the projection is unchanged (``p . sigma = p``).
    """
    edges = set(cover.cover.edges)
    faces = set(cover.cover.triangles)
    for perm in action.permutations:
        for a, b in cover.cover.edges:
            image = tuple(sorted((perm[a], perm[b])))
            if image not in edges:
                return False
            if cover.base_edge(image) != cover.base_edge((a, b)):
                return False
        for x, y, z in cover.cover.triangles:
            image = tuple(sorted((perm[x], perm[y], perm[z])))
            if image not in faces:
                return False
            if cover.base_face(image) != cover.base_face((x, y, z)):
                return False
    return True


# ---------------------------------------------------------------------------
# walks, lifts, doubled lifts
# ---------------------------------------------------------------------------

def walk_of_cycle(
    fixture: hl.SimplicialSurfaceFixture, cycle_edges: Sequence[tuple[int, int]]
) -> tuple[int, ...]:
    """A closed vertex walk through a cycle edge subset (fail-closed).

    Every vertex of a cycle subset has even degree in the subset; the walk
    follows, at each step, the one other cycle edge at the current vertex.
    """
    subset = {tuple(sorted(e)) for e in cycle_edges}
    adjacency: dict[int, list[int]] = {}
    for a, b in subset:
        adjacency.setdefault(a, []).append(b)
        adjacency.setdefault(b, []).append(a)
    for v, neighbors in adjacency.items():
        if len(neighbors) != 2:
            raise HomologyCoverError(
                f"the cycle subset is not a simple closed walk at vertex {v}"
            )
    start = min(adjacency)
    walk = [start]
    prev = None
    current = start
    while True:
        nxt = adjacency[current][0] if adjacency[current][0] != prev else adjacency[current][1]
        if nxt == start:
            walk.append(start)
            return tuple(walk)
        walk.append(nxt)
        prev, current = current, nxt
        if len(walk) > len(subset) + 1:
            raise HomologyCoverError("walk following failed to close")


def lift_walk(
    cover: HomologyCoverData,
    labelling: ClassifyingLabelling,
    walk: Sequence[int],
    start_sheet: tuple[int, ...],
) -> tuple[tuple[int, int], ...]:
    """Lift a base vertex walk from one sheet, edge lift by edge lift.

    Returns the sequence of ``(vertex, sheet)`` pairs of the lifted walk;
    the walk closes iff the monodromy ``<lambda, walk>`` vanishes.
    """
    sheet_index = {s: i for i, s in enumerate(cover.sheets)}
    n = cover.n_sheets
    pairs = [(walk[0], start_sheet)]
    sheet = start_sheet
    for a, b in zip(walk, walk[1:]):
        sheet = _xor_coords(sheet, labelling.lam((a, b)))
        pairs.append((b, sheet))
    return tuple((v * n + sheet_index[s], s) for v, s in pairs)


def doubled_lift(
    cover: HomologyCoverData,
    labelling: ClassifyingLabelling,
    walk: Sequence[int],
) -> tuple[tuple[int, int], ...]:
    """Traverse the lifted walk twice: a closed cover cycle.

    The first pass ends on sheet ``<lambda, walk>``; the second returns to
    the start sheet, so the union of both lifted edge sets is a closed
    1-cycle of the cover (the Work-72 doubled traversal, realized as cover
    data).
    """
    first = lift_walk(cover, labelling, walk, cover.sheets[0])
    end_sheet = first[-1][1]
    second = lift_walk(cover, labelling, walk, end_sheet)
    if second[-1][1] != cover.sheets[0]:
        raise HomologyCoverError("the doubled walk did not close")
    # `first`/`second` already hold cover vertex ids; collect the walked edges
    edges: set[tuple[int, int]] = set()
    for (a, _sa), (b, _sb) in zip(first, first[1:]):
        edges.add(tuple(sorted((a, b))))
    for (a, _sa), (b, _sb) in zip(second, second[1:]):
        edges.add(tuple(sorted((a, b))))
    return tuple(sorted(edges))


def named_cover_cycles(
    fixture: hl.SimplicialSurfaceFixture,
    homology: hl.F2HomologyCertificate,
    cover: HomologyCoverData,
    labelling: ClassifyingLabelling,
) -> tuple[tuple[str, tuple[tuple[int, int], ...]], ...]:
    """Doubled lifts of the certified base basis cycles, as cover edge sets.

    These are the named ``H_1`` basis cycles offered to the homology engine
    for the *cover* (each is an explicit edge subset; no selection oracle).
    """
    named: list[tuple[str, tuple[tuple[int, int], ...]]] = []
    for name, vector in homology.basis_cycles:
        mask = sum(1 << i for i, bit in enumerate(vector) if bit)
        cycle_edges = hr.edges_of_mask(fixture, mask)
        walk = walk_of_cycle(fixture, cycle_edges)
        doubled = doubled_lift(cover, labelling, walk)
        named.append((f"double({name})", doubled))
    return tuple(named)


# ---------------------------------------------------------------------------
# pullback exactness and functorial transport
# ---------------------------------------------------------------------------

def pullback_labelling(
    cover: HomologyCoverData,
    labelling: ClassifyingLabelling,
    fixture: hl.SimplicialSurfaceFixture,
) -> hl.EdgeLambdaLabelling:
    """``lambda~(e~) = lambda(p(e~))`` on the cover (Work-2-2 engine object)."""
    if not labelling.basis_names:
        raise HomologyCoverError("b1 = 0 fixtures carry no pullback labelling")
    basis = hl.F2Basis(labelling.basis_names, f"H_1({fixture.name}; F_2)")
    values = []
    for edge in cover.cover.edges:
        values.append((edge, labelling.lam(cover.base_edge(edge))))
    return hl.EdgeLambdaLabelling(
        basis=basis,
        vertices=tuple((v, hl.VertexKind.SEMANTIC) for v in cover.cover.vertices),
        edges=tuple(cover.cover.edges),
        faces=tuple(cover.cover.triangles),
        lambda_values=tuple(values),
        name=f"pullback labelling of {cover.cover.name}",
    )


def sheet_potential(
    cover: HomologyCoverData, exact: hl.ExactnessCertificate
) -> bool:
    """The exactness witness is the sheet coordinate (up to one constant)."""
    if exact.kind is not hl.ExactnessKind.EXACT:
        return False
    g = dict(exact.g_witness)
    if sorted(g) != list(range(len(cover.vertex_sheets))):
        # malformed or partial potential (e.g. a forged EXACT payload that
        # still carries no witness): fail closed
        return False
    g0 = g[0]
    s0 = cover.sheet_coordinates(0)
    for vid in range(len(cover.vertex_sheets)):
        difference = _xor_coords(g[vid], g0)
        expected = _xor_coords(cover.sheet_coordinates(vid), s0)
        if difference != expected:
            return False
    return True


def transported_labelling(
    labelling: ClassifyingLabelling,
    matrix: Sequence[Sequence[int]],
    new_names: Sequence[str],
) -> ClassifyingLabelling:
    """Transport the labelling under a basis change ``M`` (Work-73 duty).

    ``lambda' = M . lambda`` with renamed basis; the cover and deck data
    transport accordingly (the experiment verifies the cover cells are
    carried bijectively by ``(v, s) -> (v, M s)`` and the deck tables are
    conjugate — relabelling is verified functoriality, never a silent
    identification).
    """
    rank = len(labelling.basis_names)
    if len(matrix) != rank or any(len(row) != rank for row in matrix):
        raise HomologyCoverError("the change-of-basis matrix has the wrong shape")
    if rank == 0:
        raise HomologyCoverError("nothing to transport on a b1 = 0 fixture")
    # invertibility over F_2 by exact elimination (any rank, no shortcut)
    rows = [list(row) for row in matrix]
    top = 0
    for col in range(rank):
        pivot = next((r for r in range(top, rank) if rows[r][col]), None)
        if pivot is None:
            continue
        rows[top], rows[pivot] = rows[pivot], rows[top]
        for r in range(rank):
            if r != top and rows[r][col]:
                rows[r] = [a ^ b for a, b in zip(rows[r], rows[top])]
        top += 1
    if top != rank:
        raise HomologyCoverError("the change-of-basis matrix is not invertible")
    table = []
    for edge, value in labelling.lambda_table:
        new_value = tuple(
            sum(matrix[r][c] * value[c] for c in range(rank)) & 1
            for r in range(rank)
        )
        table.append((edge, new_value))
    return ClassifyingLabelling(
        fixture_name=labelling.fixture_name,
        basis_names=tuple(new_names),
        mode=labelling.mode,
        parents=labelling.parents,
        lambda_table=tuple(sorted(table)),
        tree_edges=labelling.tree_edges,
        generator_edges=labelling.generator_edges,
        digest="",
    )


# ---------------------------------------------------------------------------
# one-shot certificate
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class HomologyCoverCertificate:
    """Everything above in one replayable payload."""

    labelling: ClassifyingLabelling
    cover: HomologyCoverData
    deck: DeckAction
    cells_preserved: bool
    orientable_cover: bool
    digests: tuple[str, ...]

    def verifies(
        self,
        fixture: hl.SimplicialSurfaceFixture,
        homology: hl.F2HomologyCertificate,
        dual: hr.DualCocycles,
    ) -> bool:
        if not self.labelling.verifies(fixture, dual):
            return False
        if not self.cover.verifies(fixture, self.labelling):
            return False
        if not self.deck.verifies(self.cover):
            return False
        if not self.cells_preserved or not deck_preserves_cells(self.cover, self.deck):
            return False
        if self.orientable_cover != self.cover.cover.orientable():
            return False
        payload = (
            self.labelling.digest,
            self.cover.digests,
            self.deck.digest,
            self.cells_preserved,
            self.orientable_cover,
        )
        return _digest(payload) == self.digests[0]


def homology_cover(
    fixture: hl.SimplicialSurfaceFixture,
    homology: hl.F2HomologyCertificate,
    dual: hr.DualCocycles,
    mode: str = "bfs",
) -> HomologyCoverCertificate:
    """Classify, cover, deck: the full certificate, fail-closed."""
    labelling = classify_labelling(fixture, homology, dual, mode=mode)
    cover = build_homology_cover(fixture, labelling)
    deck = deck_action(cover)
    certificate = HomologyCoverCertificate(
        labelling=labelling,
        cover=cover,
        deck=deck,
        cells_preserved=deck_preserves_cells(cover, deck),
        orientable_cover=cover.cover.orientable(),
        digests=("",),
    )
    if not certificate.cells_preserved:
        raise HomologyCoverError("the deck action does not preserve the cover cells")
    payload = (
        labelling.digest,
        cover.digests,
        deck.digest,
        certificate.cells_preserved,
        certificate.orientable_cover,
    )
    object.__setattr__(certificate, "digests", (_digest(payload),))
    if not certificate.verifies(fixture, homology, dual):
        raise HomologyCoverError("the cover certificate failed replay")
    return certificate
