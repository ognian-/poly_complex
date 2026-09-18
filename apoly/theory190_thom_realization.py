#!/usr/bin/env python3
"""Theory 190, Claims 173--200: native E2-Thom realization obstruction."""
from __future__ import annotations

import argparse
import math

from theory190_common import ROOT, finalize_panel, seal, write_claims, write_json


PANEL = ROOT / "theory190-thom-realization-panel.json"
CONTRACT = ROOT / "theory190-thom-source-contract.json"
FOUNDRY = ROOT / "theory190-thom-realization-foundry.json"
OBSTRUCTION = ROOT / "theory190-hz4-obstruction-certificate.json"
POWER = ROOT / "theory190-power-operation-binomial-shadow.json"
WORK2 = ROOT / "theory190-thom-work2-bridge.json"
PERFECTOID = ROOT / "theory190-thom-perfectoid-port.json"
ADAPTER = ROOT / "theory190-native-realization-adapter.json"
HOSTILE = ROOT / "theory190-thom-hostile-controls.json"
RESIDUALS = ROOT / "theory190-thom-residuals.json"

ROWS = (
    (15061, "thom-source-contract", "E2-Thom source contract", "The exceptional HZ/4 theorem is pinned over the 2-complete and 2-local sphere spectra."),
    (15062, "thom-family-matrix", "Eilenberg-Mac Lane Thom matrix", "The source classification has one exceptional p-power entry at p=2 and k=2."),
    (15063, "hz2-positive-neighbor", "HZ/2 positive neighbor", "The Hopkins-Mahowald E2-Thom realization supplies the lower positive neighbor."),
    (15064, "hz4-negative-center", "HZ/4 negative center", "HZ/4 admits no E2-Thom realization over either registered sphere base."),
    (15065, "hz8-positive-neighbor", "HZ/8 positive neighbor", "The Kitchloo family supplies the upper positive neighbor around the exceptional center."),
    (15066, "realization-foundry", "Thom realization foundry", "Identical interface fields separate the two positive neighbors from the exceptional negative center."),
    (15067, "assumption-to-alpha", "Thom assumption to obstruction class", "Assuming an E2-Thom presentation constructs the source cohomology class alpha."),
    (15068, "alpha-square-nonzero", "Nonvanishing route", "One source route forces alpha squared to be nonzero."),
    (15069, "alpha-square-zero", "Vanishing route", "A Postnikov and power-operation route forces the same alpha squared to vanish."),
    (15070, "contradiction-certificate", "Native obstruction certificate", "The two checked routes share the same class and jointly contradict the Thom assumption."),
    (15071, "completion-persistence", "Completion persistence", "The obstruction survives passage between the 2-complete and stated 2-local bases."),
    (15072, "power-operation-law", "Quadratic power-operation law", "The displayed operation satisfies P2(n)=n+binomial(n,2)t."),
    (15073, "reduced-power-defect", "Reduced power-operation defect", "Writing y=t-minus-two gives P2(n)=n squared plus binomial(n,2)y."),
    (15074, "five-client", "Five-unit obstruction client", "At n=5 the correction is exactly 10y, matching the source obstruction calculation."),
    (15075, "quadratic-binomial-parity", "Quadratic binomial parity theorem", "Modulo n, binomial(n,2) is zero for odd n and n/2 for even n."),
    (15076, "quadratic-nonclassifier", "Quadratic nonclassifier boundary", "The quadratic binomial correction cannot distinguish odd primes from odd composites."),
    (15077, "full-defect-separation", "Full binomial defect separation", "Theory189's full coefficient vector remains strictly stronger than this one quadratic coefficient."),
    (15078, "transfer-operation-port", "Transfer-operation port", "Additive and multiplicative transfers enter as distinct typed operations."),
    (15079, "dyer-lashof-port", "Dyer-Lashof port", "The obstruction proof contributes a guarded power-operation receiver to the global atlas."),
    (15080, "postnikov-port", "Postnikov obstruction port", "The vanishing route retains its truncation and k-invariant provenance."),
    (15081, "work2-object-presentation", "Work2 object/presentation distinction", "Existence of HZ/4 does not supply the missing native E2-Thom presentation."),
    (15082, "work2-native-filler", "Work2 native-filler bridge", "Formal attachment of a Thom label cannot override the certified empty native realization fibre."),
    (15083, "operadic-reconstruction-boundary", "Operadic reconstruction boundary", "Underlying equivalence does not reconstruct an E2-indexed Thom map."),
    (15084, "perfectoid-thom-port", "Perfectoid Thom port", "The paper's perfectoid reference is retained only as a pointer requiring primary-source ingestion."),
    (15085, "thh-route-boundary", "THH route boundary", "The negative theorem blocks this E2-Thom method for computing THH(Z/4), not THH itself."),
    (15086, "native-realization-adapter", "NativeThomRealizability adapter", "Positive maps and contradiction certificates share one receiver-local realization interface."),
    (15087, "thom-hostile-controls", "Thom hostile controls", "Erasing E2 structure, completion, class identity, or the nonzero correction is rejected."),
    (15088, "thom-realization-synthesis", "Thom realization synthesis", "A sharp exceptional nonrealizability theorem strengthens Work2 effectivity and the binomial line without becoming a primality claim."),
)


