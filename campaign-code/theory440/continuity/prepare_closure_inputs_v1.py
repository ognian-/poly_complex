#!/usr/bin/env python3
"""Prepare advisory facets and closure inputs without atlas or ledger mutation."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = "campaign-code/theory440/"
HERE = BASE + "continuity/"


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    data = (ROOT / path).read_bytes()
    return {"path": path, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}


def write(path, value):
    data = (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()
    target = ROOT / path
    if target.exists() and target.read_bytes() != data:
        raise ValueError("Choose an additive version: " + path)
    if not target.exists():
        target.write_bytes(data)
    return pin(path)


LANES = {
    "paper-detour-k3-explicit-nikulin-abelian-bridge": {
        "packet": "root/k3/facet-handoff-v1.json", "question": "root/k3-question-freeze-v1.json", "sources": "root/k3/source-adapters-v1.json",
        "proofs": ["root/k3/arithmetic-quotient-proof-v2.md", "review-k3/manifest-v3.json"],
        "result": "The actual specified Kummer quotient has an explicit sextic function field and Ytw has a radical-free rational correspondence with the retained integral transcendental marking. At a=2 both Y and Ytw have96 points modulo5 versus56 for Km(Aminus); reviewed relative ADE resolution and lisse H2 comparison also exclude generic Q(a)-isomorphism to this specified carrier.",
        "next": "Construct a birational coordinate comparison over an explicit sufficient extension and determine the residual descent action on divisors and all H2 beyond the scalar sextic twist; retain exact object-level source comparison and individual smooth CM marking guards."
    },
    "paper-detour-octic-orbit-lattice-marking": {
        "packet": "octic/facet-handoff-v1.json", "question": "octic/question-proposal-freeze-v1.json", "sources": "octic/source-manifest-v1.json",
        "proofs": ["octic/plane-arithmetic-proof-v1.md", "octic/advisory-v1.json"],
        "result": "The original rank38 sector has primitive rank44 arithmetic closure; source-known fixed-partition rank344 primitivity is reconstructed. The64 rational scheme orbits generate the rank35 integral fixed plane lattice with index1, including a literal primitive rational cycle of square336. Its refined intersections and first-order curved-direction obstruction are checked. This orthogonal plane producer does not close the Aoki index256 gap.",
        "next": "Construct a genuinely new cycle with nonzero missing Aoki fixed coordinate or compute the mixed integral gluing of the rank380 rational plane/Aoki sum; retain other partitions, full Chow equivalence, higher-order total-class continuation and actual singular ambient specialization."
    },
    "paper-detour-curved-octic-integral-descent-extension": {
        "packet": "moving/facet-handoff-v1.json", "question": "moving/question-proposal-freeze-v1.json", "sources": "moving/sources/source-pins-v1.json",
        "proofs": ["moving/exceptional-vanishing-proof-v1.md", "moving/singular-and-arithmetic-proof-v1.md", "moving/advisory-v1.json"],
        "result": "On the retained smooth marked sector, both source sign symmetries force all80 surface H2 blocks and1024 Tate exceptional coefficients to vanish integrally. The actual64-line subgroup is16 Z^2; its pointwise4096 multiple bound does not improve the old128 recipe or16 bound for8v_i. Local selected Milnor rank16 has trivial fourth-power monodromy, while global singular models and cycle specialization remain open.",
        "next": "Determine actual integral product-source tensor coordinates and marked divisor representatives, then test integral algebraicity and field/Chow descent. Seek alternate supports or higher-order constructions for the full original integral class, and a regular or semistable model with global marked specialization."
    }
}


def main():
    opening = read(HERE + "execution-scope-v1.json")
    portfolio = read(HERE + "inherited-question-portfolio-v1.json")
    prior = read("campaign-code/theory439/root/facet-handoff-v1.json")
    facets = {}
    refinements = []
    for cid, lane in LANES.items():
        source = read(BASE + lane["packet"])
        rows = deepcopy(source["facets"])
        inherited = {row["facet"]: row for row in prior["facets"][cid]}
        if set(inherited) != {row["facet"] for row in rows} or len(rows) != len(inherited):
            raise ValueError("Inherited facet loss or duplication: " + cid)
        for row in rows:
            original = deepcopy(row)
            row["source_packet_row"] = original
            row["source_packet"] = pin(BASE + lane["packet"])
            row["inherited_facet"] = deepcopy(inherited[row["facet"]])
            row["root_admission_pending"] = True
            row["parent_closed"] = False
            row["substantive_pass"] = True
            row["next_test"] = row.get("next_test", row.get("next_producer"))
            if "guard" not in row:
                row["guard"] = "One fixed plane partition with actual signed phases, arithmetic scheme action and refined excess; no full Aoki/Chow or higher-order moving conclusion. " + row.get("falsifier", "")
            if cid == "paper-detour-k3-explicit-nikulin-abelian-bridge":
                row["status"] = "independently-reviewed-scoped-result-with-pending-parent"
                row["evidence"] = [pin(BASE + p) for p in lane["proofs"]]
                row["reviewed_v2_refinement"] = "The proof-v2 relative ADE and lisse arguments passed independent review; the manuscript-v2 abstract alone received a final editorial pin amendment."
                if row["facet"] == "field-descent":
                    row["result"] = "The scalar cocycle lambda_sigma/lambda compares Y and Ytw. At a=2,p=5 both smooth K3s have96 points versus56 for the specified Kummer carrier. Relative ADE good reduction and lisse H2 specialization prove both a=2 and generic Q(a) arithmetic nonisomorphism."
                    row["residual"] = "An explicit sufficient extension and birational coordinate comparison, plus the residual descent action on divisors and all H2 beyond the displayed scalar sextic cocycle."
                    row["next_test"] = "Compute the divisor permutation representation and its splitting field, then construct or obstruct a marked coordinate graph over that field."
                elif row["facet"] == "object-level-prior-art":
                    row["residual"] = "Exact object-level comparison of this sextic and specified cyclic-three kernel with Hunt/(1,3)-polarized Heisenberg Kummer models remains unread; no priority claim."
                    row["next_test"] = "Read the actual primary Hunt/(1,3) model and map its equations, kernel and marking to this receiver before assigning exact object-level priority."
            require_fields = ["result", "residual", "next_test", "guard"]
            if not all(isinstance(row.get(k), str) and row[k] for k in require_fields):
                raise ValueError("Incomplete substantive facet: " + row["facet"])
            refinements.append({"commitment_id": cid, "facet": row["facet"], "new_question": row["residual"], "next_test": row["next_test"], "registration_required": False, "reason": "Refines the retained parent/facet completion predicate; no separate commitment identity is minted."})
        facets[cid] = rows
    assert sum(map(len, facets.values())) == 19
    handoff = {"schema": "Theory440FacetHandoffCandidate-v1", "status": "ADVISORY-ROOT-ADMISSION-PENDING",
               "prepared_by": "continuity engineer", "adjudication_owner": "root", "root_mathematical_admission": None,
               "inherited_facet_handoff": pin("campaign-code/theory439/root/facet-handoff-v1.json"),
               "facets": facets, "facet_count": 19, "mathematical_active_parents": 3,
               "full_parent_closed": False, "automatic_promotions": 0,
               "new_questions_are_existing_facet_refinements": refinements}
    handoff_ref = write(HERE + "facet-handoff-candidate-v1.json", handoff)
    active = []
    for cid, lane in LANES.items():
        old = portfolio["active_commitments"][cid]
        active.append({"commitment_id": cid, "status": "partial", "latest_result": lane["result"],
                       "next_action": lane["next"], "original_question": old["question"],
                       "original_completion_test": old["completion_test"], "dependencies": old["dependencies"],
                       "watch_inputs": old["watch_inputs"], "watch_lines": old["watch_lines"], "facets": facets[cid]})
    successor = {"schema": "Theory440SuccessorMathematicalScopeCandidate-v1", "status": "ADVISORY-NOT-A-SUCCESSOR-OPENING",
                 "opening_scope": pin(HERE + "execution-scope-v1.json"), "facet_handoff": handoff_ref,
                 "active": active, "facet_count": 19, "new_parent_registrations": 0, "new_parent_closures": 0,
                 "deferred_commitment_ids": deepcopy(opening["deferred_commitment_ids"]),
                 "inherited_deferred_watch_changes": deepcopy(opening["inherited_deferred_watch_changes"]),
                 "activated_from_deferred_watch_changes": deepcopy(opening["activated_from_deferred_watch_changes"]),
                 "new_deferred_watch_changes": None, "new_watch_calculation": "Computed by the reviewed closure gate from the actual root-approved change event; not preclaimed here.",
                 "return_condition": opening["return_condition"], "user_acceptance": False,
                 "full_frontier_execution_claimed": False, "deferred_execution_credit": 0, "automatic_promotions": 0}
    successor_ref = write(HERE + "successor-mathematical-scope-candidate-v1.json", successor)
    backlog = {"schema": "Theory440PersistentFrontierCandidate-v1", "status": "ADVISORY-ROOT-INSTALLATION-PENDING",
               "primary_deliverable": "searchable typed atlas", "paper_detour": True, "user_acceptance": False,
               "full_frontier_execution_claimed": False, "active": active, "facet_handoff": handoff_ref,
               "closed_exact_questions": [], "new_parent_closures": 0, "new_registrations": 0,
               "total_commitments": 492, "closed_commitments": 214, "complete_pending_count": 278,
               "total_deferred": 275, "original_deferred_ids": deepcopy(opening["deferred_commitment_ids"]),
               "current_deferred_watch_handoff": deepcopy(opening["inherited_deferred_watch_changes"]),
               "watch_handoff_source": pin(HERE + "execution-scope-v1.json"), "new_deferred_watch_changes": None,
               "activated_operational_watch": deepcopy(opening["activated_from_deferred_watch_changes"]),
               "inherited_full_return_scope": opening["inherited_complete_scope"], "return_condition": opening["return_condition"],
               "mathematical_successor": successor_ref, "trajectory": pin(BASE + "policy/manifest-v1.json"),
               "mathematical_admission": None, "scoped_publication": None, "closure_staging": None,
               "source_to_execution_budget": None, "authority": "Advisory aggregation; final root admission/publication and staged watch augmentation required.",
               "deferred_execution_credit": 0, "automatic_promotions": 0}
    backlog_ref = write(HERE + "discovery-backlog-candidate-v1.json", backlog)
    plan = read(HERE + "closure-plan-template-v1.json")
    plan.update(adjudicated_by="pending root", approved=False, template_only=False,
                preparation_status="POPULATED-MATHEMATICAL-INPUTS-ROOT-PUBLICATION-AND-EFFORT-PENDING",
                new_questions=[], new_question_reason="All new questions refine the existing nineteen facets. No new parent or closure is asserted.",
                facet_handoff=handoff_ref, mathematical_successor=successor_ref, backlog_candidate=backlog_ref)
    plan["change"] = {"reason": "Actual Kummer quotient equations and arithmetic separator, integral fixed-plane orbit image and refined tangent obstruction, and selected smooth-sector exceptional vanishing provide new guarded producers while the three full parents remain pending.",
                      "changes": {"commitment_ids": list(LANES), "inputs": [], "lines": ["hodge", "compiler", "geometric-compiler", "literature", "search"]}, "evidence": [handoff_ref]}
    for cid, lane in LANES.items():
        plan["attempts"][cid].update(outcome="partial", result=lane["result"], next_action=lane["next"],
            evidence=[handoff_ref] + [pin(BASE + p) for p in lane["proofs"]],
            prospective_search=[pin(BASE + lane["question"])], source_mechanisms=[pin(BASE + lane["sources"])],
            atlas_publication=[], root_adjudication=[],
            atlas_disposition={"status": "pending actual root scoped publication", "record_ids": [], "full_parent_closed": False},
            revisit_triggers=[f["next_test"] for f in facets[cid]])
    plan["four_client_halo"] = [pin(BASE + "blind-halo/manifest-v1.json")]
    plan["fresh_source_readers"] = [pin(BASE + lane["sources"]) for lane in LANES.values()]
    plan["skeptical_review"] = [pin(BASE + "review-k3/manifest-v3.json")]
    plan["trajectory_evaluation"] = [pin(BASE + "policy/manifest-v1.json"), pin(BASE + "policy/trajectory-evaluation-v1.json")]
    plan["required_root_inputs"] = ["Actual root mathematical admission and final independent octic/moving/runtime review pins", "Actual scoped publication and record IDs for each paper parent", "Whole-campaign once-counted substantive effort, including reviews/runtime in denominator", "Root-approved aggregate facet handoff and successor scope", "Root approval flags only after these inputs are concrete"]
    plan_ref = write(HERE + "closure-plan-candidate-v1.json", plan)
    print(json.dumps({"status": "ADVISORY-INPUTS-PREPARED", "facet_count": 19, "active": 3, "deferred": 275,
                      "handoff": handoff_ref, "backlog": backlog_ref, "successor": successor_ref, "closure_plan": plan_ref}, indent=2))


if __name__ == "__main__":
    main()
