#!/usr/bin/env python3
"""Freeze bounded discovery requests without running search or reading sources.

The complete root scope is authoritative. This preparation is advisory and
does not count as a substantive mathematical pass or an executed search.
"""
from __future__ import annotations

from datetime import datetime, timezone
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re
import shlex

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
SCOPE = ROOT / "campaign-code/theory362/execution-scope-v1.json"
INDEX = Path("/tmp/theory362-complete-obligation-index.json")

# Requests name the missing operand. Full questions, actions and guards are
# retained separately; they are not replaced by these lexical requests.
PARENTS = {
"hodge-cubic329-producer-growth": "Which characteristic zero surface construction supplies an independent marked codimension two class on a named cubic fourfold?",
"hodge-cubic329-target-membership": "How can conjugate filtration projectors certify a particular rational Hodge target before requesting an algebraic cycle?",
"compiler-global-retained-choice": "Which central fibre cycle transport compares two resolutions while retaining intersection maps and parallel choices?",
"object-variety-law-adapter": "How does an inverse variety chart transport conditional probability kernels between selected and container cells?",
"work2-original-nonuniform-radius": "Which mixed sink mismatch dual certificate resolves the nonuniform Work2 radius beyond common sink and opposite sign cones?",
"compiler-general-higher-fillers": "Which cellular attaching map comparison transports a prescribed higher boundary with every upper attachment?",
"gamma-relative-optimal-entropy": "Which faithful smooth matrix density yields relative entropy production for joint geometric heat and deck generators?",
"gamma-native-finite-ancilla": "How can Gram densities and conditional expectation preserve ancilla marginals and zero trace blocks?",
"rdic-normalized-diffuse-gamma": "Which Gamma functional calculus domain supports relative RDIC on a diffuse matrix algebra with nontrivial fixed algebra?",
"ricci-spectral-rdic-bridge": "Which heat form seam matching identifies a geometric spectral limit with a normalized noncommuting RDIC detector?",
"foxh-positive-heat-producer": "Which global domination estimate certifies the actual clock Mellin strip for a positive heat Fox H representation?",
"exterior-schreyer-general-transfer": "Which graded comparison carries the quadratic exterior coefficient two Smith factor into target chain objects?",
"retained-splitting-parallel-transfer": "Which integral deck commuting comparison preserves the full complement fibre and its strict filtered image?",
"hodge-kuga-satake-tensor": "Which algebraic source and target maps identify a marked Kuga Satake tensor before surface divisor contraction?",
"categorical-moment-floer-adapter": "Which actual Hamiltonian branes and continuation equations compare moment correspondence with second order response?",
"discrete-lie-boundary-building": "Which finite index building correspondence retains central coordinates and ordered gallery cocycles?",
"prismatic-filtered-native-receiver": "Which positive dimensional formal scheme supplies finite Nygaard maps and derived degreewise specialization?",
"376-eml-affine-jet": "Which tagged recorder branch supplies an exact affine Hessian with arbitrary neighbor history?",
"376-rdic-smooth-core": "Which compensated transport flow separates viscous dissipation from force on a weighted smooth core?",
"376-poly-whole-box-map": "Which neighborhood isotopy transports a full singular simplex with every side and endpoint prism boundary?",
"376-object-retained-transition": "Which nontrivial recorder table preserves arbitrary neighbor histories and full output tracks at aligned checkpoints?",
"376-fold-full-tail-history": "Which retained shrinking code precision distinguishes both predecessor branches on off initialized half line tails?",
"376-compiler-swept-prism": "Which oriented swept simplex construction binds compensated flow seams to native chain homotopy?",
"t356-true-recorder": "Which actual instruction alphabet realizes full domain branch cylinders for whole box recorder routing?",
"t356-affine-native-chain": "Which integral affine comparison marks every meridian and deck action with actual pairings and saturation?",
"t356-source-filtration": "Which finite degree integral filtration lift identifies the bounded exponent Tor image of an observer?",
"t356-source-affine-preimage": "Which compiler constraint pullback computes empty fibres and filtered Tor with contravariant basepoint data?",
"t356-source-inseparable": "Which prime to characteristic observer scalar controls a nonzero Milnor product under a shared Frobenius exponent?",
"t356-source-cube-prior": "Which selected event kernel converts a geometric cube prior into an actual conditional cell density?",
"search-prospective-cross-lineage": "Which normalized conic incidence operator was found prospectively before compact cycle producer selection?",
"hsi-polynomial-fibre-fold": "Which shared atom polynomial fibre quotient supports both inverse and translation operations?",
"ordered-circuit-work2-relift": "Which ordered Work2 circuit word lifts through edge generators while preserving triangle boundaries?",
"group-tree-path-presentation": "Which tree clique presentation expands substitutions and inverses as genuine nonabelian group words?",
"eml-generator-laws": "Which transcendental primitive extends cubic generated algebraic inverse charts beyond the algebraicity invariant?",
"gamma-stein-jump": "Which compactly supported actual clock test domain proves a Gamma jump identity by direct domination?",
"gamma-stein-charts": "Which interval Laplace exponent comparison identifies marked atomic Gamma jump measures?",
"semigroup-difference-regularity": "Which absorption denominator and derivative gap control actual Gamma clock nonfixed Fourier modes?",
"openai312-elementary-expansion": "Which composite cell realization supplies the first upper lifting and retract diagram beyond an elementary expansion?",
"object-jacobian-metric-gamma-rdic": "Which anisotropic derivative and metric calculation transports conditional object laws into normalized trace energy?",
"poly-affine-metric-distortion": "Which marked affine chain realization bounds forward and inverse energy across anisotropic cover floor seams?",
"poly-affine-period-compactification": "Which new compact incidence cycle has marked coordinates and an explicit affine boundary correction?",
"metric-attachment-response": "Which attachment comparison transports a positive metric and separates detector loss from harmonic response?",
"poly-work2-polynomial-extension": "Which integral polynomial extension compares the quadratic exterior segment with all retained Stokes rows?",
"recorder-simultaneous-routing": "Which shifted cutoff construction routes all admitted boxes with mean zero collars and inverse history guards?",
"compiler-general-five-fillers": "Which general ruling triple boundary admits a literal five chain through the source hexagon comparison?",
"compiler-general-seven-fillers": "Which oriented seven chain realizes an ambient boundary with all six dimensional faces and upper attachments?",
"compiler-multi-rees-degeneration": "Which valuation intersection filtration yields a flat multi Rees family with explicit central cycle maps?",
"compiler-genus2-jacobian-gluing": "Which universal Jacobian cycle maps retain chamber swap and monodromy actions on Leray local systems?",
"compiler-definable-algebraization": "Which proper definable incidence reconstructs an ideal compatible with actual compiler equations?",
"hermitian-integral-saturation": "Which geometric discriminant gluing realizes or excludes an index two extension of the Hermitian fourfold cycle lattice?",
"ricci-integral-period-heat-bridge": "Which actual product heat form binds cycle dependent integral period thresholds to a normalized state?",
"gamma-diffuse-torus-subordination": "Which closed SNC Fourier form supplies actual Gamma subordination with constant preservation and seam matching?",
"ricci-normalized-spectral-trace-choice": "Which noncommuting detector distinguishes collapse normalization from a fixed spectral probability trace?",
"compiler-gale-higher-target-cycle-producer": "Which marked compact cylinder and higher target map extends the first Gale divisor action?",
"compiler-cm-primitive-field-extension": "Which explicit primitive CM field correspondence transports marked compact cycles beyond a nonpermutation biquadratic switch?",
"cubic329-planes-away-directrix": "Which extension valued plane or surface family lies outside the directrix on the named characteristic zero cubic?",
"poly-log-metric-cell-adapter": "Which logarithmic affine chart transports energy across each floor cell while preserving the cover marking?",
"poly-snc-integral-weight-comparison": "Which integral compact marking separates SNC weight extension from compact incidence generation?",
"eml-generator-completeness-invariant": "Which new primitive breaks the algebraicity invariant while preserving admissible inverse and derivative operations?",
"dispatch-recorder-native-compiler-adapter": "Which marked floor cell chain map retains both off initialized predecessor branches and full tape history?",
"recorder-native-chain-forcing-observer": "Which actual box isotopy recomputes force while transporting a marked singular simplex and its complete prism?",
"cosine-metric-gamma-native-adapter": "Which conditional inverse law map handles both cosine endpoint branches and logarithmic seams?",
"affine-pochhammer-full-period-producer": "Which normalized incidence cycle repairs a missing compact mod three period direction outside the root product family?",
}

