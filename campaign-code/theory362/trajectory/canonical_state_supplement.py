"""Append a complete canonical state view without rewriting frozen v1 evidence.

Written proof steps have no executable checker. Advisory lexical cross-links
are not evidence that a particular search hit caused a mathematical result.
"""
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def digest(x):
    return sha256(canonical(x).encode()).hexdigest()


def pin(path):
    raw = (ROOT/path).read_bytes()
    return {"path":path,"sha256":sha256(raw).hexdigest(),"bytes":len(raw)}


def main():
    source = "campaign-code/theory362/trajectory/canonical-trajectories-v1.jsonl"
    records = [json.loads(line) for line in (ROOT/source).read_text().splitlines()]
    # These are actual frozen search question IDs. They are narrow contextual
    # inputs, not a claim that retrieved literature was mathematically decisive.
    question_ids = {
        "conic-arithmetic":["prym-test.P1","prym-test.P2","prym-test.P3","prym-test.P4","prym-test.P5","prym-test.P6","prym-test.P9"],
        "curve-graph":["genus-four-anti-quotient","prym-test.P7"],
        "graph-projector":["rational-projector-cycle-transfer","cp-test.CP1","cp-test.CP2","cp-test.CP4","cp-test.CP6"],
        "chiral-coefficients":["relative-smooth-joint-entropy","operand-followup.t361-actual-deck-crossed-carrier-seams"],
        "expectation-shadow":["relative-smooth-joint-entropy","operand-followup.gamma-relative-optimal-entropy"],
        "nested-poisson":["parent.object-variety-law-adapter"],
        "heisenberg-action":["operand-followup.t361-heis-original-hseries-pbw","operand-followup.t361-nonkoszul-integral-exterior"],
        "gamma-beta":["operand-followup.foxh-positive-heat-producer"],
    }
    by_question = {}
    for r in records:
        proposal = r.get("provenance",{}).get("frozen_proposal",{})
        key = proposal.get("request_id",proposal.get("id"))
        if key:
            by_question[key] = r["trajectory_id"]
    written = 0
    for r in records:
        if r["origin_class"]=="root-written-receiver-local-adjudication":
            written += 1
            old = r.pop("actual_question_trajectories")
            r["advisory_lexical_question_crossreferences"] = old
            r["question_link_boundary"] = "Lexical links are navigation only. Explicit frozen IDs below give actual contextual questions; no source-hit causality or mathematical authority is inferred."
            ids = question_ids[r["mathematical_family"]]
            r["actual_frozen_question_references"] = [{"request_id":key,"trajectory_id":by_question[key]} for key in ids]
            if r["mathematical_family"] in ["nested-poisson","heisenberg-action","gamma-beta","expectation-shadow"]:
                r["actual_local_question_proposal_freeze"] = pin("campaign-code/theory362/corpus-reader/questions-before-probes-v1.json")
        new_steps = []
        for step in r["steps"]:
            if "state_before" in step:
                new_steps.append(step)
                continue
            feedback = step["feedback"]
            residual = feedback.get("residual_ast", {"op":"unsupplied-native-or-written-receiver-adapter"})
            before = {"source_sort":r["source_sort"],"target_sort":r["target_sort"],
                      "current_ast":{"op":"unadjudicated-record"},"residual_ast":residual,
                      "remaining_checker_budget":0,"native_realization_debt":residual,
                      "frozen_context":{"atlas":r["atlas"],"grammar":r["grammar"],"coordinates":r["coordinates"],"benchmark":r["benchmark"]},
                      "environment":"No native executor for written proof records; exact source API rejection otherwise",
                      "retained_guards":"Exact coefficient/domain/variance/orientation/field guards in pinned root proof and request provenance"}
            after = {**before,"current_ast":r["canonical_construction_ast"],"feedback_digest":digest(feedback),
                     "authority":r["authority_after"]}
            new_steps.append({**step,"state_before":before,"state_before_sha256":digest(before),
                              "action":r["canonical_construction_ast"],"state_after":after,"state_after_sha256":digest(after)})
        r["steps"] = new_steps
        r["canonical_state_completion"] = "Added without mathematical checker or promotion; frozen v1 evidence retained"
    assert len(records)==184 and written==12
    assert all(all("state_before" in s and "state_after" in s and digest(s["state_before"])==s["state_before_sha256"] and digest(s["state_after"])==s["state_after_sha256"] for s in r["steps"]) for r in records)
    target = OUT/"canonical-trajectories-v2.jsonl"
    assert not target.exists()
    target.write_text("".join(canonical(r)+"\n" for r in records))
    receipt = {"schema":"Theory362TrajectoryCanonicalStateSupplement-v1","automatic_promotions":0,
               "original_canonical_evidence":pin(source),"complete_canonical_state_view":pin(str(target.relative_to(ROOT))),
               "script":pin(str(Path(__file__).relative_to(ROOT))),"records":184,"state_hashes_verified":True,
               "written_steps_completed":12,"API_rejection_steps_completed":1,"new_checker_calls":0,
               "source_hit_causality_inferred":False,"training_effective_sample_size":0,
               "written_question_link_boundary":"Explicit frozen question references and local proposal freeze replace lexical links as contextual provenance; neither grants proof authority",
               "mathematical_and_model_state_changed":False}
    (OUT/"canonical-state-supplement-v1.json").write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
    print(canonical({"records":184,"all_state_hashes_verified":True,"new_checker_calls":0}))


if __name__=="__main__":
    main()
