#!/usr/bin/env python3
"""Theory 146 prospective charter and controls, Works 5902--5911."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory146_common import ROOT, emit, materialize, phase_common, sha256


ENTRIES = {
  5902: ("theory146-campaign-charter.md", "Theory 146 campaign charter", r"""
Theory 146 consists of Works 5902--6101.  It joins an independently checked
matrix-factorization--Cech--Jacobian Hodge pipeline, the 98-component
independent-K2 response problem, a typed interaction-reflection kernel, and
sheaf-valued phantom exactification.  Coupled Kähler, marked vanishing paths,
noncommutative spectral reconstruction, analytic untilts, and Anosov pressure
remain parallel construction tests.  No historical Work is replayed.
"""),
  5903: ("theory146-authority-and-quantifier-contract.md", "Theory 146 authority and quantifier contract", r"""
Every result records carrier, coefficient object, cohomological degree,
branch, orientation, filtration, marking, locality, convergence regime,
authority, and quantifier.  A theorem for one Fermat fourfold remains scoped;
a Chern-character formula is not a reverse cycle map; a response homotopy is
not a nonzero regulator; and a candidate interaction route is not proof.
"""),
  5904: ("theory146-source-ingestion-contract.md", "Theory 146 source ingestion contract", r"""
The source of arXiv:2609.12759v1 is pinned by URL, version, title, authors,
submission date, and archive SHA-256.  Native calculations must be rebuilt
without importing Poly Assist executable outputs.  Source theorems remain
source-attributed; only independently checked specializations become native.
"""),
  5905: ("theory146-trace-type-separation.md", "Theory 146 trace type separation", r"""
Atiyah/Chern trace, Kapustin--Li supertrace, categorical feedback trace,
matrix trace, regulator trace, and folded observer are distinct typed ports.
Shared cyclic algebra may nominate an adapter, but no two traces are identified
without a comparison square preserving carrier, degree, signs, and guards.
"""),
  5906: ("theory146-graph-response-promotion-criterion.md", "Theory 146 graph-response promotion criterion", r"""
The 98-component response target must be support-addressed before folding.
A valid homotopy must state its coefficient ring, boundary orientation,
translation or marking covariance, specialization map, and geometric
realization status.  Vanishing after a Fourier trace is only a control.
"""),
  5907: ("theory146-interaction-benchmark-contract.md", "Theory 146 interaction benchmark contract", r"""
The interaction layer is tested at macro, adapter, and microscopic scales.
Principal-port locality, active-pair execution, mismatch-cone refinement,
virtual indexed lifting, residual retention, and certified coarsening are
measured separately.  No advantage over e-graphs is claimed without a matched
fixture, equal budget, and retained-proof comparison.
"""),
  5908: ("theory146-phantom-reuse-contract.md", "Theory 146 phantom reuse contract", r"""
The private paired-cylinder, shared-helper obstruction, realization ladder,
and Schur recovery are reused as proved interfaces, not replayed.  New work is
restricted to typed branch transports, gauge quotients, functoriality, and
interaction execution.  Incidence exactification never manufactures a
missing semantic join.
"""),
  5909: ("theory146-parallel-frontier-benchmark.md", "Theory 146 parallel frontier benchmark", r"""
The Kähler track must compute an actual mixed Hessian.  The root track must
construct geometric paths or a precise obstruction.  The spectral track must
be genuinely noncommutative and unbounded.  Untilts require an analytic
comparison arrow, and the Lie track requires a pressure or surface-harmonic
comparison rather than another finite graph statistic.
"""),
  5910: ("theory146-surprise-promotion-contract.md", "Theory 146 surprise promotion contract", r"""
High-value surprise search may loosen two typed facets and refine only a
minimal mismatch cone.  It retains near-matches, negative routes, observer
changes, and missing joins.  A recurring route becomes a grammar schema only
after an independent construction re-establishes every guard and residual
species; frequency and novelty merely choose attention.
"""),
  5911: ("theory146-prospective-controls.md", "Theory 146 prospective controls", r"""