FACETS = {
"t361-complete-root-pair-graph-products": "Which nonproduct geometric cycle repairs the missing mod three direction after the complete root loop family?",
"t361-actual-deck-crossed-carrier-seams": "Which smooth covariance compatible matrix units replace Borel selectors on the crossed carrier heat domain?",
"t361-original-clock-actual-law-cell": "Which actual clock tail estimate improves a selected cell probability beyond moment quadrature bounds?",
"t361-nonlinear-zero-eml-and-steinsmooth-hostile": "Which weighted actual law expectation domain survives a flat Schwartz test for the nonlinear clock observer?",
"t361-work2-unbalanced-uniform": "Which nonuniform phase constraint changes the sharp positive unbalanced Work2 cone?",
"t361-work2-mixed-common-sink": "Which full primal and dual certificates establish the Work2 sink mismatch formula?",
"t361-heis-original-hseries-pbw": "Which genuine higher relation compares Heisenberg augmentation PBW coordinates with the original cubical complex?",
"t361-heis-native-filtered-comparisons": "Which filtered central group map preserves transgression while supplying a native integral chain lift?",
"t361-chordless-ordered-central": "Which ordered powered circuit relation supplies the missing higher comparison beyond the shortest shortcut?",
"t361-nonkoszul-integral-exterior": "Which integral exterior chain comparison preserves the quadratic coefficient two obstruction and grading?",
"t361-coupled-central-polynomial-stokes": "Which all degree polynomial Stokes map replaces a degree three central group shadow?",
"t361-full-rootcurve-product-family-obstruction": "Which compact primitive geometric family generates outside the index seven hundred twenty nine root product lattice?",
"t361-full2540-retained-complement-fibre": "Which geometric filtered section retains the complete ordinary complement fibre while confronting deck equivariance?",
"t361-integral-compactification-primitive-image": "Which actual marked compact cycle realizes the primitive restriction image with affine seam fillings?",
"t361-producer-compact-boundary-defect-extension": "Which boundary kernel chain distinguishes the nonsplit order nine extension from the compact mod three quotient?",
"t361-source-nonlinear-zero-basepoint": "Which admitted nonlinear branch has a genuine algebraic graph certificate after constants and division?",
"t361-source-stein-flat-test": "Which dominated jump integral proves the expectation identity for a flat Schwartz actual law test?",
"t361-source-filtered-localization-strictness": "Which strict filtered integral compiler map commutes with localization and its native comparison?",
"t361-source-torsion-derived-cone": "Which derived specialization retains negative degree torsion on a finite Nygaard complex?",
"t361-source-stack-scaled-central-ray": "Which stack ray multiplicity becomes a genuine building gallery and central coordinate map?",
"t361-source-two-parameter-conic-family": "Which actual semistable compiler chart retains both flat conic central components and their gluing?",
"t361-source-transfer-pairing-index": "Which degree controlled geometric transfer supplies marked pairings before prime local lattice saturation?",
"t361-source-quadratic-exterior-integral-segment": "Which right sign exterior syzygy lifts the integral quadratic segment into its target complex?",
"t361-source-halfline-neighbor-inverse": "Which arbitrary half line neighbor history identifies the inverse recorder branch beyond initialized tails?",
"t361-source-normal-compensated-metric": "Which full compensated derivative metric transports actual normalized energy beyond determinant one?",
"t361-source-poisson-channel-primitivity": "Which fixed algebra relative entropy inequality replaces a primitive Poisson channel constant?",
"t361-source-selection-versus-cell-law": "Which selected event conditional density differs from the geometric container cell law under the actual chart?",
"t361-source-ordered-triangle-relator": "Which ordered triangle relator has a genuine native circuit lift in the retained Work2 complex?",
"t361-algebraic-eml-actual-operations": "Which transcendental enlargement leaves the operation stable algebraic EML germ class?",
"t361-noncritical-auxiliary-polynomial-graph-compiler": "Which external inverse chart supplies its nonsingular auxiliary graph and Schur complement compiler certificate?",
"t361-cm-elliptic-cube-map-resolution": "Which marked integral pushforward includes all exceptional elliptic contributions of the resolved degree nine map?",
"t361-elliptic-cone-compact-cycle-correspondence": "Which explicit cone loop supplies ten compact coordinates and its separate affine seam correction?",
"t361-elliptic-cone-cylinder-pairing": "Which all cone marked Smith matrix tests joint three saturation beyond each individual cylinder?",
}