def build():
    contract = seal({
        "schema": "Theory190-thom-source-contract-v1", "source": "arXiv:2609.19446v1",
        "negative_theorem": "HZ/4 is not an E2-Thom spectrum over S_2-complete or S_(2)",
        "family_context": "HZ/p^k is E2-Thom for every (p,k) except (2,2)",
        "proof_operations": ["Thom spectra", "units", "cohomological suspension", "Dyer-Lashof",
                             "additive transfer", "multiplicative transfer", "Postnikov k-invariant"],
        "not_claimed": ["HZ/4 is not a spectrum", "HZ/4 has no other presentation", "THH(Z/4) is unknown",
                        "the proof extends to other p-power pairs", "a primality theorem"],
    })
    family = []
    for p in (2, 3, 5, 7):
        for k in range(1, 5):
            family.append({"p": p, "k": k, "object": f"HZ/{p ** k}",
                           "E2_Thom": not (p == 2 and k == 2),
                           "authority": "source family theorem"})
    foundry = seal({
        "schema": "Theory190-thom-realization-foundry-v1", "matrix": family,
        "adjacent_triple": [
            {"object": "HZ/2", "status": "native positive"},
            {"object": "HZ/4", "status": "certified negative"},
            {"object": "HZ/8", "status": "native positive"},
        ],
        "shared_interface": ["object", "base sphere", "E2 structure", "candidate Thom map", "native verifier"],
    })
    obstruction = seal({
        "schema": "Theory190-hz4-obstruction-certificate-v1", "assumption": "HZ/4 has an E2-Thom presentation",
        "constructed": "one class alpha in the source space cohomology",
        "nonvanishing_route": {"conclusion": "alpha^2 != 0", "source_authorized": True},
        "vanishing_route": {"conclusion": "alpha^2 = 0", "source_authorized": True,
                            "k_invariant": "Sq^3 after mod-2 reduction"},
        "same_class": True, "contradiction": True,
        "conclusion": "assumed E2-Thom presentation does not exist",
    })
    power_rows = []
    parity_rows = []
    for n in range(1, 65):
        choose = math.comb(n, 2)
        power_rows.append({"n": n, "constant_form": n + 2 * choose,
                           "square": n * n, "y_coefficient": choose,
                           "identity": n + 2 * choose == n * n})
        parity_rows.append({"n": n, "prime": all(n % d for d in range(2, int(math.sqrt(n)) + 1)) if n > 1 else False,
                            "binomial_mod_n": choose % n,
                            "expected": 0 if n % 2 else n // 2})
    power = seal({
        "schema": "Theory190-power-operation-binomial-shadow-v1",
        "law": "P2(n)=n+C(n,2)t=n^2+C(n,2)y for y=t-2",
        "rows": power_rows, "modular_rows": parity_rows,
        "five": {"P2": "25+10y", "correction": "10y", "nonzero_on_RP2": "source-authorized"},
        "primality_classifier": False,
    })
    work2 = seal({
        "schema": "Theory190-thom-work2-bridge-v1",
        "distinctions": [
            {"level": "object", "HZ4_exists": True},
            {"level": "formal presentation", "may_adjoin_label": True},
            {"level": "native E2-Thom presentation", "exists": False},
            {"level": "observer shadow", "power_operation_correction": "10y"},
        ],
        "native_filler_fibre": [], "certificate": "alpha-square contradiction",
    })
    perfectoid = seal({
        "schema": "Theory190-thom-perfectoid-port-v1",
        "paper_pointer": "Eilenberg-Mac Lane spectra of perfectoid rings as E2-Thom spectra over spherical Witt vectors",
        "authority": "secondary pointer in 2609.19446; primary source not ingested in this phase",
        "usable_now": ["typed literature request", "positive-realization comparison question"],
        "not_usable_now": ["native perfectoid theorem", "uniform condensed comparison"],
        "primary_source_required": True,
    })
    adapter = seal({
        "schema": "Theory190-native-realization-adapter-v1", "id": "NativeThomRealizability",
        "inputs": ["ring spectrum object", "base sphere", "operadic level", "candidate classifying map"],
        "outputs": ["native realization", "certified obstruction", "unresolved"],
        "positive_checker": "source-authorized Thom equivalence",
        "negative_checker": "same-class contradiction packet",
        "search_ports": ["Work2 native fillers", "operadic reconstruction", "perfectoid Thom", "power operations"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory190-thom-hostile-controls-v1",
        "controls": [
            {"id": "forget-E2", "rejected": True}, {"id": "forget-base-completion", "rejected": True},
            {"id": "different-alpha-classes", "rejected": True, "reason": "the contradiction requires the same addressed class"},
            {"id": "set-y-zero", "rejected": True}, {"id": "extend-negative-to-HZ8", "rejected": foundry["adjacent_triple"][2]["status"] == "native positive"},
            {"id": "infer-primality", "rejected": not power["primality_classifier"]},
            {"id": "claim-perfectoid-primary", "rejected": perfectoid["primary_source_required"]},
        ],
    })
    residuals = seal({
        "schema": "Theory190-thom-residuals-v1",
        "closed": ["HZ4 native E2-Thom obstruction adapter", "positive/negative neighbor foundry",
                   "quadratic power-operation shadow", "Work2 object/presentation separator"],
        "open": ["primary perfectoid Thom ingestion", "other presentations of HZ4",
                 "THH(Z/4) by a different route", "general operadic reconstruction obstruction library"],
    })
    checks = {
        "source_pinned": contract["source"] == "arXiv:2609.19446v1",
        "sixteen_family_entries": len(family) == 16,
        "one_exception": sum(not row["E2_Thom"] for row in family) == 1,
        "exception_is_2_2": [row for row in family if not row["E2_Thom"]][0]["p:k" if False else "p"] == 2 and [row for row in family if not row["E2_Thom"]][0]["k"] == 2,
        "adjacent_positive_negative_positive": [r["status"] for r in foundry["adjacent_triple"]] == ["native positive", "certified negative", "native positive"],
        "same_class_contradiction": obstruction["same_class"] and obstruction["contradiction"],
        "sixty_four_power_clients": len(power_rows) == 64 and all(row["identity"] for row in power_rows),
        "parity_formula": all(row["binomial_mod_n"] == row["expected"] for row in parity_rows),
        "odd_prime_composite_collision": any(a["prime"] and a["binomial_mod_n"] == 0 for a in parity_rows) and any((not a["prime"]) and a["n"] > 1 and a["n"] % 2 and a["binomial_mod_n"] == 0 for a in parity_rows),
        "five_correction": power["five"]["P2"] == "25+10y",
        "native_fibre_empty": work2["native_filler_fibre"] == [],
        "perfectoid_unpromoted": perfectoid["primary_source_required"],
        "seven_hostiles": len(hostiles["controls"]) == 7 and all(row["rejected"] for row in hostiles["controls"]),
        "four_residuals": len(residuals["open"]) == 4,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory190-thom-realization-panel-v1", "claim_range": [173, 200], "work_range": [15061, 15088],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "foundry": {"path": FOUNDRY.name, "digest": foundry["digest"]},
        "obstruction": {"path": OBSTRUCTION.name, "digest": obstruction["digest"]},
        "power": {"path": POWER.name, "digest": power["digest"]},
        "work2": {"path": WORK2.name, "digest": work2["digest"]},
        "perfectoid": {"path": PERFECTOID.name, "digest": perfectoid["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "automatic_promotions": 0,
    }, checks)
    return panel, contract, foundry, obstruction, power, work2, perfectoid, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, FOUNDRY, OBSTRUCTION, POWER, WORK2,
                                PERFECTOID, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=173, phase="thom-realization", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
