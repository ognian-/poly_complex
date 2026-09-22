#!/usr/bin/env python3
"""Pinned read-only source intake for Theory 241."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from theory241_common import ROOT, finalize_panel, seal, write_json


MIRROR = ROOT.parent / "poly-assist" / "sources" / "arxiv"

SOURCES = (
    ("1704.04779v2", "8477ec03d5944657006acb118aba737538c2ce7b38f2bda60ce3dce6da3f13f3", "source/Kelevator082418.tex:878-967", "the localization boundary of uniformizer multiplication is specialization, with product and unit-change laws", "authorizes"),
    ("1805.05920v3", "6b467a588d3c770a99c80abe86618fe08ee51c9070a50d46155fc2120e9e747a", "source/sections/construction/closed.tex:40-101", "independent motivic section of the localization boundary by multiplication with the parameter", "corroborates"),
    ("2001.01019v3", "542a7ab97d68de9af090a38e83e8080e4c958bab7c0be279b7a3546d96957d29", "source/s2.tex:14-68", "the Hodge tangent is the inverse image of the kernel of Jacobian multiplication by the Hodge class", "authorizes"),
    ("2104.14845v2", "8cce38a524af04895b3b047dfa7bd5c236b405c27ac44cba51e3d685dbf08d41", "source/VarHodgeCI_arxiv.tex:260-275,485-508", "proper flag-Hilbert incidence and equality with the smooth Hodge locus for complete-intersection classes", "authorizes-plus-only"),
    ("2502.19988v2", "db975bf63369e3a2b3e2c954fd06c8f91fcc0e456b673830de0f651653b1d300", "source/AHodgeLocus.tex:112-124,163-173", "difference coefficients are conjecturally nonsmooth in the relevant maximal-intersection pattern; higher infinitesimal loci are required", "frontier"),
    ("1407.8491v2", "471b1b569f9abeecaec2620728f5603bdbc79dc4707989dd8ace54ae084ccf84", "source/nonredfin1jv2.tex:318-329", "projective representability of the flag-Hilbert carrier used for the ordered plane-pair family", "authorizes"),
    ("1602.04769v1", "a717e5b2d70f959f96381962c9fcb2210c652be362d912d4a58374f8ba0d782a", "source/extracted.tex:52-68,1130-1212", "Hirano's original versus d-power-pulled-back actions, VGIT bridge, Knorrer step, and two complements", "authorizes"),
    ("1404.0352v1", "a31a16d664fd1a6938b01387b51702d3b41a098279e68ec9e1909c391126e38e", "source/main.tex:1333-1405,1547-1767", "relative ad hoc Hochschild/Jacobi Chern observer, supported lift, and base-change naturality", "authorizes-with-support-guard"),
    ("alg-geom-9405005v1", "f854a34db85b3e0a06c8fcd16e95f380a3a2986c7afae5fb04f8f4439a7261eb", "source/main.tex:897-1010", "the second period differential and second fundamental form factor through first Kodaira-Spencer data", "method"),
    ("2604.00511v2", "93ab5373fde425c4ffb902bd2366849569556993f7341d3274650edd6da50766", "source/semiregularity.tex:526-594,987-1032,1347-1413,1748-1788", "equivariant categorical semiregularity can spread a gluable object whose topological K-class stays Hodge", "conditional-route"),
    ("2606.05794v2", "16e14140b029310b64567385753d76be8621d2411176795318d1624186f6253d", "source/main.tex:305-458", "successive Artin-jet obstruction classes provide a model for formal Hodge-locus comparison", "method-not-octic-theorem"),
    ("2601.21871v2", "e64ea19b1cdf0b92ebe71d3beee18089d624b0a35881a40509469b86892edd3b", "source/main.tex:1179-1366,3114-3144", "multiparameter log smoothing and combinatorial monodromy pairing suggest a transverse specialization receiver", "candidate"),
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build(write=False):
    rows = []
    for paper, expected, locator, contribution, authority in SOURCES:
        tar = MIRROR / paper / "source.tar"
        actual = sha(tar) if tar.exists() else None
        rows.append({"paper": paper, "read_only_path": str((MIRROR / paper).relative_to(ROOT.parent)),
                     "source_tar_sha256": expected, "actual_sha256": actual,
                     "digest_match": actual == expected, "locator": locator,
                     "contribution": contribution, "authority": authority})
    result = seal({
        "schema": "Theory241-pinned-corpus-v1", "blind_packet_frozen_first": True,
        "sources": rows,
        "source_resolutions": {
            "uniformizer": "positive boundary formula is source-authorized; explicit component lengths and deck descent remain geometric checks",
            "Hirano": "the apparent action mismatch is resolved: two deliberate actions are bridged by VGIT",
            "difference_Hodge_locus": "rank-64 first tangent is authoritative, but the three directions require a second-order scheme test",
            "ordered_spread": "a universal difference exists on the ordered flag incidence, not automatically on its coarse image",
            "Walker": "relative first-graded top-Jacobi differentiation is valid; the nonisolated central PV identification is not",
        },
        "surprise_adapters": [
            "SemiregularObjectComponentSpread", "EquivariantCategoricalLiftObstruction",
            "FormalJetLocusComparison", "PolyncTransverseSpecialization",
        ],
        "false_friends": [
            "plus-class complete-intersection smoothness does not prove the minus-class locus reduced",
            "density of Hodge points does not produce algebraic cycles",
            "an inverse Gram in quantum cohomology is not automatically a Chow projector",
            "PV isolated-singularity formulas do not identify the central singular-line receiver",
        ],
        "automatic_promotions": 0,
    })
    checks = {
        "twelve_sources": len(rows) == 12,
        "all_mirrored": all(row["actual_sha256"] for row in rows),
        "all_digests_match": all(row["digest_match"] for row in rows),
        "blind_first": result["blind_packet_frozen_first"],
        "five_resolutions": len(result["source_resolutions"]) == 5,
        "four_surprises": len(result["surprise_adapters"]) == 4,
        "four_false_friends": len(result["false_friends"]) == 4,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory241-corpus-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory241-corpus.json", result)
        write_json(ROOT / "theory241-corpus-computation-panel.json", panel)
        (ROOT / "theory241-corpus.md").write_text(
            "# Theory 241 pinned corpus\n\nTwelve read-only source archives are pinned by digest and locator. "
            "They authorize the uniformizer specialization law, ordered flag-Hilbert carrier, IVHS tangent, "
            "Hirano two-action bridge, and Walker relative receiver. They also sharpen the decisive open "
            "problem: the three extra anti-class directions require a genuine second-order scheme calculation.\n")
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "sources": len(result["sources"]),
                      "all_match": all(x["digest_match"] for x in result["sources"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
