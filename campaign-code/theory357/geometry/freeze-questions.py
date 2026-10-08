"""Freeze original geometry receiver questions before any source conditioning."""
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
QUESTIONS = {
"hodge-cubic329-producer-growth": ("Can a surface produced by projection, liaison, or another rational parametrization have an intersection vector independent of h^2 and the cubic scroll S?", ["cubic fourfold surface projection liaison cycle lattice", "rational surface algebraic correspondence"]),
"hodge-cubic329-target-membership": ("Can an independently supplied rational Hodge vector pass the exact intersection-lattice membership test for V before any cycle is declared missing?", ["cubic fourfold Hodge lattice discriminant target", "rational Hodge class algebraic cycle"]),
"compiler-global-retained-choice": ("Can a ramified two-sheet choice be retained globally as a quotient or doubled-resolution diagram with a genuine deck action, rather than forced onto one chosen resolution?", ["simultaneous resolution monodromy semistable", "retained choice quotient degeneration"]),
"compiler-integral-thimble": ("Can a real radial ball inside a complex quadric degeneration be oriented as an integral singular thimble whose boundary is the vanishing sphere, including its central point?", ["vanishing thimble quadric integral boundary", "elementary expansion partial cylinder"]),
"compiler-general-higher-fillers": ("Does a cellular expansion or mapping-cylinder producer add actual relative cells with exact boundary, while retaining the comparison map and coefficient obstruction?", ["cellular elementary expansion chain homotopy", "higher filler mapping cylinder"]),
"compiler-general-five-fillers": ("What exact five-boundary is represented by a general ruling triple, and can an integral expansion fill it only after its class vanishes in a named native chain complex?", ["ruling triple chain integral filler", "elementary expansion composite cell"]),
"compiler-general-seven-fillers": ("Can a partial-cylinder expansion exhibit the ambient six-cycle and a seven-cell, with a native attachment map and a separate obstruction test?", ["partial cylinder higher cell realization", "ambient cycle integral filling"]),
"hodge-cm-nonpermutation-switch": ("Can an explicit rational correspondence or isogeny matrix mixing two CM factors produce a non-permutation cycle action, and what integral kernel or polarization guard survives?", ["CM surface isogeny algebraic correspondence", "non permutation divisor kernel"]),
"hodge-kuga-satake-tensor": ("Can a Clifford-module projector expose the exact Kuga-Satake target tensor and a finite algebraic-correspondence composition test, without treating Hodge embedding as algebraicity?", ["Kuga Satake algebraic correspondence tensor Clifford", "Hodge embedding algebraic cycle"]),
"categorical-moment-floer-adapter": ("Can an exact correspondence graph become an unobstructed graded Floer object, and do exactness, support, Maslov and descent guards fail for the present compact vanishing sphere?", ["Lagrangian correspondence Floer obstruction exact", "categorical moment response correspondence"]),
"discrete-lie-boundary-building": ("Can a concrete finite-index twisted equivariant map on a rank-one building extend to its boundary with the cocycle and edge indices retained?", ["building boundary finite index twisted equivariant", "lattice boundary cocycle correspondence"]),
"prismatic-filtered-native-receiver": ("Does an actual prism with an explicit two-term filtered complex realize the thickness/minor calculation, or does the proposed algebraic pilot omit the Frobenius and Nygaard structure?", ["prismatic filtered complex Nygaard torsion length", "finite thickness determinant minor"]),
"compiler-gale-correspondence": ("Can the coordinate-product Gale graph be written by elimination on a literal pair of coordinate-general orthogonal planes, with exceptional base-locus contributions separated from its degree?", ["Gale coordinate product orthogonal planes elliptic intersection", "Gale transform correspondence graph base locus"]),
"compiler-multi-rees-degeneration": ("Can a finitely generated multi-valuation section ring yield an explicit multi-Rees family whose flatness and central divisor are checked by a monomial basis rather than assumed?", ["multi Rees log Calabi Yau degeneration valuation", "finitely generated filtration flat family"]),
"compiler-genus2-jacobian-gluing": ("For two elliptic curves meeting at a node, does gluing degree-zero line bundles retain a gluing scalar after automorphisms/rigidification, and can the boundary cycle map hit a declared genus-two Jacobian target?", ["genus two compactified universal Jacobian separating gluing", "rigidification stability node line bundle"]),
"compiler-definable-algebraization": ("Can an actual proper closed definable incidence graph be algebraized by a verified theorem with explicit ideal, and which graph properties are missing for a period-image comparison?", ["definable Chow GAGA Simpson incidence graph", "definability algebraization proper graph"]),
"hermitian-integral-saturation": ("Can a primitive integral inclusion or degree-prime-to-p push-pull certificate decide saturation independently of a full-rank Gram matrix?", ["Hermitian cycles integral saturation prime to p", "Hermitian line lattice discriminant"]),
"openai312-elementary-expansion": ("Can the pinned cutoff/tree or partial-cylinder mechanism expand one composite cell with literal attaching words, orientations and inverse chain homotopy?", ["elementary expansion cutoff tree partial cylinder", "composite cell chain map"]),
"t356-source-inseparable": ("Can a literal inseparable field extension distinguish prime-to-p degree-one/two observers from an actual nonzero Milnor symbol and identify the exact coefficient guard?", ["inseparable extension prime to p Milnor K theory grading", "field observer inseparable"]),
"t356-source-cube-prior": ("Can pushforward of normalized cube volume under radial normalization be computed exactly and distinguished from spherical area, including face-chart density?", ["cube volume prior sphere radial measure", "geometric observer conditioning measure"]),
}
view = json.loads(subprocess.check_output(["python", "apoly/research_commitments.py", "list"], cwd=ROOT))
all_commitments = {c["commitment_id"]: c for c in view["commitments"]}
assert len(all_commitments) == 64
questions = []
for cid, (question, queries) in QUESTIONS.items():
    c = all_commitments[cid]
    questions.append({"commitment_id": cid, "registered_question": c["question"], "registered_next_action": c["next_action"], "original_prospective_question": question, "prospective_queries": queries, "constructor_chosen": False, "sources_reviewed": []})
raw = (ROOT / "discovery-frontier/commitments-v1.jsonl").read_bytes()
packet = {"schema": "Theory357GeometryProspectiveQuestions-v1", "baseline_commit": "02a2c5802c5fcb364d11f53bdde9641db1547860", "role": "fresh exact-source and orthogonal-surprise reader", "automatic_promotions": 0, "complete_commitment_count_read": len(all_commitments), "commitment_ledger_sha256": hashlib.sha256(raw).hexdigest(), "assigned_count": len(questions), "questions": questions, "sources_read_before_freeze": [], "boundary": "Receiver questions frozen before source retrieval and source-conditioned constructor choice. Root adjudicates all outputs."}
packet["canonical_self_digest"] = hashlib.sha256(json.dumps(packet,sort_keys=True,separators=(",", ":")).encode()).hexdigest()
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "original-questions-before-sources.json").write_text(json.dumps(packet,indent=2,sort_keys=True)+"\n")
print(packet["canonical_self_digest"], len(questions))
