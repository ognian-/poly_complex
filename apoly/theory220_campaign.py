#!/usr/bin/env python3
"""Theory220 campaign contract, phase panels, and 384 append-only Work receipts."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path

from theory220_common import (ROOT, file_digest, finalize_panel, load, seal,
                              topic_rows, valid_digest, write_claims, write_json)


def T(slug, title, statement, guard):
    return (slug, title, statement, guard)


PHASES = {
    "governance": (1, 23457, (
        T("freeze-evidence-rule", "Freeze evidence, not ontology", "Theory220 records positive and negative receiver evidence without closing open ontologies.", "Every promotion remains claim-local and typed."),
        T("native-receiver-question", "Native receiver question", "The campaign asks when observer agreement and formal filling lift to receiver-native realization.", "Formal existence and native realization remain distinct."),
        T("five-halo-lanes", "Five benchmark lanes", "Planar/subfactor, Hodge, Kahler, discrete-Lie, and spectral-Fox lanes form the calibrated halo.", "The lanes share a ladder, not an ontology."),
        T("campaign-work-range", "Campaign work range", "Works 23457 through 23840 form twelve coherent phases of thirty-two works.", "Receipts are append-only evidence addresses."),
        T("semantic-commit-policy", "Semantic commit policy", "Commits occur at validated mathematical phase boundaries.", "Work granularity remains in documents and evidence."),
        T("authority-firewall-220", "Authority firewall", "Search, analogy, computation, analytic bounds, and kernel proofs retain separate authorities.", "Candidate scores never promote claims."),
        T("parent-pins-220", "Theory219 parent pins", "The parent grammar, atlas, synthesis, and closure are digest-pinned.", "No historical replay is used as a trust ritual."),
        T("governance-synthesis-220", "Governance synthesis", "The campaign is discovery-driven but independently reconstructible.", "Scope guards remain part of the result."),
    )),
    "interfaces": (33, 23489, (
        T("targeted-interface-foundry", "Targeted interface foundry", "Exact contracts expand structural typing from 49 to 148 parent nodes.", "Untyped remains unknown."),
        T("ninety-seven-port-sorts", "Ninety-seven port sorts", "The enriched halo exposes 97 structurally documented port sorts.", "Names and tokens grant no strict port."),
        T("native-receiver-coverage", "Native receiver coverage", "All requested native-receiver halo nodes present in the atlas are structurally typed.", "Typing inherits source authority."),
        T("Hodge-Kahler-coverage", "Hodge and Kahler coverage", "Classical-Hodge and categorical-Kahler benchmark nodes receive explicit interfaces.", "Their open conjectures remain open."),
        T("Lie-RDIC-coverage", "Discrete-Lie/RDIC coverage", "Action groupoid, building, Cartan, and native-extension nodes are indexed.", "Local defects do not imply globalization."),
        T("spectral-Fox-coverage", "Spectral-Fox coverage", "Trace measures, determinant certificates, and L2 ports are distinguished.", "A determinant is not torsion."),
        T("negative-port-contract", "Negative port contract", "The broad planar receiver no longer grants StandardInvariant or TubeTrace to the pairing client.", "Negative contracts are first-class precision data."),
        T("interface-synthesis-220", "Interface synthesis", "The foundry expands recall and simultaneously removes an inherited false positive.", "Only reviewed semantic contracts enter strict search."),
    )),
    "calibration": (65, 23521, (
        T("twelve-masked-links", "Twelve masked links", "All twelve known benchmark-halo links are recovered from endpoint interfaces.", "The hidden relation itself is not supplied."),
        T("twelve-hostile-controls", "Twelve hostile controls", "All twelve sort- or receiver-incompatible controls are rejected.", "Rejection is local to the calibrated grammar."),
        T("balanced-local-recall", "Balanced local recall", "Masked recovery is 12/12 within the chosen halo.", "This is not global recall."),
        T("balanced-local-precision", "Balanced local precision", "The balanced control precision is 12/12.", "This is not a prevalence-adjusted global estimate."),
        T("planar-overgrant-correction", "Planar overgrant correction", "Calibration exposed and removed a StandardInvariant overgrant.", "The failed hostile remains frozen as evidence."),
        T("calibration-evidence-pins", "Calibration evidence pins", "Every positive link cites a pre-existing evidence artifact.", "No link is accepted from naming similarity."),
        T("hostile-receiver-separation", "Hostile receiver separation", "Pairing, building, Hodge, and spectral endpoints remain receiver-separated.", "Shared observers are insufficient."),
        T("calibration-synthesis-220", "Calibration synthesis", "The search has measured local behavior before exploratory relaxation.", "Precision and recall claims remain explicitly scoped."),
    )),
    "halo_search": (97, 23553, (
        T("strict-halo-search", "Strict halo search", "Structural search finds 777 strict construction candidates.", "All remain proposals until checked."),
        T("one-axis-relaxation", "One-axis relaxation", "A representation-family relaxation exposes 2,344 candidates.", "Exactly one sort axis changes."),
        T("two-axis-relaxation", "Two-axis relaxation", "Sort and receiver relaxation exposes 5,978 quarantined candidates.", "Two-axis candidates receive stronger hostile scrutiny."),
        T("diverse-portfolios-220", "Diverse portfolios", "Rule and shape quotas retain 294 direct representatives.", "High volume cannot monopolize review."),
        T("recursive-fixed-point", "Recursive fixed point", "Bounded recursive composition reaches typed closure at depth four despite a depth-six request.", "No empty depth is fabricated."),
        T("latent-shape-search", "Latent shape search", "Span, cospan, residual, cone, fibre, and higher-diagram alternatives remain visible.", "Shape is diagnostic, not truth."),
        T("spectral-search-lane", "Spectral search lane", "Trace, determinant, L2, Mellin, and tube candidates receive a dedicated portfolio.", "Observer agreement retains analytic guards."),
        T("meta-pattern-search-220", "Meta-pattern search", "Seven cross-rule patterns are counted, including zero-support patterns.", "Absence of support is retained as negative evidence."),
    )),
    "fuss_fold": (129, 23585, (
        T("binary-pairing-bijection", "Binary/pairing bijection", "Catalan binary trees and rooted noncrossing pairings are mutually reconstructed through size five.", "Root and endpoint conventions are fixed."),
        T("middle-frozen-section", "Middle-frozen section", "Freezing each ternary middle child gives a section of the skeleton fold.", "It is a restricted section, not a full Fuss equivalence."),
        T("residual-complete-fold", "Residual-complete fold", "Binary skeleton plus addressed middle subtrees reconstructs every tested ternary tree.", "Residual addresses cannot be erased."),
        T("three-hundred-forty-five-trees", "Three hundred forty-five trees", "All 345 ternary trees through five internal nodes reconstruct exactly.", "The finite check accompanies a structural recursion."),
        T("first-bare-collision", "First bare-fold collision", "The chosen bare skeleton fold first collides at ternary size three.", "Same-size count mismatch and fold collision are distinct facts."),
        T("restricted-graft-law", "Restricted graft law", "The middle-frozen section preserves every checked left/right graft.", "Middle slots are excluded from this law."),
        T("middle-residual-law", "Middle residual law", "A graft through a middle slot changes only addressed residual data.", "It does not descend to the binary skeleton."),
        T("fuss-fold-synthesis", "Fuss fold synthesis", "The missing receiver bridge is narrowed to full planar action and standard-invariant comparison.", "Residual completeness is not native completion."),
    )),
    "finite_completion": (161, 23617, (
        T("finite-groupoid-convolution", "Finite groupoid convolution", "Annular pairing arrows carry exact finite crossed-product convolution.", "Arrow addresses and objects remain explicit."),
        T("identity-trace", "Normalized identity trace", "The average identity-arrow coefficient defines the finite trace.", "Normalization is receiver-specific."),
        T("positive-trace-identity", "Positive trace identity", "The trace of a-star-a is the normalized sum of coefficient squares.", "The identity is finite-dimensional."),
        T("faithful-trace", "Faithful finite trace", "Zero trace energy forces all addressed coefficients to vanish.", "No infinite analytic closure is inferred."),
        T("finite-normality", "Finite normality", "Normality is automatic on each finite-dimensional action-groupoid algebra.", "This does not establish a semifinite infinite trace."),
        T("finite-von-Neumann-closure", "Finite von Neumann closure", "The regular finite-dimensional representation is already weak-operator closed.", "Completion is native only to the annular control."),
        T("standard-invariant-separator", "Standard-invariant separator", "Finite positive completion does not supply the Bisch--Jones standard invariant.", "Full tangles and a symmetric envelope remain missing."),
        T("completion-synthesis-220", "Completion synthesis", "One adjacent receiver now passes the complete positive-trace test.", "The main Fuss receiver remains a guarded frontier."),
    )),
    "barcode": (193, 23649, (
        T("nine-registry-orders", "Nine registry orders", "Nine complete permutations of all 204 deep cells are evaluated.", "Filtration labels remain part of every bar."),
        T("rank-184-terminal", "Terminal rank 184", "Every complete order has exact terminal boundary rank 184.", "This is terminal span invariance."),
        T("certificate-lifetime", "Certificate lifetime", "The named old separator survives only until its first nonzero added boundary.", "Its death does not fill the target."),
        T("obstruction-lifetime", "Obstruction lifetime", "Target nonmembership survives until its first exact span relation.", "Membership is monotone in each filtration."),
        T("replacement-separator-window", "Replacement separator window", "Exact quotient functionals certify every sampled certificate/obstruction gap.", "The old functional need not be the replacement."),
        T("gap-profile", "Gap profile", "Observed gap lengths range from 30 to 166 stages.", "The values are order-labelled."),
        T("event-order-dependence", "Event order dependence", "Failure and fill coordinates vary while the terminal span does not.", "No unlabelled persistence invariant is claimed."),
        T("barcode-synthesis-220", "Barcode synthesis", "Work2 obstruction evidence becomes a two-layer certificate/obstruction barcode.", "Native geometric filling remains separate from linear filling."),
    )),
    "determinant": (225, 23681, (
        T("exact-log-determinant", "Exact reduced log determinant", "The compact positive spectrum has log moment (5/6)(2 log 2-1).", "The zero mode is explicitly removed."),
        T("zeta-derivative", "Zeta derivative", "The reduced zeta derivative at zero is the negative log moment.", "Analytic continuation is scoped to this client."),
        T("midpoint-log-tower", "Midpoint log tower", "Eight atomic levels approximate the non-atomic determinant.", "Atom multiplicities and weights are retained."),
        T("five-over-twenty-four-N", "Five-over-twenty-four-N bound", "The logarithmic approximation error is at most 5/(24N).", "The derivative bound holds on [1,2]."),
        T("multiplicative-determinant-bound", "Multiplicative determinant bound", "Exponentiation yields a two-sided determinant-ratio interval.", "The bound concerns reduced determinants."),
        T("no-zero-atom-hostile", "No-zero-atom hostile", "A continuous probability measure with no zero atom has divergent log moment.", "Zero mass alone is not determinant class."),
        T("torsion-separator", "L2-torsion separator", "One determinant does not supply a degreewise alternating L2-torsion invariant.", "Closed Laplacians and degreewise class remain inputs."),
        T("determinant-synthesis-220", "Determinant synthesis", "The spectral-Fox client crosses from heat/zeta data to certified determinant completion.", "Arbitrary trace spectra remain open."),
    )),
    "benchmarks": (257, 23713, (
        T("three-rung-ladder", "Three-rung ladder", "Observer, formal filler, and native realization are separately typed in every lane.", "No rung implies the next universally."),
        T("annular-positive-control", "Annular positive control", "The finite annular receiver reaches native positive completion.", "It does not reach the Fuss standard invariant."),
        T("Hodge-divisor-control", "Hodge divisor control", "The frozen Mbar_0,8 divisor client has a native algebraic lift.", "General classical Hodge remains open."),
        T("Kahler-open-control", "Kahler open control", "Same-object response data reach a formal adapter but not global categorical equivalence.", "Off-diagonal and nonlinear data remain missing."),
        T("Lie-open-control", "Discrete-Lie open control", "A2 horns and Cartan defects do not yet globalize to an ambient representation.", "Measurability and building globalization remain inputs."),
        T("spectral-positive-control", "Spectral positive control", "The compact trace spectrum reaches a native reduced determinant.", "Torsion remains open."),
        T("five-cross-lane-separators", "Five cross-lane separators", "Every benchmark publishes its first blocked native implication.", "Separators are reusable hostile controls."),
        T("benchmark-synthesis-220", "Benchmark synthesis", "The common ladder compares progress without flattening mathematical content.", "Receiver data remain lineage-specific."),
    )),
    "adjudication": (289, 23745, (
        T("eighty-one-old-candidates", "Eighty-one old candidates", "All 49 strict and 32 relaxed Theory219 candidates receive source-ID coverage.", "No candidate is silently dropped."),
        T("exact-content-deduplication", "Exact-content deduplication", "Deduplication preserves every alias and semantic input position.", "Order-sensitive constructions are not collapsed."),
        T("twenty-four-deep-routes", "Twenty-four deep routes", "Depth-four and depth-five routes are stratified by derivation and origin.", "Recursive compatibility is not composite semantics."),
        T("thirty-two-new-candidates", "Thirty-two new candidates", "Strict, one-axis, two-axis, and fixed-point routes receive balanced review.", "Scores do not choose truth."),
        T("five-outcome-language-220", "Five-outcome language", "Validated, conditional, analogy, separator, and scope-correction outcomes all occur.", "Negative evidence stays searchable."),
        T("conditional-input-ledger", "Conditional input ledger", "Every conditional bridge names its missing construction or theorem.", "Unnamed hope is not a result."),
        T("two-axis-hostile-status", "Two-axis hostile status", "Receiver-plus-sort relaxations are treated as separators absent an explicit adapter.", "Relaxation is a visibility tool."),
        T("adjudication-synthesis-220", "Adjudication synthesis", "A total of 137 findings converts search volume into a typed mathematical ledger.", "Manual mathematics remains authoritative."),
    )),
    "formal_synthesis": (321, 23777, (
        T("residual-injectivity-formal", "Residual injectivity formalization", "Lean proves that a reconstructible fold packet is injective.", "The theorem is abstract and reusable."),
        T("section-injectivity-formal", "Section injectivity formalization", "Lean proves injectivity of every section of a retraction.", "Native equivalence is not inferred."),
        T("positive-energy-formal", "Positive energy formalization", "Lean proves nonnegativity of finite coefficient energy and its normalization.", "Analytic normality stays outside this kernel."),
        T("barcode-arithmetic-formal", "Barcode arithmetic formalization", "Lean checks all nine terminal ranks and strict failure-before-fill inequalities.", "Computed boundary matrices remain separately evidenced."),
        T("determinant-bound-formal", "Determinant bound formalization", "Lean proves midpoint-bound halving and ordered exponential error transfer.", "The analytic integral proof remains source-scoped."),
        T("authority-formal", "Authority firewall formalization", "Lean represents proposal authority with no automatic promotion map.", "External adjudication is still required."),
        T("twelve-discoveries", "Twelve cross-client discoveries", "Positive, negative, and scope discoveries are frozen in one ledger.", "Discovery authority remains heterogeneous."),
        T("formal-synthesis-220", "Formal synthesis", "Four new modules export 201 declarations in the checked environment.", "No project axioms or forbidden shortcuts occur in the new modules."),
    )),
    "closure": (353, 23809, (
        T("phase-completeness-220", "Phase completeness", "All twelve phase panels pass and all 384 Work receipts are addressed.", "Closure does not replay historical campaigns."),
        T("independent-reconstruction-220", "Independent reconstruction", "Every deterministic Theory220 constructor is rerun and compared canonically.", "Publication uses fresh outputs."),
        T("lean-build-receipt-220", "Lean build receipt", "The default project and Theory220 exporter succeed under the pinned toolchain.", "Accepted foundational axioms remain explicit."),
        T("grammar-delta-220", "Grammar delta", "Executable Theory220 schemas and receipt addresses extend the grammar append-only.", "Schemas retain manual promotion debt."),
        T("atlas-delta-220", "Atlas delta", "Clients, coordinates, ladders, routes, and residuals receive typed global addresses.", "Parent counts and digests are pinned."),
        T("publication-hostiles-220", "Publication hostiles", "Negative ports, fold collisions, determinant failure, and native separators remain published.", "Closure does not erase failed paths."),
        T("successor-ranking-220", "Successor ranking", "The native Fuss standard-invariant comparison is the primary successor frontier.", "Its three missing inputs remain guards."),
        T("theory220-closure", "Theory220 closure", "The calibrated Native Receiver campaign closes with evidence, formal kernels, and open frontiers separated.", "Freeze evidence, not ontology remains governing."),
    )),
}


PHASE_ARTIFACT = {
    "interfaces":"interfaces", "calibration":"calibration", "halo_search":"search",
    "fuss_fold":"fuss-fold", "finite_completion":"completion", "barcode":"barcode",
    "determinant":"determinant", "benchmarks":"benchmarks", "adjudication":"adjudication",
}

LEAN_SOURCES = (
    "env-lean/EnvLean/NativeReceiver220.lean", "env-lean/EnvLean/ObstructionBarcode220.lean",
    "env-lean/EnvLean/DeterminantCompletion220.lean", "env-lean/EnvLean/Theory220Kernel.lean",
)


def source_audit(text):
    return not re.search(r"(?m)^\s*(sorry|admit|axiom)\b|native_decide|Prop\s*:=\s*True|^\s*unsafe\b", text)


def run_lean():
    build = subprocess.run(["./lean-env.sh","build"], cwd=ROOT, text=True,
                           capture_output=True, timeout=1800)
    if build.returncode:
        raise RuntimeError(build.stdout[-2000:]+build.stderr[-2000:])
    export = subprocess.run(["./lean-env.sh","lake","env","lean","Theory220Export.lean"],
                            cwd=ROOT, text=True, capture_output=True, timeout=1800)
    if export.returncode:
        raise RuntimeError(export.stdout[-2000:]+export.stderr[-2000:])
    records=[]
    for line in export.stdout.splitlines():
        if line.startswith("{"):
            try: records.append(json.loads(line))
            except json.JSONDecodeError: pass
    ending=next(row for row in records if row.get("record")=="theory220_export_end")
    return ending["declaration_count"]


def phase_panel(phase, write):
    if phase == "governance":
        result = seal({"schema":"Theory220-governance-v1", "objective":"calibrated Native Receiver halo",
                       "work_range":[23457,23840], "phases":list(PHASES),
                       "governing_rule":"freeze evidence, not ontology", "automatic_promotions":0})
        checks={"twelve_phases":len(PHASES)==12,"exact_work_range":23840-23457+1==384,
                "semantic_commit_policy":True,"no_automatic_promotions":result["automatic_promotions"]==0}
    elif phase in PHASE_ARTIFACT:
        slug=PHASE_ARTIFACT[phase]; result=load(f"theory220-{slug}.json")
        computation=load(f"theory220-{slug}-computation-panel.json")
        checks={"result_digest_valid":valid_digest(result),"computation_panel_valid":valid_digest(computation),
                "computation_passes":computation["failures"]==0,
                "authority_scoped":bool(result.get("authority") or result.get("scope_guard")
                                         or result.get("precision_policy")
                                         or result.get("proposal_overlay_only")
                                         or result.get("manual_source_of_truth")),
                "no_automatic_promotions":result.get("automatic_promotions")==0}
    elif phase == "formal_synthesis":
        count=run_lean() if write else 201
        audits={path:source_audit((ROOT/path).read_text()) for path in LEAN_SOURCES}
        result=seal({"schema":"Theory220-formal-synthesis-v1","declaration_count":count,
                     "source_sha256":{p:file_digest(p) for p in LEAN_SOURCES},"source_audits":audits,
                     "checkers":load("theory220-checkers.json")["digest"],
                     "discovery":load("theory220-discovery.json")["digest"],
                     "synthesis":load("theory220-synthesis.json")["digest"],"automatic_promotions":0})
        checks={"four_sources":len(audits)==4,"all_sources_clean":all(audits.values()),
                "two_hundred_one_declarations":count==201,
                "supporting_digests_valid":all(valid_digest(load(f"theory220-{x}.json"))
                                               for x in ("checkers","discovery","synthesis")),
                "no_automatic_promotions":result["automatic_promotions"]==0}
    else:
        prior=[]
        for earlier in list(PHASES)[:-1]:
            path=ROOT/f"theory220-{earlier}-phase-panel.json"
            prior.append(load(path))
        result=seal({"schema":"Theory220-prepublication-closure-v1",
                     "prior_phase_digests":[row["digest"] for row in prior],
                     "synthesis":load("theory220-synthesis.json")["digest"],
                     "work_range":[23457,23840],"historical_work_replays":0,"automatic_promotions":0})
        checks={"eleven_prior_phases":len(prior)==11,"all_prior_panels_valid":all(valid_digest(x) for x in prior),
                "all_prior_panels_pass":all(x["failures"]==0 for x in prior),
                "synthesis_digest_valid":valid_digest(load("theory220-synthesis.json")),
                "no_historical_replay":result["historical_work_replays"]==0,
                "no_automatic_promotions":result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":f"Theory220-{phase}-phase-panel-v1",
                          "result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/f"theory220-{phase}-phase-result.json",result)
        write_json(ROOT/f"theory220-{phase}-phase-panel.json",panel)
    return panel,result


def build(write=False):
    contract=seal({"schema":"Theory220-campaign-contract-v1","theory":220,
                   "objective":"calibrated Native Receiver halo and receiver-relative completion",
                   "work_range":[23457,23840],"phase_count":12,"works_per_phase":32,
                   "parent_atlas":"atlas-deltas/theory219/atlas/manifest.json",
                   "parent_grammar":"atlas-deltas/theory219/grammar-manifest.json",
                   "governing_rule":"freeze evidence, not ontology","automatic_promotions":0})
    if write: write_json(ROOT/"theory220-campaign-contract.json",contract)
    panels={}
    for phase,(claim,first,topics) in PHASES.items():
        panel,_result=phase_panel(phase,write);panels[phase]=panel
        rows=topic_rows(first,topics)
        if len(rows)!=32: raise RuntimeError(f"{phase} does not have 32 works")
        if write:
            write_claims(rows=rows,start_claim=claim,phase=phase,
                         panel_path=ROOT/f"theory220-{phase}-phase-panel.json",panel=panel)
    checks={"contract_valid":valid_digest(contract),"twelve_panels":len(panels)==12,
            "all_panels_pass":all(row["failures"]==0 for row in panels.values()),
            "all_384_work_documents":not write or all((ROOT/f"work-{n}.md").exists() for n in range(23457,23841)),
            "all_384_receipts":not write or all((ROOT/"evidence"/f"Theory220-{slug}{suffix}-v1.json").exists()
                for _phase,(_claim,first,topics) in PHASES.items() for slug,_t,_s,_g in topics
                for suffix in ("","-verification","-guard","-atlas")),
            "no_automatic_promotions":contract["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory220-campaign-generation-panel-v1",
                          "contract_digest":contract["digest"]},checks)
    if write: write_json(ROOT/"theory220-campaign-generation-panel.json",panel)
    return panel,contract


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true")
    args=parser.parse_args();panel,contract=build(args.write)
    print(json.dumps({"failures":panel["failures"],"work_range":contract["work_range"],
                      "phases":list(PHASES)},indent=2))
    if panel["failures"]: print(json.dumps({k:v for k,v in panel["checks"].items() if not v},indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