CANDIDATES = {
"t361-cm-rational-projector-successor": "Which actual rational Chow projector and elliptic divisor maps establish the scoped Fermat product target?",
"t361-actual-nodal-conic-cover": "Which relative Fano normalization identifies all seven ramified nodes of the actual conic bundle?",
"t361-conic-incidence-compact-three-local": "Which normalized incidence transpose identity gives compact three local generation with only powers of two denominators?",
"t361-conic-marked-affine-comparison": "Which new genus four incidence column has an actual compact marking and affine boundary correction?",
"t361-conic-normalized-quotient-field-guards": "Which explicit order three quotient maps determine the genus four anti part field and polarization?",
"t361-conic-fold-gluing-and-current-search": "Which full seven node gluing groupoid retains nonabelian history beyond its dual graph abelianization?",
}

CP = {
"CP1": "Which regular graph pullback intersection on the resolved morphism establishes push pull degree nine?",
"CP2": "Which hyperplane projector composition verifies the actual rational middle Chow idempotent?",
"CP3": "Which deck cancellation descends the unmarked projector while retaining chosen CM graph markings?",
"CP4": "Which rational Artin centre factors distinguish geometric elliptic blowup components from point blowups?",
"CP5": "Which actual marked algebraic maps realize the elliptic middle Hodge decomposition beyond rank counting?",
"CP6": "Which elliptic origin graph divisors generate balanced monomials and transfer them to literal Fermat powers?",
"CP7": "Which geometric source basis gives integral push pull matrices and the compact producer Smith residual?",
"CP8": "Which affine seam comparison transports a rational compact projector through retained integral complements?",
"CP9": "Which independently certified standing Hodge target admits an actual correspondence from these Fermat elliptic products?",
}

