#!/usr/bin/env python3
"""Exact-source marker audit and broad-corpus intake for Theory231."""
from __future__ import annotations

import argparse
import json
import tarfile

from theory231_common import ROOT, file_digest, finalize_panel, load, seal, tree_digest, write_json


def read(relative):
    return (ROOT / relative).resolve().read_text(errors="replace")


def build(write=False):
    governance = load("theory231-governance.json")
    mf_archive = (ROOT / "../poly-assist/sources/arxiv/2609.03784v1/source/recovered.tex").resolve()
    with tarfile.open(mf_archive) as archive:
        mf_text = archive.extractfile("main.tex").read().decode(errors="replace")
    schober = read("../poly-assist/sources/arxiv/2609.19692v1/source/9_radon.tex")
    parahoric = read("../poly-assist/sources/arxiv/2609.05123v1/source/parahoric_motivic_arxiv.tex")
    solid = read("../poly-assist/sources/arxiv/2403.01951v2/source/descent.tex")
    cyclic = read("../poly-assist/sources/arxiv/math-0408389v4/source/main.tex")
    wave = read("../poly-assist/wave-31.md")
    marker_audit = {
        "matrix_factorization": {
            "markers": {"augmentation": "augmentation lattice" in mf_text,
                        "braid_permutation": "braid group permutes the root labels" in mf_text,
                        "exceptional_residue": "K_f,K_f(-1)" in mf_text},
            "scope": "root-monodromy and Orlov inputs; not an explicit arbitrary cycle producer",
        },
        "periodic_schober": {
            "markers": {"periodic": "n\\opname{-periodic}" in schober,
                        "choice_warning": "depends on the choice" in schober,
                        "object_level": "at the level of objects" in schober},
            "scope": "periodic-SOD object target with canonicity explicitly open",
        },
        "parahoric": {
            "markers": {"canonical": "canonical equivalence" in parahoric,
                        "convolution": "monoidal with respect to convolution" in parahoric,
                        "nearby": "motivic nearby cycles" in parahoric},
            "scope": "equal/mixed characteristic motivic comparison, not the finite-link inclusion",
        },
        "solid": {
            "markers": {"v_descent": "$v$-descent" in solid,
                        "dualizable": "dualizable" in solid,
                        "nuclear": "nuclear" in solid},
            "scope": "native nuclear/rigid target vocabulary with object-level duality still guarded",
        },
        "relative_cyclic": {
            "markers": {"square_zero": "square zero" in cyclic.lower(),
                        "karoubi": "Karoubi" in cyclic,
                        "mixed": "mixed complex" in cyclic.lower()},
            "scope": "source technology for the finite companion, not the geometric DB comparison",
        },
    }
    corpus = {
        "wave": 31, "path": "../poly-assist/wave-31.md", "sha256": file_digest("../poly-assist/wave-31.md"),
        "markers": {"mirrored_2002": "2,002" in wave, "candidate_cards_91": "91 lines" in wave,
                    "screened_806": "806 cohort" in wave, "parahoric_month": "p-adic/ramified month" in wave},
        "adjudicated_gain": "new microlocal, parahoric, Newton, and nuclear vocabulary sharpen residuals; none supplies the missing native comparison",
    }
    result = seal({
        "schema": "Theory231-source-corpus-intake-v1",
        "governance_digest": governance["digest"], "marker_audit": marker_audit,
        "broad_corpus": corpus,
        "report": {"path": "theory231-corpus-report.md", "sha256": file_digest("theory231-corpus-report.md")},
        "authority": "markers establish source presence and scope only; mathematical use is separately reconstructed and adjudicated",
        "automatic_promotions": 0,
    })
    checks = {
        "five_source_families": len(marker_audit) == 5,
        "all_source_markers_found": all(all(row["markers"].values()) for row in marker_audit.values()),
        "four_corpus_markers": all(corpus["markers"].values()),
        "seven_governance_source_pins": len(governance["source_pins"]) == 7,
        "report_pinned": len(result["report"]["sha256"]) == 64,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory231-corpus-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory231-corpus.json", result)
        write_json(ROOT / "theory231-corpus-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "source_families": len(result["marker_audit"]),
                      "corpus_markers": result["broad_corpus"]["markers"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
