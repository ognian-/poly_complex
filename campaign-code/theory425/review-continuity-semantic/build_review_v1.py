"""Freeze a bounded, manually authored semantic review and exact facet addresses."""
import gzip
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / "campaign-code/theory425"
OUT = Path(__file__).resolve().parent


def read(path):
    p = ROOT / path
    return json.load(gzip.open(p, "rt") if p.suffix == ".gz" else p.open())


def pin(path):
    p = ROOT / path
    raw = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def write(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, ensure_ascii=False)+"\n")


def main():
    source = "campaign-code/theory424/review-continuity/successor-pending-binding-handoff-v2.json.gz"
    bindings = read(source)["rows"]
    selected_path = "campaign-code/theory425/root/selected-records-input-v1.json"
    selected = read(selected_path)["records"]
    assert sorted(x["ordinal"] for x in selected) == list(range(1, 90))
    index = {r["ordinal"]: (i, r) for i, r in enumerate(selected)}
    definitions = [
        dict(id="prism-full-metric-and-seams", bindings=[0,3], producers=[6,7,20,36,59],
             tested_implication="The Gaussian branch exclusion, a rational higher operation, or a cable generator identity would by itself construct the original compensated singular prism.",
             rejection="These are different source objects. The exact determinant-one shear control changes the metric; no volume identity alone supplies metric naturality. Neither current producer lists a map on each of the original1215 cells or a seam chain homotopy.",
             required_input="Addressed integral maps F_k on the original T4 three-skeleton, boundary identities dF=Fd, and homotopies P with dP+Pd=F1-F0 on every wrap seam; pull back the complete original metric and force/observer, not just determinant.",
             next_test="Choose one original wrap edge and its incident2/3cells, write both recorder branch images and the signed prism boundary, then verify the full metric pullback at their common seam.", controls=[0]),
        dict(id="Fold-analytic-germ-operation-congruence", bindings=[16,71], producers=[8,11,40,44],
             tested_implication="Certified finite prefixes/jets and a positive real Gamma operator make the original EML/Fold equivalence a congruence under differentiation, division and inverse branches.",
             rejection="At order4, x and x+x^5 have the same jet but their derivatives have different order4 jets. A finite observer cannot be reused as full analytic-germ equality. The new stopping proof does not alter this algebraic obstruction.",
             required_input="Original typed operation DAG, full coefficient-germ comparison or a precision-lowering differentiation rule, explicit unit denominators, and branch-marked inverse producer equivalence.",
             next_test="Apply the actual original DAG interpreter to this pair and require either a lowered-precision result or an explicit refusal; test a nonzero-basepoint unit division and a branch-marked inverse separately.", controls=[1]),
        dict(id="recorder-contravariant-constrained-fibres", bindings=[23], producers=[40,44,63,75],
             tested_implication="An invertible affine ambient chart or retained iid history supplies all14592 original constrained recorder branch maps.",
             rejection="Ambient identity is invertible but the fibre x<=0 and x>=1 is empty. Retaining GEM prefixes proves neither the halfspace pullbacks nor original branch admission.",
             required_input="Exact instruction-labelled affine maps, original halfspace inequalities with variance, and all corner pairings/empty-fibre predicates for the native branch receiver.",
             next_test="For one actual floor seam, freeze both original branch inequalities, pull them back contravariantly, and test an inconsistent corner before attempting all14592 branches.", controls=[7]),
        dict(id="object-poly-full-boundary-versus-Jacobian", bindings=[28], producers=[1,3,38,53,54,83],
             tested_implication="A Jacobian determinant, a Q8 cup retraction, or selected C49 intersection data supplies the original all-integer power map and eighty-boundary comparison.",
             rejection="Identity and an integral shear both have determinant1 but act differently on H1 and the Euclidean metric. New exact C49/Q8 maps retain their own lattices; none supplies the named original eighty-boundary matrix intertwiner.",
             required_input="Integral matrices in the named original poly/object bases satisfying every signed boundary square, then the cup and de Rham comparison with degree/orientation/branch conventions.",
             next_test="On one original nontrivial power/shear map, check the entire retained boundary matrix equation and one cup product; reject a determinant-only certificate.", controls=[0]),
        dict(id="object-full-jet-and-density-transition", bindings=[31,40], producers=[3,14,38,52,53],
             tested_implication="The current period, scalar Gamma, or lattice-torus result supplies the original ruled-surface object-per-dimension transition DAG and density/connection naturality.",
             rejection="The same determinant-one shear changes the full pulled-back metric. A local jet or density formula has no named original chart-to-chart map until all lower derivatives, connection terms, and signed boundary data are supplied.",
             required_input="The literal original object DAG, both overlap chart maps, their density and connection transformation, and the native signed-chain map; full weight5 lower terms cannot be discarded.",
             next_test="Select one existing overlap in the original ruled-surface object, substitute its full chart map in both bracket expressions, and compare all derivative and signed-boundary terms.", controls=[0,1]),
        dict(id="Fold-history-Heisenberg-Magnus", bindings=[1,53], producers=[2,16,40,44,46,63,73],
             tested_implication="The new primitive C49 pairing or a successful retained GEM history makes Heisenberg normal form a faithful original recorder history code.",
             rejection="The formal positive words xyyx and yxxy agree through Magnus degree2 and differ in degree3. The exact control preserves the finer distinction. It does not establish that those two words are admitted with a common original head/guard/full-tail state.",
             required_input="Two actual original instruction codes and admitted initialized full-tail states with a common head/guard, a source-to-word map, update composition, and compatible ordered-series prefixes.",
             next_test="Instantiate those exact two instruction histories in the original recorder; either exhibit both admissions and their degree3 observer difference, or record the precise failed source-state guard.", controls=[4]),
        dict(id="Work2-Nielsen-full-metric-connection", bindings=[60], producers=[1,3,38,54,83,89],
             tested_implication="An integral group-word change or primitive symplectic pair already gives a full Work2-to-Gamma metric/connection intertwiner.",
             rejection="The integral shear has determinant1 and is invertible, yet S^T S is not I. Even before analytic domain questions, the unchanged tensor fails the proposed isometry. A central period or H1 pairing does not fix the tensor/connection.",
             required_input="Actual forward/inverse Nielsen maps on original marked loops, pulled-back full tensor and connection, integral gauge periods, and the initialized observer/clock comparison.",
             next_test="Carry the actual original Work2 basis through the named Nielsen map and compute the tensor and connection pullbacks, retaining the observed history words separately.", controls=[0,4]),
        dict(id="Fermat-same-event-law-versus-volume", bindings=[2193,2195], producers=[13,14,41,49,56,72],
             tested_implication="A Gamma selection operator or positive M81 port preserves the original Fermat common-event law and tangent/metric information.",
             rejection="On a simple exact positive-density control, one event has uniform mass1/2 and normalized tilted mass5/12. This is not an original Fermat computation; it proves why the missing same-event density normalization cannot be erased. The new operator is valid on its own selected-law receiver.",
             required_input="Original Fermat cube map, actual full Jacobian density, common selected event, normalized conditional kernel, and higher-rank tangent/metric readout into the original poly receiver.",
             next_test="Use a named original Fermat event and compare uniform pushforward with its actual Jacobian-tilted probability and conditional state using the same normalizer.", controls=[5]),
        dict(id="Work2-full84-fan-versus-single-chamber", bindings=[2257,2272], producers=[1,54,55],
             tested_implication="The newly proved202-release chamber and80 competing-sector lower bounds settle the arbitrary84-phase family or all earlier mixed/unbalanced cones.",
             rejection="The independent80 bounds certify all competing sectors only on the specified one-parameter interval and fixed weights. Sector completeness on that slice is distinct from varying the80 nonzero star coordinates or the full84-dimensional input. The next3/18 event is also a separate boundary.",
             required_input="For each changed original phase input, its full85-equation primal, global integer-sector lower bound, and retained secondary witness; higher-dimensional fan inequalities must be proved on their actual domains.",
             next_test="Besides the next3/18 event, choose one transverse rational mixed-star perturbation from an earlier pending cone and produce a full primal-dual certificate or exact violated cut.", controls=[]),
        dict(id="poly-Postnikov-versus-finite-signed-strand", bindings=[2280], producers=[5,39,83,89],
             tested_implication="A filler in the signed22 finite strand or six C49 homology coordinates supplies the original infinite-Laurent Moore-loop/Postnikov comparison.",
             rejection="The new section is defined on a specified1206-coordinate integral d3 kernel and checked against its768-coordinate d4 domain. The required universal cellular complex is over Z[Z4], retains deck modules and an Ext4 representative, and has not been identified with that finite strand. Equality of homology classes does not supply a cellular homotopy.",
             required_input="Original universal cellular differential over Z[Z4], named chain maps to a full Koszul/bar resolution, deck-equivariance, and an explicit Ext4 cocycle plus its comparison homotopies.",
             next_test="Transport the original all81 cube-boundary combination through an actual Laurent-chain map and evaluate its Ext4 representative; keep its zero downstairs periods separate from nullhomotopy.", controls=[]),
        dict(id="Haar-actual-geometric-period-detail", bindings=[2412], producers=[35,52,65,70,84,85,87],
             tested_implication="Nonzero Haar detail or a multiplier commutator proves improved total-period quadrature, full Gauss-Manin transport, or integral chain compatibility.",
             rejection="The actual octic k0 period is constant despite changing integrands; this is already an actual geometric counter-control. The independent two-child controls show an arbitrary chain boundary need not commute with averaging and the integer sum/difference lattice has index2. The product-model commutation theorem remains valid on its stated carrier.",
             required_input="For full geometric transport: a connection matrix on the actual de Rham local system and an integral marked cycle map. For a speedup: equal-error/equal-cost quadrature comparison on the same actual integral with certified error, including the constant-period control.",
             next_test="Use the actual k1 or k2 period and compare retained-detail continuation with a direct certified method at equal verifier budget; separately test the connection relation on the chosen forms before calling it Gauss-Manin.", controls=[2,3]),
        dict(id="C49-homology-versus-cellular-homotopy", bindings=[], producers=[2,16,46,83,89],
             tested_implication="New six-loop integral coordinates and saturation provide explicit cellular chain homotopies or an algebraic elliptic factor.",
             rejection="The six classes have rank6 and the restricted pairing has rank2; four radical classes are nonzero, not homology relations. Coordinate equality in H1 is weaker data than a specified2-chain with its literal boundary. A unimodular pairing quotient is not a proved Hodge substructure or algebraic factor.",
             required_input="The actual old-loop cellular1-chains, basis representatives, explicit2-chain homotopies between them, and then Hodge/period-compatible inclusion/projection maps for any claimed abelian factor.",
             next_test="Choose one old loop, form its literal1-chain minus the new98-basis representative, and solve its integral cellular boundary equation with a retained2-chain witness; independently certify a nonzero period on a new Prym radical class.", controls=[]),
        dict(id="Theta-analytic-input-versus-effective-equations", bindings=[], producers=[2,3,15,16,21,22,46,60,86],
             tested_implication="An actual analytic theta basis and chosen shift/clock pair already supplies every effective algebraic conductor descent and original marking.",
             rejection="The9 analytic sections and chosen matrices are completed inputs. The remaining issue is an effective comparison to the named algebraic Weierstrass sections, multiplication constants, arbitrary translations and original conductor/compact marking. Do not call the analytic basis missing; do not call its existence the requested polynomial equations.",
             required_input="Exact algebraic section representatives, their multiplication/transition maps, coefficient field and normalization, and original15/6/134/Work2 comparison maps.",
             next_test="Express one chosen analytic basis section in the named algebraic model with a verified divisor and multiplier, then compute one multiplication or conductor restriction coefficient.", controls=[]),
        dict(id="same-W-conductor-coverage", bindings=[], producers=[15,21,24,32,33,80,81,86],
             tested_implication="Adding D(r+v) to D(r),D(v) supplies the omitted conductor or all16 global semiregularity directions.",
             rejection="At r=v=0 all three functions vanish, so this triple still omits the conductor. The actual triple cocycle/Atiyah calculations improve punctured coherence but do not create the missing stalks or global Cech complex.",
             required_input="An actual algebraic cover meeting the conductor and eight double points, its restriction maps, the global Ext/d2 calculation and all16 semiregularity directions for this same nonzero object.",
             next_test="Add one actual chart containing a conductor point, compute its restrictions to the current puncture, and test a triple cocycle involving that new chart before asserting a global Ext result.", controls=[]),
        dict(id="octic-unprojected-class-and-integral-marking", bindings=[], producers=[19,23,24,29,52,76,77,78,79,82,84,85],
             tested_implication="Compatible selected V1 cycles or localized primitive monodromy imply transport of an arbitrary original unprojected cycle or a complete integral Pham marking.",
             rejection="The original Z has selected A outside V1 and unselected primitive square256. The actual obstruction blocks that individual transport. Localizing at2 proves only odd-prime primitivity; it deliberately leaves2-primary Smith data. Theory296 relative existence for compatible V1 classes is not reopened.",
             required_input="A compatible combination of original cycles, its unselected Hodge transport and full marked class; original24/Pham comparison and2-primary integral monodromy, distinguishing T from T^8 and strict/total Chow transforms.",
             next_test="For Z_A+Z_C-Z_D, first compute the actual full first Gauss-Manin/Hodge obstruction outside the selected projection, then seek equations only if that passes.", controls=[6]),
        dict(id="bounded-catalogues-and-donors", bindings=[], producers=[18,23,24,29,32,68,76,78,80,81,82,86,88],
             tested_implication="Completed fixed174/312 witnesses, irreducibility of132 supports, or all232 height<=8 quadratic donor exclusions close moving-support or unrestricted donor questions.",
             rejection="Each completed finite domain is an input. The132 existence/irreducibility question must not be reissued as absent; effective equations/places and moving transport remain. The232 census does not cover higher-degree or outside-height donors, nor produce an original CM19 correspondence.",
             required_input="Exact support equations and place/marking maps with composition; or a genuinely outside-census donor with actual same-surface H1/cycle correspondence and target comparison.",
             next_test="Choose one of the132 existing support classes and construct an effective equation/transport witness; in the CM19 lane select a degree or height outside the completed census before doing new Frobenius tests.", controls=[]),
        dict(id="crystalline-target-versus-AS3-source", bindings=[], producers=[15,22,31,42,43,47,48,51,69],
             tested_implication="High-precision target A5/J7 F,V, or the singular Witt/PD identities, select a map from the actual six-form AS3 source.",
             rejection="The target operators are now completed at the stated precisions, while the AS3 source operators and selected normal coefficient remain absent. A map cannot be tested for semilinear F/V compatibility using only its target. Singular ordinary-Witt formulas also do not identify the smooth crystalline source.",
             required_input="Actual original AS3 six-form F,V at matching precision, one selected normal coefficient with source action, then integral Smith/kernel/saturation, cup/polarization, O-action and original95 comparisons.",
             next_test="Compute one exact AS3 Frobenius column in the retained six-form basis and check its target compatibility; maintain the independent infinite-tower/solid obligations.", controls=[]),
    ]
    bound_pin = pin(source)
    selected_pin = pin(selected_path)
    rows = []
    all_matched = set()
    for d in definitions:
        requested_bindings = d.pop("bindings")
        representatives = [r for r in bindings if r["binding_index"] in requested_bindings]
        facets = {r["facet_id"] for r in representatives}
        matched = [(i,r) for i,r in enumerate(bindings) if r["facet_id"] in facets]
        all_matched.update(i for i,_ in matched)
        d["literal_matches"] = [dict(current_array_index=i, binding_index=r["binding_index"], commitment_id=r["commitment_id"], facet_id=r["facet_id"], original_question=r["original_question"], original_completion_test=r.get("original_completion_test"), exact_binding=dict(manifest=bound_pin,json_pointer=f"/rows/{i}",full_record_preserved=True)) for i,r in matched]
        d["current_producer_records"] = [dict(ordinal=n, record=dict(manifest=selected_pin,json_pointer=f"/records/{index[n][0]}",full_record_preserved=True)) for n in d.pop("producers")]
        d["exact_control_refs"] = [dict(manifest=pin("campaign-code/theory425/review-continuity-semantic/exact-guard-controls-v1.json"),json_pointer=f"/controls/{n}") for n in d.pop("controls")]
        d.update(status="bounded-applicability-screen-with-precise-missing-input", original_predicate_closed=False, new_original_construction=False, mathematical_family_credit=0, source_execution_credit=0, automatic_promotions=0)
        rows.append(d)
    write("receiver-applicability-probes-v1.json", dict(schema="Theory425SemanticApplicabilityProbes-v1", rows=rows, probe_families=len(rows), matched_literal_binding_occurrences=len(all_matched), matched_literal_indices=sorted(all_matched), matched_original_predicates_closed=0, all2272_substantive_attempts_certified=False, authority="Fresh skeptical applicability analysis; root adoption required. Exact small controls are hostile nonimplication examples, not original receiver constructions.", automatic_promotions=0))
    sys.path.insert(0,str(BASE/"opening-engineering"))
    from materialize_tests_v1 import materialize_tests
    old = materialize_tests(read("campaign-code/theory425/root/opening/execution-view-v1.json"))
    inventory = []
    for t in old:
        i,r=index[t["ordinal"]]
        assert not r.get("full_parent_closed",False) and not r.get("full_original_predicate_closed",False)
        inventory.append(dict(ordinal=t["ordinal"], original_test=t["source"], prior_next_exact_test=t["next_exact_test"], current_record=dict(manifest=selected_pin,json_pointer=f"/records/{i}"), current_receiver=r["actual_receiver"], current_families=r.get("family_ids",r.get("semantic_family_ids",[])), current_remaining=r["remaining_operand"], current_next_exact_test=r["next_exact_test"], depth="receiver, declared new-result family, original scope/next-test and residual semantics; no proof replay", independent_per_facet_execution_inferred=False, full_parent_closed=False))
    write("all89-scope-comparison-v1.json", dict(schema="Theory425All89SemanticScopeComparison-v1", records=inventory, count=89, source_selection=selected_pin, original_full_predicates_referenced=True, independent_proof_audit=False, all2272_substantive_attempts_certified=False, automatic_promotions=0))
    print(json.dumps(dict(records=len(inventory),probe_families=len(rows),matched_literal_occurrences=len(all_matched),automatic_promotions=0)))


if __name__ == "__main__":
    main()
