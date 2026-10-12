"""Seal the blind advisory only; the root integrator alone may adjudicate."""
from datetime import datetime, timezone
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT))
from run_sentinel import BASELINE, pin, save

DETAILS = {
    "LIE-EQUIVARIANT-CHAIN-MAP": dict(
        watched_producer="An actual lattice-action chain comparison preserving incidence, stabilizers, augmentation and integral local system; P40338 is only a conditional upstream declaration on supplied CongruenceResidualChainComplex and DeckTranslationAction.",
        baseline_operand_ids=["t387-integral-test-25", "t387-integral-test-28", "t387-integral-test-37", "t387-integral-test-51"],
        hypothesis="The local Q2 frame cocycle or integral Heisenberg correction could participate in such a comparison if an actual receiver map and all action squares are supplied.",
        falsifier="A nonzero triangle attaching period, nonzero chain-section defect, erased stabilizer action, or integral averaging denominator prevents the proposed identification."),
    "LIE-MEASURABLE-BOUNDARY-MAP": dict(
        watched_producer="A specified measurable boundary carrier with an almost-everywhere equivariant map and compatible measure class.",
        baseline_operand_ids=["t387-integral-test-25"],
        hypothesis="A full orbit-compatible extension of the finite Q2 object may supply boundary data only with a separate measurability and equivariance argument.",
        falsifier="An undefined positive-measure boundary set or failure of equivariance almost everywhere; a finite star has no such certificate."),
    "LIE-APARTMENT-GLOBALIZATION": dict(
        watched_producer="P40354 requires CongruenceResidualChainMap, RankTwoResidue and ApartmentOverlapData; exact current grammar scans find no output declaration for the last two.",
        baseline_operand_ids=["t387-integral-test-25"],
        hypothesis="The actual two-chamber extension is a local input for an orbit/gluing construction if every overlap and opposition square is checked.",
        falsifier="A single inconsistent panel/opposition gluing, or finite-star contraction presented as a whole-building map; changed frame matrices must use the corrected g=I+2E13."),
    "LIE-COVOLUME-ARITHMETICITY": dict(
        watched_producer="An ambient algebraic-group realization with the named lattice, local field, finite covolume and theorem hypotheses, after actual globalization.",
        baseline_operand_ids=["t387-integral-test-25"],
        hypothesis="Local lattice-index computations might constrain a later global construction; no arithmeticity implication is present.",
        falsifier="Dropping a field/lattice/covolume hypothesis or inferring rigidity from finite adjacency or bounded Cartan defect alone."),
    "COND-FINITE-FREE-COMPARISON": dict(
        watched_producer="P39364 needs KPiTorPacket and CondensedAnalyticRingReceiver; P40355 needs KPiTorPacket, SolidFiniteFreeTheorem and CompletedSolidReceiver. Three KPiTorPacket declarations exist; exact scans find none for the three receiver/theorem sorts.",
        baseline_operand_ids=["t386-CM-solid-Witt-layer-comparison", "t387-analytic-26-full-galois-transition-compatibility-toward-analytic-completion"],
        hypothesis="Finite Witt transition squares may support a finite-free comparison for a named analytic receiver after its natural square and exact source hypotheses are supplied.",
        falsifier="A finite polynomial model treated as the entire solid module, wrong residue ideal (3) in place of M_n, or an unverified natural comparison square."),
    "COND-SOLID-BASE-CHANGE": dict(
        watched_producer="A specified solid coefficient-change functor and topology-preserving comparison on the actual receiver, compatible with the retained transition and Galois data.",
        baseline_operand_ids=["t386-CM-solid-Witt-layer-comparison", "t387-analytic-26-full-galois-transition-compatibility-toward-analytic-completion"],
        hypothesis="The actual finite-n solid comparison and full two-coset Galois action can be transported only through a declared compatible analytic completion.",
        falsifier="Failure of compact-family factorization, loss of a nonzero Q_top layer or cohomological degree, or replacing a full Galois lift by a fictitious finite-order lift."),
    "COND-TENSOR-LIMIT-EXCHANGE": dict(
        watched_producer="P44469 needs FixedBESolidReceiver, CompactDualPresentation and IndependentDerivedAB6; all three have zero exact output-declaration matches. A changed analytic tensor/limit receiver needs its own equivalence proof.",
        baseline_operand_ids=["t381-projective-Nygaard-iteration-solid-perfect-exchange", "t386-CM-solid-Witt-layer-comparison", "t387-analytic-27-solid-witt-pro-system-completed-tensor-defect"],
        hypothesis="A finite-perfect/dualizable coefficient may permit exchange after fixed crystalline specialization; the chosen F_pro completion is a separate construction and does not identify an unspecified analytic tensor.",
        falsifier="The retained nonzero H0=W(k)^2 and H1=Bhat against zero comparison target, or W[1/p] outside the finite-perfect guard, refutes an unrestricted exchange claim."),
    "COND-PERFECTOID-REALIZATION": dict(
        watched_producer="An actual perfectoid tower, descent datum, effective gluing and complete limit coherences on the original requested carrier.",
        baseline_operand_ids=["t381-projective-Nygaard-iteration-solid-perfect-exchange", "t387-analytic-26-full-galois-transition-compatibility-toward-analytic-completion", "t387-analytic-27-solid-witt-pro-system-completed-tensor-defect"],
        hypothesis="Transition-compatible finite comparison data can enter a perfectoid descent attempt only after its target and analytic completion are fixed.",
        falsifier="Compatible finite local sections without effective descent, nonuniform completeness, or substituted crystalline-specialized/changed carrier."),
}