PRYM = {
"P1": "Which rank three projective bundle transition charts realize the blowup conic bundle at every rank one fibre?",
"P2": "Which scheme theoretic relative Fano gluing identifies fixed branches and normalized double covers at seven nodes?",
"P3": "Which three incidence blowdown correspondences preserve transpose signs and Tate twists on the actual cubic?",
"P4": "Which exact middle incidence operator on free integral Betti groups has only powers of two denominators?",
"P5": "Which marked integral incidence matrix extracts a missing mod three compact cycle and its two primary index?",
"P6": "Which chain correction removes intersections of a new compact cylinder with the affine boundary divisor?",
"P7": "Which explicit genus four quotient maps retain anti involution kernels and polarizations over the declared field?",
"P8": "Which seven node gluing representation distinguishes nonabelian fundamental group from finite norm kernel?",
"P9": "Which current atlas mechanism supplies normalized nodal incidence before any compact producer selection?",
}

CP_ACTIONS = [
"Which geometric graph composition checks the degree nine Chow identity and middle projector normalization?",
"Which unmarked descent calculation retains the rational Artin factors of exceptional elliptic centres?",
"Which algebraic elliptic correspondence realizes a marked middle cohomology decomposition on this target?",
"Which actual elliptic divisor construction proves scoped Fermat powers Hodge transfer?",
"Which rational geometric projector comparison preserves the ordinary and equivariant complement choices?",
]


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def pin(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    data = path.read_bytes()
    label = str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)
    return {"path": label, "sha256": sha256(data).hexdigest(), "bytes": len(data)}


