"""exp54 -- executable regressions for the live definition/theorem ledger.

This experiment does not prove the later work-40--67 theorems.  It freezes the
counterexamples and scope checks that work 39 needs before those stages can be
stated honestly.  Work 47 extends the same regression with vacuous-declaration
quarantine and exact Audit-3 machine/Markdown identifier parity:

* edgewise sound, quotient-sound, and balanced-debt are different notions;
* a one-seed BFS is connected by construction;
* H_1=0 does not imply simple connectivity, and duplicate 2-cells need not be
  homotopically redundant;
* the work-21/23 equal-boundary 2-generator type fills every 1-cycle by
  construction and therefore cannot certify FDT;
* carrier predicates are homology screens, not recognition algorithms;
* Orlik--Solomon beta_1 is not a circuit count;
* sigma_i^2 != 1 distinguishes braid from symmetric exchange, not
  Reidemeister I;
* generatorwise braid arity reduction does not respect Yang--Baxter;
* the correct tetrahedral 6j action equals geometric S_4;
* the work-36 pentagon ideal is nonradical of length 113; and
* the completed Audit-3 campaign retains exact machine/human/artifact parity.

Run in Environment A (Sage/Singular is required for the final two algebraic
checks and for the faithful braid normal form).
"""

from __future__ import annotations

import itertools
import json
import os
from pathlib import Path
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp
from sage.all import AlternatingGroup, Matrix, QQ, simplicial_complexes

from apoly import completeness as C
from apoly import pachner as P
from apoly.bfrob import _reindex_merge
from apoly.braid import braid_nf_key
from apoly.cat import cat_phi, euler_characteristic
from apoly.cell import (
    CellComplex,
    has_trivial_reduced_homology,
    is_contractible,
    is_closed_3sphere,
    is_pl_3ball,
    passes_homology_3sphere_screen,
    passes_homology_ball_screen,
    sphere3_cell,
    tetrahedron_cell,
    to_simplicial_full,
)
from apoly.incidence import orlik_solomon
from apoly.core import ArithComplex
from apoly.semantics import (
    EdgeSemantics,
    PathSemantics,
    assess_path,
    classify_edge,
)
from apoly.sixj import (
    geometric_tetrahedral_edge_group,
    sixj_tetrahedral_edge_group,
)
from experiments.exp51_pentagon_variety import build_ideal


PASS = 0
FAIL = 0


