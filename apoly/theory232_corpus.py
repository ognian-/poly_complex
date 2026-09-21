#!/usr/bin/env python3
"""Exact-source marker audit and read-only corpus intake for Theory232."""
from __future__ import annotations

import argparse
import json
import tarfile

from theory232_common import ROOT, file_digest, finalize_panel, load, seal, write_json


def read(relative):
    return (ROOT / relative).resolve().read_text(errors="replace")


def build(write=False):
    governance = load("theory232-governance.json")
    mf_archive = (ROOT / "../poly-assist/sources/arxiv/2609.03784v1/source/recovered.tex").resolve()
    with tarfile.open(mf_archive) as archive:
        mf = archive.extractfile("main.tex").read().decode(errors="replace")
    db = read("../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex")
    parahoric = read("../poly-assist/sources/arxiv/2609.05123v1/source/parahoric_motivic_arxiv.tex")
    newton = read("../poly-assist/sources/arxiv/2609.18665v1/source/main.tex")
    schober_radon = read("../poly-assist/sources/arxiv/2609.19692v1/source/9_radon.tex")
    schober_monad = read("../poly-assist/sources/arxiv/2609.19692v1/source/1_introduction.tex")
    solid = read("../poly-assist/sources/arxiv/2403.01951v2/source/descent.tex")
    sen = read("../poly-assist/sources/arxiv/2609.08287v1/source/camargo_counterexample.tex")
    cyclic = read("../poly-assist/sources/arxiv/math-0408389v4/source/main.tex")
    wave = read("../poly-assist/wave-31.md")
    audits = {
        "matrix_factorization": {
            "markers": {"augmentation": "augmentation lattice" in mf,
                        "boundary_bulk": "boundary-bulk" in mf.lower(),
                        "root_action": "braid group permutes the root labels" in mf},
            "gain": "licenses the shared address lattice, not plane-cycle identification",
        },
        "DB_path": {
            "markers": {"P_DB": "P_{\\mathrm{DB}}(A,0)" in db,
                        "interval": "\\Lambda(t,dt)" in db,
                        "contraction": "d \\eta + \\eta d" in db},
            "gain": "native interval source and contraction",
        },
        "parahoric": {
            "markers": {"canonical": "canonical equivalence" in parahoric,
                        "convolution": "monoidal with respect to convolution" in parahoric,
                        "nearby": "nearby cycles" in parahoric},
            "gain": "conditional equal/mixed-characteristic transport",
        },
        "Newton_trace": {
            "markers": {"individual": "individual Newton stratum" in newton,
                        "Frobenius_Hecke": "Frobenius--Hecke" in newton,
                        "endoscopy": "endoscopic" in newton.lower()},
            "gain": "typed trace target, not a finite-label identification",
        },
        "schober": {
            "markers": {"periodic": "periodic" in schober_radon.lower(),
                        "choice": "depends on the choice" in schober_radon,
                        "spherical_monad": "spherical monad" in schober_monad.lower()},
            "gain": "geometric receiver and canonicity guard",
        },
        "solid": {
            "markers": {"dualizable": "compactly generated, and dualizable" in solid,
                        "commutes_limits": "commutes with limits" in solid,
                        "hyperdescent": "hypercomplete $v$-sheaf" in solid},
            "gain": "native category-level tensor-limit exchange",
        },
        "Sen": {
            "markers": {"perfectoid": "affinoid perfectoid" in sen,
                        "nonsurjective": "is not surjective" in sen,
                        "disproves": "disproving" in sen},
            "gain": "hostile perfectoid-surjectivity separator",
        },
        "relative_cyclic": {
            "markers": {"square_zero": "square zero" in cyclic.lower(),
                        "mixed": "mixed complex" in cyclic.lower(),
                        "Karoubi": "Karoubi" in cyclic},
            "gain": "all-degree authority beyond the reconstructed finite pair",
        },
    }
    corpus = {
        "wave": 31, "path": "../poly-assist/wave-31.md",
        "sha256": file_digest("../poly-assist/wave-31.md"),
        "markers": {"mirrored_2002": "2,002" in wave,
                    "pass1_1944": "1,944" in wave,
                    "cohort_806": "806" in wave,
                    "cards_85_unique": "85 unique" in wave},
        "useful_candidates": ["individual Newton-stratum trace", "microlocal schober",
                              "perfectoid Sen separator", "exceptional-group endoscopy"],
        "policy": "read-only proposal input; exact main-agent reconstruction is authoritative",
    }
    result = seal({
        "schema": "Theory232-source-corpus-intake-v1",
        "governance_digest": governance["digest"], "source_audits": audits,
        "broad_corpus": corpus,
        "report": {"path": "theory232-corpus-report.md",
                   "sha256": file_digest("theory232-corpus-report.md")},
        "automatic_promotions": 0,
    })
    checks = {
        "eight_source_families": len(audits) == 8,
        "all_source_markers_found": all(all(row["markers"].values()) for row in audits.values()),
        "four_wave_markers": all(corpus["markers"].values()),
        "eight_governance_source_pins": len(governance["source_pins"]) == 8,
        "report_pinned": len(result["report"]["sha256"]) == 64,
        "four_useful_corpus_candidates": len(corpus["useful_candidates"]) == 4,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory232-corpus-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory232-corpus.json", result)
        write_json(ROOT / "theory232-corpus-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "source_families": len(result["source_audits"]),
                      "corpus": result["broad_corpus"]["markers"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