def write(name, value, compressed=False):
    path = OWN / name
    if path.exists():
        raise ValueError("Append-only preparation exists: " + str(path))
    data = canonical(value) if compressed else (json.dumps(value, indent=2, sort_keys=True) + "\n").encode()
    path.write_bytes(gzip.compress(data, mtime=0) if compressed else data)
    ref = pin(path)
    if compressed:
        ref.update(uncompressed_sha256=sha256(data).hexdigest(), uncompressed_bytes=len(data))
    return ref


def bounded(query):
    terms = {t.casefold() for t in shlex.split(query) if t}
    assert 0 < len(query) <= 4096
    assert 0 < len(terms) <= 32
    return {"characters": len(query), "unique_casefolded_shlex_terms": len(terms)}


def main():
    scope = json.loads(SCOPE.read_text())
    inventory = json.loads(INDEX.read_text())
    config = json.loads((ROOT / "search-current.json").read_text())
    adjudication = json.loads((ROOT / config["current_root_adjudication"]).read_text())
    questions = {q["commitment_id"]: q for q in scope["questions"]}
    current_facets = {f["facet_id"]: f for f in adjudication["new_parent_attached_facets"]}
    candidates = {c["facet_id"]: c for c in scope["new_discoveries"]["additional_candidate_extensions"]}
    assert set(questions) == set(PARENTS) == set(scope["must_attempt_commitment_ids"])
    assert len(questions) == 63
    assert set(current_facets) == set(FACETS) and len(current_facets) == 33
    assert set(candidates) == set(CANDIDATES) and len(candidates) == 6
    assert candidates == {c["facet_id"]: c for c in inventory["complete_candidate_extensions"]}
    assert sum(len(f["parents"]) for f in current_facets.values()) == 146
    assert sum(len(c["parents"]) for c in candidates.values()) == 62
    assert sum(len(c.get("guard_only_parents", [])) for c in candidates.values()) == 2
    assert config["automatic_promotions"] == 0

    contexts = {
        "schema": "Theory362CompleteProspectiveContexts-v1",
        "authoritative_scope": pin(SCOPE),
        "historical_inventory_origin": pin(INDEX),
        "historical_inventory_note": "Original inventory prerequisites are historical; execution authority is exclusively the root opening scope and future root readiness seal.",
        "full_original_parent_records": questions,
        "all_historical_and_current_facet_records": inventory["deduplicated_facet_inventory"],
        "all_source_context_records": inventory["deduplicated_source_context_records"],
        "full_current_33_facet_records": current_facets,
        "full_six_candidate_extensions": candidates,
        "automatic_promotions": 0,
    }
    context_ref = write("complete-contexts-v1.json.gz", contexts, compressed=True)
    rows = []

    def append(kind, identity, query, parents, pointer, record):
        safe = re.sub(r"[^a-zA-Z0-9_.-]", "-", identity)
        rows.append({
            "request_id": kind + "." + identity,
            "kind": kind,
            "identity": identity,
            "query": query,
            "lexical_bounds": bounded(query),
            "limit_per_arm": 4,
            "supported_api": "AtlasObjectBoundSearch.source.query(query, limit=4)",
            "explicit_intent_arguments": {},
            "full_context": {"manifest": context_ref, "json_pointer": pointer,
                             "record_canonical_sha256": sha256(canonical(record)).hexdigest()},
            "target_parent_ids": parents,
            "anticipated_trace_suffix": "queries/" + kind + "/" + safe + ".json.gz",
            "full_questions_guards_actions_retained": True,
            "short_request_infers_exact_original_context": False,
            "source_read_or_constructor_selected": False,
            "automatic_promotions": 0,
            "native_checker_budget": 0,
        })

    for identity, query in PARENTS.items():
        append("parent", identity, query, [identity], "/full_original_parent_records/" + identity, questions[identity])
    for identity, query in FACETS.items():
        append("facet", identity, query, current_facets[identity]["parents"], "/full_current_33_facet_records/" + identity, current_facets[identity])
    for identity, query in CANDIDATES.items():
        append("candidate", identity, query, candidates[identity]["parents"], "/full_six_candidate_extensions/" + identity, candidates[identity])

    projector = candidates["t361-cm-rational-projector-successor"]
    cp_tests = projector["advisory_literal_tests"]
    assert len(cp_tests) == 9
    for n, test in enumerate(cp_tests):
        identity = test["id"].split("-", 1)[0]
        assert identity in CP
        append("cp-test", identity, CP[identity], projector["parents"], "/full_six_candidate_extensions/t361-cm-rational-projector-successor/advisory_literal_tests/" + str(n), test)
    assert len(projector["next_actions"]) == len(CP_ACTIONS) == 5
    for n, (action, query) in enumerate(zip(projector["next_actions"], CP_ACTIONS)):
        append("cp-action", "action-" + str(n + 1), query, projector["parents"], "/full_six_candidate_extensions/t361-cm-rational-projector-successor/next_actions/" + str(n), action)

    prym_candidates = [c for key, c in candidates.items() if key != "t361-cm-rational-projector-successor"]
    full_prym_text = prym_candidates[0]["all_literal_tests_full_text"]
    assert all(c["all_literal_tests_full_text"] == full_prym_text for c in prym_candidates)
    prym_tests = {m.group(1): m.group(0).rstrip() for m in re.finditer(r"\* (P[1-9])\. .*?(?=\n\* P[1-9]\. |\n\nRelevant parent questions)", full_prym_text, re.S)}
    assert set(prym_tests) == set(PRYM)
    contexts["full_prym_literal_tests_by_id"] = prym_tests
    # The complete block already resides in every retained candidate. The
    # extracted literal test is stored as a portfolio field with its exact SHA.
    for identity, query in PRYM.items():
        candidate = prym_candidates[0]
        append("prym-test", identity, query, candidate["parents"], "/full_six_candidate_extensions/" + candidate["facet_id"] + "/all_literal_tests_full_text", full_prym_text)
        rows[-1]["literal_test_text"] = prym_tests[identity]
        rows[-1]["literal_test_sha256"] = sha256(prym_tests[identity].encode()).hexdigest()

    assert len(rows) == 125
    assert len({r["request_id"] for r in rows}) == len(rows)
    assert len({r["query"] for r in rows}) == len(rows)
    assert set(questions) == {p for r in rows for p in r["target_parent_ids"]}
    prepared = datetime.now(timezone.utc).isoformat()
    portfolio = {
        "schema": "Theory362FrozenProspectiveRequestPortfolio-v1",
        "prepared_utc": prepared,
        "authority": "Advisory prospective request preparation only; no query, mathematical investigation, source read, constructor selection or promotion has occurred.",
        "execution_status": "prepared; root BLIND_READY and a verified readiness seal are required before queries",
        "source_first_chronology": "Freeze complete questions and proposals, freeze blind packet, execute current discovery queries, then read mechanisms and select constructions; postchange current passes are separate later evidence.",
        "authoritative_scope": pin(SCOPE),
        "complete_retained_contexts": context_ref,
        "baseline_configuration": pin("search-current.json"),
        "baseline_manual": pin("search-manual.md"),
        "baseline_backend": config["backend"],
        "baseline_entrypoint": config["entrypoint"],
        "prepared_runner": pin(OWN / "run_portfolio.py"),
        "preparation_script": pin(Path(__file__)),
        "requests": rows,
        "request_count": len(rows),
        "automatic_promotions": 0,
        "math_completion_claimed": False,
        "source_verification_executed": False,
        "native_constructor_calls": 0,
        "postchange_current_pass_executed": False,
        "no_path_boundary": "The frozen current atlas, grammar, visible source slice, lexical requests and top four per arm bound any absence; changed producers, receivers, source versions or guards reopen it.",
    }
    portfolio_ref = write("prospective-portfolio-v1.json", portfolio)

    all_facets = inventory["deduplicated_facet_inventory"]
    attachment_rows = []
    for facet_id, facet in all_facets.items():
        parents = sorted({row["commitment_id"] for row in facet["parent_occurrences"]})
        for parent in parents:
            assert parent in questions
            attachment_rows.append({"facet_id": facet_id, "parent": parent,
                                    "parent_request_id": "parent." + parent,
                                    "distinct_current_facet_request_id": "facet." + facet_id if facet_id in current_facets else None,
                                    "distinct_candidate_request_id": "candidate." + facet_id if facet_id in candidates else None,
                                    "historical_attachment_full_record_retained": True})
    coverage = {
        "schema": "Theory362ProspectivePortfolioCoverage-v1",
        "prepared_utc": prepared,
        "portfolio": portfolio_ref,
        "complete_contexts": context_ref,
        "authoritative_scope": pin(SCOPE),
        "parent_ids": sorted(questions),
        "current_facet_ids": sorted(current_facets),
        "candidate_ids": sorted(candidates),
        "all_historical_and_current_facet_ids": sorted(all_facets),
        "all_facet_parent_attachments": attachment_rows,
        "current_facet_attachments": [{"facet_id": fid, "parents": f["parents"], "request_id": "facet." + fid} for fid, f in current_facets.items()],
        "candidate_attachments": [{"facet_id": fid, "parents": c["parents"], "guard_only_parents": c.get("guard_only_parents", []), "request_id": "candidate." + fid} for fid, c in candidates.items()],
        "literal_cp_ids": sorted(CP),
        "literal_prym_ids": sorted(PRYM),
        "literal_projector_actions": projector["next_actions"],
        "anticipated_trace_paths": [r["anticipated_trace_suffix"] for r in rows],
        "counts": {"parents": 63, "current_facets": 33, "current_facet_attachments": 146,
                   "candidate_extensions": 6, "candidate_primary_attachments": 62, "candidate_guard_only_attachments": 2,
                   "all_historical_and_current_facets": len(all_facets), "all_unique_facet_parent_attachments": len(attachment_rows),
                   "cp_tests": 9, "prym_tests": 9, "projector_actions": 5, "requests": 125},
        "checks": {"complete_parent_ids": True, "distinct_queries": True, "all_bounded_shlex_requests": True,
                   "full_questions_guards_sources_dependencies_watches_actions_unchanged": True,
                   "full_facet_record_variants_retained": True, "candidate_full_packets_and_tests_retained": True,
                   "no_mirror_or_external_source_reads": True, "actual_queries_executed": False,
                   "mathematical_attempt_or_closure_claimed": False, "root_admission_or_git_changes": False},
        "automatic_promotions": 0,
        "coverage_is_execution": False,
        "historical_facet_coverage_boundary": "All historical attachments retain complete contexts and a parent request; the 33 current facets and six candidate extensions additionally have distinct prospective requests. This preparation is not an actual substantive pass on any facet.",
    }
    coverage_ref = write("coverage-v1.json", coverage)
    print(json.dumps({"portfolio": portfolio_ref, "coverage": coverage_ref, "contexts": context_ref, "counts": coverage["counts"]}, indent=2))


if __name__ == "__main__":
    main()
