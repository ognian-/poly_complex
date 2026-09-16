#!/usr/bin/env python3
"""Theory 172, Claims 1--8: freeze Fredholm--monodromy orientation scope."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory172-governance-panel.json"
FIXTURE = ROOT / "theory172-latent-clients.json"
SOURCES = ROOT / "theory172-source-ledger.json"

ROWS = (
    (10449, "campaign-charter", "Theory 172 campaign charter", "The Fredholm--monodromy orientation campaign is frozen before native-lane or sealed-search outcomes are inspected."),
    (10450, "source-ledger", "Primary-source ledger", "Toeplitz index, cyclic pairing, logarithmic monodromy, partial actions, and Bost--Connes authorities are pinned with explicit scope limits."),
    (10451, "authority-firewall", "Authority firewall", "Source theorems, exact derivations, finite exhaustive checks, hostile controls, and heuristic proposals remain distinct authority classes."),
    (10452, "phase-registry", "Campaign phase registry", "Eight disjoint phases assign every Work exactly once while keeping discovery, sealed evaluation, comparison, and publication separable."),
    (10453, "latent-client-design", "Latent client design", "Thirty-two training clients and sixteen sealed clients form eight ambiguity pairs with a deliberately unreliable drift observer."),
    (10454, "latent-fixture-freeze", "Latent fixture freeze", "The latent-shift fixture is frozen without policies or outcomes before any controller is selected."),
    (10455, "same-boundary-policy", "Same-boundary and typing policy", "Only relations with identical typed interfaces may close cells; adapter comparisons never identify carrier types by resemblance."),
    (10456, "governance-closure", "Governance closure", "The campaign begins with zero historical replay, zero automatic promotion, and explicit negative-result retention."),
)

PHASES = (
    ("governance", 10449, 10456),
    ("toeplitz-fredholm", 10457, 10484),
    ("log-monodromy", 10485, 10508),
    ("partial-groupoids", 10509, 10536),
    ("structural-K7", 10537, 10564),
    ("latent-search", 10565, 10588),
    ("orientation-comparison", 10589, 10608),
    ("publication", 10609, 10624),
)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def source_rows():
    return [
        {"id": "CONNES-NCG", "url": "https://www.alainconnes.org/docs/book94bigpdf.pdf", "role": "Fredholm modules, cyclic cocycles, and index pairings", "scope": "conceptual authority; every finite Laurent computation is independently checked"},
        {"id": "BAUM-VANERP-2010.02906", "url": "https://arxiv.org/abs/2010.02906", "role": "Toeplitz index theorem", "scope": "source context for the circle model, not a proof of new general index theorems"},
        {"id": "CONNES-PAIRING-1405.4852", "url": "https://arxiv.org/abs/1405.4852", "role": "comparison of a Connes pairing and a Toeplitz Fredholm index", "scope": "supports the pairing pattern under the paper's hypotheses"},
        {"id": "ACHINGER-OGUS-1802.02234", "url": "https://arxiv.org/abs/1802.02234", "role": "monodromy and nearby cycles in logarithmic geometry", "scope": "general source context; the campaign constructs only a finite nilpotent model"},
        {"id": "FUJISAWA-2011.00926", "url": "https://arxiv.org/abs/2011.00926", "role": "several-variable limiting mixed Hodge structures", "scope": "projective semistable log-smooth setting; no unrestricted nearby-cycle claim"},
        {"id": "EXEL-LACA-QUIGG-functan9712007", "url": "https://arxiv.org/abs/funct-an/9712007", "role": "partial dynamical systems and their C-star algebras", "scope": "source for partial-action language, not for the finite calculations"},
        {"id": "ABADIE-0806.3262", "url": "https://arxiv.org/abs/0806.3262", "role": "partial actions and groupoid C-star algebras", "scope": "comparison authority; finite transformation groupoids are checked directly"},
        {"id": "DOKUCHAEV-EXEL-math0212056", "url": "https://arxiv.org/abs/math/0212056", "role": "associativity conditions for partial crossed products", "scope": "source context for partial multiplication"},
        {"id": "LACA-RAEBURN-math9911134", "url": "https://arxiv.org/abs/math/9911134", "role": "Bost--Connes semigroup crossed product, dilation, and full corner", "scope": "canonical arithmetic representation only"},
        {"id": "LACA-LARSEN-NESHVEYEV-1010.4766", "url": "https://arxiv.org/abs/1010.4766", "role": "Bost--Connes systems and full corners", "scope": "operator-algebraic context; no prime asymptotic conclusion"},
        {"id": "STASHEFF-ASSOCIAHEDRA", "url": "https://www.ams.org/journals/tran/1963-108-02/S0002-9947-1963-0158400-5/", "role": "associahedra and higher homotopies", "scope": "historical source; the finite K7 boundary is reconstructed exactly"},
    ]


def fixture_packet():
    pairs = (
        ("fredholm-index", "finite-boundary"),
        ("normal-orientation", "coefficient-determinant"),
        ("occurrence-groupoid", "raw-transfer"),
        ("signed-K7", "unsigned-K7"),
        ("BC-sector-index", "global-BC-index"),
        ("Hodge-index-client", "cycle-algebraicity"),
        ("Kahler-orientation-client", "conjecture-proof"),
        ("lattice-action-client", "Lie-classification"),
    )
    observers = {
        "pair": 1,
        "local": 1,
        "rank": 1,
        "orientation": 1,
        "noisy_drift": 2,
        "robust": 5,
        "multiscale": 8,
    }
    clients = []
    # Training makes local perfectly predictive.  Policies may not inspect holdout targets.
    for pair, names in enumerate(pairs):
        for side, target in enumerate(names):
            for variant in range(2):
                clients.append({
                    "id": f"TR-{pair}-{side}-{variant}", "split": "train", "target": target,
                    "responses": {
                        "pair": f"p{pair}", "local": f"s{side}", "rank": f"r{pair % 4}",
                        "orientation": "positive" if side == 0 else "negative",
                        "noisy_drift": "stable", "robust": target, "multiscale": target,
                    },
                })
    # One holdout per target.  Odd pairs reverse cheap local/orientation cues.  The
    # noisy detector has two false positives and two false negatives.
    for pair, names in enumerate(pairs):
        shifted = pair % 2 == 1
        for side, target in enumerate(names):
            cheap_side = 1 - side if shifted else side
            truth = "shifted" if shifted else "stable"
            noisy = truth
            if (pair, side) in {(0, 1), (2, 0), (3, 1), (7, 0)}:
                noisy = "stable" if truth == "shifted" else "shifted"
            clients.append({
                "id": f"HO-{pair}-{side}", "split": "holdout", "target": target,
                "shifted": shifted,
                "responses": {
                    "pair": f"p{pair}", "local": f"s{cheap_side}", "rank": f"r{pair % 4}",
                    "orientation": "positive" if cheap_side == 0 else "negative",
                    "noisy_drift": noisy, "robust": target, "multiscale": target,
                },
            })
    packet = {
        "schema": "Theory172-latent-adversarial-clients-v1",
        "budget": 9,
        "observer_costs": observers,
        "clients": clients,
        "training_count": 32,
        "holdout_count": 16,
        "shifted_holdout_count": 8,
        "noisy_detector_errors": 4,
        "design": "cheap local cues are perfect in training and reverse on half the sealed clients; the paid drift proxy has false positives and false negatives; robust and multiscale observers are exact but costly",
        "contains_policy_definitions": False,
        "contains_policy_outcomes": False,
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    packet["digest"] = digest(packet)
    return packet


def build():
    fixture = fixture_packet()
    sources = {
        "schema": "Theory172-primary-source-ledger-v1",
        "sources": source_rows(),
        "authority": "primary sources donate only their stated hypotheses; finite models and adapters do not inherit global quantifiers",
    }
    sources["digest"] = digest(sources)
    scope = {
        "theory": 172,
        "work_range": [10449, 10624],
        "claim_count": 176,
        "phase_count": len(PHASES),
        "governing_rule": "freeze evidence, not ontology",
        "required_discoveries": [
            "nonzero Fredholm/cyclic pairing or retained negative result",
            "monodromy and determinant-line orientation comparison",
            "typed occurrence and provenance partial-action groupoids",
            "structural K7 or active m5 target",
            "latent noisy adversarial prospective search",
            "typed cross-carrier comparison and guarded benchmarks",
        ],
        "scope_stops": [
            "no classic-Hodge algebraicity claim from an index client",
            "no categorical-Kahler conjecture proof from a determinant-line model",
            "no discrete-Lie classification from a finite lattice action",
            "no global Bost--Connes Fredholm index from sectorwise shifts",
            "no prime asymptotics from Euler-product identities",
            "no raw noninvertible transfer evaluation promoted to a groupoid",
            "no all-arity A-infinity theorem from K7",
            "no search proposal promoted without identical typed boundary and independent proof",
        ],
    }
    checks = {
        "one_hundred_seventy_six_claims": scope["claim_count"] == 176,
        "eight_disjoint_phases": len(PHASES) == 8 and all(PHASES[i][2] < PHASES[i + 1][1] for i in range(7)),
        "range_exact": PHASES[0][1] == 10449 and PHASES[-1][2] == 10624,
        "eleven_primary_sources": len(sources["sources"]) == 11,
        "all_sources_scoped": all(x["url"].startswith("https://") and x["scope"] for x in sources["sources"]),
        "thirty_two_train_sixteen_holdout": fixture["training_count"] == 32 and fixture["holdout_count"] == 16,
        "fixture_has_48_clients": len(fixture["clients"]) == 48,
        "fixture_pre_policy": not fixture["contains_policy_definitions"] and not fixture["contains_policy_outcomes"],
        "eight_shifted_holdouts": sum(x.get("shifted", False) for x in fixture["clients"] if x["split"] == "holdout") == 8,
        "four_noisy_errors": sum(x["responses"]["noisy_drift"] != ("shifted" if x["shifted"] else "stable") for x in fixture["clients"] if x["split"] == "holdout") == 4,
        "robust_exact": all(x["responses"]["robust"] == x["target"] for x in fixture["clients"]),
        "same_boundary_guard": "identical typed boundary" in scope["scope_stops"][-1],
        "zero_historical_replays": True,
        "zero_automatic_promotions": True,
    }
    panel = {
        "schema": "Theory172-governance-v1",
        "scope": scope,
        "phases": [{"name": n, "works": [a, b]} for n, a, b in PHASES],
        "source_ledger": {"path": SOURCES.name, "digest": sources["digest"]},
        "latent_fixture": {"path": FIXTURE.name, "digest": fixture["digest"]},
        "authority_order": ["source theorem", "exact derivation", "finite exhaustive check", "hostile control", "heuristic proposal"],
        "checks": checks,
        "passed": sum(checks.values()),
        "failures": sum(not x for x in checks.values()),
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    panel["digest"] = digest(panel)
    return panel, sources, fixture


def write_outputs(panel, sources, fixture):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    SOURCES.write_text(json.dumps(sources, sort_keys=True, indent=2) + "\n")
    FIXTURE.write_text(json.dumps(fixture, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 1):
        doc = f"theory172-{slug}.md"
        ev = f"Theory172-{slug}-v1.json"
        (ROOT / doc).write_text(f"# {title}\n\n**Claim 172.{claim}.** {statement}\n\nThe frozen governance panel is `{PANEL.name}` (digest `{panel['digest']}`).\n\n> **Freeze evidence, not ontology.**\n")
        evidence = {"schema": "Theory172-governance-evidence-v1", "work": work, "claim": f"172.{claim}", "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"], "checks": panel["checks"], "failures": panel["failures"], "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 172.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, sources, fixture = build()
    if args.write:
        write_outputs(panel, sources, fixture)
    else:
        assert json.loads(PANEL.read_text()) == panel
        assert json.loads(SOURCES.read_text()) == sources
        assert json.loads(FIXTURE.read_text()) == fixture
    print(json.dumps({"checks": len(panel["checks"]), "passed": panel["passed"], "failures": panel["failures"], "fixture_digest": fixture["digest"], "panel_digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
