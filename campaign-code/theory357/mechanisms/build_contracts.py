"""Publish explicitly reviewed, source-scoped proposal contracts; no proofs."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DEST = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def card(path, line):
    return json.loads((ROOT / path).read_text().splitlines()[line - 1])


def build():
    states = json.loads((DEST / "states-before-source-review.json").read_text())["states"]
    configs = [
        (0, "semigroup-finite-difference", "research-recipe", "literature/september-2026/mechanisms/batch-0194-resume-v1.jsonl", 10,
         ["semigroup-composition", "corrected-polynomial-coefficients", "native-metric-clock-adapter"],
         "factor (I-T_(Qt))^M through (I-T_(t/2))^M with the corrected nonnegative polynomial; compare finite native spectral sectors",
         "Expand (1-x^(2Q))^M and retain the printed reversed-binomial counterexample",
         "Exact polynomial identity; quantum or diffuse estimates remain separate",
         "Reversed final binomial gives 13/16 instead of 15/16 for M=1,Q=2,x=1/2"),
        (0, "semigroup-sectorial-derivative", "research-recipe", "literature/september-2026/mechanisms/batch-0194-resume-v1.jsonl", 8,
         ["bounded-analytic-semigroup", "sector-angle-less-than-pi/2", "native-metric-clock-adapter"],
         "retain sector angle and resolvent constant when proposing derivative bounds for the supplied clock",
         "Check a finite scalar sector and isolate the absent metric-to-generator map",
         "Scalar positive e^-t fits the bounded analytic contract",
         "Sector endpoint pi/2 loses the finite ray-integral constant"),
        (1, "signed-circuit-global-relift", "structural-analogy", "literature/september-2026/mechanisms/batch-0061-root.jsonl", 4,
         ["native-ordered-circuit-receiver", "signed-relift", "global-source-lift"],
         "construct the signed endpoint quotient and test every quotient cycle for one source-circuit lift",
         "Enumerate a missing global circuit while preserving the supplied local adjacency shadow",
         "A signed triangle whose three successor identifications close telescopes",
         "Local successor witnesses do not supply one global ordered circuit"),
        (1, "clique-supported-path-filler", "structural-analogy", "literature/september-2026/mechanisms/batch-0061-root.jsonl", 5,
         ["native-graph-clique-receiver", "clique-supported-tree-paths", "legal-move-language"],
         "request supporting clique fillers before compiling tree paths into a group presentation",
         "Check clique containment and reject a short tree path lacking its supporting simplex",
         "A triangle with a spanning tree has an actual supporting two-simplex",
         "The length-two tree path replacing the missing edge of a square has no supporting clique"),
        (2, "fold-polynomial-fibre", "structural-analogy", "literature/september-2026/mechanisms/batch-0073-root.jsonl", 3,
         ["positive-exponential-signature", "polynomial-part-uniqueness", "law-morphism", "domain-preserved"],
         "retain the polynomial summand and exponential-presence marker before quotienting the operation law",
         "Compare x+x^x with x^x; test the unit/exponent cases before calling the fold a congruence",
         "Polynomial marker separates x+x^x from pure x^x in the declared source signature",
         "Complex branch EML or silently erased unit laws are outside the source quotient"),
        (2, "signature-sensitive-finite-countermodel", "structural-analogy", "literature/september-2026/mechanisms/batch-0073-root.jsonl", 4,
         ["exact-operation-tables", "restricted-signature-declared", "law-morphism"],
         "validate all operations and defining laws before transporting a finite signature countermodel",
         "Replay the six-element RSI table and its addressed Martin-law witness",
         "The six-element source table satisfies the declared constant-free laws",
         "Adjoining a unit can invalidate an otherwise valid constant-free countermodel"),
        (3, "integral-coefficient-correction", "research-recipe", "literature/october-2026-high-value/mechanisms/batch-0078-wave-priority-a-v1.jsonl", 1,
         ["integral-image-membership", "fixed-coefficient-norm", "finite-lifting-volume-witness"],
         "request an integral filling and bounded mod-Z lift before correcting cochain coefficients",
         "Solve integer image membership separately from rational solvability",
         "An actual integral filling permits the mod-Z cohomology lift and correction",
         "Boundary matrix [2] and target [1] are rational-solvable but not integrally fillable"),
        (4, "rational-gram-coordinate-recovery", "research-recipe", "literature/october-2026-high-value/mechanisms/batch-0069-wave-priority-b-v1.jsonl", 2,
         ["nonsingular-supplied-Gram", "actual-cycle-pairings", "class-in-supplied-span"],
         "recover coordinates inside the supplied rational cycle span using its actual nonsingular Gram matrix",
         "Compute G^-1 times a supplied pairing vector; retain denominators and the independent-span obligation",
         "Rational pairings and a nonsingular rational Gram matrix recover rational coordinates",
         "An invertible pairing on two classes neither constructs nor excludes a third class"),
        (6, "finite-specialization-minor", "research-recipe", "literature/october-2026-high-value/mechanisms/batch-0102-wave-priority-a-v1.jsonl", 1,
         ["finite-minor-defined", "same-filtered-coefficient-context", "constant-fraction-field-rank", "horizontal-prime-divisors"],
         "compare maximal-minor valuations in one degree while retaining horizontal thickness and vertical excess",
         "Compute the two-branch finite point control and reject a thickness-erasing quotient",
         "At r=2,s=2 the point model has branch lengths 2,2 and vertical length 4",
         "A p-inverted ordinary Witt quotient loses the r thickness and cannot replace the finite model"),
        (7, "chosen-complement-projectors", "research-recipe", "literature/october-2026-high-value/mechanisms/batch-0072-searchable-n-v1.jsonl", 1,
         ["projector-identities", "chosen-complement-retained", "right-unital-module-convention", "P1-P3-module-splittings"],
         "construct AG+EY=I and GA+XF=I with the chosen kernel/image complements retained",
         "Compute two valid rank-one splittings and their nonzero difference",
         "Explicit X,F give FX=I and complementary XF and I-XF",
         "Changing X while keeping FX=I changes the projector; choice independence does not follow"),
    ]
    contracts, reviews = [], []
    for n, family, capability, path, line, guards, move, test, positive, hostile in configs:
        source = card(path, line)
        state = states[n]
        roles = {key: {"sorts": [value["sort"]], "category": value["category"]}
                 for key, value in state["objects"].items()}
        row = {"id": "T357." + family + ".v1", "family": family,
               "capability": capability, "roles": roles,
               "relations": deepcopy(state["relations"]), "move": {"kind": move},
               "required_guards": guards,
               "source": {"path": path, "line": line, "sha256": sha(ROOT / path),
                          "anchor": source["mechanism_id"], "lineage": source["paper_id"],
                          "paper_id": source["paper_id"], "mechanism_id": source["mechanism_id"]},
               "source_anchors": source["anchors"],
               "positive_instance": positive, "hostile_instance": hostile,
               "cheapest_test": test,
               "preserves": ["native receiver", "source guards", "signs and coefficient context", "original parent question"],
               "forgets": [], "authority": "reviewed source-scoped proposal; no native construction or theorem transport",
               "atlas_ids": [], "expansion": ["bind supplied receiver roles", "inspect source-native hypotheses", move, test],
               "reviewed_by": "Theory357 exact-source and atlas-adapter reader; main integration adjudicates mathematics",
               "output_holes": [{"name": "source-to-native-producer", "sort": "ReceiverLocalMechanismWitness", "category": "obligation"}],
               "automatic_promotions": 0,
               "review_boundary": "The receiver roles are proposal interfaces. Source theorem premises are guards, not inferred facts. Every strict match remains a guarded recipe; structural analogies require a native adapter."}
        if n in (1, 2, 3, 6, 7):
            keys = list(roles)
            row["axis_equalities"] = [[keys[0], keys[1], "coefficient"]]
        contracts.append(row)
        reviews.append({"contract_id": row["id"], "question_id": state["id"],
                        "source_card": {"path": path, "line": line, "mechanism_id": source["mechanism_id"]},
                        "source_anchors": source["anchors"], "operation_reviewed": source["operation"],
                        "retained_source_guards": source["guards"], "source_residual": source["residual"],
                        "authority": "advisory source review and portable proposal adaptation only"})
    # This source previously had no mechanism card.  A new bounded recipe is
    # based on its actual localization formula, not its introductory theorem.
    path = "literature/october-2026-high-value/readings/batch-0184-searchable-root-v1.jsonl"
    source = card(path, 1)
    manuscript = "../openai/math/preprints/Universal-Computation-with-Eventually-Stationary-Navier-Stokes-Forcing-September-27-2026/build/main.tex"
    anchor = {"path": manuscript, "sha256": sha(ROOT / manuscript),
              "start_line": 573, "end_line": 609, "purpose": "proof"}
    state = states[5]
    row = {"id": "T357.localized-Hamiltonian-side-retention.v1", "family": "localized-Hamiltonian-side-retention",
           "capability": "structural-analogy",
           "roles": {key: {"sorts": [value["sort"]], "category": value["category"]}
                     for key, value in state["objects"].items()},
           "relations": deepcopy(state["relations"]),
           "move": {"kind": "use a localized Hamiltonian pulse as a candidate geometric transition, then require a full oriented chain/cylinder adapter"},
           "required_guards": ["smooth-plateau-localization", "native-continuous-chain-adapter", "all-sides-retained", "closed-global-cycle"],
           "source": {"path": path, "line": 1, "sha256": sha(ROOT / path), "anchor": source["paper_id"],
                      "lineage": "openai-math:376", "paper_id": source["paper_id"]},
           "source_anchors": [anchor],
           "positive_instance": "V=(partial_Y(chi G),-partial_X(chi G)) is divergence free; on a plateau it realizes the declared local translation",
           "hostile_instance": "Omitting cutoff derivatives outside the plateau loses the divergence-free identity; open-cylinder sides prevent period invariance",
           "cheapest_test": "Check mixed derivative cancellation with a nonconstant cutoff and isolate side-flux before asserting a global cycle",
           "preserves": ["local plateau", "cutoff derivatives", "full boundary", "global period obligation"], "forgets": [],
           "authority": "new bounded source-scoped structural analogy; no full processor/PDE or chain adapter theorem",
           "atlas_ids": [], "expansion": ["read the actual Hamiltonian pulse", "retain all cutoff derivatives", "request native chain adapter", "check full oriented boundary"],
           "reviewed_by": "Theory357 exact-source and atlas-adapter reader; main integration adjudicates mathematics",
           "output_holes": [{"name": "native-flow-to-oriented-chain-adapter", "sort": "GeometricChainMap", "category": "obligation"}],
           "automatic_promotions": 0}
    contracts.append(row)
    reviews.append({"contract_id": row["id"], "question_id": state["id"],
                    "source_anchors": [anchor],
                    "operation_reviewed": "V=theta'(s)(partial_Y(chi G),-partial_X(chi G)); localization on a positive plateau and compact support",
                    "new_extraction": "selected proof formula beyond the previously retained introduction-only reading",
                    "authority": "source-scoped local formula; full construction remains unreviewed"})
    dependencies = [{"path": str((DEST / name).relative_to(ROOT)), "sha256": sha(DEST / name)}
                    for name in ("questions-before-source-review.json", "states-before-source-review.json", "prospective-freeze.json")]
    packet = {"schema": "Theory357TechniqueLibrary-v1", "contracts": contracts,
              "dependencies": dependencies, "automatic_promotions": 0,
              "boundary": "Actual native TechniqueContract rows are consumed by the existing strict/abductive runtime. Only reviewed proposal applicability is supplied; missing native producers remain explicit."}
    out = DEST / "reviewed-contracts.json"
    if out.exists():
        raise ValueError("refuse to overwrite a frozen reviewed library")
    out.write_text(json.dumps(packet, indent=2, sort_keys=True) + "\n")
    (DEST / "source-review.json").write_text(json.dumps({"schema": "Theory357MechanismSourceReview-v1", "reviews": reviews,
                                                       "automatic_promotions": 0}, indent=2, sort_keys=True) + "\n")
    return packet


if __name__ == "__main__":
    print(json.dumps({"contracts": len(build()["contracts"]), "automatic_promotions": 0}))
