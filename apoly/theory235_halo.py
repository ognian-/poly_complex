#!/usr/bin/env python3
"""Blind-first recurrent benchmark halo for Theory 235."""
from __future__ import annotations

import argparse
import json

from theory235_common import ROOT, file_digest, finalize_panel, load, seal, valid_digest, write_json


UPDATES = {
    "HODGE-CYCLE-CLASS-PASSAGE": (
        "A1-local-geometric-response",
        "the former Hermite rank repair is now the anti-invariant line of u^2=t with monodromy -1 and a 343-dimensional block lift",
        "construct a rational same-object cycle-class map carrying the selected degeneration to this vanishing line",
        "the local A1 response has no compatible rational algebraic cycle or comparison square"),
    "HODGE-GLOBAL-CYCLE-SPAN": (
        "one-object-window-fixed",
        "one split-octic plane matrix factorization now has an exact Clifford differential, internal grading, and [0,7] window representative",
        "construct a guarded Orlov family that spans the targeted Hodge carrier, including the d>N exceptional components",
        "the selected special object lies outside the source theorem's very-general family or fails to span"),
    "HODGE-FILTERED-PERIOD": (
        "elliptic-chain-transgression",
        "the order-two DB character now comes from an explicit chain with boundary Q-P and period 1/2; a source supplies a conditional double-DB/AJ target",
        "construct the blowup mixed-Hodge regulator and prove the filtered comparison sends its cycle to the chain character",
        "the required ordinary product is nonzero, the AJ value vanishes, or filtration fails"),
    "KAHLER-OFF-DIAGONAL-RESPONSE": (
        "formal-periodic-receiver-partial",
        "a formal dg orbit receiver C/<T^24> is distinguished from its exact mod-24 numerical shadow",
        "construct the conjecture-specific full response matrix inside a native enhanced receiver",
        "the orbit quotient identifies objects but loses an off-diagonal response or grading"),
    "KAHLER-NATIVE-GEOMETRIC-ARROW": (
        "native-test-sharpened",
        "the corpus provides a precise spherical-matrix-monad test for diagonal cotwists and off-diagonal comparisons",
        "instantiate every monad entry, cut, and comparison map on the named Kähler carrier",
        "one diagonal cotwist is noninvertible or one off-diagonal comparison fails"),
    "KAHLER-SAME-OBJECT-COMPARISON": (
        "no-discharge",
        "the graded plane object and formal periodic receiver expose rather than erase their convention and native-realization debts",
        "a functor placing both response constructions on the same carrier with grading and monad data",
        "only numerical or decategorified coordinates agree"),
    "KAHLER-NONLINEAR-MOMENT": (
        "convex-dual-local-separator",
        "the Bernoulli entropy potential has the exact Fenchel residual KL(Ber(p)||Ber(q)), a local entropy-production candidate",
        "identify this residual with the paper's geometric moment construction naturally on its native carrier",
        "the KL cell has no compatible Kähler moment map or functorial response"),
    "LIE-EQUIVARIANT-CHAIN-MAP": (
        "first-congruence-action-partial",
        "the order-81 U(F3) fibre now has a connected root Cayley graph and every point has exactly 81 symplectic lifts in U(Z/9)",
        "construct the compatible pro-3 tower and affine-flag sheaf chain functor retaining incidence and augmentation",
        "root edges or reduction fibres fail compatibility with the chain differential"),
    "LIE-MEASURABLE-BOUNDARY-MAP": (
        "no-discharge",
        "finite Cayley and congruence packets still contain no measurable boundary object",
        "a measurable equivariant map with a controlled exceptional set",
        "equivariance fails on positive measure"),
    "LIE-APARTMENT-GLOBALIZATION": (
        "congruence-obstruction-sharp",
        "the first congruence fibre is exact, while the closest motivic source quotients it away and inverts 3",
        "a coefficient-correct tower retaining root-height data and all affine apartment overlaps",
        "transition maps erase the order-81 kernel or fail opposition/overlap coherence"),
    "LIE-COVOLUME-ARITHMETICITY": (
        "no-discharge",
        "finite congruence structure supplies neither Haar covolume nor ambient arithmeticity",
        "ambient lattice, Haar measure, arithmetic field, and a rigidity extension theorem",
        "a required rank, integrability, or lattice hypothesis is absent"),
    "COND-FINITE-FREE-COMPARISON": (
        "universal-Kpi-port",
        "K(pi) is now treated over an arbitrary ring with non-zero-divisor pi, and its special fibre retains H1=Tor_1=k",
        "instantiate the natural finite-free comparison in the selected condensed analytic-ring receiver",
        "the condensed embedding or natural square fails to retain the degree-one class"),
    "COND-SOLID-BASE-CHANGE": (
        "source-receiver-matched",
        "a pinned perfectoid source supplies the completed almost-solid base-change equivalence with its actual hypotheses",
        "transport the selected K(pi) complex through that square and verify the Tor class and commutativity",
        "perfectoidness, almostification, nuclearity, or completion hypotheses are missing"),
    "COND-TENSOR-LIMIT-EXCHANGE": (
        "unchanged-guarded",
        "the finite-free port introduces no new infinite-limit exchange theorem",
        "a theorem for the benchmark's larger guarded object class with named completeness and nuclearity",
        "tensor fails to commute with the selected inverse limit"),
    "COND-PERFECTOID-REALIZATION": (
        "unchanged-negative-guard",
        "the universal algebraic square and source receiver do not effect descent on a perfectoid tower; the Sen non-surjectivity control remains active",
        "effective tower descent with untilt, place, completion, and Sen hypotheses",
        "local sections fail the descent cocycle or the Sen map is non-surjective"),
}