clients = []
grammar = json.loads((OUT / "exact-grammar-output-searches-v1.json").read_text())
by_obligation = {q["obligation_id"]: q for q in grammar["grammars"][1]["searches"]}
for client in ["discrete-lie", "condensed-perfectoid"]:
    path = "benchmark-clients/" + client + "-v31.json"
    spec = json.loads((ROOT / path).read_text())
    residuals = {x["obligation_id"]: x["ast"] for x in spec["normalized_residuals"]}
    obligations = []
    for o in spec["hard_obligations"]:
        oid = o["id"]
        obligations.append(dict(
            obligation_id=oid, expected_type=o["expected_type"], discharge_test=o["discharge_test"],
            residual_before=residuals[oid], residual_after=residuals[oid],
            residual_change="unchanged-open; no campaign frontier has been exposed",
            exact_grammar_declaration_matches=by_obligation[oid]["matched_before_cap"],
            declaration_ids=[m["declaration"]["id"] for m in by_obligation[oid]["matches"]],
            native_reachability="not executed in this cheap sentinel; metadata is not a native path certificate",
            reopening_condition="Supply the watched producer with all retained guards and receiver-local discharge evidence.",
            **DETAILS[oid]))
    clients.append(dict(client_id=client, baseline_pin=pin(path), client_spec_digest=spec["digest"],
                        type_guards=spec["type_guards"], hostile_controls=spec["hostile_controls"],
                        obligations=obligations, hard_discharges=0,
                        conclusion="No benchmark gate discharged by the blind bounded retrieval; preexisting scoped results retained."))

packet = dict(
    schema="Theory388BlindIntegralAdvisory-v1", campaign="Theory388", role="fresh paired-client blind sentinel",
    baseline_commit=BASELINE, automatic_promotions=0, authority="advisory; root integration required",
    blind=True, forbidden_campaign_planning_read=False, corpus_or_new_literature_suggestions_read=False,
    baseline_scope="Theory387 current reviewed frontier plus pinned installed/current-written grammar and v31 client specifications",
    pins=json.loads((OUT / "search-trace-v1.json").read_text())["pins"],
    trace_pins=[pin(str((OUT / x).relative_to(ROOT))) for x in
                ["search-trace-v1.json", "exact-followup-trace-v1.json"]],
    bounds=dict(reviewed_library_records=866, broad_queries=8, broad_display_cap=4,
                exact_address_queries=7, exact_address_display_cap=1,
                installed_grammar_rows=45969, current_written_grammar_rows=46590,
                exact_target_queries=16, exact_upstream_queries=10, grammar_match_display_cap=16,
                declaration_dependency_depth=1, native_route_search_depth=0, native_checker_calls=0),
    search_cautions=[
        "Literal-token broad retrieval can rank unrelated records and is not semantic closure. Full eligible ID orders are retained.",
        "Exact-output scans are complete for the pinned finite declaration rows, but they do not decide native reachability or mathematical existence.",
        "Historical semantic_executable flags and declared executor paths do not certify current native binding.",
        "Current configuration reports 427 native rules and 439 interfaces; this sentinel did not reinitialize their expensive unchanged runtime.",
        "The comparison of installed and current-written grammars has identical matches for all eight target sorts; it is not a claim that all recent mathematics is unchanged."],
    clients=clients,
    cross_client_observation="Integral equivariance and solid coefficient transport both need actual functor-compatible receiver maps. Their types differ; no shared adapter is admitted by vocabulary overlap.",
    strongest_bounded_followups=[
        "Discrete-Lie: extend the corrected local Q2 frame cocycle to a declared full parabolic orbit with panel and opposition coherence, retaining integral stabilizers.",
        "Condensed-perfectoid: specify the analytic A_inf completion functor and compare it to F_pro while retaining the two nonzero defect degrees; investigate finite-perfect restrictions before an exchange claim."],
    no_replay="No unchanged large exact arithmetic, Smith matrix, Witt model or formal proof was rerun.",
    non_claims=["No new theorem or benchmark discharge", "No universal no-path result", "No corpus intake", "No authoritative atlas/grammar/current-pointer edits", "No commit"],
    conditioned_status="Await root notification that all blind packets are frozen, then an explicit conditioned assignment.")
save("advisory-packet-v1.json", packet)
files = sorted(p for p in OUT.iterdir() if p.is_file() and p.name != "freeze-manifest-v1.json")
manifest = dict(schema="Theory388BlindIntegralFreeze-v1", baseline_commit=BASELINE,
                frozen_at_utc=datetime.now(timezone.utc).isoformat(), automatic_promotions=0,
                files=[pin(str(p.relative_to(ROOT))) for p in files],
                advisory=pin(str((OUT / "advisory-packet-v1.json").relative_to(ROOT))),
                forbidden_planning_and_corpus_unread=True,
                authority="frozen advisory evidence only")
print(json.dumps(save("freeze-manifest-v1.json", manifest), indent=2))
