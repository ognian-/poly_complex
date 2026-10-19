#!/usr/bin/env python3
"""Seal the fresh439 blind advisory without promoting retrieved evidence."""
import datetime
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
def read(name): return json.loads((HERE/name).read_text())
def canonical(value): return json.dumps(value,sort_keys=True,separators=(",", ":")).encode()
def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
def write(name,value):
    path=HERE/name
    assert not path.exists(), "Blind evidence is append-only"
    path.write_text(json.dumps(value,indent=2,sort_keys=True)+"\n")

assert read("execution-v1.json")["status"] == "passed"
assert read("guard-controls-v1.json")["checks_passed"]
assert read("frontend-hostile-controls-v1.json")["all_expected_rejections"]
notes = {
 "classical-hodge": {
  "observation":"Top-five rows are existing qualified multi-receiver written results, including finite trace bases, local/global semiregularity operands, curve and Jacobian calculations, and excess intersections. They retain named global Ext/Atiyah/comparison and integral/Chow marking debt. The 4359/4359 lexical eligibility shows that a broad query is not a typed receiver match.",
  "hypothesis":"An actual coefficient-correct algebraic cycle family plus its same-variety cycle-class and filtered comparison map could serve the corresponding rational Hodge obligations.",
  "reopening_condition":"A root-reviewed producer on a specified smooth projective receiver must supply the required cycle family or commuting comparison square with its exact Q structure. Finite rank, scalar extension, or a lattice index computation alone is insufficient.",
  "cheapest_falsifier":"Check actual cycle construction, rational marking, and comparison square; reject an integral conclusion derived only from rational invertibility.",
  "proposed_checker":"Receiver-local cycle equations and exact period/filtration comparison with explicit coefficients."
 },
 "categorical-kahler": {
  "observation":"The five rows concern actual disk components, resonant energies, relative spin, local normal kernels/cokernels and a scoped HH2 trace. Their statements retain source brane/determinant comparison, all same-energy and lower Maurer-Cartan terms, global oriented counts and actual quilt/geometry maps. None supplies the full nonlinear same-carrier benchmark construction.",
  "hypothesis":"A complete response on one identified geometric carrier could combine the retained local pieces if all omitted disk/MC contributions, orientation comparisons and naturality maps are provided.",
  "reopening_condition":"Produce an actual same-carrier map with full off-diagonal data and all required nonlinear terms and coherences; a finite jet or a selected disk contribution cannot close the parent.",
  "cheapest_falsifier":"Compare omitted higher jets or same-energy terms; inspect whether carrier and relative determinant conventions agree.",
  "proposed_checker":"Full receiver-local response identity, all relevant signed contributions and a naturality square on the named carrier."
 },
 "discrete-lie": {
  "observation":"Existing graph/contact Nielsen moves retain nonfaithfulness and strict/higher carrier comparison debt. The sign-local X3 chain calculation has source character chi^m and target chi, with rank81 and index2 rather than an untwisted substitution. Three further ranked analytic rows are lexical overlaps, not certified building or rigidity adapters.",
  "hypothesis":"A chain comparison with matching module characters, incidence, transported signs and every registered action could narrow the equivariant-chain obligation before measurable/global rigidity claims are attempted.",
  "reopening_condition":"Provide a typed action-compatible map on the benchmark's actual lattice/building receiver; then supply separate measurability, apartment overlap/opposition and rigidity hypotheses.",
  "cheapest_falsifier":"Multiply f rho_source and rho_target f on generators; a chain square does not imply equivariance.",
  "proposed_checker":"Exact boundary and action squares with explicit module variance, followed by separately justified global and measurable constructions."
 },
 "condensed-perfectoid": {
  "observation":"The existing projective Nygaard result exchanges a fixed crystalline-specialized solid-W limit with finite-perfect coefficients. The original CM Ainf tower has a nonzero ordinary source limit whose ordinary specialization differs from the stagewise limit. Derived/solid specialization, R1lim and original nonsplit geometric descent remain separate operands.",
  "hypothesis":"Computing the derived/solid specialization comparison and R1lim on the actual original tower may narrow tensor-limit or realization obligations under the stated complete coefficient and filtration guards.",
  "reopening_condition":"An exact original-tower map and derived/solid comparison with Frobenius, filtration and descent coherence can trigger deep work. Do not reopen the completed nonzero ordinary-limit calculation as a vanishing conjecture.",
  "cheapest_falsifier":"Test coefficient dualizability and the order of base change versus inverse limit; the explicit multiplication-by-two tower already rejects unrestricted exchange.",
  "proposed_checker":"Actual inverse-limit/derived-limit calculation and natural completed tensor comparison in the named category."
 },
 "orthogonal-fox-h": {
  "observation":"All five returned rows retain the completed original k=1,r=2 finite Gamma-quotient/ordinary finite-Fox-H exclusion on a common nonempty Mellin strip with positive scales and specified real powers. General positive k,r, broader infinite mixtures and complex/selected-law evaluator domains remain distinct. Historical residual shorthand must not reopen that completed local predicate.",
  "hypothesis":"A changed parameter family or broader representation class could warrant a new Mellin/pole investigation only after its strip, branch, contour and analytic tail hypotheses are explicit.",
  "reopening_condition":"A new law/parameter or representation language genuinely outside the frozen finite-Fox-H exclusion, or a verified changed pole producer, is required. Repeated retrieval does not reopen the original excluded class.",
  "cheapest_falsifier":"Compare pole divisors, contour crossing residues, common strip and branches before inferring equality from continuation or finite numerical agreement.",
  "proposed_checker":"Exact pole/residue comparison plus analytic contour/strip/tail proof on the new named receiver."
 }
}
sentinels=[]
for name,note in notes.items():
    response=read("calls/"+name+"/stdout.json")["result"]["reviewed_frontier"]
    rows=[m["record"] for m in response["matches"]]
    assert len(rows)==5 and all(r["native_ports"]==0 for r in rows)
    receipt={"client_id":name,"role":"orthogonal historical-reopening" if name.startswith("orthogonal") else "blind sentinel",
             "query":response["query"],"top_k":5,"library_records":response["library_records"],
             "eligible_records":response["eligible_records"],"retrieved_ids":[r["id"] for r in rows],
             "search_call":pin(HERE/"calls"/name/"receipt.json"),"full_result":pin(HERE/"calls"/name/"stdout.json"),
             "typed_new_deep_trigger":False,"hard_discharges":[],"automatic_promotions":0,
             "native_realization_debt":"Search executes no construction; retrieved written rows have zero native ports. Each actual target still requires its native receiver-local producer.",
             "bounded_conclusion":"No hard-gate discharge or newly enabled route established by this pre-frontier top-five retrieval. This is not an all-atlas nonexistence result.",
             "entry_authority":"Advisory interpretation of existing root-reviewed written records; their source-scoped/computational/written distinctions and guards survive.",
             "guard_control":"guard-controls-v1.json#"+name, **note}
    if not name.startswith("orthogonal"):
        path=ROOT/"benchmark-clients"/(name+"-v31.json")
        spec=json.loads(path.read_text())
        receipt.update(client_spec=pin(path),spec_version=31,baseline_spec_digest=spec["digest"],
                       obligation_ids=[o["id"] for o in spec["hard_obligations"]],
                       expected_types=[o["expected_type"] for o in spec["hard_obligations"]],
                       guards=spec["type_guards"],residual_before=spec["normalized_residuals"],residual_after=spec["normalized_residuals"],
                       residual_sha256=hashlib.sha256(canonical(spec["normalized_residuals"])).hexdigest(),
                       conditioned_status="Not run; campaign439 frontier not visible to this role.",
                       receipt_class="Digest-preserving blind baseline; all stable obligations preserved.")
    else:
        receipt.update(guards={"coefficient":"Named real/complex Mellin family","domain":"Common nonempty Mellin strip and integral convergence domains retained","branch":"Explicit powers, logarithms and contour choice","variance":"Transform and inverse-transform orientations declared","native_realization":"No analytic theorem inferred from evaluator output"},
                       residual_before="General k,r and broader representation classes; full selected complex evaluator and native law/clock constructions remain separately guarded.",
                       residual_after="Unchanged under the five-query blind scope.")
    sentinels.append(receipt)

