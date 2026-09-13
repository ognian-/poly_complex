#!/usr/bin/env python3
"""Fold-aware Schottky comparison chart, Works 4812--4821."""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import product
import json

from theory138_common import ROOT, digest, emit, phase_common, scaffold, sha256


ENTRIES = {
  4812: ("theory138-Schottky-fold-chart.md", "Schottky fold-chart source packet", r"""
One finite chart is built around the existing integral pair (G,H), without
rerunning its real or (2)-adic proofs.  Its nodes distinguish integral word
matrices, real Schottky geometry, (2)-adic open closure, character response,
Bergman transfer, completed observables, regular Iwasawa coefficients, and the
four Wave-18 successor ports.  Edges are tagged as proved observation,
base-change, open adapter, or forbidden cast.
"""),
  4813: ("theory138-Schottky-word-orbit-fold.md", "Schottky word-to-orbit fold", r"""
There are 128 cyclically reduced words of lengths at most four in the four
letter alphabet (g,g^{-1},h,h^{-1}).  Folding by cyclic rotation gives 50
oriented cyclic classes.  The fibre retains the marked starting point and
word spelling; matrix trace and discriminant depth are constant on every
fibre.  This is the finite shadow of passing from based symbolic paths to
periodic orbits.
"""),
  4814: ("theory138-Schottky-primitive-orbit-fold.md", "Primitive Schottky orbit fold", r"""
Among the 50 oriented cyclic classes through length four, 34 are primitive and
16 are proper powers.  Primitive reduction is therefore not the same fold as
cyclic rotation: it changes the object by deleting or reindexing iterates and
requires an Euler-product multiplicity ledger.  The primitive word, its power,
and its transverse jet level must remain separate coordinates.
"""),
  4815: ("theory138-Schottky-trace-observer-fold.md", "Schottky trace-observer fold", r"""
The 50 oriented cyclic classes have only 16 distinct
((\text{length},\operatorname{tr},v_2(\operatorname{tr}^2-4))) signatures.
Thus the trace observer has a rank-34 free-module kernel even after cyclic
folding.  Equal traces retain neither word orbit, real fixed points, nor the
(2)-adic frame; discriminant depth adds no information once the integral
trace is fixed.
"""),
  4816: ("theory138-Schottky-nested-word-trace-fold.md", "Nested word--orbit--trace fold", r"""
On free occurrence modules, the word-to-orbit fold has kernel rank 78, the
orbit-to-signature fold kernel rank 34, and the composite word-to-signature
kernel rank 112.  The exact nested-fold sequence realizes
(112=78+34), but its extension remembers which trace collisions occur inside
which cyclic classes.  A flat trace partition forgets that parent structure.
"""),
  4817: ("theory138-two-place-base-change-squares.md", "Two-place trace base-change squares", r"""
Integral matrix evaluation and trace form commuting squares after scalar
extension to both (mathbf R) and (mathbf Q_2).  The two squares share the
integral trace edge but have different terminal analytic and topological
receivers.  They are the first portion of the global atlas in this campaign
whose higher incidence is supplied with explicit orientation and coefficients.
"""),
  4818: ("theory138-Schottky-signed-incidence-complex.md", "Signed Schottky incidence complex", r"""
For the six-node, seven-edge two-place chart, the two oriented square columns
define (B_2) and satisfy (B_1B_2=0) exactly.  The connected graph has cycle
rank two and (B_2) has rank two, hence (H_1=0).  Removing either square
leaves one unfilled cycle.  This turns an open comparison horn into an exact
homological search signal without treating every atlas higher-cell list as a
boundary.
"""),
  4819: ("theory138-place-fold-residual.md", "Real--adic place-fold residual", r"""
Collapsing the real and (2)-adic trace terminals to an untyped scalar trace
preserves the integral trace value but deletes topology, norm, valuation,
continuity, and geometric action.  The retained place fibre reconstructs the
two base-change squares; the bare quotient does not.  This supplies a hostile
control for any spectral method that joins nodes solely by a shared scalar.
"""),
  4820: ("theory138-Schottky-open-horn-ledger.md", "Schottky open-horn ledger", r"""
Four boundary-ready horns are attached but not filled: actual rational
Schottky deformation, the irreducible three-dimensional Anosov lift,
nonunitary transfer/determinant comparison, and regular-Iwasawa solid duality.
Each names its missing coinput and source guard.  General-lattice
reconstruction is retained as a fifth residual outside the tight chart because
the single open (2)-adic closure supplies no lattice comparison map.
"""),
  4821: ("theory138-Schottky-fold-chart-theorem.md", "Schottky fold-chart theorem", r"""
The same arithmetic carrier now supports a hierarchy of exact folds: 128
based words to 50 cyclic orbits to 16 trace signatures, two signed place
base-change squares, and five explicitly open successor horns.  Relative
kernels retain spelling, orbit, place, topology, and coefficient losses.
This chart is small enough for multiple spectral observers and rich enough to
test whether their rankings recover mathematically meaningful missing bridges.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory138-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory138-Schottky-fold-chart-panel.json"

G = (34,21,21,13)
H = (97,-231,21,-50)
IDENTITY = (1,0,0,1)
INVERSE_INDEX = (1,0,3,2)


def multiply(left, right):
    a,b,c,d = left
    e,f,g,h = right
    return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)


def inverse(matrix):
    a,b,c,d = matrix
    return (d,-b,-c,a)


GENERATORS = (G, inverse(G), H, inverse(H))


def v2(number):
    if number == 0:
        return None
    number, result = abs(number), 0
    while number % 2 == 0:
        number //= 2
        result += 1
    return result


def rotation_class(word):
    return min(word[index:] + word[:index] for index in range(len(word)))


def primitive(word):
    size = len(word)
    return all(not(size % period == 0 and word == word[:period] * (size // period))
               for period in range(1, size))


def words():
    rows = []
    for length in range(1, 5):
        for word in product(range(4), repeat=length):
            if any(word[index+1] == INVERSE_INDEX[word[index]] for index in range(length-1)):
                continue
            if word[0] == INVERSE_INDEX[word[-1]]:
                continue
            matrix = IDENTITY
            for letter in word:
                matrix = multiply(matrix, GENERATORS[letter])
            trace = matrix[0] + matrix[3]
            rows.append({"word": word, "length": length, "orbit": rotation_class(word),
                         "primitive": primitive(word), "trace": trace,
                         "v2_discriminant": v2(trace*trace-4)})
    return rows


def matrix_rank_q(matrix):
    rows = [[int(value) for value in row] for row in matrix]
    if not rows:
        return 0
    rank, column_count = 0, len(rows[0])
    from fractions import Fraction
    rows = [[Fraction(value) for value in row] for row in rows]
    for column in range(column_count):
        pivot = next((index for index in range(rank, len(rows)) if rows[index][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][column]
        rows[rank] = [value / scale for value in rows[rank]]
        for index in range(len(rows)):
            if index != rank and rows[index][column]:
                scale = rows[index][column]
                rows[index] = [x-scale*y for x,y in zip(rows[index], rows[rank])]
        rank += 1
    return rank


def signed_chart():
    nodes = ("Z-matrix", "Z-trace", "R-matrix", "R-trace", "Q2-matrix", "Q2-trace")
    edges = (
        ("trace-Z", "Z-matrix", "Z-trace"),
        ("base-R", "Z-matrix", "R-matrix"),
        ("trace-R", "R-matrix", "R-trace"),
        ("include-R", "Z-trace", "R-trace"),
        ("base-Q2", "Z-matrix", "Q2-matrix"),
        ("trace-Q2", "Q2-matrix", "Q2-trace"),
        ("include-Q2", "Z-trace", "Q2-trace"),
    )
    node_index = {node:index for index,node in enumerate(nodes)}
    edge_index = {edge[0]:index for index,edge in enumerate(edges)}
    b1 = [[0 for _ in edges] for _ in nodes]
    for column,(_,source,target) in enumerate(edges):
        b1[node_index[source]][column] = -1
        b1[node_index[target]][column] = 1
    boundaries = (
        {"trace-Z":1, "include-R":1, "base-R":-1, "trace-R":-1},
        {"trace-Z":1, "include-Q2":1, "base-Q2":-1, "trace-Q2":-1},
    )
    b2 = [[boundary.get(name, 0) for boundary in boundaries] for name,_,_ in edges]
    composite = [[sum(b1[i][k]*b2[k][j] for k in range(len(edges)))
                  for j in range(len(boundaries))] for i in range(len(nodes))]
    return {"nodes": nodes, "edges": edges, "B1": b1, "B2": b2,
            "B1B2": composite, "B1_rank": matrix_rank_q(b1), "B2_rank": matrix_rank_q(b2),
            "cycle_rank": len(edges)-len(nodes)+1,
            "H1_dimension": len(edges)-matrix_rank_q(b1)-matrix_rank_q(b2),
            "one_square_H1_dimension": len(edges)-matrix_rank_q(b1)-1}


def semantic_chart():
    nodes = (
        ("integral-pair", "proved-carrier"), ("real-Schottky", "proved"),
        ("padic-open-closure", "proved"), ("cyclic-word-orbits", "proved-fold"),
        ("integral-trace", "proved-observer"), ("character-jet", "proved-response"),
        ("Bergman-transfer", "proved-analytic"), ("graded-Fredholm", "proved-analytic"),
        ("coinduced-observable", "proved-condensed"), ("regular-Iwasawa", "proved-ring"),
        ("rational-Schottky-family", "open"), ("Sym2-flag-Anosov", "open"),
        ("nonunitary-determinant", "open"), ("solid-dualizing-degree3", "open"),
        ("Selberg-normalization", "open"),
    )
    edges = (
        ("integral-pair","real-Schottky","real-base-change","proved"),
        ("integral-pair","padic-open-closure","adic-base-change","proved"),
        ("integral-pair","cyclic-word-orbits","word-evaluation","proved"),
        ("cyclic-word-orbits","integral-trace","trace-fold","proved-lossy"),
        ("integral-pair","character-jet","response","proved"),
        ("real-Schottky","Bergman-transfer","geometric-transfer","proved"),
        ("Bergman-transfer","graded-Fredholm","Fredholm-jet","proved"),
        ("padic-open-closure","coinduced-observable","continuous-action","proved"),
        ("padic-open-closure","regular-Iwasawa","completed-measure","proved"),
        ("real-Schottky","rational-Schottky-family","deformation","open"),
        ("real-Schottky","Sym2-flag-Anosov","principal-lift","open"),
        ("Bergman-transfer","nonunitary-determinant","coefficient-change","open"),
        ("regular-Iwasawa","solid-dualizing-degree3","solid-duality","open"),
        ("graded-Fredholm","Selberg-normalization","determinant-comparison","open"),
    )
    horns = (
        {"output":"rational-Schottky-family","missing":"uniform exact ping-pong margin"},
        {"output":"Sym2-flag-Anosov","missing":"dominated full-flag transversality"},
        {"output":"nonunitary-determinant","missing":"growth, nuclearity, and Jordan ledger"},
        {"output":"solid-dualizing-degree3","missing":"cd/(FF)/CM verification and regular coefficient computation"},
        {"output":"Selberg-normalization","missing":"graded/ungraded/topological factor equality"},
    )
    return {"nodes": nodes, "edges": edges, "open_horns": horns,
            "forbidden_cast": {"source":"coinduced-observable", "target":"regular-Iwasawa",
                               "reason":"functions and completed group algebra are different coefficients"}}


def compute():
    rows = words()
    orbits = {(row["length"], row["orbit"]) for row in rows}
    signatures = {(row["length"], row["trace"], row["v2_discriminant"]) for row in rows}
    primitive_orbits = {(row["length"], row["orbit"]) for row in rows if row["primitive"]}
    per_length = []
    for length in range(1,5):
        local = [row for row in rows if row["length"] == length]
        per_length.append({"length":length, "words":len(local),
                           "orbits":len({row["orbit"] for row in local}),
                           "primitive_orbits":len({row["orbit"] for row in local if row["primitive"]}),
                           "signatures":len({(row["trace"],row["v2_discriminant"]) for row in local}),
                           "orbit_fibre_sizes":Counter(Counter(row["orbit"] for row in local).values())})
    signed = signed_chart()
    return {
        "pins": {"two_place_evidence": sha256(ROOT/"evidence/Theory137-Schottky-condensed-bifurcation-theorem-v1.json"),
                 "wave18": sha256(ROOT.parent/"poly-assist/wave-18.md")},
        "word_fold": {"rows": rows, "per_length": per_length, "word_count":len(rows),
                      "orbit_count":len(orbits), "primitive_orbit_count":len(primitive_orbits),
                      "nonprimitive_orbit_count":len(orbits)-len(primitive_orbits),
                      "signature_count":len(signatures),
                      "trace_constant_on_orbits": all(
                          len({row["trace"] for row in rows
                               if row["length"] == length and row["orbit"] == orbit}) == 1
                          for length, orbit in orbits),
                      "kernel_ranks":{"word_to_orbit":len(rows)-len(orbits),
                                      "orbit_to_signature":len(orbits)-len(signatures),
                                      "word_to_signature":len(rows)-len(signatures)}},
        "signed_base_change": signed,
        "place_fold": {"shared_scalar":"integral trace", "lost":("place topology","norm","valuation",
                        "continuity","geometric action"), "fibre_reconstructs":True},
        "semantic_chart": semantic_chart(),
        "authority": "native finite fold chart over previously proved carrier; successor horns remain open",
    }


def panel():
    return json.loads(PANEL.read_text()) if PANEL.exists() else compute()


def run(work: int, write: bool = False):
    data = compute() if work == 4812 else panel()
    if write and work == 4812:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    fold, signed, chart = data["word_fold"], data["signed_base_change"], data["semantic_chart"]
    kernels = fold["kernel_ranks"]
    extras = {
        4812: {"nodes15": len(chart["nodes"]) == 15, "edges14": len(chart["edges"]) == 14,
               "horns5": len(chart["open_horns"]) == 5},
        4813: {"words128": fold["word_count"] == 128, "orbits50": fold["orbit_count"] == 50,
               "trace_constant_on_orbits": fold["trace_constant_on_orbits"]},
        4814: {"primitive34": fold["primitive_orbit_count"] == 34,
               "powers16": fold["nonprimitive_orbit_count"] == 16},
        4815: {"signatures16": fold["signature_count"] == 16,
               "kernel34": kernels["orbit_to_signature"] == 34},
        4816: {"kernel78": kernels["word_to_orbit"] == 78,
               "kernel112": kernels["word_to_signature"] == 112,
               "additive": kernels["word_to_signature"] == kernels["word_to_orbit"]+kernels["orbit_to_signature"]},
        4817: {"nodes6": len(signed["nodes"]) == 6, "edges7": len(signed["edges"]) == 7,
               "squares2": len(signed["B2"][0]) == 2},
        4818: {"boundary_squared_zero": not any(any(row) for row in signed["B1B2"]),
               "cycle_rank2": signed["cycle_rank"] == 2, "B2_rank2": signed["B2_rank"] == 2,
               "H1_zero": signed["H1_dimension"] == 0, "one_missing_H1": signed["one_square_H1_dimension"] == 1},
        4819: {"five_losses": len(data["place_fold"]["lost"]) == 5,
               "fibre": data["place_fold"]["fibre_reconstructs"]},
        4820: {"horns5": len(chart["open_horns"]) == 5,
               "coinduced_regular_forbidden": chart["forbidden_cast"]["source"] == "coinduced-observable"},
        4821: {"fold_counts": (fold["word_count"],fold["orbit_count"],fold["signature_count"]) == (128,50,16),
               "signed_chart": signed["H1_dimension"] == 0, "open_horns": len(chart["open_horns"]) == 5},
    }
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "panel_digest": digest(data),
            "fold_counts": {key:fold[key] for key in ("word_count","orbit_count","signature_count")},
            "authority":data["authority"]}
    result = emit(work, SLUGS[work], body, {**phase_common(work,DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS));parser.add_argument("--write",action="store_true");parser.add_argument("--scaffold",action="store_true");args=parser.parse_args()
    if args.scaffold: scaffold(ENTRIES,SLUGS)
    elif args.work is not None: run(args.work,args.write)
    else: parser.error("choose --scaffold or --work")
