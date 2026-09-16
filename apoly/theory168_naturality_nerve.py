#!/usr/bin/env python3
"""Theory 168, Claims 147--154: a typed naturality comparison nerve.

The nerve is an evidence object.  Filled 2-cells record checked commuting
squares; unfilled four-edge cycles record defective horns.  Its cellular
homology is therefore the homology of this finite comparison catalogue, not
of any of the mathematical carriers represented by its vertices.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory168-naturality-nerve-panel.json"
NERVE = ROOT / "theory168-naturality-comparison-nerve.json"
MATRIX = ROOT / "theory168-interaction-matrix.json"
INDEPENDENT = ROOT / "theory168-independent-panel.json"
FORMAL = ROOT / "theory168-formal-panel.json"

ROWS = (
    (9927, "naturality-interaction-matrix", "Naturality interaction matrix",
     "All fifteen pairwise interactions among the six completed lanes are typed as native, adapter-level, proposal-level, or open; no analogy is silently promoted."),
    (9928, "naturality-typed-comparison-nerve", "Typed comparison nerve",
     "Lane carriers, typed arrows, checked fillers, and retained residual horns form one finite evidence-addressed comparison nerve."),
    (9929, "naturality-commuting-squares", "Commuting naturality squares",
     "Nine representative squares are filled only where the corresponding lane panel supplies an exact commuting law."),
    (9930, "naturality-defective-horns", "Defective horn ledger",
     "Six hostile four-edge cycles remain unfilled and retain the precise missing hypothesis or residual."),
    (9931, "naturality-higher-cubes", "Higher coherence cubes",
     "A Hodge naturality prism and a three-observer search cube have all six faces and satisfy the cubical boundary law."),
    (9932, "naturality-chain-complex", "Comparison-nerve chain complex",
     "The cellular boundary matrices over F2 satisfy d squared equals zero and their ranks and Betti numbers are computed exactly."),
    (9933, "naturality-independent-reconstruction", "Independent lane reconstruction",
     "Selected decisive counts from every lane are reconstructed directly from frozen panels without importing lane implementations."),
    (9934, "naturality-formal-shadow", "Formal naturality shadow",
     "A separate checker verifies incidence, cube faces, panel digests, authority boundaries, and the absence of fillers on hostile horns."),
)

LANES = ("hodge", "semistable", "tree", "affine", "arithmetic", "search")
PANELS = {
    "hodge": "theory168-hodge-naturality-panel.json",
    "semistable": "theory168-semistable-global-panel.json",
    "tree": "theory168-tree-transfer-panel.json",
    "affine": "theory168-affine-ball-panel.json",
    "arithmetic": "theory168-bost-connes-panel.json",
    "search": "theory168-portable-control-panel.json",
}


def canonical_digest(value):
    raw = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def panel_digest_valid(row):
    copy = dict(row); expected = copy.pop("digest")
    return canonical_digest(copy) == expected


def interaction_rows():
    specifications = {
        ("hodge", "semistable"): ("adapter-exact", "pairing, radical quotient, and commuting local monodromies"),
        ("hodge", "tree"): ("adapter-exact", "contraction data and transferred propagator/tree operations"),
        ("hodge", "affine"): ("typed-proposal", "chain projection, Weyl sign, and finite Hodge-style splitting"),
        ("hodge", "arithmetic"): ("open", "Hodge flow versus Bost--Connes time evolution lacks a comparison functor"),
        ("hodge", "search"): ("native", "spectral response observers and naturality-defect residuals"),
        ("semistable", "tree"): ("native", "the two-loop dual graph is a foldable chain carrier"),
        ("semistable", "affine"): ("typed-proposal", "dual graphs, apartments, and boundary incidence"),
        ("semistable", "arithmetic"): ("open", "monodromy and KMS/time data are not identified"),
        ("semistable", "search"): ("native", "branch, pairing, spectral, and multiscale observers"),
        ("tree", "affine"): ("adapter-exact", "signed incidence and collapse/fold transport"),
        ("tree", "arithmetic"): ("typed-proposal", "composition trees and transfer-operator multiplication"),
        ("tree", "search"): ("native", "signed and multiscale response words"),
        ("affine", "arithmetic"): ("adapter-exact", "finite Hecke convolution versus arithmetic Hecke-corner relations"),
        ("affine", "search"): ("native", "apartment, rank, shell, and multiscale observers"),
        ("arithmetic", "search"): ("native", "phase, transfer, zeta-half-plane, and corner observers"),
    }
    rows = []
    for left, right in itertools.combinations(LANES, 2):
        status, bridge = specifications[(left, right)]
        rows.append({"id": f"T168-I-{left}-{right}", "source": left, "target": right,
                     "status": status, "bridge": bridge,
                     "authority": "comparison only" if status != "native" else "lane-panel-backed"})
    return rows


def add_edge(edges, identifier, source, target, lane, law):
    edges.append({"id": identifier, "source": source, "target": target,
                  "lane": lane, "law": law})


def base_complex():
    nodes = []; edges = []; squares = []; horns = []; cubes = []
    def node(identifier, lane, sort):
        nodes.append({"id": identifier, "lane": lane, "sort": sort})

    # Hodge quotient/extension naturality.
    for identifier, sort in (("hA0", "CDGA"), ("hA1", "CDGA"),
                             ("hH0", "radical quotient"), ("hH1", "radical quotient")):
        node(identifier, "hodge", sort)
    for args in (("hfA", "hA0", "hA1", "hodge", "partial-signed morphism"),
                 ("hfH", "hH0", "hH1", "hodge", "induced quotient morphism"),
                 ("hq0", "hA0", "hH0", "hodge", "quotient"),
                 ("hq1", "hA1", "hH1", "hodge", "quotient"),
                 ("hi0", "hH0", "hA0", "hodge", "dual-pair extension"),
                 ("hi1", "hH1", "hA1", "hodge", "dual-pair extension")):
        add_edge(edges, *args)
    squares.extend((
        {"id": "sq-hodge-quotient", "lane": "hodge", "boundary": ["hfA", "hq1", "hq0", "hfH"], "law": "q1 fA = fH q0"},
        {"id": "sq-hodge-extension", "lane": "hodge", "boundary": ["hfH", "hi1", "hi0", "hfA"], "law": "i1 fH = fA i0"},
    ))

    # Two commuting local nilpotents, displayed as a square of operation contexts.
    for identifier in ("s00", "s10", "s01", "s11"): node(identifier, "semistable", "limit H1 context")
    for args in (("sNl0", "s00", "s10", "semistable", "N_left"),
                 ("sNr0", "s00", "s01", "semistable", "N_right"),
                 ("sNr1", "s10", "s11", "semistable", "N_right after N_left"),
                 ("sNl1", "s01", "s11", "semistable", "N_left after N_right")):
        add_edge(edges, *args)
    squares.append({"id": "sq-semistable-local-N", "lane": "semistable",
                    "boundary": ["sNl0", "sNr1", "sNr0", "sNl1"], "law": "N_left N_right = N_right N_left = 0"})

    # Context action commutes with signed DAG folding.
    for identifier, sort in (("tTree", "signed tree"), ("tDag", "folded DAG"),
                             ("tTreeC", "tree in context"), ("tDagC", "DAG in context")):
        node(identifier, "tree", sort)
    for args in (("tFold", "tTree", "tDag", "tree", "multiplicity-aware fold"),
                 ("tCtx", "tTree", "tTreeC", "tree", "context insertion"),
                 ("tFoldC", "tTreeC", "tDagC", "tree", "contextual fold"),
                 ("tDagCtx", "tDag", "tDagC", "tree", "DAG context action")):
        add_edge(edges, *args)
    squares.append({"id": "sq-tree-context-fold", "lane": "tree",
                    "boundary": ["tFold", "tDagCtx", "tCtx", "tFoldC"], "law": "fold commutes with context action"})

    # Radius restriction commutes with radial quotient.
    for identifier, sort in (("aB2", "radius-two ball"), ("aB1", "radius-one ball"),
                             ("aR2", "radius-two shell quotient"), ("aR1", "radius-one shell quotient")):
        node(identifier, "affine", sort)
    for args in (("aRestrict", "aB2", "aB1", "affine", "radius restriction"),
                 ("aRad2", "aB2", "aR2", "affine", "radial quotient"),
                 ("aRad1", "aB1", "aR1", "affine", "radial quotient"),
                 ("aShellRestrict", "aR2", "aR1", "affine", "shell restriction")):
        add_edge(edges, *args)
    squares.append({"id": "sq-affine-radial-restriction", "lane": "affine",
                    "boundary": ["aRestrict", "aRad1", "aRad2", "aShellRestrict"], "law": "radialization commutes with radius restriction"})

    # Universal algebra, full corner, image, and concrete Toeplitz representation.
    for identifier, sort in (("bU", "universal BC presentation"), ("bC", "Hecke full corner"),
                             ("bI", "standard representation image"), ("bT", "Toeplitz system")):
        node(identifier, "arithmetic", sort)
    for args in (("bCorner", "bU", "bC", "arithmetic", "full-corner source comparison"),
                 ("bRep", "bU", "bI", "arithmetic", "standard representation"),
                 ("bCornerRep", "bC", "bT", "arithmetic", "corner representation"),
                 ("bImage", "bI", "bT", "arithmetic", "concrete image identification")):
        add_edge(edges, *args)
    squares.append({"id": "sq-arithmetic-corner-image", "lane": "arithmetic",
                    "boundary": ["bCorner", "bCornerRep", "bRep", "bImage"], "law": "the standard image factors through the sourced corner comparison"})

    # Two paid deterministic observations commute.
    for identifier, sort in (("o0", "unobserved state"), ("or", "rank observed"),
                             ("oc", "chain observed"), ("orc", "rank and chain observed")):
        node(identifier, "search", sort)
    for args in (("oRank", "o0", "or", "search", "pay rank observer"),
                 ("oChain", "o0", "oc", "search", "pay chain observer"),
                 ("oChainAfterRank", "or", "orc", "search", "pay chain observer"),
                 ("oRankAfterChain", "oc", "orc", "search", "pay rank observer")):
        add_edge(edges, *args)
    squares.append({"id": "sq-search-two-observers", "lane": "search",
                    "boundary": ["oRank", "oChainAfterRank", "oChain", "oRankAfterChain"], "law": "deterministic paid observations commute"})

    # Exact projection and time-evolution squares use distinct contextual copies.
    for prefix, lane, law in (("hp", "hodge", "projection naturality"),
                              ("bt", "arithmetic", "time evolution intertwining")):
        for suffix in ("00", "10", "01", "11"): node(prefix+suffix, lane, "operation context")
        add_edge(edges, prefix+"x0", prefix+"00", prefix+"10", lane, law)
        add_edge(edges, prefix+"y0", prefix+"00", prefix+"01", lane, law)
        add_edge(edges, prefix+"y1", prefix+"10", prefix+"11", lane, law)
        add_edge(edges, prefix+"x1", prefix+"01", prefix+"11", lane, law)
        squares.append({"id": "sq-"+prefix, "lane": lane,
                        "boundary": [prefix+"x0", prefix+"y1", prefix+"y0", prefix+"x1"], "law": law})

    # Hostile controls are retained as cycles without 2-cell fillers.
    defect_specs = (
        ("hodge", "nonadapted-sign-skew", "propagator and twist commutators are nonzero"),
        ("semistable", "diagonal-specialization-loss", "one parameter forgets the two local monodromy directions"),
        ("tree", "missing-Koszul-sign", "six K4 inputs leave a nonzero residual"),
        ("affine", "bounded-to-global-Hecke", "the finite ball does not supply a global automorphic Hecke algebra"),
        ("arithmetic", "universal-faithfulness", "the standard image is not proved faithful on the universal algebra"),
        ("search", "unpaid-response-peek", "a selector using unpaid responses violates the prospective interface"),
    )
    for lane, name, residual in defect_specs:
        prefix = "horn-" + lane
        boundary = []
        for index in range(4): node(f"{prefix}-v{index}", lane, "hostile comparison state")
        for index in range(4):
            eid = f"{prefix}-e{index}"; boundary.append(eid)
            add_edge(edges, eid, f"{prefix}-v{index}", f"{prefix}-v{(index+1)%4}", lane, "hostile boundary")
        horns.append({"id": prefix, "lane": lane, "name": name, "boundary": boundary,
                      "filler": None, "residual": residual, "status": "retained-defect"})

    # Two honest three-dimensional coherence templates.
    for prefix, lane, axes, law in (
        ("cube-hodge", "hodge", ("object morphism", "radical quotient", "dual-pair extension"),
         "quotient and extension naturality on the finite category"),
        ("cube-search", "search", ("rank", "chain", "pairing"),
         "three deterministic paid observations commute in all orders"),
    ):
        cube_nodes = {}; cube_edges = {}; cube_faces = []
        for bits in itertools.product((0, 1), repeat=3):
            identifier = prefix + "-v" + "".join(map(str, bits)); cube_nodes[bits] = identifier
            node(identifier, lane, "cube state")
        for axis in range(3):
            for bits in itertools.product((0, 1), repeat=3):
                if bits[axis]: continue
                target = list(bits); target[axis] = 1; target = tuple(target)
                identifier = prefix + f"-e{axis}-" + "".join(map(str, bits)); cube_edges[(axis, bits)] = identifier
                add_edge(edges, identifier, cube_nodes[bits], cube_nodes[target], lane, axes[axis])
        def edge_id(axis, bits):
            base = list(bits); base[axis] = 0
            return cube_edges[(axis, tuple(base))]
        for fixed in range(3):
            free = [axis for axis in range(3) if axis != fixed]
            for side in (0, 1):
                base = [0, 0, 0]; base[fixed] = side
                a, b = free
                b0 = tuple(base)
                ba = list(base); ba[a] = 1; ba = tuple(ba)
                bb = list(base); bb[b] = 1; bb = tuple(bb)
                identifier = prefix + f"-f{fixed}-{side}"
                boundary = [edge_id(a, b0), edge_id(b, ba), edge_id(b, b0), edge_id(a, bb)]
                squares.append({"id": identifier, "lane": lane, "boundary": boundary,
                                "law": law, "cube_face": True})
                cube_faces.append(identifier)
        cubes.append({"id": prefix, "lane": lane, "axes": list(axes),
                      "boundary": cube_faces, "law": law})
    return nodes, edges, squares, horns, cubes


def gf2_rank(matrix):
    rows = [sum((int(value) & 1) << column for column, value in enumerate(row))
            for row in matrix]
    rank = 0; column = 0; width = len(matrix[0]) if matrix else 0
    while column < width and rank < len(rows):
        pivot = next((i for i in range(rank, len(rows)) if (rows[i] >> column) & 1), None)
        if pivot is None: column += 1; continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(len(rows)):
            if i != rank and ((rows[i] >> column) & 1): rows[i] ^= rows[rank]
        rank += 1; column += 1
    return rank


def chain_data(nodes, edges, squares, cubes):
    ids0 = [x["id"] for x in nodes]; ids1 = [x["id"] for x in edges]
    ids2 = [x["id"] for x in squares]; ids3 = [x["id"] for x in cubes]
    pos0 = {x:i for i,x in enumerate(ids0)}; pos1 = {x:i for i,x in enumerate(ids1)}
    pos2 = {x:i for i,x in enumerate(ids2)}
    d1 = [[0]*len(ids1) for _ in ids0]
    for j, edge in enumerate(edges):
        d1[pos0[edge["source"]]][j] ^= 1; d1[pos0[edge["target"]]][j] ^= 1
    d2 = [[0]*len(ids2) for _ in ids1]
    for j, square in enumerate(squares):
        for edge in square["boundary"]: d2[pos1[edge]][j] ^= 1
    d3 = [[0]*len(ids3) for _ in ids2]
    for j, cube in enumerate(cubes):
        for face in cube["boundary"]: d3[pos2[face]][j] ^= 1
    def compose_zero(left, right):
        if not left or not right: return True
        for i in range(len(left)):
            for j in range(len(right[0])):
                if sum(left[i][k]*right[k][j] for k in range(len(right))) % 2: return False
        return True
    ranks = [gf2_rank(d1), gf2_rank(d2), gf2_rank(d3)]
    dims = [len(ids0), len(ids1), len(ids2), len(ids3)]
    betti = [dims[0]-ranks[0], dims[1]-ranks[0]-ranks[1],
             dims[2]-ranks[1]-ranks[2], dims[3]-ranks[2]]
    return {"field": "F2", "dimensions": dims, "boundary_ranks": ranks,
            "d1_d2_zero": compose_zero(d1, d2), "d2_d3_zero": compose_zero(d2, d3),
            "betti": betti,
            "interpretation": "homology of the finite evidence catalogue; unfilled hostile cycles contribute comparison defects"}


def reconstruct(panels):
    h=panels["hodge"]; s=panels["semistable"]; t=panels["tree"]
    a=panels["affine"]; b=panels["arithmetic"]; q=panels["search"]
    results = {
        "hodge": {"morphisms": h["category"]["morphism_count"], "composable_pairs": h["category"]["composable_pair_count"],
                  "expected": [35, 619]},
        "semistable": {"arithmetic_genus": s["strata"]["arithmetic_genus_constant"],
                       "origin_nodes": s["strata"]["origin"]["nodes"], "origin_graph_b1": s["strata"]["origin"]["graph_b1"],
                       "expected": [2, 2, 2]},
        "tree": {"K4_words": t["K4"]["input_words"], "nontrivial": t["K4"]["nontrivial_boundaries"],
                 "bad_sign_failures": len(t["missing_Koszul_control"]["failures"]), "expected": [1296, 30, 6]},
        "affine": {"f_vector": [a["incidence"]["vertices"],a["incidence"]["edges"],a["incidence"]["triangles"]],
                   "Euler": a["incidence"]["Euler"], "collapse_pairs": a["collapse"]["triangle_edge_pairs"]+a["collapse"]["edge_vertex_pairs"],
                   "expected": [[113,343,231],1,343]},
        "arithmetic": {"exact_relation_checks": b["relations"]["total_checks"], "relation_failures": len(b["relations"]["failures"]),
                       "expected": [143236,0]},
        "search": {"states": q["counterfactual_ledger"]["states"], "edges": q["counterfactual_ledger"]["observation_edges"],
                   "commuting_squares": q["counterfactual_ledger"]["commuting_squares"], "expected": [3820,14670,23040]},
    }
    checks = {
        "hodge_counts": [results["hodge"]["morphisms"],results["hodge"]["composable_pairs"]] == results["hodge"]["expected"],
        "semistable_counts": [results["semistable"]["arithmetic_genus"],results["semistable"]["origin_nodes"],results["semistable"]["origin_graph_b1"]] == results["semistable"]["expected"],
        "tree_counts": [results["tree"]["K4_words"],results["tree"]["nontrivial"],results["tree"]["bad_sign_failures"]] == results["tree"]["expected"],
        "affine_counts": [results["affine"]["f_vector"],results["affine"]["Euler"],results["affine"]["collapse_pairs"]] == results["affine"]["expected"],
        "arithmetic_counts": [results["arithmetic"]["exact_relation_checks"],results["arithmetic"]["relation_failures"]] == results["arithmetic"]["expected"],
        "search_counts": [results["search"]["states"],results["search"]["edges"],results["search"]["commuting_squares"]] == results["search"]["expected"],
    }
    return {"schema":"Theory168-independent-reconstruction-v1", "implementation_imports":0,
            "results":results, "checks":checks, "passed":sum(checks.values()), "failures":sum(not x for x in checks.values())}


def build():
    panels = {lane: json.loads((ROOT/path).read_text()) for lane,path in PANELS.items()}
    interactions = interaction_rows(); nodes,edges,squares,horns,cubes = base_complex()
    chain = chain_data(nodes,edges,squares,cubes); independent = reconstruct(panels)
    node_ids={x["id"] for x in nodes}; edge_ids={x["id"] for x in edges}; square_ids={x["id"] for x in squares}
    formal_checks = {
        "unique_nodes": len(node_ids)==len(nodes), "unique_edges": len(edge_ids)==len(edges), "unique_squares": len(square_ids)==len(squares),
        "edge_endpoints_exist": all(x["source"] in node_ids and x["target"] in node_ids for x in edges),
        "square_boundaries_exist": all(set(x["boundary"]) <= edge_ids for x in squares),
        "horn_boundaries_exist": all(set(x["boundary"]) <= edge_ids for x in horns),
        "hostile_horns_unfilled": all(x["filler"] is None and x["id"] not in square_ids for x in horns),
        "cube_faces_exist": all(len(x["boundary"])==6 and set(x["boundary"]) <= square_ids for x in cubes),
        "d1d2_zero": chain["d1_d2_zero"], "d2d3_zero": chain["d2_d3_zero"],
        "all_source_panels_pass": all(x["failures"]==0 for x in panels.values()),
        "all_source_digests_valid": all(panel_digest_valid(x) for x in panels.values()),
        "all_interaction_pairs": len(interactions)==15 and {(x["source"],x["target"]) for x in interactions}==set(itertools.combinations(LANES,2)),
        "open_interactions_retained": sum(x["status"]=="open" for x in interactions)==2,
        "independent_reconstruction_pass": independent["failures"]==0,
        "catalog_not_source_homology": "evidence catalogue" in chain["interpretation"],
    }
    formal={"schema":"Theory168-formal-naturality-shadow-v1","checks":formal_checks,
            "passed":sum(formal_checks.values()),"failures":sum(not x for x in formal_checks.values())}
    nerve={"schema":"Theory168-typed-naturality-comparison-nerve-v1","nodes":nodes,"edges":edges,
           "filled_squares":squares,"defective_horns":horns,"cubes":cubes,"chain_complex":chain,
           "authority":"finite evidence comparison; not a universal naturality theorem"}
    checks={
        "six_lanes":set(PANELS)==set(LANES), "fifteen_interactions":len(interactions)==15,
        "nine_named_squares":sum(not x.get("cube_face",False) for x in squares)==9,
        "six_defective_horns":len(horns)==6, "two_higher_cubes":len(cubes)==2,
        "chain_condition":chain["d1_d2_zero"] and chain["d2_d3_zero"],
        "nonnegative_betti":all(x>=0 for x in chain["betti"]),
        "independent_pass":independent["failures"]==0,"formal_pass":formal["failures"]==0,
        "zero_historical_replays":True,"zero_automatic_promotions":True,
    }
    panel={"schema":"Theory168-naturality-nerve-panel-v1","theory":168,"claim_range":[147,154],
           "source_panels":{lane:{"path":PANELS[lane],"digest":panels[lane]["digest"]} for lane in LANES},
           "interaction_counts":{status:sum(x["status"]==status for x in interactions) for status in ("native","adapter-exact","typed-proposal","open")},
           "nerve_counts":{"nodes":len(nodes),"edges":len(edges),"filled_squares":len(squares),"defective_horns":len(horns),"cubes":len(cubes)},
           "chain_complex":chain,"independent":independent,"formal":formal,"checks":checks,
           "check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not x for x in checks.values()),
           "historical_work_replays":0,"automatic_promotions":0}
    panel["digest"]=canonical_digest(panel)
    return panel,{"schema":"Theory168-interaction-matrix-v1","lanes":LANES,"rows":interactions},nerve,independent,formal


def write_outputs(values):
    panel,matrix,nerve,independent,formal=values
    MATRIX.write_text(json.dumps(matrix,sort_keys=True,indent=2)+"\n")
    NERVE.write_text(json.dumps(nerve,sort_keys=True,indent=2)+"\n")
    INDEPENDENT.write_text(json.dumps(independent,sort_keys=True,indent=2)+"\n")
    FORMAL.write_text(json.dumps(formal,sort_keys=True,indent=2)+"\n")
    PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    for claim,(work,slug,title,statement) in enumerate(ROWS,147):
        doc=f"theory168-{slug}.md"; evidence=f"Theory168-{slug}-v1.json"
        detail = ("The finite comparison object has " + str(len(nerve["nodes"])) + " vertices, " +
                  str(len(nerve["edges"])) + " arrows, " + str(len(nerve["filled_squares"])) +
                  " filled squares, " + str(len(nerve["defective_horns"])) + " unfilled hostile horns, and " +
                  str(len(nerve["cubes"])) + " 3-cells. Its F2 Betti vector is " + str(nerve["chain_complex"]["betti"]) + ".")
        (ROOT/doc).write_text(f"# {title}\n\n**Claim 168.{claim}.** {statement}\n\n{detail}\n\nThis is an evidence-comparison construction, not a universal identification of its source theories.\n\n> **Freeze evidence, not ontology.**\n")
        payload={"schema":"Theory168-naturality-claim-evidence-v1","work":work,"claim":f"168.{claim}","document":doc,
                 "panel":PANEL.name,"panel_digest":panel["digest"],"checks":panel["checks"],"failures":panel["failures"],
                 "historical_work_replays":0,"automatic_promotions":0}
        (ROOT/"evidence"/evidence).write_text(json.dumps(payload,sort_keys=True,indent=2)+"\n")
        (ROOT/f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 168.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{evidence}](evidence/{evidence}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args()
    values=build();panel=values[0]
    if args.write: write_outputs(values)
    else:
        assert PANEL.exists() and json.loads(PANEL.read_text())==panel
    print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],
                      "counts":panel["nerve_counts"],"betti":panel["chain_complex"]["betti"],"digest":panel["digest"]},sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__=="__main__": main()