packet={"schema":"Theory439BlindHaloAdvisory-v1","campaign":439,"baseline_commit":"0aaeb9359d37f48a1b774672aa55b399bc90ab1d",
        "role_instance":"/root/t439_blind","frozen_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "configuration":pin(ROOT/"theory438-search-current-v2.json"),"question_freeze":pin(HERE/"question-freeze-v1.json"),
        "visible_evidence_pins":pin(HERE/"visible-evidence-pins-v1.json"),"execution":pin(HERE/"execution-v1.json"),
        "guard_controls":pin(HERE/"guard-controls-v1.json"),"frontend_hostile_controls":pin(HERE/"frontend-hostile-controls-v1.json"),
        "automatic_promotions":0,"atlas_mutations":0,"authority":"Advisory; root must perform receiver-local adjudication.",
        "blinding":{"campaign439_scope_read":False,"campaign439_hypotheses_read":False,"new_literature_suggestions_read":False,"poly_assist_reads":0,
                    "prior_machinery_inspected":"theory438 blind runner/guards/freeze formatting was inspected; no prior verdict supplies current evidence"},
        "bounds":{"positive_cli_queries":5,"top_k":5,"frontend_hostile_calls":2,"mathematical_guard_controls":5,"deep_attacks":0,"native_calls":0,"separately_callable_source_service_calls":0},
        "sentinels":sentinels,
        "hard_obligations_preserved":15,"hard_discharge_count":0,
        "cross_client_synthesis":"Coefficient transport, same-carrier maps, equivariance and infinite completion are distinct missing operands. This packet supplies no common executable adapter. The inverse-limit separator is relevant to coefficient/limit guard design without constituting a new benchmark theorem.",
        "limits":["All4359 written records were available but only five lexical results per query were examined as selected results; absence from the top five is not a theorem.",
                  "Native-policy execution and separately callable source services were not replayed; their existing438 admissions remain separate evidence.",
                  "Finite arithmetic controls verify elementary separators, not geometric or analytic parent claims.",
                  "A conditioned pass must use an explicit frontier delta and dependency closure after this blind freeze."],
        "next_step":"Root may now commission literature and conditioned lanes; preserve this packet unchanged."}