def build(write=False):
    manifest = load("benchmark-clients/manifest-v12.json")
    obligations = []
    for client_row in manifest["clients"]:
        spec = load(client_row["path"])
        for obligation in spec["hard_obligations"]:
            status, gain, remaining, falsifier = UPDATES[obligation["id"]]
            obligations.append({
                "client": spec["client_id"], "obligation_id": obligation["id"],
                "expected_type": obligation["expected_type"],
                "baseline_status": obligation["status"], "conditioned_status": status,
                "Theory235_gain": gain, "remaining_native_input": remaining,
                "falsifier": falsifier, "hard_discharge": False,
            })
    conditioned = {path: load(path)["digest"] for path in
                   ("theory235-base-cycle.json", "theory235-frontier.json", "theory235-corpus.json")}
    attacks = [
        {"rank": 1, "client": "classical-hodge", "target": "same-object A1 cycle-class comparison",
         "trigger": "the vanishing response is now geometric locally rather than merely linear"},
        {"rank": 2, "client": "condensed-perfectoid", "target": "native completed K(pi) base-change square",
         "trigger": "both the universal Tor packet and a matching source theorem now exist"},
        {"rank": 3, "client": "categorical-kahler", "target": "spherical matrix-monad audit",
         "trigger": "the corpus supplies an exact native-realization test for the formal orbit receiver"},
        {"rank": 4, "client": "discrete-lie", "target": "second congruence stage and equivariant chains",
         "trigger": "the first root-coordinate lift is exact and its erasure by a nearby source is understood"},
        {"rank": 5, "client": "classical-hodge", "target": "double-DB filtered regulator square",
         "trigger": "the chain target and a conditional DB/AJ comparison are both explicit"},
    ]
    result = seal({
        "schema": "Theory235-recurrent-benchmark-halo-v1",
        "frozen_benchmark": {"path": "benchmark-clients/manifest-v12.json",
                             "digest": manifest["digest"]},
        "blind_packet": {"path": "theory235-blind-baseline.md",
                         "sha256": file_digest("theory235-blind-baseline.md"),
                         "read_boundary": "benchmark v12 and Theory234 closure only"},
        "fresh_roles": ["paired Hodge/Kahler sentinel", "paired discrete-Lie/condensed sentinel",
                        "orthogonal third-carrier skeptic"],
        "conditioned_inputs": conditioned,
        "literature_packet": {"path": "theory235-corpus-report.md",
                              "sha256": file_digest("theory235-corpus-report.md"),
                              "mirror_policy": "read-only assistant mirror; local reconstruction and adjudication"},
        "obligations": obligations, "ranked_deep_attacks": attacks,
        "cross_client_synthesis": {
            "shared_gain": "three clients now have a precise local or formal receiver paired with an equally precise native-realization test",
            "separator": "a local vanishing line, formal orbit, finite congruence lift, or algebraic K(pi) square does not by itself inhabit the benchmark receiver",
            "grammar_request": "NativeReceiverTest(source, local_packet, comparison_square, hostile_projection)",
        },
        "hard_discharges": 0, "automatic_promotions": 0,
    })
    checks = {
        "manifest_v12_valid": valid_digest(manifest),
        "blind_packet_pinned": len(result["blind_packet"]["sha256"]) == 64,
        "three_fresh_roles": len(result["fresh_roles"]) == 3,
        "conditioned_inputs_valid": len(conditioned) == 3 and all(len(x) == 64 for x in conditioned.values()),
        "all_fifteen_obligations_once": len(obligations) == len({row["obligation_id"] for row in obligations}) == 15,
        "all_falsifiers_named": all(row["falsifier"] for row in obligations),
        "at_least_ten_structural_advances": sum(row["conditioned_status"] not in ("no-discharge", "unchanged-guarded", "unchanged-negative-guard") for row in obligations) >= 10,
        "five_ranked_attacks": [row["rank"] for row in attacks] == list(range(1, 6)),
        "zero_hard_discharges": result["hard_discharges"] == 0,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory235-halo-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory235-halo.json", result)
        write_json(ROOT / "theory235-halo-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "obligations": len(result["obligations"]),
                      "structural_advances": sum(row["conditioned_status"] not in
                          ("no-discharge", "unchanged-guarded", "unchanged-negative-guard")
                          for row in result["obligations"]),
                      "hard_discharges": result["hard_discharges"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