Eighty answer-blind packet commitments and ninety-six hostile casts are sealed
before native outcomes.  Controls separate Cech closure from algebraicity,
matrix-factorization images from all Hodge classes, coefficient homotopy from
geometric graph motion, interaction execution from semantic equality,
phantom normalization from fillers, and scoped benchmark success from global
classification.
"""),
}
SLUGS = {w: "Theory146-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory146-governance-panel.json"
SOURCES = ROOT / "theory146-source-ledger.json"
COMMITMENTS = ROOT / "theory146-prospective-commitments.jsonl"
HOSTILES = ROOT / "theory146-hostile-controls.json"

PACKETS = (
 "governance","source-ingestion","Cech-Chern","Atiyah","Jacobian","KL-trace",
 "Koszul-determinant","Fermat7","Fermat33","Shioda","classic-Hodge-verdict",
 "K2-response","cyclotomic-homotopy","regulator","nearby","interaction-ports",
 "EML-interaction","GoI-Schur","critical-cells","defect-profile","observer-change",
 "mismatch-cone","indexed-virtual","search-benchmark","phantom-sheaf","phantom-gauge",
 "phantom-Schur","phantom-functoriality","strict-alternative","Kahler-Hessian",
 "Kahler-coercivity","PL-paths","root-descent","noncommutative-triple",
 "spectral-Galerkin","untilt-analytic","Anosov-pressure","cross-surprise",
 "assurance","synthesis",
)
HOSTILE_KINDS = (
 "one-Fermat-is-unrestricted-Hodge","Chern-formula-is-reverse-cycle-map",
 "Jacobian-polynomial-is-algebraic-cycle","matrix-factorization-span-is-automatic",
 "Cech-cocycle-is-global-Chow-class","source-theorem-is-native-proof",
 "Fourier-zero-is-source-nullhomotopy","coefficient-homotopy-is-geometric-motion",
 "graph-response-is-nonzero-regulator","same-named-traces-are-identical",
 "active-pair-is-global-equivalence","principal-port-presents-every-cell",
 "observer-equality-is-rewrite-filler","missing-join-is-residual-cell-filler",
 "defect-score-is-a-metric","search-frequency-is-proof",
 "phantom-chain-is-semantics","phantom-repair-creates-join",
 "square-zero-is-geometric-realization","shared-helper-is-automatically-acyclic",
 "finite-Galerkin-is-general-Connes","marked-path-is-canonical-unmarked",
 "finite-untilt-torsor-is-analytic-effectivity","Anosov-openness-is-classification",
)


def source_ledger():
    return {
      "paper": {"id": "2609.12759v1",
        "url": "https://arxiv.org/abs/2609.12759v1",
        "source_url": "https://arxiv.org/e-print/2609.12759v1",
        "title": "The Chern Character of a coherent sheaf on a smooth projective hypersurface",
        "authors": ["David Favero", "Tyler L. Kelly"],
        "submitted": "2026-09-11", "source_archive_sha256": "4823b982c2122b8a391a07e2ceb29e27d0e639dcad477563bcc7f7ac31a8067f",
        "source_file": "FKChernv1.tex", "source_lines": 1333},
      "wave20": {"path": "/home/ogi-agent/github/poly-assist/wave-20.md",
        "sha256": "f1c40f670252097d49170e10bdf5842961387c805a9f79905a6c74bf54fb6c89",
        "authority": "research-only; native reconstruction required"},
      "direction": {"path": "/home/ogi-agent/github/poly-assist/multiscale-interaction-reflection-direction.md",
        "sha256": "df6e031137a29b26c69ac763fec87753ea325e4ad4eace570e4aa13083b7100d"},
      "phantom_reference": {"path": "/home/ogi-agent/tmp/phantom_pair_repairs_reference.md",
        "sha256": "0ed40e341dea03bc9106db3dc40a934016abc60d65b8be296ab98dfb41eb51ef",
        "dependency": False, "use": "non-native sheaf/gauge/functorial prompts only"},
    }


def baseline():
    atlas = json.loads((ROOT / "atlas-deltas/theory145/atlas/manifest.json").read_text())
    grammar = json.loads((ROOT / "atlas-deltas/theory145/grammar-manifest.json").read_text())
    return {"atlas_counts": atlas["top_level_overlay"]["global_counts"],
            "atlas_digest": atlas["target_semantic_digest"],
            "grammar_count": grammar["target_length"],
            "grammar_digest": grammar["target_digest"], "historical_replays": 0}


def commitments():
    rows=[]
    for packet in PACKETS:
        for polarity in ("construction-or-sharp-separator", "scope-stop-retained"):
            seed=f"T146:{packet}:{polarity}:sealed-before-result"
            rows.append({"id":f"T146-H-{packet}-{len(rows):02d}","packet":packet,
                         "commitment":hashlib.sha256(seed.encode()).hexdigest(),
                         "answer_withheld":True})
    return rows


def hostiles():
    facets=("carrier","law","observer","guard")
    return [{"id":f"T146-X-{kind}-{i}","kind":kind,"facet":facets[i],"expected":"reject"}
            for kind in HOSTILE_KINDS for i in range(4)]


def compute():
    return {"planned_range":[5902,6101],"planned_works":200,"packets":list(PACKETS),
      "baseline":baseline(),"sources":source_ledger(),
      "primary":["matrix-factorization to primitive Hodge adapter",
                 "98-component cyclotomic graph-response homotopy",
                 "typed multiscale interaction-reflection kernel",
                 "sheaf-valued gauge-quotiented phantom execution"],
      "parallel":["coupled Kähler Hessian","geometric Picard-Lefschetz paths",
                  "noncommutative unbounded spectral triple","analytic untilt comparison",
                  "Anosov pressure and surface harmonic response"],
      "commitments":len(commitments()),"hostiles":len(hostiles()),"historical_replays":0}


def checks(work,d):
    text=(ROOT/ENTRIES[work][0]).read_text()
    common={"range200":d["planned_range"]==[5902,6101] and d["planned_works"]==200,
            "parent_nodes5876":d["baseline"]["atlas_counts"]["nodes"]==5876,
            "parent_grammar5155":d["baseline"]["grammar_count"]==5155,
            "no_replay":d["historical_replays"]==0}
    table={
      5902:{**common,"primary4":len(d["primary"])==4,"parallel5":len(d["parallel"])==5},
      5903:{**common,"facets":all(x in text for x in ("carrier","coefficient","degree","branch","marking","quantifier"))},
      5904:{**common,"paper_pin":d["sources"]["paper"]["source_archive_sha256"].startswith("4823b982"),"native": "independently" in text},
      5905:{**common,"six_traces":sum(x in text for x in ("Atiyah","Kapustin","feedback","matrix trace","regulator","folded"))==6},
      5906:{**common,"support": "support-addressed" in text,"not_trace": "Fourier trace" in text},
      5907:{**common,"three_scales":all(x in text for x in ("macro","adapter","microscopic")),"matched": "matched" in text},
      5908:{**common,"reuse": "reused" in text,"no_fill": "never manufactures" in text},
      5909:{**common,"fronts":all(x in text for x in ("Kähler","root","spectral","Untilts","Lie"))},
      5910:{**common,"two_facet": "two typed facets" in text,"independent": "independent construction" in text},
      5911:{**common,"commitments80":len(commitments())==80,"unique":len({x["commitment"] for x in commitments()})==80,
            "withheld":all(x["answer_withheld"] for x in commitments()),"hostiles96":len(hostiles())==96,
            "classes24":len({x["kind"] for x in hostiles()})==24},
    }
    return table[work]


def run(work:int,write:bool=False):
    if write: materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==5902:
        PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        SOURCES.write_text(json.dumps(source_ledger(),sort_keys=True,indent=2)+"\n")
    if write and work==5911:
        COMMITMENTS.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in commitments()))
        HOSTILES.write_text(json.dumps(hostiles(),sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
          "authority":"prospective typed campaign design; mathematical outcomes withheld"}
    out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,data)},write=write)
    if out["failures"]: raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();run(a.work,a.write)