write("advisory-v1.json",packet)
summary="""# Theory439 blind sentinel freeze

Baseline `0aaeb9359d37f48a1b774672aa55b399bc90ab1d`; immutable `theory438-search-current-v2.json`.

Five actual reviewed435 public CLI queries passed with top-five displays over4359 written records: all four standing v31 clients plus the independently chosen Fox H lineage. Two hostile frontend calls rejected an invalid display bound and an attempted native-authority escalation. Five independent elementary guard controls passed.

All15 standing hard obligations remain open and their residuals and client digests are preserved. No new hard discharge or typed deep trigger is established; this is a pre-frontier bounded retrieval result. The explicit inverse-limit control has `lim(Z --2--> Z)=0`, but the rationalized tower has limit `Q`, separating unrestricted tensor/limit exchange. The Fox H check preserves the completed original-law finite-representation exclusion and requires a genuinely changed receiver or representation class before reopening.

No campaign439 hypothesis, source suggestion or mirrored literature was read. Native calls, separately callable source-service calls, atlas mutations and automatic promotions are all zero. The full JSON advisory retains exact source/code/configuration pins, commands, outputs, client guards, falsifiers, residuals and reopening conditions. Main-agent receiver-local adjudication remains required.
"""
(HERE/"advisory-v1.md").write_text(summary)
files=sorted(p for p in HERE.rglob("*") if p.is_file() and p.name not in {"manifest-v1.json","manifest-v1.sha256"})
manifest={"schema":"Theory439BlindHaloManifest-v1","baseline_commit":packet["baseline_commit"],"freeze_kind":"Append-only blind evidence","automatic_promotions":0,"files":[pin(p) for p in files]}
write("manifest-v1.json",manifest)
(HERE/"manifest-v1.sha256").write_text(hashlib.sha256((HERE/"manifest-v1.json").read_bytes()).hexdigest()+"  manifest-v1.json\n")
for ref in manifest["files"]:
    assert pin(ROOT/ref["path"])==ref
for ref in read("question-freeze-v1.json")["pins"]:
    assert pin(ROOT/ref["path"])==ref
print(json.dumps({"packet":pin(HERE/"advisory-v1.json"),"manifest":pin(HERE/"manifest-v1.json"),"files":len(files),"verified":True},indent=2))
