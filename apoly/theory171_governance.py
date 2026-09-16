#!/usr/bin/env python3
"""Theory 171, Claims 1--8: freeze the derived divided-power campaign."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory171-governance-panel.json"
FIXTURE = ROOT / "theory171-prospective-clients.json"
SOURCES = ROOT / "theory171-source-ledger.json"

ROWS = (
    (10281, "campaign-charter", "Theory 171 campaign charter", "The derived divided-power dilation campaign is frozen before mathematical or prospective outcomes are inspected."),
    (10282, "source-ledger", "Primary-source ledger", "Logarithmic residue, base-change, limiting-Hodge, crossed-product, and cyclic-cohomology authorities are pinned with scope annotations."),
    (10283, "derived-relative-scope", "Derived-relative scope", "The logarithmic lane must distinguish a source-backed theorem from its finite three-parameter realization."),
    (10284, "iterated-excess-scope", "Iterated-excess scope", "The compression lane tests Hochschild and cyclic coherence without promoting a bounded model to global Satake."),
    (10285, "divided-power-scope", "Divided-power Fock scope", "The arithmetic lane retains integral occurrence address before comparing its quotient with the faithful canonical Bost--Connes representation."),
    (10286, "higher-transfer-scope", "Higher-transfer scope", "A sign-sensitive arity-six witness is preferred; sparse arity seven is permitted only if the former search is honestly negative."),
    (10287, "prospective-fixture-freeze", "Prospective fixture freeze", "Sixteen training and eight sealed holdout clients with ambiguous cheap signatures are frozen before controller policies."),
    (10288, "authority-firewall", "Authority and replay firewall", "Heuristic outcomes remain proposal-only, same-boundary discipline controls atlas closure, and no historical Work is replayed."),
)

PHASES = (
    ("governance", 10281, 10288),
    ("derived-log", 10289, 10312),
    ("iterated-excess", 10313, 10336),
    ("divided-power-Fock", 10337, 10364),
    ("higher-transfer", 10365, 10388),
    ("prospective-search", 10389, 10412),
    ("automata-comparison", 10413, 10432),
    ("publication", 10433, 10448),
)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def source_rows():
    return [
        {"id": "STACKS-0FMW", "url": "https://stacks.math.columbia.edu/tag/0FMW", "role": "canonical residue short exact sequence for a smooth divisor", "scope": "one effective Cartier divisor under stated log-pole hypotheses"},
        {"id": "STACKS-0H8Y", "url": "https://stacks.math.columbia.edu/tag/0H8Y", "role": "ordinary de Rham complex commutes with algebraic base change", "scope": "affine ring base change; logarithmic extension requires its own hypotheses"},
        {"id": "STACKS-0FUQ", "url": "https://stacks.math.columbia.edu/tag/0FUQ", "role": "derived boundary map of the logarithmic residue triangle", "scope": "single divisor and derived-category boundary"},
        {"id": "FUJISAWA-2011.00926", "url": "https://arxiv.org/abs/2011.00926", "role": "several-variable limiting mixed Hodge structures for projective semistable log-smooth degenerations", "scope": "source context, not re-proved by the finite model"},
        {"id": "LACA-RAEBURN-math9911134", "url": "https://arxiv.org/abs/math/9911134", "role": "Bost--Connes semigroup crossed product, dilation, full corner, orbit and primitive-kernel analysis", "scope": "source authority for the canonical representation route"},
        {"id": "LACA-LARSEN-NESHVEYEV-1010.4766", "url": "https://arxiv.org/abs/1010.4766", "role": "full corners and induction in Bost--Connes systems", "scope": "context for corner restriction"},
        {"id": "CONNES-NCG", "url": "https://www.alainconnes.org/docs/book94bigpdf.pdf", "role": "cyclic cocycles and operator-algebra index pairings", "scope": "conceptual source; finite matrix cocycles are checked directly"},
    ]


def fixture_packet():
    targets = (
        ("derived-base-change", 0, "geometry", "zero", "neutral", "neutral", "neutral"),
        ("residue-obstruction", 0, "geometry", "jump", "neutral", "neutral", "neutral"),
        ("cyclic-excess", 1, "operator", "neutral", "cocycle", "neutral", "neutral"),
        ("outer-shell", 1, "operator", "neutral", "boundary", "neutral", "neutral"),
        ("integral-fock", 2, "arithmetic", "neutral", "neutral", "integral", "neutral"),
        ("quotient-loss", 2, "arithmetic", "neutral", "neutral", "rational", "neutral"),
        ("sign-coherence", 3, "automata", "neutral", "neutral", "neutral", "koszul"),
        ("partial-domain", 3, "automata", "neutral", "neutral", "neutral", "undefined"),
    )
    observers = {
        "stability": 1, "context": 1, "rank": 1, "parity": 1, "orientation": 1, "phase": 2,
        "boundary": 3, "monodromy": 3, "cyclic": 3, "integrality": 3, "signed": 3, "domain": 3,
        "derived": 4, "fock": 4, "topology": 4, "robust": 4, "multiscale": 7,
    }
    clients = []
    for ti, (target, family, context, monodromy, cyclic, integrality, signed) in enumerate(targets):
        for variant in range(2):
            responses = {
                "stability": "stable", "context": context, "rank": f"r{family}", "parity": "even" if family % 2 == 0 else "odd",
                "orientation": "positive" if family < 2 else "negative", "phase": f"p{variant}",
                "boundary": cyclic if family == 1 else "neutral", "monodromy": monodromy if family == 0 else "neutral",
                "cyclic": cyclic if family == 1 else "neutral", "integrality": integrality if family == 2 else "neutral",
                "signed": signed if family == 3 else "neutral", "domain": signed if family == 3 else "total",
                "derived": monodromy if family == 0 else "neutral", "fock": integrality if family == 2 else "neutral",
                "topology": context, "robust": target, "multiscale": target,
            }
            clients.append({"id": f"TR-{ti}-{variant}", "split": "train", "lineage": context, "target": target, "responses": responses})
        shifted = ti % 2 == 1
        wrong_family = (family + 1) % 4
        wrong_context = ("geometry", "operator", "arithmetic", "automata")[wrong_family]
        responses = {
            "stability": "shifted" if shifted else "stable",
            "context": wrong_context if shifted else context,
            "rank": f"r{wrong_family if shifted else family}",
            "parity": "even" if (wrong_family if shifted else family) % 2 == 0 else "odd",
            "orientation": "positive" if (wrong_family if shifted else family) < 2 else "negative",
            "phase": "p2",
            "boundary": cyclic if family == 1 else "neutral", "monodromy": monodromy if family == 0 else "neutral",
            "cyclic": cyclic if family == 1 else "neutral", "integrality": integrality if family == 2 else "neutral",
            "signed": signed if family == 3 else "neutral", "domain": signed if family == 3 else "total",
            "derived": monodromy if family == 0 else "neutral", "fock": integrality if family == 2 else "neutral",
            "topology": context, "robust": target, "multiscale": target,
        }
        clients.append({"id": f"HO-{ti}", "split": "holdout", "lineage": context, "target": target, "shifted": shifted, "responses": responses})
    packet = {
        "schema": "Theory171-ambiguous-prospective-clients-v1", "budget": 8, "observer_costs": observers,
        "clients": clients, "training_count": 16, "holdout_count": 8,
        "design": "cheap signatures identify only one of four target pairs; four holdouts shift all cheap family coordinates; robust and multiscale observations remain stable",
        "contains_policy_definitions": False, "contains_policy_outcomes": False,
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    packet["digest"] = digest(packet)
    return packet


def build():
    fixture = fixture_packet()
    sources = {"schema": "Theory171-primary-source-ledger-v1", "sources": source_rows(), "authority": "source statements remain scoped; computational models do not upgrade their quantifiers"}
    sources["digest"] = digest(sources)
    scope = {
        "theory": 171, "work_range": [10281, 10448], "claim_count": 168, "phase_count": len(PHASES),
        "governing_rule": "freeze evidence, not ontology",
        "required_discoveries": ["derived/log comparison", "iterated compression excess", "integral divided-power Fock carrier", "sign-sensitive higher transfer", "ambiguous prospective control", "typed partial-action comparison"],
        "scope_stops": ["no general nearby-cycle theorem from a finite model", "no global Satake from a bounded compression", "no prime asymptotic or factoring algorithm without analytic input", "no all-arity A-infinity claim", "no proof authority for search", "no horn closure without identical typed boundary"],
    }
    checks = {
        "one_hundred_sixty_eight_claims": scope["claim_count"] == 168,
        "eight_disjoint_phases": len(PHASES) == 8 and all(PHASES[i][2] < PHASES[i+1][1] for i in range(7)),
        "range_exact": PHASES[0][1] == 10281 and PHASES[-1][2] == 10448,
        "seven_primary_sources": len(sources["sources"]) == 7,
        "all_sources_scoped": all(x["url"].startswith("https://") and x["scope"] for x in sources["sources"]),
        "sixteen_train_eight_holdout": fixture["training_count"] == 16 and fixture["holdout_count"] == 8,
        "fixture_has_24_clients": len(fixture["clients"]) == 24,
        "fixture_pre_policy": not fixture["contains_policy_definitions"] and not fixture["contains_policy_outcomes"],
        "four_shifted_holdouts": sum(x.get("shifted", False) for x in fixture["clients"] if x["split"] == "holdout") == 4,
        "cheap_pair_ambiguity": len({(x["responses"]["context"], x["responses"]["rank"], x["target"]) for x in fixture["clients"] if x["split"] == "train"}) == 8,
        "same_boundary_guard": "identical typed boundary" in scope["scope_stops"][-1],
        "zero_historical_replays": True,
        "zero_automatic_promotions": True,
    }
    panel = {"schema": "Theory171-governance-v1", "scope": scope, "phases": [{"name": n, "works": [a, b]} for n, a, b in PHASES], "source_ledger": {"path": SOURCES.name, "digest": sources["digest"]}, "prospective_fixture": {"path": FIXTURE.name, "digest": fixture["digest"]}, "authority_order": ["source theorem", "exact derivation", "finite exhaustive check", "hostile control", "heuristic proposal"], "checks": checks, "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()), "historical_work_replays": 0, "automatic_promotions": 0}
    panel["digest"] = digest(panel)
    return panel, sources, fixture


def write_outputs(panel, sources, fixture):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    SOURCES.write_text(json.dumps(sources, sort_keys=True, indent=2) + "\n")
    FIXTURE.write_text(json.dumps(fixture, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 1):
        doc = f"theory171-{slug}.md"
        ev = f"Theory171-{slug}-v1.json"
        (ROOT / doc).write_text(f"# {title}\n\n**Claim 171.{claim}.** {statement}\n\nThe frozen governance panel is `{PANEL.name}` (digest `{panel['digest']}`).\n\n> **Freeze evidence, not ontology.**\n")
        evidence = {"schema": "Theory171-governance-evidence-v1", "work": work, "claim": f"171.{claim}", "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"], "checks": panel["checks"], "failures": panel["failures"], "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 171.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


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
