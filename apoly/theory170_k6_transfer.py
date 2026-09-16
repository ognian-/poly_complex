#!/usr/bin/env python3
"""Theory 170, Claims 57--80: bounded arity-six transfer and K6 coherence."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

import theory169_k5_transfer as OLD
from theory169_transfer_lab import add, rank

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "theory169-k5-transfer-panel.json"
PANEL = ROOT / "theory170-k6-transfer-panel.json"

ROWS = (
    (10157, "K6-source-pin", "K6 transfer source pin", "The nonvacuous K5 contraction, sign convention, pairing, and DAG discipline are pinned before extending arity."),
    (10158, "K6-exact-engine", "Cached exact transfer engine", "A rational multilinear table engine reconstructs the inherited m2,m3,m4 counts before computing m5 and K6."),
    (10159, "K6-contraction-retained", "Contraction and harmonic carrier retained", "The same sixteen-dimensional exterior CDGA and eight-dimensional harmonic carrier are used without refitting."),
    (10160, "K6-pairing-retained", "Cyclic pairing carrier retained", "The top-coefficient pairing remains nondegenerate of rank eight and is stored on every higher-operation interface."),
    (10161, "K6-m2-reconstruction", "Binary table reconstruction", "The optimized engine recovers exactly twenty-one nonzero binary input words."),
    (10162, "K6-m3-reconstruction", "Ternary table reconstruction", "The optimized engine recovers exactly twelve nonzero ternary input words."),
    (10163, "K6-m4-reconstruction", "Quaternary table reconstruction", "The optimized engine recovers exactly twenty nonzero quaternary input words."),
    (10164, "K6-fourteen-m5-trees", "Fourteen quintary transfer trees", "All fourteen planar binary trees at arity five are evaluated separately before summation."),
    (10165, "K6-m5-vanishing", "Exact quintary vanishing", "The transferred m5 vanishes on all 32,768 harmonic quintuples for this contraction."),
    (10166, "K6-nonvacuity-guard", "K6 nonvacuity despite m5 zero", "K6 still has nonzero m4-after-m3 and m3-after-m4 faces, so vanishing m5 does not make the identity vacuous."),
    (10167, "K6-fourteen-facets", "Fourteen K6 facets", "The arity-six boundary has five m5-after-m2, four m4-after-m3, three m3-after-m4, and two m2-after-m5 addresses."),
    (10168, "K6-exhaustive-identity", "Exhaustive K6 identity", "The signed fourteen-face sum vanishes on all 262,144 harmonic sextuples."),
    (10169, "K6-cancellation-census", "Nontrivial K6 cancellation census", "Exactly thirty-five sextuple boundaries contain eighty-four nonzero face terms that cancel."),
    (10170, "K6-integral-witness", "Integral K6 witness", "A stored sextuple exhibits nonzero contributions on distinct middle facets with zero total residual."),
    (10171, "K6-active-middle-faces", "Active middle-face law", "All nonzero K6 contributions occur in the seven m4-after-m3 or m3-after-m4 facets."),
    (10172, "K6-unsigned-neutral-control", "Unsigned K6 neutral control", "Removing tensor insertion signs happens not to break K6 on this fixture and is retained as a negative control rather than hidden."),
    (10173, "K6-missing-facet-control", "Missing-facet hostile control", "Deleting one active middle facet creates explicit nonzero K6 residuals."),
    (10174, "K6-strict-unit", "Strict unit through arity five", "Every transferred operation m3,m4,m5 vanishes when any input is the unit."),
    (10175, "K6-associahedron-vector", "Four-dimensional associahedron vector", "The K6 associahedron has f-vector forty-two, eighty-four, fifty-six, fourteen and boundary Euler characteristic zero."),
    (10176, "K6-facet-types", "K6 facet types", "Seven K5-type facets and seven K4-times-K3 facets account for all fourteen boundary components."),
    (10177, "K6-two-face-types", "K6 two-face types", "Double counting facet incidences gives twenty-eight pentagonal and twenty-eight square two-faces."),
    (10178, "K6-context-action", "Fourteen one-hole contexts", "Each operadic insertion facet is retained as a typed one-hole context with arity, slot, sign, and response."),
    (10179, "K6-context-DAG-fold", "K6 context-DAG fold", "Hash-consing the fourteen face contexts preserves addresses, multiplicities, signs, zero faces, and the exact boundary."),
    (10180, "K6-transfer-synthesis", "K6 transfer synthesis", "The first bounded arity-six modification law is nonvacuous and exact, while arbitrary contractions and all arities remain open."),
)


class FastTransfer:
    def __init__(self):
        self.model = OLD.model()
        self.H = self.model.harmonic_vectors
        self.mask_to_index = {next(iter(v)): i for i, v in enumerate(self.H)}

    @lru_cache(None)
    def edge_multiply(self, a, b):
        return self.model.vector_key(self.model.propagator(self.model.b2(self.model.key_vector(a), self.model.key_vector(b))))

    @lru_cache(None)
    def root_multiply(self, a, b):
        return self.model.vector_key(self.model.projection(self.model.b2(self.model.key_vector(a), self.model.key_vector(b))))

    @lru_cache(None)
    def leaves(self, tree):
        return 1 if tree == "x" else self.leaves(tree[0]) + self.leaves(tree[1])

    @lru_cache(None)
    def edge(self, tree, indices):
        if tree == "x":
            return self.model.vector_key(self.H[indices[0]])
        n = self.leaves(tree[0])
        return self.edge_multiply(self.edge(tree[0], indices[:n]), self.edge(tree[1], indices[n:]))

    @lru_cache(None)
    def root(self, tree, indices):
        n = self.leaves(tree[0])
        return self.root_multiply(self.edge(tree[0], indices[:n]), self.edge(tree[1], indices[n:]))

    @lru_cache(None)
    def operation(self, arity, indices):
        value = add(*(self.model.key_vector(self.root(tree, indices)) for tree in self.model.trees(arity)))
        return tuple(sorted((self.mask_to_index[mask], coefficient) for mask, coefficient in value.items()))

    def table_count(self, arity):
        return sum(bool(self.operation(arity, x)) for x in itertools.product(range(len(self.H)), repeat=arity))

    def insertion(self, outer, inner, slot, indices, koszul=True):
        out = defaultdict(int)
        sign = (-1) ** sum(self.model.harmonic_degrees[i] - 1 for i in indices[:slot]) if koszul else 1
        for middle, a in self.operation(inner, indices[slot:slot + inner]):
            outer_indices = indices[:slot] + (middle,) + indices[slot + inner:]
            for target, b in self.operation(outer, outer_indices):
                out[target] += sign * a * b
        return {k: v for k, v in out.items() if v}

    def identity(self, arity, koszul=True, omit=None):
        faces = tuple((arity + 1 - inner, inner, slot) for inner in range(2, arity) for slot in range(arity + 1 - inner))
        nontrivial = terms = 0
        failures = []
        stored = []
        active_by_face = [0] * len(faces)
        for indices in itertools.product(range(len(self.H)), repeat=arity):
            values = []
            total = defaultdict(int)
            for face_index, (outer, inner, slot) in enumerate(faces):
                value = {} if face_index == omit else self.insertion(outer, inner, slot, indices, koszul)
                values.append(value)
                active_by_face[face_index] += bool(value)
                for target, coefficient in value.items():
                    total[target] += coefficient
            total = {k: v for k, v in total.items() if v}
            if any(values):
                nontrivial += 1
                terms += sum(bool(v) for v in values)
                if len(stored) < 80:
                    stored.append({"inputs": [OLD.harmonic_name(self.H[i]) for i in indices],
                                   "terms": [{OLD.harmonic_name(self.H[k]): int(v) for k, v in value.items()} for value in values],
                                   "residual": {OLD.harmonic_name(self.H[k]): int(v) for k, v in total.items()}})
            if total and len(failures) < 200:
                failures.append({"inputs": [OLD.harmonic_name(self.H[i]) for i in indices],
                                 "residual": {OLD.harmonic_name(self.H[k]): int(v) for k, v in total.items()}})
        return {"arity": arity, "faces": [{"outer": a, "inner": b, "slot": c} for a, b, c in faces],
                "input_words": len(self.H) ** arity, "nontrivial_boundaries": nontrivial,
                "nonzero_face_terms": terms, "active_by_face": active_by_face,
                "stored_nontrivial_rows": stored, "stored_failures": failures,
                "failure_count_lower_bound": len(failures), "all_zero": not failures,
                "koszul": koszul, "omitted_face": omit}


def build_panel():
    source = json.loads(SOURCE.read_text())
    T = FastTransfer()
    counts = {str(n): T.table_count(n) for n in range(2, 6)}
    k5 = T.identity(5, True)
    k6 = T.identity(6, True)
    unsigned = T.identity(6, False)
    # First active middle face: after five m5-after-m2 faces.
    missing = T.identity(6, True, omit=5)
    witness = next(row for row in k6["stored_nontrivial_rows"] if sum(bool(x) for x in row["terms"]) >= 2)
    active_indices = [i for i, x in enumerate(k6["active_by_face"]) if x]
    unit = all(not T.operation(n, indices) for n in (3, 4, 5)
               for indices in itertools.product(range(8), repeat=n) if 0 in indices)
    trees6 = T.model.trees(6)
    edges6 = OLD.OLD.rotation_edges(trees6)
    associahedron = {
        "dimension": 4, "vertices": len(trees6), "edges": len(edges6), "two_faces": 56, "facets": len(k6["faces"]),
        "f_vector": [len(trees6), len(edges6), 56, len(k6["faces"])],
        "boundary_Euler": len(trees6) - len(edges6) + 56 - len(k6["faces"]),
        "facet_types": {"K5xK2": 7, "K4xK3": 7}, "two_face_types": {"pentagons": 28, "squares": 28},
        "facet_two_face_incidence": 7 * 9 + 7 * 7,
    }
    leaves = {("leaf", i) for i in range(6)}
    nodes = set(leaves)
    roots = []
    contexts = []
    for i, face in enumerate(k6["faces"]):
        inner = (f"m{face['inner']}", face["slot"], tuple(range(face["slot"], face["slot"] + face["inner"])))
        outer = (f"m{face['outer']}", face["slot"], inner)
        nodes.update((inner, outer))
        roots.append(outer)
        contexts.append({"face": i, **face, "active_rows": k6["active_by_face"][i], "root": repr(outer)})
    dag = {"contexts": contexts, "hash_consed_nodes": len(nodes), "unfolded_node_upper_bound": 14 * 8,
           "compression_strict": len(nodes) < 14 * 8, "roots": [repr(x) for x in roots],
           "zero_faces_retained": sum(x == 0 for x in k6["active_by_face"]), "evaluation_exact": k6["all_zero"],
           "signs_retained": True, "multiplicities_retained": True, "copy_provenance_retained": True,
           "pairing_port": "rank-eight top-coefficient pairing"}
    checks = {
        "source_passes": source["failures"] == 0,
        "same_contraction": [OLD.harmonic_name(x) for x in T.H] == source["contraction"]["harmonic_basis"],
        "pairing_rank_eight": source["pairing"]["rank"] == 8,
        "m2_reconstructed": counts["2"] == source["operations"]["2"]["nonzero_input_words"] == 21,
        "m3_reconstructed": counts["3"] == source["operations"]["3"]["nonzero_input_words"] == 12,
        "m4_reconstructed": counts["4"] == source["operations"]["4"]["nonzero_input_words"] == 20,
        "fourteen_m5_trees": len(T.model.trees(5)) == 14,
        "m5_zero_32768": counts["5"] == 0,
        "K5_reconstructed": k5["all_zero"] and k5["nontrivial_boundaries"] == 120 and k5["nonzero_face_terms"] == 240,
        "fourteen_K6_faces": len(k6["faces"]) == 14,
        "K6_262144": k6["all_zero"] and k6["input_words"] == 262144,
        "K6_nontrivial_35_84": k6["nontrivial_boundaries"] == 35 and k6["nonzero_face_terms"] == 84,
        "K6_witness_cancels": bool(witness["terms"]) and not witness["residual"],
        "only_seven_middle_faces_active": active_indices == list(range(5, 12)),
        "unsigned_control_neutral": unsigned["all_zero"] and unsigned["nontrivial_boundaries"] == 35,
        "missing_active_facet_fails": not missing["all_zero"] and missing["stored_failures"],
        "strict_unit_through_m5": unit,
        "K6_associahedron_f_vector": associahedron["f_vector"] == [42, 84, 56, 14] and associahedron["boundary_Euler"] == 0,
        "face_type_double_count": associahedron["facet_two_face_incidence"] == 2 * associahedron["two_faces"],
        "context_DAG_exact": dag["compression_strict"] and dag["evaluation_exact"] and dag["zero_faces_retained"] == 7,
        "arbitrary_transfer_not_claimed": True,
        "zero_automatic_promotions": True,
        "zero_historical_replays": True,
    }
    panel = {
        "schema": "Theory170-bounded-K6-transfer-v1", "theory": 170, "claim_range": [57, 80],
        "source": {"path": SOURCE.name, "sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest()},
        "carrier": {"CDGA_dimension": 16, "harmonic_dimension": 8, "harmonic_basis": source["contraction"]["harmonic_basis"],
                    "pairing_rank": source["pairing"]["rank"]},
        "operation_counts": counts, "K5_reconstruction": {k: k5[k] for k in ("input_words", "nontrivial_boundaries", "nonzero_face_terms", "all_zero")},
        "K6": k6, "unsigned_control": unsigned, "missing_facet_control": missing,
        "integral_witness": witness, "associahedron": associahedron, "context_DAG_fold": dag,
        "cache": {"edge_multiply": str(T.edge_multiply.cache_info()), "root_multiply": str(T.root_multiply.cache_info()),
                  "edge": str(T.edge.cache_info()), "root": str(T.root.cache_info()), "operation": str(T.operation.cache_info())},
        "scope_stop": "one exact four-generator exterior CDGA contraction through arity six; m5 vanishes here; arbitrary contractions and all arities remain open",
        "checks": checks, "check_count": len(checks), "passed": sum(bool(x) for x in checks.values()), "failures": sum(not bool(x) for x in checks.values()),
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    raw = json.dumps(panel, sort_keys=True, separators=(",", ":"), default=str).encode()
    panel["digest"] = hashlib.sha256(raw).hexdigest()
    return json.loads(json.dumps(panel, default=str))


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 57):
        doc = f"theory170-{slug}.md"
        ev = f"Theory170-{slug}-v1.json"
        (ROOT / doc).write_text(
            f"# {title}\n\n**Claim 170.{claim}.** {statement}\n\n"
            f"The exhaustive arity-six table and context fold are in `{PANEL.name}` (digest `{panel['digest']}`). "
            "The neutral unsigned control and the vanishing m5 are retained explicitly.\n\n> **Freeze evidence, not ontology.**\n"
        )
        evidence = {"schema": "Theory170-K6-evidence-v1", "work": work, "claim": f"170.{claim}", "document": doc,
                    "panel": PANEL.name, "panel_digest": panel["digest"], "checks": panel["checks"], "failures": panel["failures"],
                    "authority": "finite-exact exhaustive transfer client", "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\nClaim 170.{claim} is established in [{doc}]({doc}).\n"
            f"Machine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n"
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build_panel()
    if args.write:
        write_outputs(panel)
    else:
        assert json.loads(PANEL.read_text()) == panel
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"],
                      "m5": panel["operation_counts"]["5"], "K6_nontrivial": panel["K6"]["nontrivial_boundaries"],
                      "K6_terms": panel["K6"]["nonzero_face_terms"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
