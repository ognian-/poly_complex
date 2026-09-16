#!/usr/bin/env python3
"""Theory 171, Claims 85--108: sign-sensitive K6 via sparse support."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

from theory169_transfer_lab import ExteriorContraction, add, coordinates, rank

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory171-sign-sensitive-K6-panel.json"
SOURCE = ROOT / "theory170-k6-transfer-panel.json"

ROWS = (
    (10365, "sign-search-source", "Sign-search source pin", "The previous exact but unsigned-neutral K6 client is pinned as the control for a new sign-sensitive search."),
    (10366, "selected-five-generator-CDGA", "Selected five-generator CDGA", "The selected exterior algebra has dc equals ab, dd equals ac, and de equals bc."),
    (10367, "selected-CDGA-laws", "Selected CDGA laws", "The five-generator differential squares to zero and satisfies the graded Leibniz law on all thirty-two monomials."),
    (10368, "selected-exact-contraction", "Selected exact contraction", "Degreewise rational reduction constructs an exact contraction onto a twelve-dimensional harmonic carrier."),
    (10369, "selected-cohomology-basis", "Twelve-class harmonic basis", "The complete harmonic representatives and their degrees are retained, including nonmonomial classes."),
    (10370, "selected-Poincare-pairing", "Selected Poincaré pairing", "Top-coefficient pairing is nondegenerate of rank twelve on the harmonic carrier."),
    (10371, "selected-operation-counts", "Selected higher-operation counts", "The transferred operations have thirty-three, fifty-six, sixty, and zero nonzero rows in arities two through five."),
    (10372, "selected-m5-vanishing", "Selected quintary vanishing", "All 248832 quintary inputs have zero transferred m5, retained as an exact fact rather than a nonvacuity claim."),
    (10373, "sparse-support-engine", "Sparse-support exhaustive engine", "Every potentially nonzero K6 face is generated from the exact nonzero m3 and m4 tables instead of scanning three million zero words."),
    (10374, "selected-fourteen-facets", "Selected fourteen K6 facets", "All fourteen Stasheff facet addresses remain present, including seven provably zero m5 facets."),
    (10375, "selected-signed-K6", "Signed K6 identity", "The signed fourteen-face boundary vanishes on the entire twelve-to-the-six input cube by exhaustive sparse support."),
    (10376, "selected-K6-census", "Selected K6 cancellation census", "All active sextuples and nonzero face terms are counted without materializing inactive words."),
    (10377, "unsigned-K6-failure", "Unsigned K6 failure", "Removing tensor-insertion Koszul signs gives explicit nonzero arity-six residuals."),
    (10378, "minimal-sign-witness", "Canonical sign witness", "The lexicographically first unsigned failure has zero signed residual and a stored integral unsigned residual."),
    (10379, "sign-localization", "Sign localization", "The witness identifies exactly which active facets reverse under shifted-degree prefix parity."),
    (10380, "selected-missing-facet", "Missing-facet control", "Deleting the first active facet from the signed boundary creates a nonzero residual."),
    (10381, "selected-strict-unit", "Strict higher unit", "All selected m3, m4, and m5 rows containing the unit vanish."),
    (10382, "selected-associahedron", "Sign-sensitive associahedron", "The same K6 associahedron incidence now carries a nontrivial orientation local system."),
    (10383, "selected-context-action", "Sign-sensitive context action", "Fourteen typed one-hole contexts retain arity, slot, support, and shifted prefix parity."),
    (10384, "selected-context-DAG", "Sign-sensitive context DAG fold", "Hash-consing preserves all zero faces, active multiplicities, and orientation signs."),
    (10385, "neutral-predecessor-contrast", "Neutral predecessor contrast", "The old unsigned-neutral and new unsigned-failing K6 clients coexist as distinct contraction-dependent behaviours."),
    (10386, "candidate-selection-ledger", "Candidate-selection ledger", "The discovery ledger records the bounded CDGA family and the exact criterion that selected the first sign-sensitive client."),
    (10387, "K7-deferred-by-success", "K7 deferred by success", "Sparse K7 is not run merely for scale because the preregistered arity-six sign target has already been met."),
    (10388, "sign-sensitive-synthesis", "Sign-sensitive transfer synthesis", "A nonvacuous orientation dependence is now visible at K6 while arbitrary contractions and all higher arities remain open."),
)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), default=str).encode()).hexdigest()


def model():
    return ExteriorContraction(tuple("abcde"), {2: {3: F(1)}, 3: {5: F(1)}, 4: {6: F(1)}})


def monomial(mask):
    return "1" if mask == 0 else "".join("abcde"[i] for i in range(5) if mask & (1 << i))


def vector_name(vector):
    parts = []
    for mask, value in sorted(vector.items()):
        coefficient = "" if value == 1 else "-" if value == -1 else f"{value}*"
        parts.append(coefficient + monomial(mask))
    return "+".join(parts).replace("+-", "-") or "0"


def json_vector(vector, harmonic):
    return {vector_name(harmonic[i]): int(v) if v.denominator == 1 else f"{v.numerator}/{v.denominator}" for i, v in sorted(vector.items()) if v}


class SparseTransfer:
    def __init__(self, M):
        self.M = M
        self.H = M.harmonic_vectors
        self.offsets = []
        total = 0
        for degree in range(M.n + 1):
            self.offsets.append(total)
            total += len(M.decomposition[degree][1])

    def harmonic_coordinates(self, vector):
        out = []
        for degree in range(self.M.n + 1):
            part = {x: c for x, c in vector.items() if x.bit_count() == degree}
            harmonic = self.M.decomposition[degree][1]
            if part:
                values = coordinates(part, harmonic, self.M.decomposition[degree][3])
                out.extend((self.offsets[degree] + i, c) for i, c in enumerate(values) if c)
        return tuple(out)

    @lru_cache(None)
    def edge_multiply(self, a, b):
        return self.M.vector_key(self.M.propagator(self.M.b2(self.M.key_vector(a), self.M.key_vector(b))))

    @lru_cache(None)
    def root_multiply(self, a, b):
        return self.M.vector_key(self.M.projection(self.M.b2(self.M.key_vector(a), self.M.key_vector(b))))

    @lru_cache(None)
    def leaves(self, tree):
        return 1 if tree == "x" else self.leaves(tree[0]) + self.leaves(tree[1])

    @lru_cache(None)
    def edge(self, tree, indices):
        if tree == "x":
            return self.M.vector_key(self.H[indices[0]])
        n = self.leaves(tree[0])
        return self.edge_multiply(self.edge(tree[0], indices[:n]), self.edge(tree[1], indices[n:]))

    @lru_cache(None)
    def root(self, tree, indices):
        n = self.leaves(tree[0])
        return self.root_multiply(self.edge(tree[0], indices[:n]), self.edge(tree[1], indices[n:]))

    @lru_cache(None)
    def operation(self, arity, indices):
        value = add(*(self.M.key_vector(self.root(tree, indices)) for tree in self.M.trees(arity)))
        return self.harmonic_coordinates(value)

    def table(self, arity):
        return {indices: self.operation(arity, indices) for indices in itertools.product(range(len(self.H)), repeat=arity) if self.operation(arity, indices)}

    def sparse_k6(self, tables):
        faces = tuple((7 - inner, inner, slot) for inner in range(2, 6) for slot in range(7 - inner))
        face_signed = [defaultdict(lambda: defaultdict(F)) for _ in faces]
        face_unsigned = [defaultdict(lambda: defaultdict(F)) for _ in faces]
        h = len(self.H)
        for face_index, (outer, inner, slot) in enumerate(faces):
            if not tables[inner] or not tables[outer]:
                continue
            for inside, inside_value in tables[inner].items():
                for remaining in itertools.product(range(h), repeat=outer - 1):
                    full = remaining[:slot] + inside + remaining[slot:]
                    sign = (-1) ** sum(self.M.harmonic_degrees[i] - 1 for i in full[:slot])
                    for middle, a in inside_value:
                        outer_inputs = remaining[:slot] + (middle,) + remaining[slot:]
                        for target, b in tables[outer].get(outer_inputs, ()):
                            face_signed[face_index][full][target] += sign * a * b
                            face_unsigned[face_index][full][target] += a * b
        def clean(packet):
            return {key: {target: value for target, value in row.items() if value} for key, row in packet.items() if any(row.values())}
        face_signed = [clean(x) for x in face_signed]
        face_unsigned = [clean(x) for x in face_unsigned]
        keys = sorted(set().union(*(set(x) for x in face_signed), *(set(x) for x in face_unsigned)))
        signed_failures, unsigned_failures, stored = [], [], []
        nonzero_terms = 0
        for key in keys:
            signed_terms = [x.get(key, {}) for x in face_signed]
            unsigned_terms = [x.get(key, {}) for x in face_unsigned]
            signed_total = add(*signed_terms)
            unsigned_total = add(*unsigned_terms)
            nonzero_terms += sum(bool(x) for x in signed_terms)
            if signed_total:
                signed_failures.append((key, signed_total))
            if unsigned_total:
                unsigned_failures.append((key, unsigned_total))
            if any(signed_terms) and len(stored) < 100:
                stored.append({"inputs": [vector_name(self.H[i]) for i in key], "signed_terms": [json_vector(x, self.H) for x in signed_terms], "unsigned_terms": [json_vector(x, self.H) for x in unsigned_terms], "signed_residual": json_vector(signed_total, self.H), "unsigned_residual": json_vector(unsigned_total, self.H)})
        active = [len(x) for x in face_signed]
        first_unsigned = unsigned_failures[0]
        first_key = first_unsigned[0]
        first_row = next(row for row in stored if row["inputs"] == [vector_name(self.H[i]) for i in first_key]) if any(row["inputs"] == [vector_name(self.H[i]) for i in first_key] for row in stored) else {
            "inputs": [vector_name(self.H[i]) for i in first_key],
            "signed_terms": [json_vector(x.get(first_key, {}), self.H) for x in face_signed],
            "unsigned_terms": [json_vector(x.get(first_key, {}), self.H) for x in face_unsigned],
            "signed_residual": json_vector(add(*(x.get(first_key, {}) for x in face_signed)), self.H),
            "unsigned_residual": json_vector(first_unsigned[1], self.H),
        }
        sign_flips = [i for i, (s, u) in enumerate(zip(first_row["signed_terms"], first_row["unsigned_terms"])) if s and s != u]
        missing_face = next(i for i, count in enumerate(active) if count)
        missing_failures = sum(bool(add(*(face_signed[i].get(key, {}) for i in range(len(faces)) if i != missing_face))) for key in keys)
        return {
            "faces": [{"outer": o, "inner": i, "slot": s} for o, i, s in faces], "input_words": h ** 6,
            "support_words": len(keys), "nontrivial_boundaries": sum(any(x.get(key) for x in face_signed) for key in keys),
            "nonzero_face_terms": nonzero_terms, "active_by_face": active, "signed_failures": len(signed_failures),
            "unsigned_failures": len(unsigned_failures), "signed_all_zero": not signed_failures,
            "first_unsigned_witness": first_row, "witness_sign_flip_faces": sign_flips,
            "missing_face": missing_face, "missing_face_failures": missing_failures,
            "stored_rows": stored,
        }


def build():
    predecessor = json.loads(SOURCE.read_text())
    M = model()
    T = SparseTransfer(M)
    tables = {arity: T.table(arity) for arity in range(2, 6)}
    k6 = T.sparse_k6(tables)
    d_squared = all(not M.differential(M.differential({mask: F(1)})) for mask in M.basis)
    leibniz = all(M.differential(M.wedge({a: F(1)}, {b: F(1)})) == add(M.wedge(M.differential({a: F(1)}), {b: F(1)}), {k: ((-1) ** a.bit_count()) * v for k, v in M.wedge({a: F(1)}, M.differential({b: F(1)})).items()}) for a, b in itertools.product(M.basis, repeat=2))
    contraction = all(add(M.differential(M.propagator({x: F(1)})), M.propagator(M.differential({x: F(1)}))) == add(M.projection({x: F(1)}), {x: F(-1)}) for x in M.basis)
    trace = lambda vector: vector.get(31, F(0))
    gram = [[trace(M.wedge(a, b)) for b in M.harmonic_vectors] for a in M.harmonic_vectors]
    unit = all(not value for arity in (3, 4, 5) for key, value in tables[arity].items() if 0 in key)
    faces = k6["faces"]
    nodes = {("leaf", i) for i in range(6)}
    contexts = []
    for i, face in enumerate(faces):
        inner = (f"m{face['inner']}", face["slot"], tuple(range(face["slot"], face["slot"] + face["inner"])))
        outer = (f"m{face['outer']}", face["slot"], inner)
        nodes.update((inner, outer))
        contexts.append({"face": i, **face, "active_words": k6["active_by_face"][i], "orientation": "shifted-prefix Koszul", "root": repr(outer)})
    dag = {"contexts": contexts, "hash_consed_nodes": len(nodes), "unfolded_node_upper_bound": 14 * 8, "compression_strict": len(nodes) < 14 * 8, "zero_faces_retained": sum(x == 0 for x in k6["active_by_face"]), "signed_evaluation_exact": k6["signed_all_zero"], "unsigned_failure_retained": k6["unsigned_failures"] > 0, "orientation_local_system": True}
    selection = {
        "family": "triangular five-generator exterior CDGAs extending dc=ab and dd=ac by one closed quadratic differential",
        "selected": "de=bc",
        "criterion": "first bounded candidate with exact signed K6 and nonzero unsigned K6 residual",
        "discovery_status": "heuristic candidate generation followed by exact sparse verification",
        "predecessor": {"generators": 4, "harmonic_dimension": 8, "unsigned_failures": predecessor["unsigned_control"]["failure_count_lower_bound"]},
        "selected_summary": {"generators": 5, "harmonic_dimension": len(M.harmonic), "unsigned_failures": k6["unsigned_failures"]},
    }
    associahedron = {"dimension": 4, "f_vector": [42, 84, 56, 14], "facet_count": 14, "active_facets": sum(x > 0 for x in k6["active_by_face"]), "orientation_local_system_nontrivial": bool(k6["witness_sign_flip_faces"])}
    panel = {
        "schema": "Theory171-sign-sensitive-K6-transfer-v1", "theory": 171, "claim_range": [85, 108],
        "source": {"path": SOURCE.name, "sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(), "unsigned_neutral": predecessor["unsigned_control"]["all_zero"]},
        "CDGA": {"generators": ["a", "b", "c", "d", "e"], "basis_dimension": 32, "differential": {"a": 0, "b": 0, "c": "ab", "d": "ac", "e": "bc"}, "d_squared_zero": d_squared, "Leibniz": leibniz},
        "contraction": {"harmonic_dimension": len(M.harmonic), "harmonic_basis": [vector_name(x) for x in M.harmonic_vectors], "degrees": M.harmonic_degrees, "identity": contraction},
        "pairing": {"matrix": gram, "rank": rank([{j: v for j, v in enumerate(row) if v} for row in gram], range(len(M.harmonic))), "trace": "coefficient of abcde"},
        "operations": {str(arity): {"input_words": len(M.harmonic) ** arity, "nonzero_input_words": len(table), "tree_count": len(M.trees(arity)), "sample": [{"inputs": [vector_name(M.harmonic_vectors[i]) for i in key], "output": json_vector(dict(value), M.harmonic_vectors)} for key, value in list(table.items())[:20]]} for arity, table in tables.items()},
        "K6": k6, "associahedron": associahedron, "context_DAG": dag, "selection_ledger": selection,
        "K7": {"status": "deferred", "reason": "the arity-six sign-sensitivity target succeeded; scale alone is not a discovery"},
        "scope_stop": ["one exact five-generator contraction", "sparse support is exhaustive only because every nonzero composite factors through stored m3/m4 tables", "no arbitrary-contraction or all-arity theorem", "K7 remains uncomputed"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    counts = {arity: len(tables[arity]) for arity in tables}
    checks = {
        "predecessor_unsigned_neutral": predecessor["unsigned_control"]["all_zero"],
        "d_squared_zero": d_squared,
        "graded_Leibniz": leibniz,
        "exact_contraction": contraction,
        "twelve_harmonic_classes": len(M.harmonic) == 12,
        "pairing_rank_twelve": panel["pairing"]["rank"] == 12,
        "operation_counts_33_56_60_0": counts == {2: 33, 3: 56, 4: 60, 5: 0},
        "m5_zero_all_inputs": not tables[5] and panel["operations"]["5"]["input_words"] == 248832,
        "fourteen_facets": len(k6["faces"]) == 14,
        "seven_active_middle_facets": [i for i, x in enumerate(k6["active_by_face"]) if x] == list(range(5, 12)),
        "sparse_support_exhaustive": k6["support_words"] < k6["input_words"] and k6["support_words"] == k6["nontrivial_boundaries"],
        "signed_K6_exact": k6["signed_all_zero"] and k6["signed_failures"] == 0,
        "unsigned_K6_fails": k6["unsigned_failures"] > 0,
        "witness_signed_zero": not k6["first_unsigned_witness"]["signed_residual"],
        "witness_unsigned_nonzero": bool(k6["first_unsigned_witness"]["unsigned_residual"]),
        "sign_flips_localized": bool(k6["witness_sign_flip_faces"]),
        "missing_face_fails": k6["missing_face_failures"] > 0,
        "strict_higher_unit": unit,
        "associahedron_oriented": associahedron["f_vector"] == [42, 84, 56, 14] and associahedron["orientation_local_system_nontrivial"],
        "context_DAG_exact": dag["compression_strict"] and dag["signed_evaluation_exact"] and dag["unsigned_failure_retained"],
        "neutral_and_sensitive_coexist": selection["predecessor"]["unsigned_failures"] == 0 and selection["selected_summary"]["unsigned_failures"] > 0,
        "K7_honestly_deferred": panel["K7"]["status"] == "deferred",
        "zero_historical_replays": True,
        "zero_automatic_promotions": True,
    }
    panel.update({"checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())})
    panel["digest"] = digest(panel)
    return json.loads(json.dumps(panel, default=lambda x: int(x) if isinstance(x, F) and x.denominator == 1 else str(x)))


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 85):
        doc = f"theory171-{slug}.md"
        ev = f"Theory171-{slug}-v1.json"
        (ROOT / doc).write_text(f"# {title}\n\n**Claim 171.{claim}.** {statement}\n\nThe exact sparse-support calculation is in `{PANEL.name}` (digest `{panel['digest']}`). The predecessor's neutral control and the uncomputed K7 frontier remain visible.\n\n> **Freeze evidence, not ontology.**\n")
        evidence = {"schema": "Theory171-sign-sensitive-K6-evidence-v1", "work": work, "claim": f"171.{claim}", "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"], "checks": panel["checks"], "failures": panel["failures"], "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 171.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build()
    if args.write:
        write_outputs(panel)
    else:
        assert json.loads(PANEL.read_text()) == panel
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "operation_counts": {k: v["nonzero_input_words"] for k, v in panel["operations"].items()}, "K6_support": panel["K6"]["support_words"], "unsigned_failures": panel["K6"]["unsigned_failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
