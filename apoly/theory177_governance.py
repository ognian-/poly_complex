#!/usr/bin/env python3
"""Theory 177, Claims 1--16: prospective combined-campaign commitments."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from theory177_common import ROOT, digest, file_digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory177-governance-panel.json"
BASELINE = ROOT / "theory177-baseline-commitment.json"
TRANSFER = ROOT / "theory177-higher-transfer-contract.json"
VALUATION = ROOT / "theory177-K9-valuation-contract.json"
SINGULAR = ROOT / "theory177-singular-projective-contract.json"
HISTORY = ROOT / "theory177-noncyclic-history-contract.json"
DUAL = ROOT / "theory177-dual-chart-deployment-contract.json"
RDIC = ROOT / "theory177-RDIC-contract.json"

ROWS = (
    (11473, "campaign-charter", "Theory 177 campaign charter", "Theory 177 jointly advances the five Theory 176 successor frontiers and a forty-eight-work real-dimensional incidence annex."),
    (11474, "phase-map", "Twelve-phase combined map", "Twelve disjoint phases cover 256 consecutive claims from Work 11473 through Work 11728."),
    (11475, "theory176-baseline", "Theory 176 temporal baseline", "The Theory 176 closure, integrated theorem, atlas, grammar, and successor handoff are digest-frozen prospectively."),
    (11476, "higher-transfer-contract", "Regular higher-transfer contract", "The comparison must either construct an A-infinity gauge over Q[t] or locate the first arity at which regular invertibility fails."),
    (11477, "unary-gauge-firewall", "Unary gauge firewall", "Determinant cancellation cannot substitute for invertibility of every degreewise unary component."),
    (11478, "K9-valuation-contract", "K9 valuation contract", "The inherited depth-one rules must be derived from matched transfer paths and tested on previously unopened arity-nine rows."),
    (11479, "K9-authority-firewall", "K9 authority firewall", "A K7/K8 predictor may nominate a K9 rule, but exact rational transfer remains the label authority."),
    (11480, "singular-projective-contract", "Singular projective source-client contract", "A projective lci degeneration must retain its singular fibre, cotangent complex, duality, and a genuinely nonflat derived base change."),
    (11481, "noncyclic-history-contract", "Noncyclic coefficient-history contract", "Parental histories must support a nonabelian finite group representation category without replacing representation dimension by coefficient sum."),
    (11482, "dual-chart-contract", "Global dual-chart deployment contract", "Atlas candidates must pass inverse-transition and pairing checks before entering the certified reciprocal-chart schema."),
    (11483, "RDIC-rank-separation", "RDIC rank separation", "Metric rank is a nonnegative real coordinate distinct from integer homological degree, attachment shift, arity, coherence degree, and filtration."),
    (11484, "RDIC-receiver-plurality", "RDIC receiver plurality", "Radial, trace-module, categorical, Bessel, heat, and attachment receivers remain separately typed until a witness compares them."),
    (11485, "RDIC-native-boundary-firewall", "RDIC native-boundary firewall", "Shell differentiation, fractional integration, and diagonal boundary conjugation are not called native cellular boundaries."),
    (11486, "cross-lineage-contract", "Combined interaction contract", "Every cross-lineage bridge records direction, information loss, authority, residual, and hostile controls."),
    (11487, "negative-evidence-contract", "Theory 177 negative-evidence contract", "Failed gauges, broken valuation proxies, dimension disagreements, and nonnilpotent shell operators remain durable searchable results."),
    (11488, "governance-synthesis", "Theory 177 governance synthesis", "All construction boundaries are frozen before outcomes while the typed ontology remains revisable."),
)

PHASES = (
    ("governance", 11473, 11488),
    ("higher-transfer", 11489, 11520),
    ("valuation-K9", 11521, 11552),
    ("singular-projective", 11553, 11584),
    ("noncyclic-history", 11585, 11608),
    ("dual-chart-deployment", 11609, 11632),
    ("RDIC-radial", 11633, 11648),
    ("RDIC-trace-bridge", 11649, 11664),
    ("RDIC-boundary-search", 11665, 11680),
    ("integration", 11681, 11696),
    ("publication", 11697, 11712),
    ("closure", 11713, 11728),
)

BASELINE_PATHS = (
    "theory176-actual-closure-panel.json",
    "theory176-integrated-theorem.json",
    "theory176-campaign-consequences.json",
    "theory176-successor-handoff.json",
    "theory176-emergent-receivers.json",
    "theory176-global-cohomology-lattice.json",
    "theory176-path-asymmetry-theorem.json",
    "atlas-deltas/theory176/atlas/manifest.json",
    "atlas-deltas/theory176/grammar-manifest.json",
)


def source_record(path: Path):
    return {
        "path": str(path), "present_at_freeze": path.exists(),
        "sha256": file_digest(path) if path.exists() else None,
    }


def build():
    baseline = {
        "schema": "Theory177-baseline-commitment-v1", "parent_theory": 176,
        "parent_commit": "77a7d0551",
        "files": [{"path": path, "sha256": file_digest(ROOT / path)} for path in BASELINE_PATHS],
        "RDIC_inputs": [
            source_record(Path("/home/ogi-agent/tmp/real_dimensional_incidence_complexes.md")),
            source_record(Path("/home/ogi-agent/tmp/rdic_direction.md")),
        ],
        "purpose": "prospective Theory177 comparison root; no historical Work replay",
    }
    baseline["digest"] = digest(baseline)
    transfer = {
        "schema": "Theory177-regular-higher-transfer-contract-v1",
        "base_ring": "Q[t]", "generic_ring": "Q[t,t^-1]",
        "source": "Theory176 global self-dual cohomology lattice",
        "target": "Theory175 generic harmonic contraction and independent t=0 contraction",
        "tests": ["unary component regularity", "degreewise determinant", "A-infinity arity filtration", "elementary-modification divisor", "homotopy-coherent span"],
        "success": "regular gauge or a first-component obstruction that no higher component can repair",
        "forbidden_shortcut": "infer regular gauge from total determinant one",
    }
    transfer["digest"] = digest(transfer)
    valuation = {
        "schema": "Theory177-K9-valuation-contract-v1", "arity": 9,
        "wall": "t=1/2", "unopened_at_freeze": True,
        "candidate_rules": ["marginal inner/outer asymmetry", "matched path-product minimum", "leading initial-form noncancellation"],
        "authority": "exact Q(t) transfer followed by exact specialization",
        "retain": ["every proxy counterexample", "facet address", "input word", "output coordinate", "matched intermediate channel"],
    }
    valuation["digest"] = digest(valuation)
    singular = {
        "schema": "Theory177-singular-projective-client-contract-v1",
        "family": "XY=tZ^2 inside P2 times A1",
        "required": ["flat projective lci family", "singular central fibre", "relative cotangent complex", "dualizing sheaf", "node deformation class", "nonflat closed-fibre base change", "positive Tor witness"],
        "source_boundary": "relative Du Bois source results used only inside their audited smooth-factorizable scope",
        "forbidden_shortcut": "call ordinary tensor product a derived nonflat base change",
    }
    singular["digest"] = digest(singular)
    history = {
        "schema": "Theory177-noncyclic-history-contract-v1", "group": "S3",
        "irreducibles": ["1", "sign", "standard"],
        "required": ["exact representation multiplication", "dimension augmentation", "parented chain boundary", "index observer", "raw substitution associativity", "terminal reduction", "tensor action"],
        "forbidden_shortcut": "use sector count as representation dimension",
    }
    history["digest"] = digest(history)
    dual = {
        "schema": "Theory177-dual-chart-deployment-contract-v1",
        "parent_schema": "T176-SCHEMA-RECIPROCAL-DUAL-CHART",
        "search_axes": ["transition", "inverse transition", "evaluation pairing", "determinant line", "orientation", "parameter stratum"],
        "promotion": "independent exact adjudication only", "global_search_is_proposal_only": True,
    }
    dual["digest"] = digest(dual)
    rdic = {
        "schema": "Theory177-RDIC-contract-v1", "works": 48,
        "typed_coordinates": ["homological_degree", "metric_rank", "attachment_shift", "arity", "coherence_degree", "filtration"],
        "exact_targets": ["Gamma convolution", "Beta corrected product", "Dirichlet associativity", "integer Riemannian product", "radial fold residual", "trace-determinant partition response", "inverse-Laplace radial law", "3/2-to-2 completion", "denominator refinement", "observer-level radial Stokes"],
        "open_targets": ["intrinsic fractional direction object", "native fractional attachment", "cellular boundary derived from attachment", "native Stokes theorem"],
        "nonidentifications": ["metric rank is not chain degree", "shell is not boundary", "categorical dimension is not volume dimension", "matching scalar parameters are not geometric equivalences"],
        "governing_rule": "freeze evidence, not ontology",
    }
    rdic["digest"] = digest(rdic)
    panel = {
        "schema": "Theory177-governance-panel-v1", "theory": 177,
        "work_range": [11473, 11728], "claim_count": 256,
        "governing_rule": "freeze evidence, not ontology",
        "phases": [{"name": name, "works": [first, last]} for name, first, last in PHASES],
        "contracts": {
            "baseline": {"path": BASELINE.name, "digest": baseline["digest"]},
            "higher_transfer": {"path": TRANSFER.name, "digest": transfer["digest"]},
            "K9_valuation": {"path": VALUATION.name, "digest": valuation["digest"]},
            "singular_projective": {"path": SINGULAR.name, "digest": singular["digest"]},
            "noncyclic_history": {"path": HISTORY.name, "digest": history["digest"]},
            "dual_chart": {"path": DUAL.name, "digest": dual["digest"]},
            "RDIC": {"path": RDIC.name, "digest": rdic["digest"]},
        },
        "scope_stops": [
            "regular cohomology does not imply a regular contraction gauge",
            "K9 does not prove arbitrary arity",
            "one lci degeneration is not singular relative Du Bois theory",
            "R(S3) is commutative although S3 is nonabelian",
            "atlas similarity is not a theorem",
            "radial response is not fractional directional geometry",
            "observer Stokes is not a native boundary",
            "external benchmark conjectures remain open",
        ],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "two_hundred_fifty_six_claims": panel["claim_count"] == 256,
        "twelve_disjoint_phases": len(PHASES) == 12 and all(PHASES[i][2] < PHASES[i + 1][1] for i in range(11)),
        "exact_work_range": PHASES[0][1] == 11473 and PHASES[-1][2] == 11728,
        "phase_counts_sum": sum(last - first + 1 for _name, first, last in PHASES) == 256,
        "forty_eight_RDIC_works": sum(last-first+1 for name,first,last in PHASES if name.startswith("RDIC")) == 48,
        "nine_parent_files_frozen": len(baseline["files"]) == 9 and all(len(row["sha256"]) == 64 for row in baseline["files"]),
        "two_RDIC_inputs_recorded": len(baseline["RDIC_inputs"]) == 2,
        "seven_contracts": len(panel["contracts"]) == 7,
        "six_rank_coordinates": len(rdic["typed_coordinates"]) == 6,
        "ten_exact_RDIC_targets": len(rdic["exact_targets"]) == 10,
        "four_open_RDIC_targets": len(rdic["open_targets"]) == 4,
        "eight_scope_stops": len(panel["scope_stops"]) == 8,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), baseline, transfer, valuation, singular, history, dual, rdic


def write_outputs(values):
    panel, baseline, transfer, valuation, singular, history, dual, rdic = values
    for path, value in ((PANEL, panel), (BASELINE, baseline), (TRANSFER, transfer),
                        (VALUATION, valuation), (SINGULAR, singular), (HISTORY, history),
                        (DUAL, dual), (RDIC, rdic)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=1, phase="governance", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        write_outputs(values)
    else:
        for path, value in zip((PANEL, BASELINE, TRANSFER, VALUATION, SINGULAR, HISTORY, DUAL, RDIC), values):
            assert json.loads(path.read_text()) == value
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
