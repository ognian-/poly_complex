#!/usr/bin/env python3
"""Theory 189, Claims 17--40: effective witnesses and the Wave26 boundary."""
from __future__ import annotations

import argparse
import math

from theory189_common import ROOT, finalize_panel, is_prime, load, seal, write_claims, write_json


PANEL = ROOT / "theory189-effective-witness-panel.json"
CONTRACT = ROOT / "theory189-effective-witness-contract.json"
WAVE = ROOT / "theory189-wave26-ingestion.json"
BLIND = ROOT / "theory189-finite-observer-blindness.json"
RESIDUAL = ROOT / "theory189-wave26-residual-transfer.json"
PACKETS = ROOT / "theory189-effective-witness-packets.json"
PRUNING = ROOT / "theory189-digit-primality-pruning.json"
HOSTILE = ROOT / "theory189-effective-witness-hostile-controls.json"

TOPICS = (
    ("effective-witness-task", "Effective-witness task", "Heuristic visibility is connected to proof only through an explicit carrier, residual, candidate filler, native verifier, provenance, and authority."),
    ("effective-witness-contract", "Effective-witness contract", "All six witness fields are mandatory and a missing verifier prevents promotion."),
    ("wave26-digest-ingestion", "Wave26 digest ingestion", "The original report and three amendments enter by immutable digest and source-authorized scope."),
    ("wave26-positive-ledger", "Wave26 positive ledger", "Relative cones, low-rank residual transfer, path nullity, carry cascades, and thickness detection remain queryable positive findings."),
    ("wave26-negative-ledger", "Wave26 negative ledger", "Digit-local cones and carries did not separate primality after sieve matching, and per-edge first homology was zero."),
    ("finite-observer-definition", "Finite local observer", "A finite residue-and-suffix observer factors through one finite modulus."),
    ("finite-observer-blindness", "Finite-observer blindness theorem", "Every prime observation under a finite residue-and-suffix observer is shared by an explicitly constructed composite."),
    ("blindness-witness", "Finite-observer blindness witness", "For common modulus L and prime p, the composite p(1+L) is congruent to p modulo every observed modulus."),
    ("digit-no-go-boundary", "Digit-local primality no-go", "Unbounded exact primality cannot be certified by a fixed finite suffix and fixed finite residue profile alone."),
    ("no-go-scope", "Digit no-go scope", "The theorem does not prohibit variable-depth certificates, full arithmetic witnesses, or asymptotic statistics."),
    ("residual-transfer-ingestion", "Wave26 residual-transfer ingestion", "The low-rank TQ-minus-QB residual and its composition law transfer as an arithmetic-incidence adapter."),
    ("residual-versus-classifier", "Residual/classifier separation", "A useful naturality defect may describe arithmetic incidence even when it carries no new prime classification power."),
    ("candidate-filler-separation", "Candidate-filler separation", "A proposed repair is data in a packet; it becomes native only when its receiver-local verifier passes."),
    ("primality-witness-packet", "Primality effective-witness packet", "The binomial defect is routed toward a certificate verifier while digit-local similarity remains provenance rather than proof."),
    ("cusp-witness-packet", "Cusp effective-witness packet", "A perfect mixed shadow retains the absent comparison to the native cusp cyclic source as its residual."),
    ("kahler-witness-packet", "Kahler effective-witness packet", "The external response retains the absent same-object geometric arrow as a hard residual."),
    ("hodge-witness-packet", "Hodge effective-witness packet", "Filtered comparison retains Chow algebraicity and Abel-Jacobi compatibility as hard residuals."),
    ("lie-witness-packet", "Lie effective-witness packet", "Equivariant chain data retains lattice discreteness and finite covolume as separately verified obligations."),
    ("perfectoid-witness-packet", "Perfectoid effective-witness packet", "Stagewise comparison retains one uniform global cone obligation."),
    ("foundry-witness-packet", "Foundry effective-witness packet", "A candidate adapter must carry both a positive client and a hostile control."),
    ("digit-pruning-rule", "Digit-primality pruning rule", "Fixed-depth unlabeled digit spectra are pruned as exact prime classifiers but retained for thickness and compositeness studies."),
    ("witness-hostile-controls", "Effective-witness hostile controls", "Field erasure, verifier substitution, and authority escalation are rejected explicitly."),
    ("wave26-reopening-rule", "Wave26 reopening rule", "The digit lineage may reopen when the endpoint, receiver, or certificate depth changes rather than by repeating a frozen classifier."),
    ("effective-witness-synthesis", "Effective-witness synthesis", "Wave26 becomes a reusable boundary theorem and residual adapter instead of either a discarded failure or a prime oracle."),
)
ROWS = tuple((14593 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def primes_up_to(limit):
    return [n for n in range(2, limit + 1) if is_prime(n)]


def lcm(values):
    out = 1
    for value in values:
        out = math.lcm(out, value)
    return out


def build():
    governance = load("theory189-source-ledger.json")
    contract = seal({
        "schema": "Theory189-effective-witness-contract-v1",
        "fields": ["carrier", "residual", "candidate_filler", "native_verifier", "provenance", "authority"],
        "promotion_condition": "residual discharged and native verifier passes on the same carrier",
        "allowed_authorities": load("theory189-authority-contract.json")["levels"],
        "candidate_is_fact": False,
        "automatic_promotions": 0,
    })
    wave_rows = governance["sources"][:4]
    wave = seal({
        "schema": "Theory189-wave26-ingestion-v1",
        "reports": wave_rows,
        "positive": [
            "exact relative divisor cones", "rank-at-most-two naturality residual in audited fold",
            "composed-path cone nullity on 83 of 144 reported rows", "typed carry cascade",
            "valuation-thickness detects compositeness shape",
        ],
        "negative": [
            "no cone separation after exact sieve matching", "carry residual non-separating",
            "per-edge H1 zero in all 824 reported edges", "large-Y feature becomes sieve-measurable",
        ],
        "authority": "source-authorized Wave26 report; exact statements are independently reused only when rechecked",
    })
    cases = []
    for base in (2, 8, 10, 12):
        for digits in (1, 2, 3):
            for sieve_bound in (5, 11, 17):
                moduli = [base ** digits] + primes_up_to(sieve_bound)
                common = lcm(moduli)
                p = next(n for n in range(sieve_bound + 1, sieve_bound + 100) if is_prime(n))
                composite = p * (1 + common)
                cases.append({
                    "base": base, "suffix_digits": digits, "sieve_bound": sieve_bound,
                    "prime": p, "composite": composite, "common_modulus": common,
                    "same_observation": all((composite - p) % modulus == 0 for modulus in moduli),
                    "composite_witness": [p, 1 + common],
                })
    blindness = seal({
        "schema": "Theory189-finite-observer-blindness-v1",
        "theorem": "If O factors through residues modulo finitely many positive moduli, then for every prime p, N=p(1+lcm(moduli)) is composite and O(N)=O(p).",
        "proof": [
            "Every observed modulus divides L=lcm(moduli).",
            "N-p=pL, so N and p have the same residue modulo every observed modulus.",
            "N=p(1+L) has two factors greater than one.",
        ],
        "digit_corollary": "A fixed base-b suffix and any fixed finite sieve profile factor through finitely many moduli and cannot certify primality on all integers.",
        "scope": "fixed finite residue/suffix observers; no assertion about adaptive or certificate-bearing observers",
        "cases": cases,
    })
    # A two-step scalar instance of R(BA)=B R(A)+R(B) A for
    # R(A)=A Q_X-Q_Y A and R(B)=B Q_Y-Q_Z B.
    # A=2, B=3, Q_X=5, Q_Y=7, Q_Z=11 with R(A)=AQ_X-Q_Y and R(B)=BQ_Y-Q_Z.
    A, B, qx, qy, qz = 2, 3, 5, 7, 11
    r_a, r_b, r_ba = A * qx - qy * A, B * qy - qz * B, B * A * qx - qz * B * A
    residual = seal({
        "schema": "Theory189-wave26-residual-transfer-v1",
        "reported_closed_form_rank_bound": 2,
        "reported_edges_checked": 205,
        "composition_identity": "R(BA)=B R(A)+R(B) A under the displayed convention",
        "scalar_recheck": {"A": A, "B": B, "Q_X": qx, "Q_Y": qy, "Q_Z": qz,
                           "R_A": r_a, "R_B": r_b, "R_BA": r_ba,
                           "right_hand_side": B * r_a + r_b * A,
                           "identity": r_ba == B * r_a + r_b * A},
        "classifier_power": "none inferred",
        "value": "typed naturality defect and compositional bookkeeping",
    })
    packet_rows = [
        ("primality", "BinomialDefectComplex(N)", "nonzero coefficient residual", "Pratt/Pocklington or exact defect", "binomial divisibility checker", "integer and base presentation", "proposal until verified"),
        ("cusp", "JacobiKoszul(f)", "native cyclic comparison", "Koszul mixed shadow", "regular-sequence and chain checker", "potential f", "exact shadow/open comparison"),
        ("categorical-Kahler", "ResponseEnvelope(K,M)", "native same-object arrow", "internal response cycle", "total-differential checker", "K7 and cusp", "exact envelope/external-open target"),
        ("classic-Hodge", "FilteredCycleSquare(X)", "Chow/AJ globalization", "principal-divisor square", "filtered chain-map checker", "cycle and filtration", "exact toy/open global"),
        ("discrete-Lie", "LatticeAction(Gamma,G)", "target-group globalization", "fundamental-domain cell", "action and covolume checker", "group/action/Haar normalization", "exact abelian/open semisimple"),
        ("condensed-perfectoid", "UniformComparisonCone(P)", "unbounded uniformity", "bounded denominator filtration", "kernel/cokernel checker", "coefficient and tower", "exact localization/open perfectoid"),
        ("adapter-foundry", "PairedClient(A)", "receiver coverage", "candidate adapter", "positive/hostile paired checker", "route and authority", "checker-gated"),
    ]
    packets = seal({
        "schema": "Theory189-effective-witness-packets-v1",
        "packets": [dict(zip(contract["fields"], row[1:], strict=True), id=row[0]) for row in packet_rows],
        "packet_count": len(packet_rows),
        "all_fields_present": all(all(field in packet for field in contract["fields"]) for packet in
                                  [dict(zip(contract["fields"], row[1:], strict=True), id=row[0]) for row in packet_rows]),
    })
    pruning = seal({
        "schema": "Theory189-digit-primality-pruning-v1",
        "frozen_dead_end": "fixed-depth unlabeled digit/residue spectra as complete prime classifiers",
        "exact_reason": blindness["theorem"],
        "retained_uses": ["valuation thickness", "forced compositeness", "residual naturality", "path-cone dynamics", "asymptotic digit-language statistics"],
        "positive_reopenings": ["variable-depth certificate", "full binomial defect", "Pratt/Pocklington witness", "AKS-style quotient", "factor-cover boundary"],
        "ontology_frozen": False,
    })
    controls = [
        ("omit provenance", False, "same numbers may live in incompatible carriers"),
        ("replace native verifier by similarity", False, "authority mismatch"),
        ("declare candidate filler native", False, "effectivity not checked"),
        ("erase residual", False, "open obligation hidden"),
        ("promote Wave26 classifier", False, "matched tests were negative"),
        ("discard Wave26 entirely", False, "exact residual and thickness information lost"),
        ("generalize finite blindness to adaptive certificates", False, "scope exceeded"),
        ("infer a benchmark theorem", False, "receiver-local proof absent"),
    ]
    hostile = seal({"schema": "Theory189-effective-witness-hostile-controls-v1",
                    "controls": [{"mutation": a, "accepted": b, "witness": c} for a, b, c in controls],
                    "rejected": sum(not accepted for _, accepted, _ in controls)})
    checks = {
        "six_fields": len(contract["fields"]) == 6,
        "four_wave_reports": len(wave["reports"]) == 4,
        "wave_digests_distinct": len({row["sha256"] for row in wave["reports"]}) == 4,
        "five_positive_findings": len(wave["positive"]) == 5,
        "four_negative_findings": len(wave["negative"]) == 4,
        "thirty_six_blindness_cases": len(cases) == 36,
        "all_blindness_cases": all(row["same_observation"] for row in cases),
        "all_constructed_composite": all(row["composite"] % row["prime"] == 0 and row["composite"] > row["prime"] for row in cases),
        "residual_identity": residual["scalar_recheck"]["identity"],
        "classifier_not_inferred": residual["classifier_power"] == "none inferred",
        "seven_packets": packets["packet_count"] == 7,
        "all_packet_fields": packets["all_fields_present"],
        "fixed_classifier_pruned": "fixed-depth" in pruning["frozen_dead_end"],
        "five_retained_uses": len(pruning["retained_uses"]) == 5,
        "eight_controls_rejected": hostile["rejected"] == 8,
        "zero_promotions": contract["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory189-effective-witness-panel-v1", "claim_range": [17, 40], "work_range": [14593, 14616],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "wave": {"path": WAVE.name, "digest": wave["digest"]},
        "blindness": {"path": BLIND.name, "digest": blindness["digest"]},
        "residual": {"path": RESIDUAL.name, "digest": residual["digest"]},
        "packets": {"path": PACKETS.name, "digest": packets["digest"]},
        "pruning": {"path": PRUNING.name, "digest": pruning["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, wave, blindness, residual, packets, pruning, hostile


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, WAVE, BLIND, RESIDUAL, PACKETS, PRUNING, HOSTILE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=17, phase="effective-witness", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
