"""Read-only deterministic Theory274 trajectory and conditioned-halo exporter.

Emit records for apply_patch publication; check published records without
running native experiments, source retrieval, proof replay, training or Lean.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "edbb7273ac0c3ef3e5a08277ed281c5ee6b76edc"


def read(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def pin(path):
    return {"path": path, "sha256": sha(path)}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=True).encode()).hexdigest()


# Every tuple is action, typed output, guards, and named residuals.
FAMILIES = [
 {"id":"eight-endpoint-chow","source":"FixedComplexRationalSNCModelWithSplitMinusChowSummands",
  "target":"EightIndependentTransportedMinusChowClasses","terminal":"validated",
  "origin":"manual quartic-coordinate and actual-resolution inspection",
  "steps":[
   ("define-block-exchange","FamilyPreservingDeckCommutingAutomorphism",["alpha^4=-1","A->-B and B->A","base fixed"],["lift through specified resolution"]),
   ("verify-weighted-ideals-and-ordered-fan","ActualLiftedBlockExchange",["U->iU and V->-iV","z/w exchange preserves every repair ray","same model"],["transport actual nonzero endpoint class"]),
   ("transport-nonzero-class-to-eight-summands","EightNonzeroEndpointClasses",["Q coefficients","inherited same-cycle nonzero class","deck anticharacter retained"],["linear independence"]),
   ("apply-component-retractions","InjectiveQ8IntoGlobalMinusChow",["actual split inclusions","do not assume g beta=beta"],["scalar evaluation","original opposite-block coefficients","smooth-fibre/period passage","motivic cocycle"])],
  "proofs":["theory274-hodge.md","theory274-hodge-independent-review.md","theory274-hodge-independent-review.json"],
  "checks":["apoly/theory274_math.py","apoly/test_theory274_math.py","theory274-math-checks.json"],
  "hostile":"Ambient invariance does not establish g_*beta=beta; support counts and32 written terms do not prove independence.",
  "reopen":"Evaluate a native scalar anti-character pairing or construct the same-cycle smooth/motivic transport."},
 {"id":"solid-finite-cell-and-product","source":"FixedNativeELocalTInvertibleCategoryAndActualCounit",
  "target":"FiniteCellFactorizationCriterionAndNoncellularInfiniteProduct","terminal":"separator",
  "origin":"manual compact adjunction, noetherian common-pole lifting and canonical native product map",
  "steps":[
   ("lift-Q-null-compact-source-map","FiniteRCellularFactorization",["source compact in N","actual native maps","Ind-perfect presentation"],["ordinary section presentation"]),
   ("clear-uniform-poles-and-lift-row-relations","FilteredFiniteFreeSectionCategory",["A=Z[[t]] noetherian","one common denominator across J","w=zT and TD=0"],["native counit cofibers"]),
   ("take-filtered-native-cofibers","InvisibleProbeAsFilteredCompactCofibers",["actual evaluation arrows","compact stages in N","ordinary flatness not solid flatness"],["infinite native product test"]),
   ("test-canonical-product-map-rank","NonzeroInvisibleMapIntoProductQuotient",["G_J compact in N","infinite independent coordinate vectors","X_J is actual native product, not F(C^J)"],["finite-prefix false certificate"]),
   ("separate-finite-cells-from-split-limit","ProductRCellularIffIndexFinite",["Q does not preserve this limit","E exchange not reopened","finite deletion only"],["specified geometric defect factorization","perfectoid realization","effective descent"])],
  "proofs":["theory274-solid.md","theory274-solid.json"],
  "checks":["apoly/theory274_solid.py","apoly/test_theory274_solid.py"],
  "hostile":"Finite free stages and split inverse-tower maps do not imply a cellular limit; Gamma-zero is not native zero.",
  "reopen":"Supply the actual compact presentation/factorization for a specified geometric defect; retain source compactness and uniform poles."},
 {"id":"continuous-spectral-mellin","source":"PositiveExponentialConvolutionLawWithRatesAboveZero",
  "target":"NativeReducedL2ComplexWithCollisionMultiplicityAndHeatMellinResponse","terminal":"validated",
  "origin":"manual continuous spectral receiver extending an old finite-atomic research question",
  "steps":[
   ("construct-positive-law-before-formula","ProbabilityMeasureOnOpenUnitInterval",["positive rates","positivity by convolution not coefficient signs"],["actual operator and trace"]),
   ("form-multiplication-Hilbert-complex","DenseNonclosedRangeReducedL2AcyclicComplex",["degrees1/0","finite Hilbert von Neumann module","not algebraically acyclic","finite absolute log moment"],["heat and contour comparison"]),
   ("derive-heat-Mellin-and-invert","EntireHeatFunctionWithGuardedGammaRatioContour",["0<Re(s)<min rates","upward contour","ordinary integral only |arg t|<pi/2"],["collision response"]),
   ("retain-repeated-pole-log-multiplicity","DeterminantClassCollisionAndLogHeatAsymptotic",["rates uniformly away from zero","same coupled law","fixed a,r remainder O(exp(-t)t^-r)"],["finite observer blindness"]),
   ("construct-Legendre-moment-hostile","EqualFiniteMomentsDifferentPositiveMeasures",["strict positive density","all specified finite moments agree"],["group/subfactor realization","arbitrary Fox-H packet","native other-receiver adapter"])],
  "proofs":["theory274-mellin.md","theory274-mellin-review.md","theory274-mellin-review.json","theory274-mellin-corrigendum-approval.md","theory274-mellin-corrigendum-approval.json"],
  "checks":["apoly/theory274_math.py","apoly/test_theory274_math.py","theory274-math-checks.json"],
  "hostile":"Reduced Betti zero neither closes the range nor kills unreduced algebraic H0; finite moments and leading exponent lose collision data.",
  "reopen":"Supply a specified group/subfactor trace or another actual contour receiver, with all branch/measure maps."},
 {"id":"labeled-skyscraper-action","source":"RationalSkyscraperOnFixedLabeledProjectivePlaneWithActualCoordinateMaps",
  "target":"RecoveredProjectivePointModuloCommonVertexBasisChange","terminal":"validated",
  "origin":"fresh blind orthogonal query and read-only source deduction, plus separately authored Q probe; one common mathematical family",
  "steps":[
   ("retain-actual-coordinate-multiplications","ThreeLabeledArrowsBetweenOneDimensionalFibres",["same field and P2 labels","rational point","nonzero arrow triple"],["basis-independent recovery"]),
   ("quotient-common-basis-action","ProjectiveArrowClassDeterminesPoint",["one common scalar across arrows","not independent arrow rescaling"],["lossy observer controls"]),
   ("check-Q-examples-and-F3-omissions","ScopedExactArithmeticAndOmittedArrowSeparators",["Q seven supplied cases","F3 thirteen rational points","not independent training samples"],["arbitrary derived reconstruction","nonrational residue fields","solid/Chow/Kahler/Lie transport"])],
  "proofs":["theory274-corpus.md","theory274-corpus.json","theory274-search-probe.md"],
  "checks":["apoly/theory274_search_probe.py","theory274-search-probe-inputs.json","theory274-search-probe.json"],
  "hostile":"Equal cohomology values, omitted x2 arrow or nonzero-pattern data can collide; zero triple is not a point.",
  "reopen":"Supply enhanced action/differentials for general objects or residue-field data for nonrational points."},
 {"id":"corrected-matched-search","source":"FrozenSameQuestionTwoChannelV3RequestsAndParentAtlas",
  "target":"MatchedNoNewIngredientReceiptWithGuardAndCoordinateDiagnostics","terminal":"useful-partial",
  "origin":"prospectively frozen source-authored questions and matched symbolic retrieval comparison",
  "steps":[
   ("freeze-matched-questions-and-budgets","SameQueryOverlayPairDesign",["same atlas/channels/receiver/adapters","no adaptive receiver drift","hard authority/quantifier"],["actual two-input execution"]),
   ("execute-with-attributed-proposal-overlays","RawTwoInputAndAdapterProposalReceipts",["research comparison is not native map","all rejections retained","beam4 and top2/channel"],["manual usefulness and false-positive audit"]),
   ("separate-positive-content-from-denial","GuardOnlyFalseMatchAndSelfMatchDiagnosis",["no new non-overlay ingredient across six pairs","overlays can displace role-distinct coinputs"],["exact declaration check"]),
   ("retrieve-exact-existing-coordinates","RecoveredTwoExisting5882Coordinates",["580-coordinate and44488-grammar chains pinned","no value-only equivalence","bounded misses not absence"],["role-sensitive ranking","new independent native coinputs","prospective reevaluation"])],
  "proofs":["theory274-search.md","theory274-search-design.md","theory274-search-design.json","theory274-search-freeze.json","theory274-search-portfolio.json"],
  "checks":["apoly/theory274_search.py","apoly/test_theory274_search.py","theory274-search-attempt-001.json","theory274-search-attempt-001.jsonl"],
  "hostile":"Guard-only strict admission and author-supplied5882 self-match cannot discharge native input or prove atlas absence.",
  "reopen":"New frozen role-sensitive/content-polarity ranking, new independent inputs or changed exact declaration schema."},
 {"id":"fresh-adaptive-ac","source":"FreshHistoricalOrbitExcludedRankTwoLiteralACPanel",
  "target":"PaidLiteralCertificatesWithTwoCaseAdaptiveSchedulingLoss","terminal":"useful-partial",
  "origin":"prospectively frozen outcome-conditioned symbolic allocation, no learned model",
  "steps":[
   ("freeze-eight-unseen-source-orbits","ProspectiveWithinLineageACPanel",["exclude signed orbits from265-273","zero native selection calls","literal positive target"],["paid native comparison"]),
   ("allocate-success-stopped-pilots-and-restart","OutcomeConditionedPaidWorkerSchedule",["4096 ceiling","A/B/W=7/10/58","identity512 then swap512 then static signed restart","all boundary/replay costs"],["certificate audit"]),
   ("independently-replay-all-positive-paths","VerifiedInteriorAndLiteralCertificates",["inherited independent implementation","native moves58106 total including audit","no signed state merging"],["compare solved sets and costs"]),
   ("retain-two-case-loss-against-single","Adaptive4of8VersusSingle6of8",["uniform4of8","negative result unchanged","quota stop not infeasible"],["new frozen continuation/restart policy","whole-lineage holdout","learned-policy readiness"])],
  "proofs":["theory274-ac.md","theory274-ac-design.md","theory274-ac-design.json","theory274-ac.json"],
  "checks":["apoly/theory274_ac.py","apoly/test_theory274_ac.py","theory274-ac-attempt-001.json"],
  "hostile":"Savings against all-workers-after-success do not imply gain over single; pilot cutoff can lose a solution at623 calls.",
  "reopen":"Different fresh panel, resource box, deeper identity reserve or continuation policy under a new freeze."},
]


def versions():
    baseline = read("theory274-baseline.json")
    assert baseline["commit"] == BASELINE
    pins = {p["path"]: p["sha256"] for p in baseline["pins"]}
    paths = {"atlas":"atlas-deltas/theory273/atlas/manifest.json",
             "grammar":"atlas-deltas/theory273/grammar-manifest.json",
             "coordinates":"theory273-coordinate-delta.json"}
    result = {key: {"path": path, "sha256": pins[path]} for key, path in paths.items()}
    for item in result.values():
        assert sha(item["path"]) == item["sha256"]
    result.update({"benchmark":pin("benchmark-clients/manifest-v31.json"),
                   "environment":pin("SETUP.md"), "blind":pin("theory274-blind-halo.json"),
                   "protocol":pin("atlas-trajectory-synthesis-protocol.md")})
    return result


def trajectory(spec, version_pins):
    current, prefix, steps = spec["source"], [], []
    for index, (action, target, guards, residuals) in enumerate(spec["steps"]):
        prefix.append(action)
        state = {"interface":target,"guards":guards,"construction_prefix":list(prefix),
                 "residual_ast":{"op":"retained-obligations","items":residuals}}
        steps.append({"node":index,"action":action,"depends_on":[] if index == 0 else [index-1],
                      "source_type":current,"target_type":target,"substitutions":{},
                      "state":state,"state_hash":digest(state),
                      "checker_request":"Pinned receiver-local argument; exact checker only for its stated finite/native scope",
                      "checker_result":"Retained proof/review/computational receipt; no automatic execution of abstract proof"})
        current = target
    features = {"source_type":spec["source"],"target_type":spec["target"],
                "construction_ast":[{k:v for k,v in step.items() if k not in ("checker_request","checker_result")} for step in steps],
                "hostile":spec["hostile"],"reopening":spec["reopen"]}
    return {"schema":"AtlasTrajectory-v1","trajectory_id":"Theory274:"+spec["id"],
            "campaign":"Theory274","frozen_commit":BASELINE,"family":spec["id"],
            "versions":version_pins,"initially_visible_atlas_slice":"pinned Theory273 endpoints, before any Theory274 authoritative export",
            "origin_class":spec["origin"],"canonical_features":features,"canonical_digest":digest(features),
            "construction_records":steps,"dependency_partial_order":[[i-1,i] for i in range(1,len(steps))],
            "provenance":[pin(p) for p in spec["proofs"]],"checker_provenance":[pin(p) for p in spec["checks"]],
            "terminal_class":spec["terminal"],"authority_before":"proposal or inherited source-scoped input",
            "authority_after":"receiver-local argument or bounded exact receipt; main admission remains external",
            "blindness":"fresh campaign blind packet precedes conditioning; final curated export sees outcomes",
            "retrieval_discovered":False,"model":None,"decoding_budget":0,"manual_decision_required":True,
            "training_admission":"not automatic","automatic_promotions":0}


def policy():
    rows = [trajectory(s, versions()) for s in FAMILIES]
    raw = sorted({p for s in FAMILIES for p in s["proofs"]+s["checks"]})
    ac = read("theory274-ac.json")
    search = read("theory274-search-attempt-001.json")
    assert ac["status"] == search["status"] == "completed"
    assert ac["freeze_sha256"] == sha("theory274-ac-design.json")
    assert search["freeze_sha256"] == sha("theory274-search-freeze.json")
    approval = read("theory274-mellin-corrigendum-approval.json")
    assert approval["corrected_source_sha256"] == sha("theory274-mellin.md")
    return {"schema":"Theory274Policy-v1","baseline_commit":BASELINE,"parent_policy":pin("theory273-policy.json"),
            "source":pin("theory274-policy.md"),"exporter":pin("apoly/theory274_auxiliary.py"),
            "trajectories":rows,"families":6,"canonical_records":6,"action_steps":sum(len(s["steps"]) for s in FAMILIES),
            "raw_companion_artifacts":len(raw),"raw_companion_pins":[pin(p) for p in raw],
            "effective_independent_sample_size":None,
            "sample_size_interpretation":"six curated mathematical families, not six independent samples; Q/F3 skyscraper probes grouped; ESS not estimated",
            "canonicalization":{"serialization":"sorted compact JSON","local_addresses":"sequential step indices",
             "companion_quotient_sizes":{s["id"]:len(s["proofs"]+s["checks"]) for s in FAMILIES},
             "commuting_orders":"not quotiented without coherence certificate","automatic_mathematical_canonicalizer_claimed":False},
            "symbolic_comparisons":{"AC":ac["totals"],"AC_evidence":pin("theory274-ac.json"),
             "search":pin("theory274-search-attempt-001.json"),"search_paired_questions":6,
             "search_new_nonoverlay_ingredients":0,"learned_policy_compared":False},
            "review_boundaries":{"Mellin_corrected_source_approval":pin("theory274-mellin-corrigendum-approval.json"),
             "solid":"Current corrected MD is the mathematical argument; original JSON is retained companion provenance, not proof of its own current source digest. Main/erratum owns any stale receipt reconciliation.",
             "formal":"No later formal receipt or final synthesis required or inferred."},
            "learning_readiness":{"gate":"closed","training_enabled":False,"RL_or_return_conditioned_enabled":False,
             "weights_written":False,"new_model_evaluation":False,"temporal_holdout":False,"whole_lineage_holdout":False,
             "masked_route_evaluation":"not run","hostile_abstention_metric":"not run; no learned policy",
             "equal_checker_learned_gain":"not evaluated; symbolic comparisons only","calibration":"not run",
             "leakage_audit":"AC source-orbit exclusion is within-lineage; search authored from parent sources; final curation sees outcomes",
             "features_exclude":["campaign/work identifiers","source filenames","authority labels","terminal verdicts"],
             "proposal_time_masking":"Future states and reviews must be masked before any supervised episode; this is not a ready-to-train matrix.",
             "useful_partial_constructions":["eight local Chow classes without global period map","native finite-cell criterion with infinite-product separator","actual spectral Hilbert complex without group realization","labeled rational skyscraper recovery only","paid AC paths despite scheduling loss"]},
            "lane_minimum":"six grouped canonical campaign trajectories plus bounded symbolic comparisons",
            "shared_canonical_index_mutated":False,"automatic_promotions":0}


def conditioned():
    old = read("theory273-conditioned-halo.json")
    blind = read("theory274-blind-halo.json")
    by_id = {c["client_id"]:c for c in blind["clients"]}
    data = {
      "classical-hodge":("scoped lower bound strengthened", "Actual lifted block exchange strengthens split endpoint minus-Chow dimension lower bound from4 to8; transported classes not identified with old opposite-block coefficients.", "Scalar pairing, local classes, same-cycle motivic/smooth-fibre transport and all three standing outputs remain.", ["theory274-hodge.md","theory274-hodge-independent-review.json"]),
      "condensed-perfectoid":("new finite-cell criterion and native product separator", "Compact-source Q-null maps factor through finite R-cells; bounded-pole finite relations and actual cofiber presentation; native product of R is cellular iff index finite.", "Specified geometric factorization, perfectoid realization, effective descent and ComparisonNerve remain; inherited fixed-E outer exchange remains proved.", ["theory274-solid.md","theory274-solid.json"]),
      "categorical-kahler":("unchanged", "No new native same-carrier nonlinear response or geometric arrow; projective point recovery is not that receiver.", "All four hard native-output obligations unchanged.", []),
      "discrete-lie":("unchanged", "Continuous Hilbert spectral example and literal AC paths supply no group/building/lattice realization or equivariant boundary map.", "All four hard native-output obligations unchanged.", [])}
    clients = deepcopy(old["clients"])
    for client in clients:
        key = client["client_id"]
        b = by_id[key]
        assert client["unchanged_spec_digest"] == b["spec_digest"]
        assert sha(b["spec_path"]) == b["spec_file_sha256"]
        compact = lambda rows: sorted(({k:o[k] for k in ("id","expected_type","discharge_test","status")} for o in rows), key=lambda o:o["id"])
        assert compact(client["obligations"]) == compact(b["obligations"])
        change, delta, residual, proofs = data[key]
        client.update({"delta":delta,"route_change_class":change,"blind_result":b["blind_result"],
          "residual_before":b["residual_after"],"residual_after":residual,"frontier_evidence":[pin(p) for p in proofs],
          "standing_obligation_ASTs_unchanged":True,"conditioned_deep_attack":bool(proofs),
          "spec_file":pin(b["spec_path"]),"authority":"advisory conditioned receipt; main admission external"})
    assert sum(len(c["obligations"]) for c in clients) == 15
    return {"schema":"Theory274ConditionedHalo-v1","baseline_commit":BASELINE,"source":pin("theory274-conditioned-halo.md"),
      "parent_conditioned_receipt":pin("theory273-conditioned-halo.json"),"blind_packet":pin("theory274-blind-halo.json"),
      "clients":clients,"registry_pin":pin("benchmark-clients/manifest-v31.json"),
      "all_fifteen_hard_gates_remain_open":True,"hard_obligations_discharged":0,"inherited_scoped_exchange_discharge":True,
      "orthogonal_corpus":pin("theory274-corpus.json"),"corpus_native_standing_adapter_supplied":False,
      "no_change_clients":["categorical-kahler","discrete-lie"],"automatic_promotions":0}


def cards(halo):
    return sorted([{"client_id":c["client_id"],**deepcopy(o)} for c in halo["clients"] for o in c["obligations"]],key=lambda c:(c["client_id"],c["id"]))


def manifest():
    parent, target = read("theory273-conditioned-halo.json"), read("theory274-conditioned-halo.json")
    before, after = cards(parent), cards(target)
    assert before == after and len(after) == 15 and all(c["status"] == "open" for c in after)
    reconstructed = deepcopy(parent)
    for c in reconstructed["clients"]:
        c["obligations"] = [{k:v for k,v in x.items() if k != "client_id"} for x in after if x["client_id"] == c["client_id"]]
    assert cards(reconstructed) == before
    return {"schema":"Theory274HaloManifest-v1","baseline_commit":BASELINE,
       "parent_manifest":pin("halo-deltas/theory273/manifest.json"),
       "parent_conditioned_receipt":pin("theory273-conditioned-halo.json"),"conditioned_receipt":pin("theory274-conditioned-halo.json"),
       "packets":[pin(p) for p in ("theory274-blind-halo.json","theory274-conditioned-halo.json","theory274-corpus.json","theory274-policy.json")],
       "parent_client_count":4,"target_client_count":4,"parent_obligation_count":15,"target_obligation_count":15,
       "delta_obligation_count":0,"original_hard_obligation_ids":15,"conditioned_obligation_cards":after,
       "parent_obligation_digest":digest(before),"target_obligation_digest":digest(after),"obligation_roundtrip_validated":True,
       "all_cards_open":True,"scoped_advanced_clients":["classical-hodge","condensed-perfectoid"],
       "no_change_clients":["categorical-kahler","discrete-lie"],"global_hard_obligations_discharged":0,
       "inherited_scoped_exchange_discharge":True,"automatic_promotions":0,
       "authority":"append-only advisory halo receipt; no inferred global closure"}


def self_check(records):
    p = records["theory274-policy.json"]
    assert p["families"] == 6 and len({x["canonical_digest"] for x in p["trajectories"]}) == 6
    for row in p["trajectories"]:
        assert row["canonical_digest"] == digest(row["canonical_features"])
        for step in row["construction_records"]:
            assert step["state_hash"] == digest(step["state"])
            assert all(i < step["node"] for i in step["depends_on"])
    assert not p["learning_readiness"]["training_enabled"]
    checked = set()
    def visit(value):
        if isinstance(value, dict):
            if isinstance(value.get("path"),str) and "sha256" in value:
                assert sha(value["path"]) == value["sha256"], value["path"]
                checked.add(value["path"])
            for child in value.values(): visit(child)
        elif isinstance(value,list):
            for child in value: visit(child)
    visit(records)
    assert len(cards(records["theory274-conditioned-halo.json"])) == 15
    return {"families":6,"actions":p["action_steps"],"hard_obligations":15,
            "unique_file_pins_verified":len(checked),"native_moves_executed":0,
            "formal_receipt_required":False,"training_enabled":False,"automatic_promotions":0}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit-base",action="store_true")
    parser.add_argument("--emit-manifest",action="store_true")
    parser.add_argument("--check",action="store_true")
    args = parser.parse_args()
    records = {"theory274-policy.json":policy(),"theory274-conditioned-halo.json":conditioned()}
    result = self_check(records)
    if args.emit_base:
        print(json.dumps(records,sort_keys=True))
    elif args.emit_manifest:
        print(json.dumps({"halo-deltas/theory274/manifest.json":manifest()},sort_keys=True))
    else:
        records["halo-deltas/theory274/manifest.json"] = manifest()
        result = self_check(records)
        for path, value in records.items():
            assert read(path) == value, "changed auxiliary receipt: " + path
        print(json.dumps(result,sort_keys=True))
