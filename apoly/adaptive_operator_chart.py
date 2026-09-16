#!/usr/bin/env python3
"""Finite signed operator charts for adaptive atlas diagnostics.

The atlas stores incidence and typed metadata, but an incidence list is not a
signed chain operator.  This module keeps that distinction explicit.  A
canonical edge endpoint, or an independently supplied signed sidecar, may
provide a verified boundary.  Unsigned incidence remains structural data and
never silently acquires alternating signs.

The classes here are deliberately independent of theorem publication.  They
construct disposable, content-addressed diagnostic views and have no atlas
mutation or promotion API.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from fractions import Fraction
import hashlib
import json
from pathlib import Path
from typing import Callable, Iterable, Mapping


Q = Fraction


def _serial(value):
    if hasattr(value, "__dataclass_fields__"):
        return _serial(asdict(value))
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [_serial(item) for item in value]
    if isinstance(value, set):
        return sorted((_serial(item) for item in value), key=str)
    if isinstance(value, dict):
        return {str(key): _serial(value[key]) for key in sorted(value, key=str)}
    return value


def canonical(value) -> str:
    return json.dumps(_serial(value), sort_keys=True, separators=(",", ":"), default=str)


def digest(value) -> str:
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def _q(value) -> Q:
    if isinstance(value, Fraction):
        return value
    if isinstance(value, dict) and set(value) == {"numerator", "denominator"}:
        return Q(int(value["numerator"]), int(value["denominator"]))
    return Q(value)


def _qstr(value: Q):
    value = Q(value)
    return value.numerator if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def transpose(matrix):
    return [list(row) for row in zip(*matrix)] if matrix else []


def matmul(left, right):
    if not left:
        return []
    if not right:
        return [[] for _ in left]
    rt = transpose(right)
    return [[sum(Q(a) * Q(b) for a, b in zip(row, col)) for col in rt] for row in left]


def add(left, right):
    if not left:
        return [[Q(x) for x in row] for row in right]
    if not right:
        return [[Q(x) for x in row] for row in left]
    return [[Q(a) + Q(b) for a, b in zip(x, y)] for x, y in zip(left, right)]


def rank_q(matrix) -> int:
    work = [[Q(x) for x in row] for row in matrix]
    if not work:
        return 0
    rows, cols = len(work), len(work[0])
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if work[r][col]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        scale = work[pivot_row][col]
        work[pivot_row] = [x / scale for x in work[pivot_row]]
        for row in range(rows):
            if row == pivot_row or not work[row][col]:
                continue
            scale = work[row][col]
            work[row] = [x - scale * y for x, y in zip(work[row], work[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def trace_power(matrix, exponent: int):
    if not matrix:
        return Q(0)
    power = [[Q(int(i == j)) for j in range(len(matrix))] for i in range(len(matrix))]
    base = [[Q(x) for x in row] for row in matrix]
    for _ in range(exponent):
        power = matmul(power, base)
    return sum(power[i][i] for i in range(len(power)))


@dataclass(frozen=True)
class SignedBoundary:
    coefficients: tuple[tuple[str, Q], ...]
    verified: bool
    authority: str

    @staticmethod
    def make(coefficients: Mapping[str, object], *, verified: bool, authority: str):
        return SignedBoundary(
            tuple(sorted((str(key), _q(value)) for key, value in coefficients.items() if _q(value))),
            bool(verified), str(authority),
        )


@dataclass(frozen=True)
class ChartCell:
    identifier: str
    degree: int
    structural_incidence: tuple[str, ...] = ()
    boundary: SignedBoundary | None = None
    address: str = "unspecified"
    weight: Q = Q(1)
    gradings: tuple[tuple[str, int], ...] = ()
    isotype: str = "trivial"
    features: tuple[str, ...] = ()

    def grading(self, axis: str) -> int:
        return dict(self.gradings).get(axis, 0)


@dataclass(frozen=True)
class OperatorChart:
    name: str
    cells: tuple[ChartCell, ...]
    source: str
    metadata: tuple[tuple[str, str], ...] = ()
    chart_digest: str = ""

    def __post_init__(self):
        ids = [cell.identifier for cell in self.cells]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate operator-chart cell")
        known = set(ids)
        for cell in self.cells:
            if cell.degree < 0:
                raise ValueError("negative chart degree")
            if cell.boundary is None:
                continue
            for target, _coefficient in cell.boundary.coefficients:
                if target not in known:
                    raise ValueError(f"boundary target outside chart: {target}")
                lower = next(item for item in self.cells if item.identifier == target)
                if lower.degree != cell.degree - 1:
                    raise ValueError(f"boundary degree mismatch: {cell.identifier}->{target}")
        actual = digest({
            "name": self.name, "cells": self.cells, "source": self.source,
            "metadata": self.metadata,
        })
        if self.chart_digest and self.chart_digest != actual:
            raise ValueError("operator-chart digest mismatch")
        object.__setattr__(self, "chart_digest", actual)

    @property
    def max_degree(self):
        return max((cell.degree for cell in self.cells), default=0)

    def cells_at(self, degree: int):
        return tuple(cell for cell in self.cells if cell.degree == degree)

    def operator_authority(self):
        verified = tuple(cell.identifier for cell in self.cells
                         if cell.boundary is not None and cell.boundary.verified)
        hypothetical = tuple(cell.identifier for cell in self.cells
                             if cell.boundary is not None and not cell.boundary.verified)
        unsigned = tuple(cell.identifier for cell in self.cells
                         if cell.degree > 0 and cell.boundary is None)
        return {"verified": verified, "hypothetical": hypothetical, "unsigned": unsigned}

    def boundary_matrix(self, degree: int, *, include_hypothetical=False,
                        cell_filter: Callable[[ChartCell], bool] | None = None):
        lower = [cell for cell in self.cells_at(degree - 1)
                 if cell_filter is None or cell_filter(cell)]
        upper = [cell for cell in self.cells_at(degree)
                 if cell.boundary is not None
                 and (cell.boundary.verified or include_hypothetical)
                 and (cell_filter is None or cell_filter(cell))]
        lower_index = {cell.identifier: i for i, cell in enumerate(lower)}
        matrix = [[Q(0) for _ in upper] for _ in lower]
        authorities = []
        for column, cell in enumerate(upper):
            authorities.append({"cell": cell.identifier, "verified": cell.boundary.verified,
                                "authority": cell.boundary.authority})
            for target, coefficient in cell.boundary.coefficients:
                if target in lower_index:
                    matrix[lower_index[target]][column] = coefficient
        return matrix, tuple(cell.identifier for cell in lower), tuple(cell.identifier for cell in upper), tuple(authorities)

    def boundary_square_failures(self, *, include_hypothetical=False):
        failures = []
        for degree in range(2, self.max_degree + 1):
            low, low_rows, low_cols, _ = self.boundary_matrix(
                degree - 1, include_hypothetical=include_hypothetical)
            high, high_rows, high_cols, authorities = self.boundary_matrix(
                degree, include_hypothetical=include_hypothetical)
            if low_cols != high_rows:
                failures.append({"degree": degree, "reason": "operator-domain-gap",
                                 "lower_columns": low_cols, "upper_rows": high_rows})
                continue
            product = matmul(low, high)
            if any(value for row in product for value in row):
                failures.append({"degree": degree, "reason": "boundary-square",
                                 "columns": high_cols, "authorities": authorities})
        return tuple(failures)


@dataclass(frozen=True)
class BoundarySidecarEntry:
    cell_id: str
    coefficients: tuple[tuple[str, Q], ...]
    verified: bool
    authority: str
    weight: Q = Q(1)
    gradings: tuple[tuple[str, int], ...] = ()
    isotype: str = "trivial"
    address: str = "unspecified"


@dataclass(frozen=True)
class BoundarySidecar:
    entries: tuple[BoundarySidecarEntry, ...]
    source: str
    source_digest: str

    @staticmethod
    def from_dict(row):
        entries = []
        for cell_id, entry in sorted(row.get("entries", {}).items()):
            entries.append(BoundarySidecarEntry(
                str(cell_id),
                tuple(sorted((str(k), _q(v)) for k, v in entry.get("boundary", {}).items() if _q(v))),
                bool(entry.get("verified", False)), str(entry.get("authority", "hypothetical-sidecar")),
                _q(entry.get("weight", 1)),
                tuple(sorted((str(k), int(v)) for k, v in entry.get("gradings", {}).items())),
                str(entry.get("isotype", "trivial")), str(entry.get("address", "unspecified")),
            ))
        source = str(row.get("source", "in-memory-sidecar"))
        actual = digest({"entries": entries, "source": source})
        claimed = str(row.get("source_digest", actual))
        if claimed != actual:
            raise ValueError("boundary-sidecar digest mismatch")
        return BoundarySidecar(tuple(entries), source, actual)

    def by_id(self):
        return {entry.cell_id: entry for entry in self.entries}


class AtlasOperatorChartDecoder:
    """Decode a finite atlas chart without inventing higher-cell signs."""

    def __init__(self, atlas):
        self.atlas = atlas

    def decode(self, name: str, record_ids: Iterable[str], sidecar: BoundarySidecar | None = None):
        requested = set(map(str, record_ids))
        payloads = {}
        pointers = {}
        frontier = list(requested)
        # Endpoints and incidence faces are part of the finite operator chart.
        while frontier:
            rid = frontier.pop()
            if rid in payloads:
                continue
            pointer = self.atlas.handle(rid)
            payload = self.atlas.load(pointer)
            payloads[rid] = payload
            pointers[rid] = pointer
            if pointer.collection == "edges":
                related = (payload.get("source"), payload.get("target"))
            elif pointer.collection == "higher_cells":
                related = tuple(payload.get("incidence", ()))
            else:
                related = ()
            for other in related:
                if other and other not in payloads:
                    try:
                        self.atlas.handle(str(other))
                    except KeyError:
                        continue
                    frontier.append(str(other))
        side = sidecar.by_id() if sidecar else {}
        cells = []
        residuals = []
        degree_for = {"nodes": 0, "edges": 1, "higher_cells": 2}
        for rid in sorted(payloads):
            payload, pointer = payloads[rid], pointers[rid]
            if pointer.collection == "residual_signatures":
                meta = self.atlas.record_meta(rid)
                residuals.append((rid, str(meta.get("zero_means", ""))))
                continue
            if pointer.collection not in degree_for:
                continue
            degree = degree_for[pointer.collection]
            fibre = payload.get("fiber", {}) if isinstance(payload.get("fiber"), dict) else {}
            entry = side.get(rid)
            if pointer.collection == "edges":
                coefficients = {str(payload["source"]): -1, str(payload["target"]): 1}
                boundary = SignedBoundary.make(coefficients, verified=True,
                                               authority="canonical-atlas-endpoints")
            elif entry:
                boundary = SignedBoundary(entry.coefficients, entry.verified, entry.authority)
            else:
                boundary = None
            cells.append(ChartCell(
                identifier=rid, degree=degree,
                structural_incidence=tuple(map(str, payload.get("incidence", ()))),
                boundary=boundary,
                address=entry.address if entry and entry.address != "unspecified"
                        else str(fibre.get("address", payload.get("address", "unspecified"))),
                weight=entry.weight if entry else _q(payload.get("weight", 1)),
                gradings=entry.gradings if entry else (),
                isotype=entry.isotype if entry else str(payload.get("isotype", "trivial")),
                features=tuple(map(str, payload.get("features", ()))),
            ))
        return OperatorChart(
            name=name, cells=tuple(cells), source="content-addressed-atlas-chart",
            metadata=tuple(sorted({
                "atlas_root": self.atlas.root_digest,
                "sidecar": sidecar.source_digest if sidecar else "none",
                "address_axis": "decoded-from-fibre-or-sidecar",
                "residuals": canonical(residuals),
            }.items())),
        )


@dataclass(frozen=True)
class Observation:
    observer: str
    tier: int
    signature: object
    verified: bool
    authority: str
    cost: int
    chart_digest: str
    cache_key: str = ""


@dataclass(frozen=True)
class ObserverSpec:
    name: str
    tier: int
    cost: int
    requirements: tuple[str, ...]
    version: str
    runner: Callable[[OperatorChart, bool], object] = field(compare=False, repr=False)

    def identity(self):
        return {"name": self.name, "tier": self.tier, "cost": self.cost,
                "requirements": self.requirements, "version": self.version}


class ContentAddressedObserverCache:
    def __init__(self, directory: Path | None = None):
        self.directory = Path(directory) if directory else None
        if self.directory:
            self.directory.mkdir(parents=True, exist_ok=True)
        self.memory = {}
        self.hits = 0
        self.misses = 0

    def key(self, chart: OperatorChart, spec: ObserverSpec, hypothetical: bool):
        return digest({"chart": chart.chart_digest, "observer": spec.identity(),
                       "operator_channel": "hypothetical" if hypothetical else "verified"})

    def get_or_compute(self, chart, spec, hypothetical, compute):
        key = self.key(chart, spec, hypothetical)
        if key in self.memory:
            self.hits += 1
            return self.memory[key], key
        path = self.directory / f"{key}.json" if self.directory else None
        if path and path.exists():
            value = json.loads(path.read_text())
            self.memory[key] = value
            self.hits += 1
            return value, key
        self.misses += 1
        value = compute()
        self.memory[key] = value
        if path:
            temporary = path.with_suffix(".tmp")
            temporary.write_text(json.dumps(value, sort_keys=True, indent=2) + "\n")
            temporary.replace(path)
        return value, key

    def report(self):
        return {"entries": len(self.memory), "hits": self.hits, "misses": self.misses,
                "directory": str(self.directory) if self.directory else None}


def _degree_dimensions(chart, hypothetical):
    dimensions = []
    for degree in range(chart.max_degree + 1):
        if degree == 0:
            dimensions.append(len(chart.cells_at(0)))
        else:
            dimensions.append(sum(cell.boundary is not None and
                                  (cell.boundary.verified or hypothetical)
                                  for cell in chart.cells_at(degree)))
    return dimensions


def _operator_filter(hypothetical):
    return lambda cell: (cell.degree == 0 or
                         (cell.boundary is not None and
                          (cell.boundary.verified or hypothetical)))


def structural_observer(chart, hypothetical=False):
    cells = chart.cells
    adjacency = {cell.identifier: set(cell.structural_incidence) for cell in cells}
    for cell in cells:
        if cell.boundary:
            adjacency[cell.identifier].update(target for target, _ in cell.boundary.coefficients)
    undirected = {cell.identifier: set() for cell in cells}
    for source, targets in adjacency.items():
        for target in targets:
            if target in undirected:
                undirected[source].add(target); undirected[target].add(source)
    components = 0
    unseen = set(undirected)
    while unseen:
        components += 1
        stack = [unseen.pop()]
        while stack:
            for nxt in undirected[stack.pop()] & unseen:
                unseen.remove(nxt); stack.append(nxt)
    authority = chart.operator_authority()
    return {"degree_counts": [len(chart.cells_at(k)) for k in range(chart.max_degree + 1)],
            "structural_incidences": sum(len(x) for x in adjacency.values()),
            "components": components,
            "addressed": sum(cell.address != "unspecified" for cell in cells),
            "signed_verified": len(authority["verified"]),
            "signed_hypothetical": len(authority["hypothetical"]),
            "unsigned": len(authority["unsigned"])}


def polynomial_rank_observer(chart, hypothetical=False):
    rows = []
    for degree in range(1, chart.max_degree + 1):
        matrix, lower, upper, _ = chart.boundary_matrix(
            degree, include_hypothetical=hypothetical,
            cell_filter=_operator_filter(hypothetical))
        rows.append({"degree": degree, "shape": [len(lower), len(upper)], "rank": rank_q(matrix)})
    return {"boundaries": rows, "chain_dimensions": _degree_dimensions(chart, hypothetical),
            "boundary_square_failures": list(chart.boundary_square_failures(include_hypothetical=hypothetical))}


def _hodge_matrices(chart, hypothetical=False):
    dimensions = _degree_dimensions(chart, hypothetical)
    boundaries = {}
    for degree in range(1, chart.max_degree + 1):
        boundaries[degree] = chart.boundary_matrix(
            degree, include_hypothetical=hypothetical,
            cell_filter=_operator_filter(hypothetical))[0]
    out = []
    for degree, dimension in enumerate(dimensions):
        laplacian = [[Q(0) for _ in range(dimension)] for _ in range(dimension)]
        if degree in boundaries:
            boundary = boundaries[degree]
            laplacian = add(laplacian, matmul(transpose(boundary), boundary))
        if degree + 1 in boundaries:
            boundary = boundaries[degree + 1]
            laplacian = add(laplacian, matmul(boundary, transpose(boundary)))
        out.append(laplacian)
    return out


def hodge_observer(chart, hypothetical=False):
    matrices = _hodge_matrices(chart, hypothetical)
    return {"degrees": [{"degree": degree, "dimension": len(matrix),
                          "rank": rank_q(matrix), "nullity": len(matrix) - rank_q(matrix),
                          "traces": [_qstr(trace_power(matrix, k)) for k in range(1, 4)]}
                         for degree, matrix in enumerate(matrices)]}


def weighted_observer(chart, hypothetical=False):
    rows = []
    by_id = {cell.identifier: cell for cell in chart.cells}
    for degree in range(1, chart.max_degree + 1):
        boundary, lower, upper, _ = chart.boundary_matrix(
            degree, include_hypothetical=hypothetical,
            cell_filter=_operator_filter(hypothetical))
        weights = [by_id[cell_id].weight for cell_id in upper]
        weighted = [[value * weights[j] for j, value in enumerate(row)] for row in boundary]
        gram = matmul(weighted, transpose(boundary))
        rows.append({"degree": degree, "weights": [_qstr(x) for x in weights],
                     "rank": rank_q(gram),
                     "traces": [_qstr(trace_power(gram, k)) for k in range(1, 4)]})
    return {"weighted_boundary_grams": rows}


def isotypic_observer(chart, hypothetical=False):
    labels = sorted({cell.isotype for cell in chart.cells})
    blocks = []
    for label in labels:
        counts = [sum(cell.isotype == label for cell in chart.cells_at(degree))
                  for degree in range(chart.max_degree + 1)]
        ranks = []
        for degree in range(1, chart.max_degree + 1):
            matrix, _lower, _upper, _ = chart.boundary_matrix(
                degree, include_hypothetical=hypothetical,
                cell_filter=lambda cell, label=label, hypothetical=hypothetical:
                    cell.isotype == label and _operator_filter(hypothetical)(cell))
            ranks.append(rank_q(matrix))
        blocks.append({"isotype": label, "degree_counts": counts, "boundary_ranks": ranks})
    return {"blocks": blocks}


def moment_observer(chart, hypothetical=False):
    axes = sorted({axis for cell in chart.cells for axis, _ in cell.gradings})
    out = []
    by_id = {cell.identifier: cell for cell in chart.cells}
    for axis in axes:
        moments = []
        commutators = []
        for degree in range(chart.max_degree + 1):
            values = [cell.grading(axis) for cell in chart.cells_at(degree)]
            moments.append({"degree": degree,
                            "moments": [sum(value ** k for value in values) for k in range(1, 4)]})
        for degree in range(1, chart.max_degree + 1):
            boundary, lower, upper, _ = chart.boundary_matrix(
                degree, include_hypothetical=hypothetical,
                cell_filter=_operator_filter(hypothetical))
            commutator = [[(by_id[lower[i]].grading(axis) - by_id[upper[j]].grading(axis)) * value
                           for j, value in enumerate(row)] for i, row in enumerate(boundary)]
            commutators.append({"degree": degree, "rank": rank_q(commutator),
                                "square_norm": _qstr(sum(value * value for row in commutator for value in row))})
        out.append({"axis": axis, "moments": moments, "commutators": commutators})
    return {"grading_axes": out}


class TypedObserverRegistry:
    DEFAULTS = (
        ObserverSpec("structural", 0, 1, ("incidence",), "v1", structural_observer),
        ObserverSpec("polynomial-rank", 1, 2, ("signed-boundary",), "v1", polynomial_rank_observer),
        ObserverSpec("hodge", 2, 4, ("signed-boundary",), "v1", hodge_observer),
        ObserverSpec("weighted", 3, 6, ("signed-boundary", "weights"), "v1", weighted_observer),
        ObserverSpec("isotypic", 4, 8, ("signed-boundary", "isotypes"), "v1", isotypic_observer),
        ObserverSpec("moment", 5, 10, ("signed-boundary", "gradings"), "v1", moment_observer),
    )

    def __init__(self, specs=DEFAULTS):
        self.specs = tuple(sorted(specs, key=lambda spec: (spec.tier, spec.name)))
        if len({spec.name for spec in self.specs}) != len(self.specs):
            raise ValueError("duplicate observer")

    def available(self, chart: OperatorChart, spec: ObserverSpec, hypothetical=False):
        authority = chart.operator_authority()
        requirements = set(spec.requirements)
        if "signed-boundary" in requirements:
            signed = authority["verified"] + (authority["hypothetical"] if hypothetical else ())
            if not signed:
                return False
        if "weights" in requirements and not any(cell.weight != 1 for cell in chart.cells):
            return False
        if "isotypes" in requirements and len({cell.isotype for cell in chart.cells}) <= 1:
            return False
        if "gradings" in requirements and not any(cell.gradings for cell in chart.cells):
            return False
        return True

    def observe(self, chart: OperatorChart, spec: ObserverSpec,
                cache: ContentAddressedObserverCache, *, hypothetical=False):
        if not self.available(chart, spec, hypothetical):
            return None
        signature, key = cache.get_or_compute(
            chart, spec, hypothetical, lambda: spec.runner(chart, hypothetical))
        failures = chart.boundary_square_failures(include_hypothetical=hypothetical)
        verified = not hypothetical and not failures
        authority = "verified-input-diagnostic" if verified else "hypothetical-operator-diagnostic"
        return Observation(spec.name, spec.tier, signature, verified, authority,
                           spec.cost, chart.chart_digest, key)


__all__ = [
    "Q", "SignedBoundary", "ChartCell", "OperatorChart", "BoundarySidecarEntry",
    "BoundarySidecar", "AtlasOperatorChartDecoder", "Observation", "ObserverSpec",
    "ContentAddressedObserverCache", "TypedObserverRegistry", "canonical", "digest",
    "rank_q", "trace_power",
]
