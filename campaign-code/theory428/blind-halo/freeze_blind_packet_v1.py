#!/usr/bin/env python3
"""Fresh blind sentinel; creates only campaign-local advisory artifacts."""
from datetime import datetime, timezone
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json
import subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE = "f4e70904b8e33c75935a6cdaaf0d78d933b172d7"
CLIENTS = ["classical-hodge", "categorical-kahler", "discrete-lie", "condensed-perfectoid"]

def digest(data):
    return sha256(data).hexdigest()

def baseline_bytes(path):
    return subprocess.check_output(["git", "show", f"{BASELINE}:{path}"], cwd=ROOT)

def write_json(name, value):
    path = OUT / name
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")
    return {"path": str(path.relative_to(ROOT)), "sha256": digest(path.read_bytes()), "bytes": path.stat().st_size}

def matmul(a, b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def sub(a, b):
    return [[x-y for x,y in zip(ar,br)] for ar,br in zip(a,b)]

def main():
    snapshots = OUT / "snapshots"
    snapshots.mkdir(exist_ok=True)
    config = json.loads(baseline_bytes("search-current.json"))
    paths = ["AGENTS.md", "benchmark-halo-protocol.md", "search-current.json",
             "benchmark-clients/manifest-v31.json"]
    paths += [f"benchmark-clients/{c}-v31.json" for c in CLIENTS]
    paths += [config[k]["path"] for k in ["current_written_atlas", "current_written_grammar"]]
    pins = []
    for p in paths:
        data = baseline_bytes(p)
        snap = snapshots / p.replace("/", "__")
        snap.write_bytes(data)
        pins.append({"path": p, "sha256": digest(data), "bytes": len(data),
                     "snapshot": str(snap.relative_to(ROOT)),
                     "worktree_matches_baseline_at_freeze": (ROOT/p).read_bytes() == data})
    specs = {c: json.loads(baseline_bytes(f"benchmark-clients/{c}-v31.json")) for c in CLIENTS}
    I = [[1,0],[0,1]]
    swap = [[0,1],[1,0]]
    hodge_span = {"cycle_class_matrix": [[1],[0]], "target": [0,1],
                  "image_rank": 1, "target_dimension": 2,
                  "separator_covector": [0,1], "separator_on_image": [0],
                  "separator_on_target": 1}
    assert matmul([[0,1]], [[1],[0]]) == [[0]]
    assert sum(a*b for a,b in zip([0,1],[0,1])) == 1
    filtration_defect = sub(matmul(swap, [[1,0],[0,0]]), matmul([[1,0],[0,0]], swap))
    assert filtration_defect == [[0,-1],[1,0]]
    lie_defect = sub(matmul(I, swap), matmul(I,I))
    assert lie_defect == [[-1,1],[1,-1]]
    response_plus = [[Q(1),Q(1,2)],[Q(1,2),Q(1)]]
    response_minus = [[Q(1),Q(-1,2)],[Q(-1,2),Q(1)]]
    response_determinants = [r[0][0]*r[1][1]-r[0][1]*r[1][0] for r in [response_plus,response_minus]]
    assert response_determinants == [Q(3,4),Q(3,4)]
    finite_denominators = []
    for n in range(1,9):
        vector = [Q(1,2**i) for i in range(1,n+1)]
        assert all((x*2**n).denominator == 1 for x in vector)
        finite_denominators.append({"stage": n, "common_denominator": 2**n})
    jet_tests = [{"jet_order": n, "first_hidden_monomial_degree": n+1,
                  "equal_coefficients_through_order": n} for n in range(1,5)]
    exact = {
        "schema": "Theory428BlindExactGuardProbes-v1", "automatic_promotions": 0,
        "authority": "exact finite linear-algebra computations; universal statements have explicit elementary derivations in advisory packet",
        "classical_hodge": {"span_separator": hodge_span, "filtration_projector": [[1,0],[0,0]],
                            "comparison": swap, "filtration_commutator": filtration_defect},
        "categorical_kahler": {"matrices": [[[str(x) for x in row] for row in r] for r in [response_plus,response_minus]],
                               "determinants": [str(x) for x in response_determinants],
                               "same_diagonal": True, "off_diagonal_difference": "1", "finite_jet_controls": jet_tests},
        "discrete_lie": {"source_C2_action": swap, "target_C2_action": I, "candidate_chain_map": I,
                         "equivariance_defect": lie_defect, "augmentation_preserved": True,
                         "boundary_operators": "zero; complexes concentrated in degree zero"},
        "condensed_perfectoid": {"finite_free_stages": finite_denominators,
                                "infinite_target_coordinate": "x_n = 1/2^n", "no_common_denominator": True,
                                "scope": "ordinary Z-modules; rejects an unguarded general tensor/limit rule, not a guarded solid comparison theorem"},
        "historical_integral_chain": {"complexes": ["Z --2--> Z", "Z --1--> Z"],
                                      "rational_homology": [[0,0],[0,0]],
                                      "integral_H0": ["Z/2", "0"],
                                      "mod2_homology_dimensions_H1_H0": [[1,1],[0,0]]},
        "assertions_passed": True
    }
    exact_ref = write_json("exact-guard-probes-v1.json", exact)
    proposals = {
        "classical-hodge": {
            "junction": "A labelled Chow carrier must give a coefficient-correct cycle-class map, cover the selected rational target, and commute with the same object's filtered comparison.",
            "typed_hypothesis": "A named algebraic family with exact rational cycle-class columns spanning the target and a filtration-preserving comparison would strictly reduce the matching obligations.",
            "falsifiers": ["The exact covector (0,1) annihilates the proposed one-column cycle image (1,0) but evaluates to 1 on target (0,1).", "The swap matrix fails to preserve the chosen one-dimensional filtration; its commutator with the filtration projector is nonzero."],
            "deep_trigger": "An actual AlgebraicCycleFamily or CycleClassMap on the named smooth projective carrier with rational coefficients, plus a full-target rank or exact missing-class certificate.",
            "native_realization_debt": "The toy matrices do not construct cycles, rational equivalences, algebraicity, effectivity, or a filtered-period comparison.",
            "watch": ["family carrier identity", "Q coefficient certificate", "full target span", "proper-push/flat-pull variance", "same-family filtered comparison"]
        },
        "categorical-kahler": {
            "junction": "A response jet and a harmonic or moment carrier must meet through a native same-object geometric arrow; a full response and nonlinear naturality remain separate gates.",
            "typed_hypothesis": "A receiver-valid arrow supplying off-diagonal response and an exact naturality square would reduce the first three gates; the nonlinear gate additionally needs a global identity or adequate analytic control.",
            "falsifiers": ["The two positive-definite symmetric matrices with diagonal (1,1) and off-diagonal +1/2 versus -1/2 have determinant 3/4 yet disagree under the fixed identity comparison.", "For each finite N, 0 and t^(N+1) have identical N-jets and differ as functions; no finite jet alone proves the nonlinear relation."],
            "deep_trigger": "A GeometricMorphism on the named categorical carrier with explicit off-diagonal component and a SameObjectComparison preserving the declared data.",
            "native_realization_debt": "Positive response matrices do not supply a geometric arrow, a canonical comparison, or nonlinear moment reconstruction.",
            "watch": ["same carrier", "all response entries", "naturality direction", "analytic branch", "response order separate from cohomological grading"]
        },
        "discrete-lie": {
            "junction": "Local apartment or chain data must retain the named action, stabilizers, panel overlaps, and measurable boundary receiver before globalization can be asserted.",
            "typed_hypothesis": "A chain map commuting with each registered action and incidence operator, accompanied by overlap and boundary certificates, could reduce the corresponding local gates.",
            "falsifiers": ["The identity between degree-zero rank-two chain complexes with source C2 swap action and target trivial action preserves augmentation and every zero differential, but its equivariance defect is [[-1,1],[1,-1]].", "For a point, the quotient set of the trivial group action and that of a C2 action both have one element; their action groupoids have different stabilizers."],
            "deep_trigger": "A named EquivariantChainMap carrying stabilizer data or a measurable equivariant boundary map whose receiver agrees with the standing obligation; local matrices alone are insufficient.",
            "native_realization_debt": "No lattice action, building atlas, almost-everywhere boundary map, covolume, or field-hypothesis certificate is supplied by these toy controls.",
            "watch": ["integral/local-field coefficient module", "action generators and relations", "stabilizers", "panel/opposition coherence", "measurability", "lattice and field hypotheses"]
        },
        "condensed-perfectoid": {
            "junction": "A natural finite-free comparison must survive the named solid base change and the actual completed tensor/limit exchange, then effective descent on the specified tower.",
            "typed_hypothesis": "A theorem or constructed comparison with explicit completeness, continuity, derived-limit, and descent hypotheses matching the same tower could reduce a named gate.",
            "falsifiers": ["For M_N=Z^N with truncation, the ordinary comparison Q tensor lim M_N -> lim(Q tensor M_N) misses (1/2^n)_n. Every finite truncation has a common denominator, while the infinite sequence has none.", "Hence finite-free stagewise success cannot by itself certify tensor/limit exchange; a completed/solid receiver needs its own positive theorem and guards."],
            "deep_trigger": "An explicit TensorLimitExchange or FiniteFreeCondensedComparison with the actual topology/completion and tower guards, or a computable nonzero derived-limit/descent obstruction.",
            "native_realization_debt": "The ordinary-module example is not a counterexample to a guarded solid theorem and does not construct a perfectoid comparison or effective descent.",
            "watch": ["named solid coefficients", "completed versus ordinary tensor", "tower uniformity", "derived limits", "effective gluing", "untilt/place", "cohomological degree versus tower index"]
        }
    }
    sentinels = []
    for c in CLIENTS:
        s = specs[c]
        sentinels.append({"client_id": c, "spec_version": s["spec_version"],
                          "baseline_semantic_digest": s["digest"],
                          "baseline_file_sha256": digest(baseline_bytes(f"benchmark-clients/{c}-v31.json")),
                          "obligation_ids": [o["id"] for o in s["hard_obligations"]],
                          "guards": s["type_guards"], "residual_before": s["normalized_residuals"],
                          "residual_after_blind": s["normalized_residuals"],
                          "changed_typed_inputs": [], "blind_status": "standing residuals retained; exact hostile guard controls supplied",
                          "conditioned_status": "not run; requires a later typed frontier delta",
                          "entry_authority": "advisory proposal with exact computational controls",
                          "hard_discharges": [], "bounded_conclusion": "No benchmark promotion or new receiver-native output in this bounded blind sentinel.",
                          "reopening_condition": proposals[c]["deep_trigger"], **proposals[c]})
    atlas = json.loads(baseline_bytes(config["current_written_atlas"]["path"]))
    grammar = json.loads(baseline_bytes(config["current_written_grammar"]["path"]))
    packet = {
        "schema": "Theory428BlindHaloAdvisory-v1", "campaign": "Theory428", "run_id": "theory428-fresh-blind-four-client-v1",
        "role": "fresh blind sentinel and bounded historical reopening skeptic", "repository_commit": BASELINE,
        "frozen_utc": datetime.now(timezone.utc).isoformat(), "automatic_promotions": 0,
        "blindness": {"Theory428_frontier_read": False, "expected_conclusions_read": False,
                      "latest_user_discussion_read": False, "corpus_read_before_freeze": False,
                      "allowed_material": "Repository protocol, v31 standing-client receiver specifications, baseline current-search configuration, atlas/grammar manifest metadata; filenames only elsewhere.",
                      "historical_claim_limit": "The v31 client campaign_state dates to Theory253; it is not asserted to summarize all later scoped advances. No latest conditioned portfolio or literature source content was read."},
        "baseline": {"pins": pins, "atlas_semantic_digest": atlas["target_semantic_digest"],
                     "grammar_semantic_digest": grammar["target_digest"], "grammar_rules_written": grammar["target_length"],
                     "backend": config["backend"], "search_schema": config["schema"],
                     "runtime_native_interfaces": config["runtime_revision"]["native_interfaces"],
                     "runtime_native_rules": config["runtime_revision"]["native_rules"]},
        "bounds": {"clients": 4, "hard_obligations": sum(len(s["hard_obligations"]) for s in specs.values()),
                   "native_search_calls": 0, "corpus_calls": 0, "deep_attacks": 0,
                   "method": "Direct typed receiver/spec inspection and fresh exact hostile controls, not exhaustive route search.",
                   "no_path_claim": False, "frontier_delta": None, "affected_dependency_closure": "not evaluated before frontier delta"},
        "exact_checks": exact_ref, "sentinels": sentinels,
        "orthogonal_historical_reopening": {
            "candidate_id": "t428-blind-integral-chain-shadow", "authority": "proposal with elementary exact separator",
            "historical_hook": "The v31 standing specs retain Theory253 finite chain/spectral receiver advances outside benchmark target types. Reopen their usefulness only when an integral chain-level producer is supplied; no historical bounded failure is claimed disproved.",
            "typed_source": "An integral chain complex with its differential and coefficient-change maps, not only rational homology or a rational spectral shadow",
            "typed_target": "An integral torsion/Bockstein witness preserving the named receiver and grading",
            "hypothesis": "A rationally invisible torsion class may supply a useful obstruction or distinguish candidate receivers before any benchmark promotion.",
            "exact_separator": "For C(2)=[Z --2--> Z] and C(1)=[Z --1--> Z], both rationalizations are acyclic. Integral H0(C(2))=Z/2 while H0(C(1))=0. Modulo 2, C(2) has H1=H0=F2 while C(1) remains acyclic.",
            "derivation": "Multiplication by a nonzero integer is injective on Z and surjective on Q. Its integral cokernel is Z/d. Modulo 2, d=2 becomes the zero differential and d=1 the identity. In C(2), lifting the mod-2 degree-one generator gives differential 2, so the homological Bockstein sends it to the nonzero degree-zero class.",
            "guards": ["homological grading degrees 1 -> 0", "integral differential supplied", "explicit coefficient change Z -> F2", "receiver-compatible chain map", "no recovery of integral data from rational shadow alone"],
            "falsifier": "Any proposed reconstruction depending only on rational homology identifies these two rationally acyclic complexes and therefore cannot recover their integral H0 groups.",
            "deep_trigger": "A newly supplied integral chain-level map with a relevant nonzero Bockstein or Smith invariant; then reopen only the named historical receiver and guarded use.",
            "residual": "No such new producer is supplied in this blind pass; geometry, effectivity, globalization and perfectoid realization remain separate.",
            "provenance": ["benchmark-clients/*-v31.json campaign_state", "fresh elementary calculation in exact-guard-probes-v1.json"]
        },
        "cross_client_synthesis": {
            "shared_candidate": "Exact comparison-square and carrier-preservation checking is a useful common testing pattern.",
            "not_a_shared_native_adapter": "Cycle effectivity, geometric naturality, equivariant globalization, and solid descent have different target types and guards. Their common missing-native-output AST does not identify their mathematics.",
            "conditioned_followup": "Compare a pinned typed delta against the explicit deep triggers; emit compact unchanged receipts for clients with no matching producer."
        },
        "non_claims": ["No hard benchmark discharged", "No exhaustive search or absolute no-path result", "No source theorem ingested", "No atlas or grammar mutation", "No formal proof claim", "No claimed positive perfectoid or geometric construction"]
    }
    packet_ref = write_json("advisory-v1.json", packet)
    manifest = {"schema": "Theory428BlindHaloFreezeManifest-v1", "repository_commit": BASELINE,
                "automatic_promotions": 0, "artifacts": [packet_ref, exact_ref],
                "script": {"path": str(Path(__file__).relative_to(ROOT)), "sha256": digest(Path(__file__).read_bytes())},
                "source_snapshot_pins": pins, "client_count": 4, "hard_gate_count": 15,
                "corpus_read_before_freeze": False}
    manifest_ref = write_json("manifest-v1.json", manifest)
    print(json.dumps({"manifest": manifest_ref, "packet": packet_ref, "checks_passed": exact["assertions_passed"],
                      "baseline_inputs_unchanged": all(p["worktree_matches_baseline_at_freeze"] for p in pins)}, indent=2))

if __name__ == "__main__":
    main()
