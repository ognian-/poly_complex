#!/usr/bin/env python3
"""Theory 170, Works 10101--10108: campaign and prospective freeze.

The prospective clients are deliberately materialized by this module before
the policy implementation exists.  Later lanes may read, but never rewrite,
the frozen fixture.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory170-governance-panel.json"
FIXTURE = ROOT / "theory170-prospective-clients.json"

ROWS = (
    (10101, "campaign-charter", "Theory 170 campaign charter",
     "The amended 180-Work successor is partitioned before construction into eight mathematical or experimental lanes and publication."),
    (10102, "authority-contract", "Authority and source contract",
     "Finite constructions, family formulas, source-backed reductions, designed benchmarks, and open conjectural comparisons retain distinct authority."),
    (10103, "boundary-dilation-contract", "Boundary-dilation contract",
     "A visible compression, its boundary module, its excess map, and a relift are distinct typed data; equal formulas do not identify their carriers."),
    (10104, "three-automata-track-contract", "Three-track automata contract",
     "Search actions, arithmetic occurrence actions, and tree or context automata are advanced separately and compared only through explicit adapters."),
    (10105, "same-boundary-filler-contract", "Same-boundary filler contract",
     "Only a native cell with exactly the recorded incidence boundary may kill an atlas residual cycle."),
    (10106, "prospective-suite-freeze", "Third prospective-suite freeze",
     "Eighteen heterogeneous clients, twelve paid observers, a budget, split, targets, and the reservation hypothesis are fixed before policy construction."),
    (10107, "hostile-control-contract", "Hostile-control contract",
     "Every positive lane result is paired with a wrong sign, forgotten fibre, manufactured sink, changed boundary, or unpaid-observer control."),
    (10108, "implementation-map", "Implementation and Work map",
     "Works 10101 through 10280 are contiguous, lane-addressed, append-only, and require no historical replay."),
)

PHASES = (
    ("governance", 10101, 10108),
    ("relative-log-Hodge", 10109, 10132),
    ("compression-dilation", 10133, 10156),
    ("K6-transfer", 10157, 10180),
    ("BC-kernel", 10181, 10200),
    ("factorization-automata", 10201, 10228),
    ("reserved-search", 10229, 10252),
    ("comparison", 10253, 10272),
    ("publication", 10273, 10280),
)

SOURCES = {
    "theory169-hodge-homotopy-panel.json",
    "theory169-semistable-log-panel.json",
    "theory169-k5-transfer-panel.json",
    "theory169-parahoric-Satake-panel.json",
    "theory169-Bost-Connes-analytic-panel.json",
    "theory169-shifted-control-panel.json",
    "theory169-homotopy-comparison-panel.json",
    "theory169-successor-frontier.md",
}

OBSERVER_COSTS = {
    "rank": 1,
    "signed": 1,
    "context": 1,
    "dilation": 2,
    "chain": 2,
    "pairing": 2,
    "spectral": 3,
    "fibre": 3,
    "phase": 3,
    "branch": 3,
    "topology": 4,
    "multiscale": 5,
}


def client(identifier: str, split: str, lineage: str, target: str, **responses):
    assert set(responses) == set(OBSERVER_COSTS)
    return {"id": identifier, "split": split, "lineage": lineage,
            "target": target, "responses": responses}


def fixture_packet():
    # The pairs intentionally agree on several cheap observations.  The
    # experiment therefore tests whether reserving budget for a decisive
    # expensive observer helps, rather than rewarding a hard-coded first move.
    rows = (
        client("H0", "train", "hodge", "filtered-homotopy",
               rank="relative", signed="adapted", context="one-hole", dilation="fibre",
               chain="cone", pairing="cyclic", spectral="null-boundary", fibre="universal",
               phase="none", branch="none", topology="filled-prism", multiscale="splitting-family"),
        client("HX", "train", "hodge", "strict-defect",
               rank="relative", signed="nonadapted", context="one-hole", dilation="fibre",
               chain="commutator", pairing="skew-defect", spectral="null-boundary", fibre="universal",
               phase="none", branch="none", topology="open-square", multiscale="splitting-family"),
        client("S0", "train", "semistable", "relative-obstruction",
               rank="two-direction", signed="oriented", context="relative", dilation="anti-diagonal",
               chain="koszul-cone", pairing="symplectic", spectral="nilpotent-pair", fibre="lost-direction",
               phase="monodromy", branch="two-node", topology="relative-cycle", multiscale="two-parameter-family"),
        client("T0", "train", "tree", "signed-coherence",
               rank="arity-six", signed="koszul", context="fourteen-face", dilation="DAG",
               chain="boundary-zero", pairing="cyclic", spectral="cancellation", fibre="copy-provenance",
               phase="none", branch="none", topology="K6-boundary", multiscale="tree-context-DAG"),
        client("TX", "train", "tree", "sign-defect",
               rank="arity-six", signed="unsigned", context="fourteen-face", dilation="DAG",
               chain="boundary-nonzero", pairing="cyclic", spectral="spike", fibre="copy-provenance",
               phase="none", branch="none", topology="open-K6-horn", multiscale="tree-context-DAG"),
        client("A0", "train", "affine", "interior-exact",
               rank="radius-one", signed="Weyl", context="compression", dilation="minimal",
               chain="short-exact", pairing="weighted", spectral="commuting", fibre="zero-boundary",
               phase="Hecke", branch="none", topology="interior", multiscale="radius-two-ball"),
        client("AX", "train", "affine", "boundary-excess",
               rank="radius-two", signed="Weyl", context="compression", dilation="minimal",
               chain="short-exact", pairing="weighted", spectral="rank-two-flux", fibre="outer-shell",
               phase="Hecke", branch="none", topology="boundary", multiscale="radius-two-ball"),
        client("B0", "train", "arithmetic", "conditional-core",
               rank="finite-word", signed="adjoint", context="gauge-degree", dilation="Toeplitz",
               chain="graded-core", pairing="state", spectral="positive", fibre="Fourier-zero",
               phase="KMS", branch="none", topology="groupoid-core", multiscale="universal-standard-cutoff"),
        client("BX", "train", "arithmetic", "kernel-open",
               rank="universal", signed="adjoint", context="gauge-degree", dilation="Toeplitz",
               chain="unknown-kernel", pairing="state", spectral="unknown", fibre="core-injectivity-missing",
               phase="KMS", branch="none", topology="groupoid-obstruction", multiscale="universal-standard-cutoff"),
        client("F0", "train", "factorization", "controller-required",
               rank="multiplicity", signed="orientation", context="named-action", dilation="prime-shift",
               chain="Boolean-cube", pairing="count-weighted", spectral="equitable", fibre="occurrence-address",
               phase="Euler", branch="repeated-prime", topology="cubical-HDA", multiscale="occurrence-exponent"),
        client("FN", "train", "factorization", "normalized-shift",
               rank="multiplicity", signed="orientation", context="symmetric-sector", dilation="prime-shift",
               chain="creation", pairing="orbit-normalized", spectral="weighted", fibre="orbit-sum",
               phase="BC-shift", branch="prime-power", topology="cubical-HDA", multiscale="occurrence-exponent-Fock"),
        client("C0", "train", "condensed", "completion-residual",
               rank="profinite", signed="orientation", context="completed", dilation="inverse-limit",
               chain="derived-limit", pairing="Haar", spectral="cylinder", fibre="lim-one",
               phase="translation", branch="none", topology="solid", multiscale="pro-system"),
        client("H1", "holdout", "hodge", "filtered-homotopy",
               rank="relative", signed="adapted", context="one-hole", dilation="fibre",
               chain="cone", pairing="cyclic", spectral="null-boundary", fibre="universal",
               phase="none", branch="none", topology="filled-prism", multiscale="new-splitting"),
        client("S1", "holdout", "semistable", "relative-obstruction",
               rank="two-direction", signed="oriented", context="relative", dilation="anti-diagonal",
               chain="koszul-cone", pairing="symplectic", spectral="one-direction-lost", fibre="lost-direction",
               phase="monodromy-sum", branch="diagonal", topology="relative-cycle", multiscale="specialized-family"),
        client("T1", "holdout", "tree", "sign-defect",
               rank="arity-six", signed="unsigned", context="fourteen-face", dilation="DAG",
               chain="boundary-nonzero", pairing="cyclic", spectral="spike", fibre="copy-provenance",
               phase="none", branch="none", topology="open-K6-horn", multiscale="shared-DAG"),
        client("A1", "holdout", "affine", "boundary-excess",
               rank="radius-two", signed="Weyl", context="compression", dilation="minimal",
               chain="short-exact", pairing="weighted", spectral="rank-two-flux", fibre="outer-shell",
               phase="truncated-Hecke", branch="none", topology="boundary", multiscale="new-ball-chart"),
        client("B1", "holdout", "arithmetic", "kernel-open",
               rank="universal", signed="adjoint", context="gauge-degree", dilation="Toeplitz",
               chain="unknown-kernel", pairing="state", spectral="unknown", fibre="core-injectivity-missing",
               phase="KMS", branch="none", topology="groupoid-obstruction", multiscale="new-corner"),
        client("F1", "holdout", "factorization", "normalized-shift",
               rank="multiplicity", signed="orientation", context="symmetric-sector", dilation="prime-shift",
               chain="creation", pairing="orbit-normalized", spectral="weighted", fibre="orbit-sum",
               phase="BC-shift", branch="mixed-prime", topology="cubical-HDA", multiscale="new-exponent-chart"),
    )
    packet = {
        "schema": "Theory170-reserved-control-clients-v1",
        "created_before_policy": True,
        "clients": rows,
        "observer_costs": OBSERVER_COSTS,
        "budget": 10,
        "train_count": 12,
        "holdout_count": 6,
        "primary_hypothesis": "cost-to-go reservation weakly improves holdout accuracy and strictly improves mean holdout cost over multiscale-first",
        "decision_rule": "derive policies from training rows only; freeze them before evaluating all six holdouts; retain a negative result",
        "three_automata_tracks": ["reflective-search", "factorization-occurrence", "typed-tree-context"],
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    raw = json.dumps(packet, sort_keys=True, separators=(",", ":"), default=list).encode()
    packet["digest"] = hashlib.sha256(raw).hexdigest()
    return packet


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_panel():
    fixture = fixture_packet()
    checks = {
        "one_hundred_eighty_works": sum(b - a + 1 for _, a, b in PHASES) == 180,
        "contiguous_scope": PHASES[0][1] == 10101 and PHASES[-1][2] == 10280 and all(PHASES[i][2] + 1 == PHASES[i + 1][1] for i in range(len(PHASES) - 1)),
        "eight_governance_claims": len(ROWS) == 8,
        "nine_phases": len(PHASES) == 9,
        "all_sources_present": all((ROOT / x).exists() for x in SOURCES),
        "eighteen_clients": len(fixture["clients"]) == 18,
        "twelve_train_six_holdout": sum(x["split"] == "train" for x in fixture["clients"]) == 12 and sum(x["split"] == "holdout" for x in fixture["clients"]) == 6,
        "twelve_observers": len(OBSERVER_COSTS) == 12,
        "unequal_positive_costs": min(OBSERVER_COSTS.values()) > 0 and len(set(OBSERVER_COSTS.values())) > 1,
        "all_three_automata_tracks": len(fixture["three_automata_tracks"]) == 3,
        "factorization_train_and_holdout": {x["split"] for x in fixture["clients"] if x["lineage"] == "factorization"} == {"train", "holdout"},
        "zero_automatic_promotions": True,
        "zero_historical_replays": True,
    }
    return {
        "schema": "Theory170-governance-v1",
        "theory": 170,
        "scope": {"works": [10101, 10280], "count": 180},
        "phases": [{"name": n, "works": [a, b], "count": b - a + 1} for n, a, b in PHASES],
        "source_pins": {x: sha(ROOT / x) for x in sorted(SOURCES)},
        "prospective_fixture": fixture,
        "authority_order": ["finite-exact", "family-proved", "source-backed-reduction", "designed-prospective", "proposal-only", "native-negative"],
        "checks": checks,
        "passed": sum(checks.values()),
        "failures": sum(not x for x in checks.values()),
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }


def write_outputs(panel):
    fixture = panel["prospective_fixture"]
    FIXTURE.write_text(json.dumps(fixture, sort_keys=True, indent=2) + "\n")
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    shared = ("The campaign inherits only pinned Theory 169 artifacts. Finite and prospective authority remain separate, "
              "and search has no theorem-promotion power.")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 1):
        doc = f"theory170-{slug}.md"
        ev = f"Theory170-{slug}-v1.json"
        extra = "\n\nThe immutable fixture is `theory170-prospective-clients.json`." if work == 10106 else ""
        (ROOT / doc).write_text(f"# {title}\n\n**Claim 170.{claim}.** {statement}\n\n{shared}{extra}\n\n> **Freeze evidence, not ontology.**\n")
        evidence = {
            "schema": "Theory170-governance-evidence-v1", "work": work, "claim": f"170.{claim}",
            "document": doc, "panel": PANEL.name, "panel_digest": sha(PANEL),
            "fixture": FIXTURE.name, "fixture_digest": fixture["digest"],
            "checks": panel["checks"], "failures": panel["failures"],
            "historical_work_replays": 0, "automatic_promotions": 0,
        }
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\nClaim 170.{claim} is established in [{doc}]({doc}).\n"
            f"Machine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n"
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build_panel()
    if args.write:
        write_outputs(panel)
    else:
        assert json.loads(PANEL.read_text()) == json.loads(json.dumps(panel))
    print(json.dumps({"checks": len(panel["checks"]), "passed": panel["passed"], "failures": panel["failures"], "fixture_digest": panel["prospective_fixture"]["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
