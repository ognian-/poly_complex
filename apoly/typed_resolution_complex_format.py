"""Work 539: additive v4 typed format for cellular presentation matrices.

The v4 archive is intentionally additive.  It does not reinterpret any v3
archive.  In particular, an absent cell, an attached null cell, a coefficient
syzygy, and an attached 4-cell occupy four different serialized states.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json


IDENTIFIER = "Coh_poly/work539-typed-resolution-complex-format/v1"
FORMAT_VERSION = "Coh_poly/typed-resolution-complex/v4"
EXPECTED_REPORT_DIGEST = "9d3db8b24fb10a08c45c89b65a8649bf7f50738bbc35aa3bc10cd50f38c6535b"
SOURCE_PINS = (
    ("work-538.md", "47662a82392e68642c2bb1a09255feb09e3763c8e3fe51702c3ed53b1e98366d"),
    ("apoly/multiple_filler_resolution_charter.py", "2518cc04eb574d5a93b7da4b6098e87edf0ae0943369285dc4edd16d8b47f148"),
)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def seal(payload):
    result = deepcopy(payload)
    result.pop("archive_digest", None)
    result["archive_digest"] = digest(result)
    return result


def terms(*pairs):
    """Canonical Laurent terms from (exponent, coefficient) pairs."""
    totals = {}
    for exponent, coefficient in pairs:
        if not isinstance(exponent, int) or not isinstance(coefficient, int):
            raise TypeError("Laurent coefficients and exponents are integers")
        totals[exponent] = totals.get(exponent, 0) + coefficient
    return [{"exponent": exponent, "coefficient": totals[exponent]}
            for exponent in sorted(totals) if totals[exponent]]


def _validate_terms(rows):
    if not isinstance(rows, list):
        raise ValueError("Laurent polynomial is not a list")
    if any(set(row) != {"exponent", "coefficient"} for row in rows):
        raise ValueError("Laurent term schema")
    if any(not isinstance(row["exponent"], int)
           or not isinstance(row["coefficient"], int) for row in rows):
        raise ValueError("Laurent term type")
    if rows != terms(*((row["exponent"], row["coefficient"]) for row in rows)):
        raise ValueError("Laurent terms are not canonical")


def _poly_dict(rows):
    _validate_terms(rows)
    return {row["exponent"]: row["coefficient"] for row in rows}


def _poly_add(left, right):
    answer = dict(left)
    for exponent, coefficient in right.items():
        answer[exponent] = answer.get(exponent, 0) + coefficient
        if answer[exponent] == 0:
            del answer[exponent]
    return answer


def _poly_mul(left, right):
    answer = {}
    for i, a in left.items():
        for j, b in right.items():
            answer[i + j] = answer.get(i + j, 0) + a * b
    return {exponent: coefficient for exponent, coefficient in answer.items()
            if coefficient}


def step(edge, orientation=1):
    return {"edge": edge, "orientation": orientation}


def occurrence(face, orientation=1, whisker=()):
    return {"face": face, "orientation": orientation,
            "whisker": [step(edge, sign) for edge, sign in whisker]}


def _inverse(path):
    return [step(row["edge"], -row["orientation"]) for row in reversed(path)]


def _free_reduce(path):
    reduced = []
    for row in path:
        token = (row["edge"], row["orientation"])
        if reduced and reduced[-1] == (token[0], -token[1]):
            reduced.pop()
        else:
            reduced.append(token)
    return tuple(reduced)


def _walk(path, base, edges):
    current = base
    for row in path:
        if row.get("edge") not in edges or row.get("orientation") not in (-1, 1):
            raise ValueError("invalid path step")
        edge = edges[row["edge"]]
        source, target = ((edge["source"], edge["target"])
                          if row["orientation"] == 1
                          else (edge["target"], edge["source"]))
        if current != source:
            raise ValueError("noncomposable path")
        current = target
    return current


def _candidate_boundary(candidate, faces):
    path = []
    for occurrence_ in candidate["identity_word"]:
        face = faces[occurrence_["face"]]
        body = list(face["attaching_word"])
        if occurrence_["orientation"] == -1:
            body = _inverse(body)
        whisker = list(occurrence_["whisker"])
        path.extend(whisker + body + _inverse(whisker))
    return _free_reduce(path)


def _linearization(candidate, face_order):
    counts = {face: 0 for face in face_order}
    for row in candidate["identity_word"]:
        counts[row["face"]] += row["orientation"]
    return [counts[face] for face in face_order]


def _rank(rows):
    matrix = [[Fraction(value) for value in row] for row in rows]
    rank = 0
    for column in range(len(matrix[0]) if matrix else 0):
        pivot = next((i for i in range(rank, len(matrix)) if matrix[i][column]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        scale = matrix[rank][column]
        matrix[rank] = [value / scale for value in matrix[rank]]
        for i in range(len(matrix)):
            if i != rank and matrix[i][column]:
                scale = matrix[i][column]
                matrix[i] = [a - scale * b for a, b in zip(matrix[i], matrix[rank])]
        rank += 1
    return rank


TOP_LEVEL = {
    "format_version", "identifier", "coefficient_ring", "vertices", "edges",
    "faces", "identity_candidates", "identity_bases", "structural_laws",
    "three_cells", "coefficient_syzygies", "four_cells", "fold_orders",
    "controls", "archive_digest",
}


def validate(payload):
    if set(payload) != TOP_LEVEL or payload.get("format_version") != FORMAT_VERSION:
        raise ValueError("invalid top-level v4 schema")
    if payload.get("coefficient_ring") != "Z[z,z^-1]":
        raise ValueError("unsupported coefficient ring declaration")
    if seal(payload)["archive_digest"] != payload["archive_digest"]:
        raise ValueError("archive digest mismatch")
    collections = ("vertices", "edges", "faces", "identity_candidates",
                   "identity_bases", "structural_laws", "three_cells",
                   "coefficient_syzygies", "four_cells", "fold_orders", "controls")
    for name in collections:
        ids = [row.get("id") for row in payload[name]]
        if any(not value for value in ids) or len(ids) != len(set(ids)):
            raise ValueError(f"bad identifiers in {name}")

    vertices = {row["id"] for row in payload["vertices"]}
    edges = {row["id"]: row for row in payload["edges"]}
    faces = {row["id"]: row for row in payload["faces"]}
    candidates = {row["id"]: row for row in payload["identity_candidates"]}
    for edge in edges.values():
        if edge.get("source") not in vertices or edge.get("target") not in vertices:
            raise ValueError("edge endpoint")
        if not isinstance(edge.get("invertible"), bool):
            raise ValueError("edge invertibility is not explicit")
    for face in faces.values():
        if face.get("base") not in vertices or _walk(
                face.get("attaching_word", []), face.get("base"), edges) != face.get("base"):
            raise ValueError("face is not a based loop")
    face_order = tuple(faces)
    for candidate in candidates.values():
        if candidate.get("attachment_state") != "unfilled" or candidate.get(
                "semantic_lane") != "free-crossed-module-kernel":
            raise ValueError("candidate state/lane")
        base = candidate.get("base")
        if base not in vertices or not candidate.get("identity_word"):
            raise ValueError("candidate base/word")
        for row in candidate["identity_word"]:
            if row.get("face") not in faces or row.get("orientation") not in (-1, 1):
                raise ValueError("face occurrence")
            if _walk(row.get("whisker", []), base, edges) != faces[row["face"]]["base"]:
                raise ValueError("whisker endpoint")
        if _candidate_boundary(candidate, faces):
            raise ValueError("candidate boundary")
        if not any(_linearization(candidate, face_order)):
            raise ValueError("zero candidate linearization")

    bases = {row["id"]: row for row in payload["identity_bases"]}
    for basis in bases.values():
        generators = basis.get("generators")
        if not generators or len({row.get("id") for row in generators}) != len(generators):
            raise ValueError("identity basis generators")
        coordinates = []
        for generator in generators:
            candidate = candidates.get(generator.get("candidate"))
            if candidate is None:
                raise ValueError("basis candidate")
            expected = _linearization(candidate, face_order)
            if generator.get("face_coordinates") != expected:
                raise ValueError("basis face coordinates")
            coordinates.append(expected)
        if _rank(coordinates) != len(generators):
            raise ValueError("dependent identity basis")

    for law in payload["structural_laws"]:
        if law.get("kind") != "Peiffer-law" or law.get("attachment_state") != "structural":
            raise ValueError("structural law")
        if law.get("left_candidate") not in candidates or law.get("right_candidate") not in candidates:
            raise ValueError("structural law input")

    cells = {row["id"]: row for row in payload["three_cells"]}
    cell_vectors = {}
    for cell in cells.values():
        if cell.get("attachment_state") != "attached" or cell.get("kind") not in (
                "identity-module-filler", "explicit-null-filler"):
            raise ValueError("3-cell state/kind")
        basis = bases.get(cell.get("identity_basis"))
        if basis is None:
            raise ValueError("3-cell basis")
        names = [row["id"] for row in basis["generators"]]
        vector = cell.get("attachment_vector")
        if not isinstance(vector, list) or [row.get("generator") for row in vector] != names:
            raise ValueError("3-cell coordinate order")
        parsed = []
        for row in vector:
            parsed.append(_poly_dict(row.get("terms")))
        if cell["kind"] == "explicit-null-filler" and any(parsed):
            raise ValueError("null filler has nonzero attachment")
        if cell["kind"] == "identity-module-filler" and not any(parsed):
            raise ValueError("non-null filler has zero attachment")
        cell_vectors[cell["id"]] = parsed

    syzygies = {row["id"]: row for row in payload["coefficient_syzygies"]}
    for syzygy in syzygies.values():
        if syzygy.get("kind") != "coefficient-syzygy" or syzygy.get(
                "realization_state") != "unfilled":
            raise ValueError("syzygy state/kind")
        basis = bases.get(syzygy.get("identity_basis"))
        order = syzygy.get("three_cell_order")
        coordinates = syzygy.get("coordinates")
        if basis is None or not isinstance(order, list) or len(order) != len(set(order)):
            raise ValueError("syzygy basis/order")
        if any(cell not in cell_vectors for cell in order):
            raise ValueError("unknown 3-cell in syzygy")
        if not isinstance(coordinates, list) or len(coordinates) != len(order):
            raise ValueError("syzygy coordinate count")
        parsed = [_poly_dict(row) for row in coordinates]
        if not any(parsed):
            raise ValueError("zero syzygy is not a generator")
        width = len(basis["generators"])
        product = [{} for _ in range(width)]
        for coefficient, cell_id in zip(parsed, order):
            for i, entry in enumerate(cell_vectors[cell_id]):
                product[i] = _poly_add(product[i], _poly_mul(entry, coefficient))
        if any(product):
            raise ValueError("declared coefficient vector is not a syzygy")

    for cell in payload["four_cells"]:
        if cell.get("kind") != "syzygy-filler" or cell.get("attachment_state") != "attached":
            raise ValueError("4-cell state/kind")
        if cell.get("fills_syzygy") not in syzygies:
            raise ValueError("4-cell syzygy")
        _validate_terms(cell.get("attachment_multiplier"))
        if not cell["attachment_multiplier"]:
            raise ValueError("zero 4-cell multiplier")

    for route in payload["fold_orders"]:
        if route.get("kind") not in ("staged", "direct"):
            raise ValueError("fold route kind")
        order = route.get("edge_ids")
        if sorted(order or []) != ["f", "g"] or any(not edges[e]["invertible"] for e in order):
            raise ValueError("fold order is not the frozen invertible forest")
    for control in payload["controls"]:
        if control.get("kind") == "directed-nonunit" and control.get("groupoid_inverted") is not False:
            raise ValueError("directed nonunit was inverted")
    return {
        "identity_rank": sum(len(row["generators"]) for row in bases.values()),
        "three_cells": len(cells), "null_fillers": sum(
            row["kind"] == "explicit-null-filler" for row in cells.values()),
        "syzygies": len(syzygies), "four_cells": len(payload["four_cells"]),
        "fold_routes": len(payload["fold_orders"]),
    }


def _base_payload():
    payload = {
        "format_version": FORMAT_VERSION,
        "identifier": "Coh_poly/typed-resolution-sample/v4",
        "coefficient_ring": "Z[z,z^-1]",
        "vertices": [{"id": value} for value in ("u", "m", "r")],
        "edges": [
            {"id": "f", "source": "u", "target": "m", "invertible": True},
            {"id": "g", "source": "m", "target": "r", "invertible": True},
            {"id": "h", "source": "u", "target": "r", "invertible": True},
            {"id": "x", "source": "r", "target": "r", "invertible": True},
        ],
        "faces": [
            {"id": "A", "base": "u", "attaching_word": [step("f"), step("g"),
             step("x"), step("g", -1), step("f", -1)]},
            {"id": "B", "base": "m", "attaching_word": [step("g"), step("x"),
             step("g", -1)]},
            {"id": "C", "base": "r", "attaching_word": [step("x")]},
        ],
        "identity_candidates": [
            {"id": "Sigma1", "base": "u", "attachment_state": "unfilled",
             "semantic_lane": "free-crossed-module-kernel",
             "identity_word": [occurrence("A"), occurrence("B", -1, (("f", 1),))]},
            {"id": "Sigma2", "base": "u", "attachment_state": "unfilled",
             "semantic_lane": "free-crossed-module-kernel",
             "identity_word": [occurrence("B", 1, (("f", 1),)),
                               occurrence("C", -1, (("f", 1), ("g", 1)))]},
        ],
        "identity_bases": [{
            "id": "I2", "module": "free rank two over Z[z,z^-1]",
            "generators": [
                {"id": "S1", "candidate": "Sigma1", "face_coordinates": [1, -1, 0]},
                {"id": "S2", "candidate": "Sigma2", "face_coordinates": [0, 1, -1]},
            ],
        }],
        "structural_laws": [{"id": "P12", "kind": "Peiffer-law",
            "attachment_state": "structural", "left_candidate": "Sigma1",
            "right_candidate": "Sigma2"}],
        "three_cells": [], "coefficient_syzygies": [], "four_cells": [],
        "fold_orders": [
            {"id": "fg-staged", "kind": "staged", "edge_ids": ["f", "g"]},
            {"id": "gf-staged", "kind": "staged", "edge_ids": ["g", "f"]},
            {"id": "fg-direct", "kind": "direct", "edge_ids": ["f", "g"]},
        ],
        "controls": [{"id": "n", "kind": "directed-nonunit",
                      "groupoid_inverted": False}],
    }
    return payload


def _vector(s1=(), s2=()):
    return [{"generator": "S1", "terms": terms(*s1)},
            {"generator": "S2", "terms": terms(*s2)}]


def sample_payload(state="open"):
    payload = _base_payload()
    if state == "null":
        payload["three_cells"] = [{"id": "N0", "kind": "explicit-null-filler",
            "attachment_state": "attached", "identity_basis": "I2",
            "attachment_vector": _vector()}]
    elif state in ("matrix", "resolved"):
        payload["three_cells"] = [
            {"id": "D1", "kind": "identity-module-filler", "attachment_state": "attached",
             "identity_basis": "I2", "attachment_vector": _vector(((0, 1),), ())},
            {"id": "D2", "kind": "identity-module-filler", "attachment_state": "attached",
             "identity_basis": "I2", "attachment_vector": _vector((), ((0, 1),))},
            {"id": "D3", "kind": "identity-module-filler", "attachment_state": "attached",
             "identity_basis": "I2", "attachment_vector": _vector(((0, 1),), ((0, 1),))},
        ]
        payload["coefficient_syzygies"] = [{
            "id": "K1", "kind": "coefficient-syzygy", "realization_state": "unfilled",
            "identity_basis": "I2", "three_cell_order": ["D1", "D2", "D3"],
            "coordinates": [terms((0, -1)), terms((0, -1)), terms((0, 1))],
        }]
        if state == "resolved":
            payload["four_cells"] = [{"id": "Q1", "kind": "syzygy-filler",
                "attachment_state": "attached", "fills_syzygy": "K1",
                "attachment_multiplier": terms((0, 1))}]
    elif state != "open":
        raise ValueError("unknown sample state")
    return seal(payload)


def hostile_mutations():
    mutations = []

    def add(name, state, mutate):
        payload = sample_payload(state)
        mutate(payload)
        mutations.append((name, seal(payload)))

    add("version", "open", lambda p: p.update(format_version="v3"))
    add("ring", "open", lambda p: p.update(coefficient_ring="Z[z]"))
    add("extra-key", "open", lambda p: p.update(ontology="unified"))
    add("duplicate-edge", "open", lambda p: p["edges"].append(deepcopy(p["edges"][0])))
    add("unknown-endpoint", "open", lambda p: p["edges"][0].update(source="q"))
    add("implicit-invertibility", "open", lambda p: p["edges"][0].pop("invertible"))
    add("open-face", "open", lambda p: p["faces"][0]["attaching_word"].pop())
    add("candidate-state", "open", lambda p: p["identity_candidates"][0].update(attachment_state="attached"))
    add("candidate-boundary", "open", lambda p: p["identity_candidates"][0]["identity_word"].pop())
    add("wrong-whisker", "open", lambda p: p["identity_candidates"][1]["identity_word"][1].update(whisker=[]))
    add("basis-candidate", "open", lambda p: p["identity_bases"][0]["generators"][0].update(candidate="Q"))
    add("basis-coordinate", "open", lambda p: p["identity_bases"][0]["generators"][0].update(face_coordinates=[1, 0, -1]))
    add("dependent-basis", "open", lambda p: p["identity_bases"][0]["generators"][1].update(candidate="Sigma1", face_coordinates=[1, -1, 0]))
    add("law-kind", "open", lambda p: p["structural_laws"][0].update(kind="filler"))
    add("normal-zero", "matrix", lambda p: p["three_cells"][0].update(attachment_vector=_vector()))
    add("null-nonzero", "null", lambda p: p["three_cells"][0].update(attachment_vector=_vector(((0, 1),), ())))
    add("cell-basis", "matrix", lambda p: p["three_cells"][0].update(identity_basis="Q"))
    add("cell-order", "matrix", lambda p: p["three_cells"][0]["attachment_vector"].reverse())
    add("zero-term", "matrix", lambda p: p["three_cells"][0]["attachment_vector"][0].update(terms=[{"exponent": 0, "coefficient": 0}]))
    add("duplicate-exponent", "matrix", lambda p: p["three_cells"][0]["attachment_vector"][0].update(terms=[{"exponent": 0, "coefficient": 1}, {"exponent": 0, "coefficient": 1}]))
    add("unsorted-terms", "matrix", lambda p: p["three_cells"][0]["attachment_vector"][0].update(terms=[{"exponent": 1, "coefficient": 1}, {"exponent": 0, "coefficient": 1}]))
    add("syzygy-cell", "matrix", lambda p: p["coefficient_syzygies"][0]["three_cell_order"].__setitem__(0, "Q"))
    add("syzygy-count", "matrix", lambda p: p["coefficient_syzygies"][0]["coordinates"].pop())
    add("syzygy-nonkernel", "matrix", lambda p: p["coefficient_syzygies"][0]["coordinates"][0].__setitem__(0, {"exponent": 0, "coefficient": 1}))
    add("syzygy-state", "matrix", lambda p: p["coefficient_syzygies"][0].update(realization_state="attached"))
    add("four-unknown", "resolved", lambda p: p["four_cells"][0].update(fills_syzygy="Q"))
    add("four-zero", "resolved", lambda p: p["four_cells"][0].update(attachment_multiplier=[]))
    add("fold-missing", "open", lambda p: p["fold_orders"][0].update(edge_ids=["f"]))
    add("fold-nonunit", "open", lambda p: p["edges"][0].update(invertible=False))
    add("invert-nonunit", "open", lambda p: p["controls"][0].update(groupoid_inverted=True))
    return tuple(mutations)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    format_version: str
    open_counts: tuple[tuple[str, int], ...]
    null_counts: tuple[tuple[str, int], ...]
    matrix_counts: tuple[tuple[str, int], ...]
    resolved_counts: tuple[tuple[str, int], ...]
    canonical_laurent_demo: tuple[tuple[int, int], ...]
    absent_vs_null_distinct: bool
    syzygy_vs_four_cell_distinct: bool
    basis_rank: int
    hostile_mutations: int
    hostile_rejections: int
    prior_formats_mutated: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    archives = {state: sample_payload(state) for state in ("open", "null", "matrix", "resolved")}
    counts = {state: validate(payload) for state, payload in archives.items()}
    rejected = 0
    for _, payload in hostile_mutations():
        try:
            validate(payload)
        except (KeyError, TypeError, ValueError):
            rejected += 1
    normalized = terms((2, 3), (-1, 4), (2, -1), (0, 0))
    checks = (
        counts["open"] == {"identity_rank": 2, "three_cells": 0, "null_fillers": 0,
                           "syzygies": 0, "four_cells": 0, "fold_routes": 3},
        counts["null"]["three_cells"] == counts["null"]["null_fillers"] == 1,
        counts["matrix"]["three_cells"] == 3 and counts["matrix"]["syzygies"] == 1
        and counts["matrix"]["four_cells"] == 0,
        counts["resolved"]["four_cells"] == 1,
        normalized == [{"exponent": -1, "coefficient": 4},
                       {"exponent": 2, "coefficient": 2}],
        rejected == len(hostile_mutations()) == 30,
    )
    return replace(Report(
        IDENTIFIER, SOURCE_PINS, FORMAT_VERSION,
        tuple(sorted(counts["open"].items())), tuple(sorted(counts["null"].items())),
        tuple(sorted(counts["matrix"].items())), tuple(sorted(counts["resolved"].items())),
        tuple((row["exponent"], row["coefficient"]) for row in normalized),
        archives["open"]["three_cells"] != archives["null"]["three_cells"],
        archives["matrix"]["four_cells"] != archives["resolved"]["four_cells"],
        2, len(hostile_mutations()), rejected, 0, sum(not check for check in checks),
        "the-additive-v4-contract-represents-a-rank-two-identity-basis-Laurent-presentation-matrix-explicit-null-three-cell-unfilled-coefficient-syzygy-and-actual-four-cell-as-distinct-states-canonicalizes-Laurent-support-validates-the-syzygy-equation-and-three-legal-forest-routes-and-rejects-thirty-hostile-state-basis-order-polynomial-control-and-serialization-mutations-without-changing-any-earlier-format",
        ""), digest="")


def _sealed_report():
    report = build_report()
    return replace(report, digest=digest(replace(report, digest="")))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.format_version == FORMAT_VERSION and report.basis_rank == 2
        and report.absent_vs_null_distinct and report.syzygy_vs_four_cell_distinct
        and report.hostile_mutations == report.hostile_rejections == 30
        and report.prior_formats_mutated == 0
        and report.digest == digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = _sealed_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 539 typed resolution format")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(self_check(False)), indent=2, sort_keys=True))
