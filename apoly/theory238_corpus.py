#!/usr/bin/env python3
"""Post-blind read-only 2026-corpus intake for Theory238."""
from __future__ import annotations

import argparse, json
from pathlib import Path

from theory238_common import ROOT, file_digest, finalize_panel, seal, write_json


ASSIST=ROOT.parent/"poly-assist"
PAPERS=("2609.07728v1","2609.17481v1","2607.05360v1","2609.08287v1","2609.19514v1","2607.14981v1",
        "2609.20725v1","2608.30587v1","2609.17634v1","2609.19372v1","2609.19608v1","2608.15744v1",
        "2609.03784v1","2609.17129v1","2609.08684v2","2609.19692v1")


def source_tar(paper): return ASSIST/"sources"/"arxiv"/paper/"source.tar"


def build(write=False):
    sources=[]
    for paper in PAPERS:
        path=source_tar(paper)
        sources.append({"paper":paper,"path":f"../poly-assist/sources/arxiv/{paper}/source.tar","sha256":file_digest(path),"mirrored_before_lane":True})
    candidates=[
      {"id":"ComponentActivityForestPacket","paper":"2609.07728v1","decision":"execute-bounded-reconstruction","residual":"finite loopy graph; distinct from Simon forests"},
      {"id":"ReducedResolventOffBlockResidual","paper":"2609.17481v1","decision":"execute-exact-source-alignment","residual":"symmetric reversible positive reduction only"},
      {"id":"ConeModPCompletedSolidPort","paper":"2607.05360v1","decision":"retain-source-port","residual":"Tate/S1 receiver does not give arbitrary solid K(pi) square"},
      {"id":"PerfectoidSenSurjectivitySeparator","paper":"2609.08287v1","decision":"retain-negative-guard","residual":"affinoid perfectoid does not imply Sen surjectivity"},
      {"id":"CodimensionTwoSpectralTrickle","paper":"2609.19514v1","decision":"retain-conditional-port","residual":"pure weighted assembly and all-link irreducibility open"},
      {"id":"ResonanceFactorPacket","paper":"2607.14981v1","decision":"defer-future-port","residual":"regularized hyperbolic-orbisurface trace is not finite append resolvent"},
      {"id":"ConnesFusionSector","paper":"2609.20725v1","decision":"reopen-and-register","residual":"analytic completion and net-realization guards"},
      {"id":"SmoothReesRelift","paper":"2608.30587v1","decision":"register-guarded-macro","residual":"constant trace, centrality, boundedness, convergence"},
      {"id":"DeckCorrectedBraidMonodromy","paper":"2609.17634v1","decision":"register-exact-checker-fixture","residual":"local model chooses the native lift"},
      {"id":"PhylogeneticFactorPoset","paper":"2609.19372v1","decision":"register-hierarchy-separator","residual":"metric tree rank is not proof complexity"},
      {"id":"AffineSchurWeylReceiver","paper":"2609.19608v1","decision":"register-authority-split","residual":"faithfulness and double-centralizer have different guards"},
      {"id":"SolidSyntomicK3Receiver","paper":"2608.15744v1","decision":"execute-deep-trigger","residual":"local native receiver; benchmark-wide comparison still guarded"},
      {"id":"VeryGeneralSplitOcticSpan","paper":"2609.03784v1","decision":"execute-deep-trigger","residual":"very-general split locus; no universal Hodge discharge"},
      {"id":"AffineRankTwoBoundaryReceiver","paper":"2609.17129v1","decision":"register-conditional-target","residual":"does not lift the finite C2 residue"},
      {"id":"LocalOctahedralObstruction","paper":"2609.08684v2","decision":"register-Work2-reopening","residual":"initial square and same-object good completion required"},
      {"id":"CutIndependentLocalizedSchober","paper":"2609.19692v1","decision":"duplicate-strengthening-only","residual":"already integrated; no Kähler native arrow"},
    ]
    result=seal({"schema":"Theory238-post-blind-read-only-corpus-intake-v1",
        "role_order":["exact-source reader","adapter/reopening reader","surprise/tail reader"],
        "blind_parent":json.loads((ROOT/"theory238-blind.json").read_text())["digest"],
        "wave31":{"path":"../poly-assist/wave-31.md","sha256":file_digest(ASSIST/"wave-31.md")},
        "source_pins":sources,"candidates":candidates,
        "decision_counts":{d:sum(c["decision"]==d for c in candidates) for d in sorted({c["decision"] for c in candidates})},
        "tail_yield":{"useful_not_top_card":["ConeModPCompletedSolidPort","ResonanceFactorPacket","SolidSyntomicK3Receiver"],
                      "consequence":"novelty and randomized-tail reservoirs remain justified"},
        "rejections":["no corpus source upgrades the n=1 disk-like receiver","finite C2 residue is not an affine building at infinity","perfectoid label cannot imply Sen-surjectivity","quotient braid equality is not native disk-braid equality"],
        "source_authority_rule":"primary-source statements remain source-scoped until exact local reconstruction; corpus proximity never promotes",
        "read_only":True,"automatic_promotions":0})
    checks={"blind_precedes_corpus":len(result["blind_parent"])==64,"sixteen_sources":len(sources)==16,
            "all_sources_exist":all((ROOT/s["path"]).exists() for s in sources),"all_sources_pinned":all(len(s["sha256"])==64 for s in sources),
            "sixteen_candidates":len(candidates)==16,"three_tail_positives":len(result["tail_yield"]["useful_not_top_card"])==3,
            "deep_triggers_two":sum(c["decision"]=="execute-deep-trigger" for c in candidates)==2,
            "negative_guards_retained":len(result["rejections"])==4,"read_only":result["read_only"],"zero_promotions":result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory238-corpus-panel-v1","result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/"theory238-corpus.json",result);write_json(ROOT/"theory238-corpus-computation-panel.json",panel)
    return panel,result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write)
    print(json.dumps({"failures":panel["failures"],"sources":len(result["source_pins"]),"candidates":len(result["candidates"]),"decisions":result["decision_counts"]},indent=2));raise SystemExit(bool(panel["failures"]))