def section(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


def check(label: str, cond: bool, detail: str = "") -> None:
    global PASS, FAIL
    ok = bool(cond)
    PASS += int(ok)
    FAIL += int(not ok)
    print(f"  [{'PASS' if ok else 'FAIL'}] {label}"
          + (f" -- {detail}" if detail else ""))


def semantic_regressions() -> None:
    section("§A  exact move semantics")
    x, y = sp.symbols("x y")
    quotient_nf = lambda f: sp.expand(f.subs(y, x))
    check("zero defect is edgewise sound",
          classify_edge(0) is EdgeSemantics.EDGEWISE_SOUND)
    check("x-y is quotient-sound modulo <x-y>",
          classify_edge(x - y, quotient_normal_form=quotient_nf)
          is EdgeSemantics.QUOTIENT_SOUND)
    check("a generic nonzero defect incurs debt",
          classify_edge(x) is EdgeSemantics.DEBT_INCURRING)

    balanced = assess_path([x, -x])
    check("[x,-x] is balanced debt, not edgewise sound",
          balanced.semantics is PathSemantics.BALANCED_DEBT,
          f"profile={balanced.profile}")
    quotient = assess_path([x - y, y - x], quotient_normal_form=quotient_nf)
    check("an edgewise quotient path remains quotient-sound",
          quotient.semantics is PathSemantics.QUOTIENT_SOUND)
    check("nonzero endpoint debt is unbalanced",
          assess_path([x]).semantics is PathSemantics.UNBALANCED)


def bfs_regressions() -> None:
    section("§B  one-seed BFS scope")
    capped = C.explore_ball_graph(
        P.tetrahedron([1, 1, 1, 1]),
        [0, 1],
        max_verts=5,
        max_tets=5,
        max_nodes=1,
        verify_ball=False,
    )
    zero_tet = C.canonical_key(P.tetrahedron([0, 0, 0, 0]))
    check("a node-capped search records seed-component provenance",
          capped.scope == "seed_component"
          and capped.truncated
          and not capped.search_exhausted
          and not capped.ambient_universe_enumerated)
    check("a within-budget target may be absent from a connected stored graph",
          zero_tet not in capped.nodes and len(C.components(capped)) == 1)

    g = C.explore_ball_graph(
        P.tetrahedron([1, 1, 1, 1]),
        [0, 1],
        max_verts=5,
        max_tets=5,
        max_nodes=40,
        verify_ball=False,
    )
    check("the stored one-seed graph has one component by construction",
          len(C.components(g)) == 1, f"nodes={g.num_nodes()}")
    parent_witness = all(
        k == g.seed_key
        or any(g.dist.get(k2) == g.dist[k] - 1 for k2, _kind, _d in g.adj[k])
        for k in g.nodes
    )
    check("every nonseed stored node has a predecessor at distance d-1",
          parent_witness)
    check("the implementation labels the result reachable-from-one-seed",
          g.scope == "seed_component"
          and not g.ambient_universe_enumerated
          and "necessarily one" in (C.components.__doc__ or ""))


def rewrite_regressions() -> None:
    section("§C  rewrite theorem boundaries")
    # A_5 is nontrivial and perfect.  Hence H_1(A_5;Z)=A_5^ab=0 although
    # pi_1=A_5 is certainly nontrivial.
    a5 = AlternatingGroup(5).gap()
    check("A5 is a nontrivial perfect group: H1=0 does not imply pi1=1",
          int(a5.Size()) == 60 and int(a5.DerivedSubgroup().Size()) == 60)

    # Two 2-cells with the same attaching loop give d2=[1 1].  Without a
    # 3-cell, ker(d2) has rank one: deduplicating the columns deletes H2.
    d2 = Matrix(QQ, [[1, 1]])
    check("equal-boundary 2-cells carry a nonzero identity among relations",
          d2.right_kernel().dimension() == 1)

    root = Path(__file__).resolve().parents[1]
    capstone = (root / "env-lean/EnvLean/Capstone.lean").read_text()
    certs = (root / "env-lean/EnvLean/Certs.lean").read_text()
    squier = (root / "env-lean/EnvLean/Squier.lean").read_text()
    squier3 = (root / "env-lean/EnvLean/Squier3.lean").read_text()
    squier_complex = (root / "env-lean/EnvLean/SquierComplex.lean").read_text()
    betti_one = (root / "env-lean/EnvLean/BettiOne.lean").read_text()
    exp07 = (root / "experiments/exp07_local_moves.py").read_text()
    exp46 = (root / "experiments/exp46_completeness.py").read_text()
    check("the capstone pi0 theorem explicitly assumes termination and local confluence",
          "(hwf : WellFounded" in capstone and
          "(hlc : LocallyConfluent" in capstone)
    structure = squier.split("structure Squier2Cell", 1)[1].split(
        "noncomputable def cellBoundary", 1
    )[0]
    check("the historical Squier2Cell omits WalkValid from its fields",
          "valid :" not in structure)
    check("the vacuous Prop-4.1 carrier axiom is absent from the theorem surface",
          not re.search(
              r"^\s*(?:axiom|theorem)\s+prop4p1_lower_bound\b",
              certs,
              flags=re.MULTILINE,
          )
          and "def prop4p1_lower_bound : Unit := ()" in certs
          and "@[deprecated" in certs)
    check("the vacuous tower-contractibility theorem is quarantined as Unit",
          not re.search(
              r"^\s*(?:axiom|theorem)\s+squiertower_contractible\b",
              squier3,
              flags=re.MULTILINE,
          )
          and "def squiertower_contractible : Unit := ()" in squier3
          and "@[deprecated" in squier3)
    check("legacy experiment placeholders and dead branches are absent",
          "# placeholder" not in exp07
          and "and False" not in exp46
          and "every path edge has an explicit stored move-kind label" in exp46)
    sc_structure = squier_complex.split("structure Squier2Cell", 1)[1].split(
        "abbrev S2", 1
    )[0]
    check("work-21 S2 checks only equal boundaries, not composable paths",
          "pathA_boundary" in sc_structure
          and "pathB_boundary" in sc_structure
          and "WalkValid" not in sc_structure
          and "universalCycleFiller" in squier_complex)
    bo_structure = betti_one.split("structure Squier2CellO", 1)[1].split(
        "abbrev S2O", 1
    )[0]
    check("work-23 exactness is now exposed as tautological cycle filling",
          "WalkValid" not in bo_structure
          and "universalCycleFillerO" in betti_one
          and "theorem b1_zero_tautological" in betti_one)


def carrier_and_os_regressions() -> None:
    section("§D  carrier screens and actual OS Betti numbers")
    tet = tetrahedron_cell()
    s3 = sphere3_cell()
    check("the acyclicity compatibility alias has identical behavior",
          is_contractible(tet) == has_trivial_reduced_homology(tet))
    check("the historical PL-ball name aliases the homology screen",
          is_pl_3ball(tet) == passes_homology_ball_screen(tet))
    check("the historical S3 name aliases the homology-sphere screen",
          is_closed_3sphere(s3) == passes_homology_3sphere_screen(s3))
    check("the corrected API says screen rather than recognition",
          "does not" in (passes_homology_ball_screen.__doc__ or "") and
          "recognition" in (passes_homology_3sphere_screen.__doc__ or ""))

    def from_sage_facets(facets) -> CellComplex:
        facets = [tuple(int(v) for v in f) for f in facets]
        verts = sorted(set().union(*(set(f) for f in facets)))
        carrier = CellComplex(labels={v: 1 for v in verts})
        for tet_vertices in facets:
            ordered = sorted(tet_vertices)
            base = carrier.add_face(ordered[1:])
            carrier.add_cell(ordered[0], base)
        return carrier

    poincare = simplicial_complexes.PoincareHomologyThreeSphere()
    facets = list(poincare.facets())
    poincare_carrier = from_sage_facets(facets)
    punctured_carrier = from_sage_facets(facets[1:])
    pi1_closed = to_simplicial_full(poincare_carrier).fundamental_group().order()
    pi1_punctured = to_simplicial_full(punctured_carrier).fundamental_group().order()
    check("Poincare sphere passes the historical S3 screen but has |pi1|=120",
          passes_homology_3sphere_screen(poincare_carrier)
          and pi1_closed == 120)
    check("its puncture passes the historical ball screen but has |pi1|=120",
          passes_homology_ball_screen(punctured_carrier)
          and pi1_punctured == 120)

    os3 = orlik_solomon([(1, 0), (0, 1), (1, 1)])
    os4 = orlik_solomon([(1, 0), (0, 1), (1, 1), (1, -1)])
    a3_normals = [
        (1, -1, 0), (1, 0, -1), (1, 0, 0),
        (0, 1, -1), (0, 1, 0), (0, 0, 1),
    ]
    os_a3 = orlik_solomon(a3_normals)
    check("three simple central rank-2 lines have OS Betti (1,3,2)",
          os3["betti"] == (1, 3, 2),
          f"circuits={os3['n_circuits']}, betti={os3['betti']}")
    check("four simple central rank-2 lines have OS Betti (1,4,3)",
          os4["betti"] == (1, 4, 3),
          f"circuits={os4['n_circuits']}, betti={os4['betti']}")
    check("the actual A3 braid arrangement has OS Betti (1,6,11,6)",
          os_a3["betti"] == (1, 6, 11, 6),
          f"circuits={os_a3['n_circuits']}, betti={os_a3['betti']}")
    check("OS beta1 is hyperplane count here, not circuit count",
          os3["beta1"] == 3 != os3["n_circuits"])


def braid_regressions() -> None:
    section("§E  braid terminology and invalid arity reindexing")
    identity = braid_nf_key(2, ())
    square = braid_nf_key(2, ((0, 1), (0, 1)))
    check("sigma_0^2 != 1 in B2 (braid versus symmetric quotient)",
          square != identity)

    lhs = ((0, 1), (1, 1), (0, 1))
    rhs = ((1, 1), (0, 1), (1, 1))
    check("the two B3 Yang--Baxter words are equal",
          braid_nf_key(3, lhs) == braid_nf_key(3, rhs))
    lhs_m = _reindex_merge(lhs, 0)
    rhs_m = _reindex_merge(rhs, 0)
    check("generatorwise merge sends them to unequal B2 words",
          braid_nf_key(2, lhs_m) != braid_nf_key(2, rhs_m),
          f"images={lhs_m} and {rhs_m}")


def _close(gens):
    group = {tuple(range(6))}
    frontier = list(group)
    while frontier:
        g = frontier.pop()
        for h in gens:
            gh = tuple(g[i] for i in h)
            if gh not in group:
                group.add(gh)
                frontier.append(gh)
    return group


def symmetry_regressions() -> None:
    section("§F  correct tetrahedral 6j action")
    edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    eidx = {e: i for i, e in enumerate(edges)}

    def edge_perm(pi):
        p = [0] * 6
        for i, (a, b) in enumerate(edges):
            p[eidx[tuple(sorted((pi[a], pi[b])))]] = i
        return tuple(p)

    geom = set(geometric_tetrahedral_edge_group())
    check("the exported geometric action agrees with direct vertex permutations",
          geom == {edge_perm(pi) for pi in itertools.permutations(range(4))})
    arg_to_edge = (0, 3, 5, 2, 1, 4)  # (a,b,c,d,e,f) -> edge index

    def on_edges(arg_perm):
        p = [0] * 6
        for i in range(6):
            p[arg_to_edge[i]] = arg_to_edge[arg_perm[i]]
        return tuple(p)

    # Historical exp53 action: columns (a,d),(b,e),(c,f) plus global row swap.
    def old_col_swap(i, j):
        p = list(range(6))
        p[i], p[j] = p[j], p[i]
        p[i + 3], p[j + 3] = p[j + 3], p[i + 3]
        return tuple(p)

    old_row = (3, 4, 5, 0, 1, 2)
    old = {on_edges(p) for p in _close(
        [old_col_swap(0, 1), old_col_swap(1, 2), old_row]
    )}
    check("the historical wrong action has order 12 and accidental intersection 1",
          len(old) == 12 and len(old & geom) == 1)

    correct = set(sixj_tetrahedral_edge_group())
    check("the corrected 6j action has order 24", len(correct) == 24)
    check("the corrected 6j action equals geometric tetrahedral S4",
          correct == geom and len(correct & geom) == 24)


def scheme_regressions() -> None:
    section("§G  nonradical pentagon scheme")
    _R, _cs, ideal = build_ideal()
    radical = ideal.radical()
    check("the pentagon quotient has scheme length 113",
          ideal.vector_space_dimension() == 113)
    check("its reduced quotient has length 20",
          radical.vector_space_dimension() == 20)
    check("zero-dimensional does not imply radical here", ideal != radical)


def ledger_schema_regressions() -> None:
    section("§H  machine-readable theorem ledger")
    root = Path(__file__).resolve().parents[1]
    ledger = json.loads((root / "theorem-ledger.json").read_text())
    coverage = (root / "audit-3-coverage.md").read_text()
    records = ledger["records"]
    required_fields = {
        "id", "status", "object", "hypotheses", "quantifiers", "scope",
        "evidence", "permitted_wording",
    }
    ids = [record["id"] for record in records]
    check("the live ledger retains the work-39 schema and frozen Audit-3 boundary",
          ledger.get("schema_version") == 1
          and ledger.get("audit3_completed_after_work") == 67
          and ledger.get("updated_after_work", 0) >= 67)
    check("every record carries the theorem-boundary fields",
          all(required_fields <= set(record) for record in records),
          f"records={len(records)}")
    check("ledger identifiers are unique", len(ids) == len(set(ids)))
    check("every status belongs to the declared vocabulary",
          all(record["status"] in ledger["status_vocabulary"]
              for record in records))
    status_vocab = set(ledger["status_vocabulary"])
    markdown_vocab = set(ledger["markdown_disposition_vocabulary"])
    disposition_map = ledger["markdown_disposition_mapping"]
    check("machine statuses have a total map to documented Markdown dispositions",
          set(disposition_map) == status_vocab
          and set(disposition_map.values()) <= markdown_vocab)

    parity_block = coverage.split("## Machine-record parity", 1)[1].split(
        "## Live headline theorem ledger", 1
    )[0]
    markdown_parity: dict[str, tuple[str, str]] = {}
    for line in parity_block.splitlines():
        if not line.startswith("| `"):
            continue
        cells = [cell.strip() for cell in line.split("|")[1:-1]]
        if len(cells) != 4:
            continue
        item = cells[0].strip("`")
        markdown_parity[item] = (
            cells[1].strip("`"),
            cells[2].strip("`"),
        )
    required_ids = {
        "scalar.signature-completeness",
        "rewrite.rule-soundness",
        "rewrite.pi0-confluence",
        "rewrite.fdt",
        "rewrite.unrestricted-cycle-fillers",
        "rewrite.ambient-simplex-tower",
        "rewrite.equal-boundary-dedup",
        "carrier.ball-predicate",
        "carrier.sphere-predicate",
        "incidence.orlik-solomon-betti",
        "ball-search.seed-component",
        "semantics.edgewise",
        "semantics.quotient",
        "semantics.balanced-debt",
        "braid.fixed-arity",
        "braid.arity-reindex",
        "stellar.degree-three-ansatz",
        "pentagon.restricted-scheme",
        "associator.two-fixed-rules",
        "sixj.historical-projection",
        "categorification.catphi",
        "valuation.face-local-universality",
        "defect.graph-cochain-exactness",
        "defect.hexagon-quotient",
        "incidence.orlik-terao-reciprocal",
        "toric.signed-unit-markov-graver",
        "debt.hexagon-minimax",
        "stellar.all-degree-coboundary",
        "stellar.closed-boundary-no-go",
        "boundary.rank-two-special-frobenius",
        "pentagon.local-artin-scheme",
        "pentagon.normalized-one-four-cut",
        "statesum.ideal-nilpotent-separator",
        "statesum.restricted-induced-classification",
        "sixj.fibonacci-spherical-projection",
        "dw.z2-branched-cocycles",
        "statesum.rank-two-induced-panel",
        "boundary.phi-tv-pairing",
        "rewrite.finite-occurrence-fiber",
        "rewrite.finite-polygraphic-invariants",
        "rewrite.finite-normal-section",
        "braid.colored-action-groupoid",
        "braid.groupoid-phi-refinement",
        "category.typed-braided-prop-fragment",
        "link.reduced-burau-alexander",
        "categorification.coefficientwise-cancellation",
        "categorification.elementary-chain-equivalences",
        "carrier.local-link-certificates",
        "carrier.certified-pachner-history",
        "carrier.poincare-a5-separator",
        "carrier.global-recognition",
        "macro.literal-endpoint-replay",
        "newton.exact-affine-hull",
        "rewrite.unrestricted-evaluation-connectivity",
        "rewrite.persistent-higher-cells",
        "rewrite.four-rule-ac-convergence",
        "rewrite.four-rule-fdt",
        "defect.hexagon-syzygies",
        "incidence.orlik-terao-closure",
        "toric.geometric-lifts",
        "polytope.hexagon-persistence",
        "category.unital-lawvere",
        "category.rank-two-ribbon-fixed",
        "category.rank-two-ribbon-modular",
        "categorification.filtered-geometric",
        "deformation.quantum-plane-hochschild",
        "realization.u24-pgl-monodromy",
        "complexity.minimal-geometry-circuit",
        "category.uapoly-universality",
        "ball-search.bounded-universe-classification",
    }
    check("the stable Audit-3 headline set is an exact historical subset",
          required_ids == set(markdown_parity)
          and required_ids <= set(ids),
          f"covered={len(required_ids & set(ids))}/{len(required_ids)}")
    by_id = {record["id"]: record for record in records}
    check("Audit-3 Markdown rows exactly match their frozen machine records",
          set(markdown_parity) == required_ids
          and all(
              markdown_parity[item]
              == (by_id[item]["status"], disposition_map[by_id[item]["status"]])
              for item in required_ids
          ),
          f"rows={len(markdown_parity)}")
    artifact_index = ledger["artifact_index"]

    def artifact_exists(relpath: str) -> bool:
        path = Path(relpath)
        return (not path.is_absolute()
                and ".." not in path.parts
                and (root / path).is_file())

    check("every record has a nonempty artifact-index entry",
          set(artifact_index) == set(ids)
          and all(isinstance(paths, list) and paths
                  for paths in artifact_index.values()))
    check("every indexed evidence artifact exists in the repository",
          all(isinstance(path, str) and artifact_exists(path)
              for paths in artifact_index.values() for path in paths))
    check("every indexed artifact is named in its record evidence",
          all(path in " ".join(by_id[item]["evidence"])
              for item, paths in artifact_index.items() for path in paths))
    check("the Audit-3 coverage ledger names each historical record once",
          all(coverage.count(f"`{item}`") == 1 for item in required_ids),
          f"historical_records={len(required_ids)}")
    check("retracted/refuted claims carry forbidden replacement wording",
          all("forbidden_wording" in by_id[item] for item in {
              "rewrite.equal-boundary-dedup",
              "rewrite.unrestricted-cycle-fillers",
              "braid.arity-reindex",
              "sixj.historical-projection",
          }))


def catphi_regressions() -> None:
    section("§I  zero-differential CatPhi is presentation data")
    a, b = sp.symbols("a b")
    two_positive = ArithComplex(
        labels={0: a, 1: b, 2: a, 3: b},
        boundary=[(0, 1), (2, 3)],
        name="2(+ab)",
    )
    three_minus_one = ArithComplex(
        labels={
            0: a, 1: b, 2: a, 3: b, 4: a, 5: b,
            6: a, 7: b, 8: -1,
        },
        boundary=[(0, 1), (2, 3), (4, 5), (6, 7, 8)],
        name="3(+ab)+1(-ab)",
    )
    c1, c2 = cat_phi(two_positive), cat_phi(three_minus_one)
    check("opposite-sign insertion preserves Phi",
          sp.expand(two_positive.value() - three_minus_one.value()) == 0)
    check("both graded Euler characteristics still recover Phi",
          sp.expand(euler_characteristic(c1) - two_positive.value()) == 0
          and sp.expand(euler_characteristic(c2) - three_minus_one.value()) == 0)
    check("the zero-differential homology/table changes",
          c1.counts != c2.counts,
          "therefore it is not a move-invariant categorification")
    check("the source API states the presentation-only scope",
          "presentation" in (cat_phi.__module__ and
                              (__import__("apoly.cat", fromlist=["__doc__"]).__doc__ or "")).lower())


def main() -> int:
    print("=" * 72)
    print("exp54 -- live definition/theorem ledger regressions")
    print("=" * 72)
    semantic_regressions()
    bfs_regressions()
    rewrite_regressions()
    carrier_and_os_regressions()
    braid_regressions()
    symmetry_regressions()
    scheme_regressions()
    ledger_schema_regressions()
    catphi_regressions()
    print()
    print("=" * 72)
    print(f"exp54 summary: {PASS} PASS, {FAIL} FAIL ({PASS + FAIL} checks)")
    print("=" * 72)
    return 0 if FAIL == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
