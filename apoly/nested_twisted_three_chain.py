"""Work 519: nested right-Fox three-chains and frame composition."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from nested_peiffer_carrier import build_archive as build_source_archive
from nested_relative_quotient import collapse_direct, collapse_f, collapse_g_after_f


IDENTIFIER = "Coh_poly/work519-nested-twisted-three-chain/v1"
EXPECTED_REPORT_DIGEST = "30cd728cae08bf4e462eba40aa07fd29324fd06a72043ea34b5d4683fc808211"
ARCHIVE_PATH = "evidence/nested-twisted-three-chain-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e138eb0d97c8d0f0587f49cd9a7d0703ed66697372e5b7b5612df63988d9a1a8"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "24511bf7ca7c1e120790709d7e29678667644e736f723c60c39e081a49c94240"
SOURCE_PINS = (
    ("work-518.md", "3105dca932ff7a0a652b9cf29aad44e2afd5f0666fb633b706a100ea36e499e9"),
    ("apoly/nested_integral_chains.py", "31e128f72adf7ce145e9a6707116c42197d72062e0c776de0f63105daa942c93"),
    ("evidence/nested-integral-chains-v1.json", "68a3b5bb898462e23541bfbd0043d16674db574ce5713e8b6889525531757a24"),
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


def matrix(rows):
    return tuple(tuple(Fraction(value) for value in row) for row in rows)


def identity(size):
    return matrix([[int(i == j) for j in range(size)] for i in range(size)])


def zero(rows, columns):
    return matrix([[0 for _ in range(columns)] for _ in range(rows)])


def add(left, right):
    return matrix([[left[i][j] + right[i][j] for j in range(len(left[0]))]
                   for i in range(len(left))])


def negate(value):
    return matrix([[-entry for entry in row] for row in value])


def multiply(left, right):
    return matrix([[sum(left[i][k] * right[k][j] for k in range(len(right)))
                    for j in range(len(right[0]))]
                   for i in range(len(left))])


def inverse(value):
    size = len(value)
    rows = [list(value[i]) + list(identity(size)[i]) for i in range(size)]
    for column in range(size):
        pivot = next((row for row in range(column, size) if rows[row][column]), None)
        if pivot is None:
            raise ValueError("nonunit matrix")
        rows[column], rows[pivot] = rows[pivot], rows[column]
        scale = rows[column][column]
        rows[column] = [entry / scale for entry in rows[column]]
        for row in range(size):
            if row == column or not rows[row][column]:
                continue
            scale = rows[row][column]
            rows[row] = [left - scale * right
                         for left, right in zip(rows[row], rows[column])]
    return matrix([row[size:] for row in rows])


def hcat(blocks):
    return tuple(tuple(entry for block in blocks for entry in block[row])
                 for row in range(len(blocks[0])))


def vcat(blocks):
    return tuple(row for block in blocks for row in block)


def block_diagonal(blocks):
    total = sum(len(block) for block in blocks)
    rows = [[Fraction(0) for _ in range(total)] for _ in range(total)]
    offset = 0
    for block in blocks:
        for i in range(len(block)):
            for j in range(len(block)):
                rows[offset + i][offset + j] = block[i][j]
        offset += len(block)
    return matrix(rows)


def put_block(rows, block_row, block_column, block):
    size = len(block)
    for i in range(size):
        for j in range(size):
            rows[block_row * size + i][block_column * size + j] += block[i][j]


def get_block(value, block_row, block_column, size):
    return matrix([[value[block_row * size + i][block_column * size + j]
                    for j in range(size)] for i in range(size)])


def rank_q(value):
    rows = [list(row) for row in value]
    if not rows:
        return 0
    rank = 0
    for column in range(len(rows[0])):
        pivot = next((row for row in range(rank, len(rows)) if rows[row][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][column]
        rows[rank] = [entry / scale for entry in rows[rank]]
        for row in range(len(rows)):
            if row == rank or not rows[row][column]:
                continue
            scale = rows[row][column]
            rows[row] = [left - scale * right for left, right in zip(rows[row], rows[rank])]
        rank += 1
    return rank


def right_fox(word, representation, generators):
    size = len(next(iter(representation.values())))
    unit = identity(size)
    derivatives = {generator: zero(size, size) for generator in generators}
    relation = unit
    for generator, orientation in word:
        positive = representation[generator]
        factor = positive if orientation == 1 else inverse(positive)
        for label in generators:
            derivatives[label] = multiply(derivatives[label], factor)
        derivatives[generator] = add(
            derivatives[generator], unit if orientation == 1 else negate(factor))
        relation = multiply(relation, factor)
    return relation, derivatives


def root_complex(root_archive, representation):
    edges = tuple(row["id"] for row in root_archive["edges"])
    faces = tuple(row["id"] for row in root_archive["faces"])
    cells = tuple(row["id"] for row in root_archive["three_cells"])
    size = len(next(iter(representation.values())))
    unit = identity(size)
    d1 = hcat(tuple(add(representation[edge], negate(unit)) for edge in edges))
    face_blocks, relations = [], []
    for face in root_archive["faces"]:
        word = tuple((step["edge"], step["orientation"])
                     for step in face["attaching_word"])
        relation, derivatives = right_fox(word, representation, edges)
        relations.append(relation)
        face_blocks.append(vcat(tuple(derivatives[edge] for edge in edges)))
    d2 = hcat(tuple(face_blocks))
    d3_rows = [[Fraction(0) for _ in range(len(cells) * size)]
               for _ in range(len(faces) * size)]
    for column, cell in enumerate(root_archive["three_cells"]):
        if cell["coherence_type"] == "literal-shell":
            for occurrence in cell["literal_shell"]:
                block = unit if occurrence["orientation"] == 1 else negate(unit)
                put_block(d3_rows, faces.index(occurrence["face"]), column, block)
        # Under flat face holonomy, the two occurrences of each Peiffer
        # generator cancel in the relation-module linearization.
    d3 = matrix(d3_rows)
    return (d1, d2, d3), tuple(relations), edges, faces, cells


def normalized_complex(archive, root_result):
    root_d, _, root_edges, root_faces, root_cells = root_result
    size = len(root_d[0])
    unit = identity(size)
    edges = tuple(row["id"] for row in archive["edges"])
    vertices = tuple(row["id"] for row in archive["vertices"])
    faces = tuple(row["id"] for row in archive["faces"])
    cells = tuple(row["id"] for row in archive["three_cells"])
    d1rows = [[Fraction(0) for _ in range(len(edges) * size)]
              for _ in range(len(vertices) * size)]
    vertex_at = {name: index for index, name in enumerate(vertices)}
    edge_at = {name: index for index, name in enumerate(edges)}
    for edge in archive["edges"]:
        column = edge_at[edge["id"]]
        if edge["source"] != edge["target"]:
            put_block(d1rows, vertex_at[edge["source"]], column, negate(unit))
            put_block(d1rows, vertex_at[edge["target"]], column, unit)
        else:
            root_column = root_edges.index(edge["id"])
            put_block(d1rows, vertex_at[edge["source"]], column,
                      get_block(root_d[0], 0, root_column, size))
    d2rows = [[Fraction(0) for _ in range(len(faces) * size)]
              for _ in range(len(edges) * size)]
    for edge in root_edges:
        for face in root_faces:
            block = get_block(root_d[1], root_edges.index(edge), root_faces.index(face), size)
            put_block(d2rows, edge_at[edge], faces.index(face), block)
    d3rows = [[Fraction(0) for _ in range(len(cells) * size)]
              for _ in range(len(faces) * size)]
    for face in faces:
        for cell in cells:
            block = get_block(root_d[2], root_faces.index(face), root_cells.index(cell), size)
            put_block(d3rows, faces.index(face), cells.index(cell), block)
    return matrix(d1rows), matrix(d2rows), matrix(d3rows)


def frame_blocks(archive, vertex_frames):
    vertices = tuple(row["id"] for row in archive["vertices"])
    edges = tuple(row["id"] for row in archive["edges"])
    faces = tuple(row["id"] for row in archive["faces"])
    cells = tuple(row["id"] for row in archive["three_cells"])
    edge_rows = {row["id"]: row for row in archive["edges"]}
    face_rows = {row["id"]: row for row in archive["faces"]}
    cell_rows = {row["id"]: row for row in archive["three_cells"]}
    return (
        block_diagonal(tuple(vertex_frames[name] for name in vertices)),
        block_diagonal(tuple(vertex_frames[edge_rows[name]["source"]] for name in edges)),
        block_diagonal(tuple(vertex_frames[face_rows[name]["base"]] for name in faces)),
        block_diagonal(tuple(vertex_frames[cell_rows[name]["base"]] for name in cells)),
    )


def physical_complex(normalized, blocks):
    return tuple(multiply(multiply(blocks[degree], normalized[degree]),
                          inverse(blocks[degree + 1]))
                 for degree in range(3))


def normalized_quotient_map(source, target, collapsed, size):
    maps = []
    for degree, key in enumerate(("vertices", "edges", "faces", "three_cells")):
        source_rows, target_rows = source[key], target[key]
        target_at = {row["id"]: index for index, row in enumerate(target_rows)}
        rows = [[Fraction(0) for _ in range(len(source_rows) * size)]
                for _ in range(len(target_rows) * size)]
        vertex_map = ({"u": "m", "m": "m", "r": "r"} if collapsed == {"f"}
                      else {"m": "r", "r": "r"} if collapsed == {"g"}
                      else {"u": "r", "m": "r", "r": "r"})
        for column, row in enumerate(source_rows):
            if degree == 0:
                target_id = vertex_map[row["id"]]
            elif degree == 1 and row["id"] in collapsed:
                continue
            else:
                target_id = row["id"]
            put_block(rows, target_at[target_id], column, identity(size))
        maps.append(matrix(rows))
    return tuple(maps)


def physical_quotient_map(normalized_map, source_blocks, target_blocks):
    return tuple(multiply(multiply(target_blocks[degree], normalized_map[degree]),
                          inverse(source_blocks[degree])) for degree in range(4))


def chain_map_checks(qmap, source_d, target_d):
    return tuple(multiply(qmap[degree], source_d[degree])
                 == multiply(target_d[degree], qmap[degree + 1])
                 for degree in range(3))


def changed_basis_complex(differentials, changes):
    return tuple(multiply(multiply(changes[degree], differentials[degree]),
                          inverse(changes[degree + 1])) for degree in range(3))


def _evidence_payload():
    source = build_source_archive()
    middle = collapse_f(source)
    root = collapse_g_after_f(middle)
    direct = collapse_direct(source)
    unit = identity(2)
    fmat = matrix([[1, 1], [0, 1]])
    gmat = matrix([[1, 0], [1, 1]])
    swap = matrix([[0, 1], [1, 0]])
    zmat = matrix([[2, 0], [0, 1]])
    representation = {"a": unit, "b": unit, "t": swap, "x": unit, "z": zmat}
    root_result = root_complex(root, representation)
    root_norm = normalized_complex(root, root_result)
    middle_norm = normalized_complex(middle, root_result)
    source_norm = normalized_complex(source, root_result)
    root_frames = {"r": unit}
    middle_frames = {"m": inverse(gmat), "r": unit}
    source_frames = {"u": inverse(multiply(gmat, fmat)), "m": inverse(gmat), "r": unit}
    root_blocks = frame_blocks(root, root_frames)
    middle_blocks = frame_blocks(middle, middle_frames)
    source_blocks = frame_blocks(source, source_frames)
    root_d = physical_complex(root_norm, root_blocks)
    middle_d = physical_complex(middle_norm, middle_blocks)
    source_d = physical_complex(source_norm, source_blocks)
    qf_norm = normalized_quotient_map(source, middle, {"f"}, 2)
    qg_norm = normalized_quotient_map(middle, root, {"g"}, 2)
    qfg_norm = normalized_quotient_map(source, direct, {"f", "g"}, 2)
    direct_blocks = frame_blocks(direct, root_frames)
    qf = physical_quotient_map(qf_norm, source_blocks, middle_blocks)
    qg = physical_quotient_map(qg_norm, middle_blocks, root_blocks)
    qfg = physical_quotient_map(qfg_norm, source_blocks, direct_blocks)
    q_composes = tuple(multiply(qg[degree], qf[degree]) == qfg[degree]
                       for degree in range(4))
    cells = tuple(row["id"] for row in source["three_cells"])
    faces = tuple(row["id"] for row in source["faces"])
    source_blocks_d3 = {
        cell: {face: get_block(source_d[2], faces.index(face), cells.index(cell), 2)
               for face in faces}
        for cell in cells
    }
    # The middle cell C_bx must be transported back along f before adding it
    # to the two u-based columns.
    derived_rows = [[Fraction(0) for _ in range(2)] for _ in range(len(faces) * 2)]
    for face_index, face in enumerate(faces):
        block = add(add(source_blocks_d3["coherence-ab"][face],
                        multiply(source_blocks_d3["coherence-bx"][face], fmat)),
                    source_blocks_d3["coherence-composite"][face])
        put_block(derived_rows, face_index, 0, block)
    derived = matrix(derived_rows)
    expected_rows = [[Fraction(0) for _ in range(2)] for _ in range(len(faces) * 2)]
    put_block(expected_rows, faces.index("A"), 0, unit)
    put_block(expected_rows, faces.index("D"), 0, unit)
    put_block(expected_rows, faces.index("X"), 0, negate(multiply(gmat, fmat)))
    expected_direct_shell = matrix(expected_rows)
    wrong_order_rows = [list(row) for row in expected_direct_shell]
    put_block(wrong_order_rows, faces.index("X"), 0,
              add(multiply(gmat, fmat), negate(multiply(fmat, gmat))))
    wrong_order = matrix(wrong_order_rows)
    wrong_middle_rows = [[Fraction(0) for _ in range(2)] for _ in range(len(faces) * 2)]
    for face_index, face in enumerate(faces):
        block = add(add(source_blocks_d3["coherence-ab"][face],
                        source_blocks_d3["coherence-bx"][face]),
                    source_blocks_d3["coherence-composite"][face])
        put_block(wrong_middle_rows, face_index, 0, block)
    wrong_middle = matrix(wrong_middle_rows)
    peiffer_column = matrix(tuple(row[cells.index("peiffer-rs") * 2:
                                       cells.index("peiffer-rs") * 2 + 2]
                                   for row in source_d[2]))
    wrong_peiffer_rows = [[Fraction(0) for _ in range(2)] for _ in range(len(faces) * 2)]
    put_block(wrong_peiffer_rows, faces.index("S"), 0,
              add(fmat, negate(inverse(fmat))))
    wrong_peiffer = matrix(wrong_peiffer_rows)
    ranks = tuple(rank_q(value) for value in source_d)
    homology = (len(cells) * 2 - ranks[2], len(faces) * 2 - ranks[1] - ranks[2],
                len(source["edges"]) * 2 - ranks[0] - ranks[1],
                len(source["vertices"]) * 2 - ranks[0])
    # Independent changes of vertex/fold frames.
    f2 = matrix([[2, 0], [0, 1]])
    g2 = matrix([[1, 2], [0, 1]])
    source_frames2 = {"u": inverse(multiply(g2, f2)), "m": inverse(g2), "r": unit}
    source_blocks2 = frame_blocks(source, source_frames2)
    source_d2frames = physical_complex(source_norm, source_blocks2)
    frame_changes = tuple(multiply(source_blocks2[d], inverse(source_blocks[d]))
                          for d in range(4))
    frame_covariance = tuple(multiply(source_d2frames[d], frame_changes[d + 1])
                             == multiply(frame_changes[d], source_d[d])
                             for d in range(3))
    # Face base and orientation changes are separate C2/C3 basis changes.
    c0 = identity(len(source["vertices"]) * 2)
    c1 = identity(len(source["edges"]) * 2)
    c2blocks = [unit for _ in faces]
    c2blocks[faces.index("S")] = gmat
    c2 = block_diagonal(tuple(c2blocks))
    c3 = identity(len(cells) * 2)
    base_changed = changed_basis_complex(source_d, (c0, c1, c2, c3))
    base_covariance = (multiply(base_changed[0], base_changed[1]) == zero(len(c0), len(c2)),
                       multiply(base_changed[1], base_changed[2]) == zero(len(c1), len(c3)))
    o2blocks = [unit for _ in faces]
    o2blocks[faces.index("R")] = negate(unit)
    o3blocks = [unit for _ in cells]
    o3blocks[cells.index("coherence-composite")] = negate(unit)
    orientation_changed = changed_basis_complex(
        source_d, (c0, c1, block_diagonal(tuple(o2blocks)), block_diagonal(tuple(o3blocks))))
    orientation_covariance = (
        multiply(orientation_changed[0], orientation_changed[1]) == zero(len(c0), len(c2)),
        multiply(orientation_changed[1], orientation_changed[2]) == zero(len(c1), len(c3)),
        tuple(rank_q(value) for value in orientation_changed) == ranks,
    )
    return {
        "format_version": "Coh_poly/nested-twisted-three-chain-evidence/v1",
        "identifier": "Coh_poly/work519-nested-twisted-three-chain-evidence/v1",
        "convention": "column fibers, left path transport, right suffix Fox derivative",
        "matrices": {"F": fmat, "G": gmat, "GF": multiply(gmat, fmat), "FG": multiply(fmat, gmat)},
        "flat_relations": tuple(relation == unit for relation in root_result[1]),
        "chain_squares": {
            "source_d1d2_zero": multiply(source_d[0], source_d[1]) == zero(len(source_d[0]), len(source_d[1][0])),
            "source_d2d3_zero": multiply(source_d[1], source_d[2]) == zero(len(source_d[1]), len(source_d[2][0])),
            "middle_d1d2_zero": multiply(middle_d[0], middle_d[1]) == zero(len(middle_d[0]), len(middle_d[1][0])),
            "middle_d2d3_zero": multiply(middle_d[1], middle_d[2]) == zero(len(middle_d[1]), len(middle_d[2][0])),
            "root_d1d2_zero": multiply(root_d[0], root_d[1]) == zero(len(root_d[0]), len(root_d[1][0])),
            "root_d2d3_zero": multiply(root_d[1], root_d[2]) == zero(len(root_d[1]), len(root_d[2][0])),
        },
        "chain_maps": {"qf": chain_map_checks(qf, source_d, middle_d),
                       "qg": chain_map_checks(qg, middle_d, root_d),
                       "qfg": chain_map_checks(qfg, source_d, root_d),
                       "q_composes": q_composes},
        "source_d3_blocks": source_blocks_d3,
        "derived": {
            "computed": derived, "expected": expected_direct_shell,
            "composition_holds": derived == expected_direct_shell,
            "chain_zero": multiply(source_d[1], derived) == zero(len(source_d[1]), 2),
            "wrong_GF_to_FG_chain_zero": multiply(source_d[1], wrong_order) == zero(len(source_d[1]), 2),
            "omit_middle_F_chain_zero": multiply(source_d[1], wrong_middle) == zero(len(source_d[1]), 2),
            "omit_middle_F_matches_direct": wrong_middle == expected_direct_shell,
        },
        "peiffer": {
            "column": peiffer_column, "column_zero": peiffer_column == zero(len(peiffer_column), 2),
            "inverse_whisker_guess_chain_zero": multiply(source_d[1], wrong_peiffer) == zero(len(source_d[1]), 2),
        },
        "ranks": ranks, "homology_H3_H2_H1_H0": homology,
        "covariance": {"fold_frames": frame_covariance,
                       "face_base": base_covariance,
                       "orientations": orientation_covariance},
    }


def build_evidence_archive():
    payload = _evidence_payload()
    payload["archive_digest"] = _digest(payload)
    return payload


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    archive_semantic_digest: str
    convention: str
    fold_matrices_noncommute: bool
    flat_faces: int
    chain_square_checks: int
    chain_square_failures: int
    chain_map_checks: int
    chain_map_failures: int
    quotient_composition_checks: int
    quotient_composition_failures: int
    source_ranks: tuple[int, int, int]
    source_homology_h3_h2_h1_h0: tuple[int, int, int, int]
    C_ab_blocks_A_B_R: tuple[tuple[tuple[Fraction, ...], ...], ...]
    C_bx_blocks_B_S_X: tuple[tuple[tuple[Fraction, ...], ...], ...]
    C_composite_blocks_D_R_S: tuple[tuple[tuple[Fraction, ...], ...], ...]
    peiffer_column_zero: bool
    derived_direct_composition_holds: bool
    derived_direct_chain_zero: bool
    wrong_fold_order_chain_zero: bool
    omitted_middle_transport_chain_zero: bool
    omitted_middle_transport_matches_direct: bool
    inverse_peiffer_whisker_chain_zero: bool
    fold_frame_covariance: tuple[bool, bool, bool]
    face_base_covariance: tuple[bool, bool]
    orientation_covariance: tuple[bool, bool, bool]
    approximate_arithmetic_used: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence_archive()
    blocks = evidence["source_d3_blocks"]
    chain_squares = tuple(evidence["chain_squares"].values())
    chain_maps = tuple(value for name in ("qf", "qg", "qfg")
                       for value in evidence["chain_maps"][name])
    qcomp = evidence["chain_maps"]["q_composes"]
    raw = (json.dumps(_canonical(evidence), sort_keys=True, indent=2, ensure_ascii=True)
           + "\n").encode("ascii")
    sha = hashlib.sha256(raw).hexdigest()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    derived, peiffer, covariance = evidence["derived"], evidence["peiffer"], evidence["covariance"]
    checks = (
        evidence["matrices"]["GF"] != evidence["matrices"]["FG"],
        all(evidence["flat_relations"]), all(chain_squares), all(chain_maps), all(qcomp),
        evidence["ranks"] == (6, 7, 6),
        evidence["homology_H3_H2_H1_H0"] == (2, 1, 1, 0),
        peiffer["column_zero"], derived["composition_holds"], derived["chain_zero"],
        not derived["wrong_GF_to_FG_chain_zero"],
        derived["omit_middle_F_chain_zero"],
        not derived["omit_middle_F_matches_direct"],
        not peiffer["inverse_whisker_guess_chain_zero"],
        all(covariance["fold_frames"]), all(covariance["face_base"]),
        all(covariance["orientations"]), committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, sha, evidence["archive_digest"],
        evidence["convention"], evidence["matrices"]["GF"] != evidence["matrices"]["FG"],
        sum(evidence["flat_relations"]), len(chain_squares),
        sum(not value for value in chain_squares), len(chain_maps),
        sum(not value for value in chain_maps), len(qcomp), sum(not value for value in qcomp),
        evidence["ranks"], evidence["homology_H3_H2_H1_H0"],
        (blocks["coherence-ab"]["A"], blocks["coherence-ab"]["B"], blocks["coherence-ab"]["R"]),
        (blocks["coherence-bx"]["B"], blocks["coherence-bx"]["S"], blocks["coherence-bx"]["X"]),
        (blocks["coherence-composite"]["D"], blocks["coherence-composite"]["R"],
         blocks["coherence-composite"]["S"]),
        peiffer["column_zero"], derived["composition_holds"], derived["chain_zero"],
        derived["wrong_GF_to_FG_chain_zero"], derived["omit_middle_F_chain_zero"],
        derived["omit_middle_F_matches_direct"],
        peiffer["inverse_whisker_guess_chain_zero"], covariance["fold_frames"],
        covariance["face_base"], covariance["orientations"], False,
        sum(not check for check in checks),
        "right-Fox-linearization-on-the-root-pulled-back-through-composed-tree-frames-produces-inner-shell-block-minus-F-outer-shell-block-minus-G-and-direct-shell-block-minus-GF-the-derived-column-is-exactly-Cab-plus-Cbx-composed-with-F-plus-Ccomposite-all-stage-and-direct-chain-maps-compose-wrong-FG-order-and-inverse-Peiffer-whisker-break-d2d3-while-omitting-the-middle-F-produces-a-different-cycle-that-only-typed-fiber-composition-rejects-and-frame-base-orientation-changes-remain-covariant",
        "",
    ))


def verify(report, freeze_digest=True, check_committed=True):
    expected_ok = (not freeze_digest or (
        report.digest == EXPECTED_REPORT_DIGEST
        and report.archive_sha256 == EXPECTED_ARCHIVE_SHA256
        and report.archive_semantic_digest == EXPECTED_ARCHIVE_SEMANTIC_DIGEST
    ))
    committed_ok = (not check_committed or
                    (_root() / report.archive_path).exists() and
                    hashlib.sha256((_root() / report.archive_path).read_bytes()).hexdigest()
                    == report.archive_sha256)
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.fold_matrices_noncommute and report.flat_faces == 7
        and report.chain_square_failures == 0 and report.chain_map_failures == 0
        and report.quotient_composition_failures == 0
        and report.source_ranks == (6, 7, 6)
        and report.source_homology_h3_h2_h1_h0 == (2, 1, 1, 0)
        and report.peiffer_column_zero and report.derived_direct_composition_holds
        and report.derived_direct_chain_zero
        and not report.wrong_fold_order_chain_zero
        and report.omitted_middle_transport_chain_zero
        and not report.omitted_middle_transport_matches_direct
        and not report.inverse_peiffer_whisker_chain_zero
        and all(report.fold_frame_covariance) and all(report.face_base_covariance)
        and all(report.orientation_covariance) and not report.approximate_arithmetic_used
        and report.digest == _digest(replace(report, digest=""))
        and expected_ok and committed_ok
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed=check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 519 nested twisted three-chain")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
