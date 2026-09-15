#!/usr/bin/env python3
"""Full Theory 152 assurance and synthesis, Works 7213--7214."""
from __future__ import annotations

import argparse
import json
import subprocess

from atlas_delta_adapter import digest_file
from federated_atlas import FederatedAtlas
from theory152_assurance import compute as assurance_compute
from theory152_common import ROOT, emit, materialize, phase_common


SYNTHESIS = r"""
The campaign opens the Langlands program as a typed atlas continent by
constructing a narrow corridor whose native and sourced portions can be told
apart.  It first repairs Wave 22's productive near-miss.  Geometric
\(PGL_2\) has parity-separated Schubert closures, dimensions \(n\), dual
\(SL_2\), and \(V_1^2=V_2+V_0\).  Geometric \(SL_2\) has a total rank-one
closure order, dimensions \(2n\), dual \(PGL_2\), and
\(W_1^2=W_2+W_1+W_0\).  The two packages cannot be spliced.  A third
\(GL_2\) client retains its center and verifies

\[
  IC_{(1,0)}\star IC_{(1,0)}
  =IC_{(2,0)}\oplus IC_{(1,1)}(-1)
\]

as a content-pinned source theorem, with exact native character shadows.
The determinant label and Tate twist then descend through separate graded
\(K_0\), ungraded \(K_0\), central-quotient, Frobenius trace, and spectrum
receivers.  The loss maps commute, but their kernels differ; trace equality
is not categorical equivalence.

The spherical-Hecke client is symbolic in \(q=s^2\).  It reconstructs
\(XT_n=T_{n+1}+qT_{n-1}\), the radial basis
\(\Psi_n=T_n-T_{n-2}\), the character basis
\(C_n=s^{-n}T_n\), and the transform
\(C_n\mapsto z^n+z^{n-2}+\cdots+z^{-n}\) through degree eight.  The radial
fold retains its exceptional coefficient \((q+1)/q\), and a Dyck fold gives
thirteen exact \(q=2\) moments.  The old three-point operator is connected by
honest algebra quotients: \(q=1\) is a non-p-adic degenerate positive shadow,
while at \(q=2\) the arithmetic basis collapses and the radial positive cone,
vacuum functional, and Kesten spectral measure do not descend.

Factorization now has a genuine source-bounded Beilinson--Drinfeld receiver:
disjoint external product, collision/fusion, and its associator.  Fold now
acts as pull--tensor--proper-push convolution and as a coweight-graded
constant-term totalization.  Their nesting is stored with base-change cells
and boundary residuals.  This also strengthens object-per-dimension: one
coweight carries seven independent relative ranks (component, Schubert,
perverse, Tate, highest-weight, Hecke-radius, and moment degrees).  ETP can
host the resulting multi-operation family; the folded EML-DAG relation is a
guarded shape candidate, not an analytic/categorical identification.

The resulting 22-field LanglandsFibre supports six strict routes, eight
relaxed routes, and eight catalytic negatives.  One hundred twelve read-free
checks and eighty warning-free Lean shadows (twenty explicit scope stops)
guard the campaign.  The append-only grammar has 6,901 productions.  The
lazy global atlas has 7,496 nodes, 8,758 edges, 4,554 higher cells, 150,416
proof routes, and 2,122 residual signatures: 173,346 addressable records with
no semantic payload copied into the current-root adapter.

This is a scoped unramified rank-one corridor.  It does not prove geometric
Satake, local or global Langlands, Fargues--Scholze, or the classic Hodge
conjecture.  Native categorical reconstruction, Iwahori/ramified Hecke,
Weil--Deligne parameters, global trace, higher-rank root data, and the
Hodge/EML transfers remain explicit successor ports.
"""

ENTRIES = {
    7213: ("theory152-full-campaign-assurance.md", "Theory 152 full campaign assurance", "Works 7071--7212 have unique sequential commits and digest-valid zero-failure receipts. Independent, formal, hostile, source, append-only grammar/atlas, cumulative-document, and zero-copy multiscale checks agree."),
    7214: ("theory-152.md", "Theory 152 synthesis", "Scoped synthesis theorem. "+SYNTHESIS),
}
SLUGS = {7213:"Theory152-full-campaign-assurance",7214:"Theory152-synthesis"}
PANEL=ROOT/"theory152-full-assurance-panel.json"
SYNTHESIS_PANEL=ROOT/"theory152-synthesis-panel.json"


def load(name): return json.loads((ROOT/name).read_text())


def integration_state(validate_lazy):
    grammar=load("atlas-deltas/theory152/grammar-manifest.json")
    manifest=load("atlas-deltas/theory152/atlas/manifest.json")
    atlas=load("theory152-atlas-integration-panel.json")["atlas"]
    documents=load("theory152-document-integration-panel.json")
    multiscale=load("theory152-multiscale-panel.json")
    source_exact=(digest_file(ROOT/grammar["delta_path"])==grammar["delta_sha256"] and
                  all(digest_file(ROOT/x["path"])==x["file_sha256"] for x in manifest["deltas"].values()))
    lazy=FederatedAtlas(ROOT,latest="atlas-deltas/theory152/atlas/manifest.json").summary() if validate_lazy else {
        "counts":atlas["global_counts"],"indexed_records":sum(atlas["global_counts"].values()),
        "unique_ids":sum(atlas["global_counts"].values()),"semantic_payloads_copied":0}
    return {"grammar":{"count":grammar["target_length"],"digest":grammar["target_digest"]},
            "atlas":atlas,"documents":documents,"multiscale":multiscale,"lazy":lazy,
            "source_digests_exact":source_exact}


def python_compile():
    files=sorted((ROOT/"apoly").glob("*theory152*.py"))+[ROOT/"apoly/typed_interactions_v2.py"]
    run=subprocess.run(["python","-Werror","-m","py_compile",*map(str,files)],cwd=ROOT,text=True,capture_output=True)
    return {"returncode":run.returncode,"stdout":run.stdout,"stderr":run.stderr,
            "files":len(files),"clean":run.returncode==0 and not run.stdout and not run.stderr}


def compute(last,validate_lazy):
    return {"assurance":assurance_compute(last),"integration":integration_state(validate_lazy),
            "Python":python_compile(),"historical_work_replays":0,
            "authority":"native panels plus independent, formal, source, receipt, lazy-storage, and document assurance"}


def common_checks(work,data):
    assurance=data["assurance"]; integration=data["integration"]
    atlas=integration["atlas"]; lazy=integration["lazy"]
    return {**phase_common(work,ENTRIES[work][0]),
        "all_prefix_receipts":assurance["chain"]["all_exact"],
        "independent112":assurance["independent"]["check_count"]==112 and assurance["independent"]["failures"]==0,
        "read_free":assurance["independent_audit"]["clean"],
        "formal80":assurance["formal"]["warning_free"] and assurance["formal"]["theorem_count"]==80 and assurance["formal"]["scope_count"]==20,
        "hostile27":assurance["hostiles"]["total"]==27 and assurance["hostiles"]["all_nonzero"],
        "sources7":len(assurance["sources"])==7 and all(x["exists"] and x["sha256"] for x in assurance["sources"]),
        "gaps_scoped":len(assurance["gaps"]["closed"])==6 and len(assurance["gaps"]["open"])==8 and not assurance["gaps"]["classic_Hodge"],
        "grammar6901":integration["grammar"]["count"]==6901,
        "atlas_counts":atlas["global_counts"]=={"nodes":7496,"edges":8758,"higher_cells":4554,"proof_routes":150416,"residual_signatures":2122},
        "atlas_prefix":atlas["prefix_exact"],
        "lazy_exact":lazy["counts"]==atlas["global_counts"] and lazy["indexed_records"]==lazy["unique_ids"]==173346 and lazy["semantic_payloads_copied"]==0,
        "source_digests":integration["source_digests_exact"],
        "typed_integrated":all(integration["documents"]["documents"]["typed"].values()),
        "roadmap_integrated":all(integration["documents"]["documents"]["roadmap"].values()),
        "multiscale":integration["multiscale"]["recursive_exact"] and integration["multiscale"]["SQLite_exact"] and integration["multiscale"]["payloads_copied"]==0,
        "Python_warning_free":data["Python"]["clean"],
        "no_replay":data["historical_work_replays"]==0}


def synthesis_checks(data):
    text=(ROOT/"theory-152.md").read_text()
    required=("Claim 152.144","Scoped synthesis theorem","PGL_2","SL_2","IC_{(1,1)}(-1)",
              "(q+1)/q","q=1","q=2","22-field LanglandsFibre","six strict routes",
              "6,901","173,346","does not prove geometric","classic Hodge conjecture",
              "Freeze evidence, not ontology")
    stops=("Iwahori/ramified Hecke","Weil--Deligne parameters","global trace",
           "higher-rank root data","Hodge/EML transfers")
    return {**common_checks(7214,data),"prefix143":data["assurance"]["chain"]["count"]==143,
            "required_synthesis":all(x in text for x in required),
            "scope_stops_listed":all(x in text for x in stops),
            "three_root_clients":all(x in text for x in ("Geometric \\(PGL_2\\)","Geometric \\(SL_2\\)","third \\(GL_2\\)"))}


def run(work,write=False):
    if write: materialize(work,ENTRIES,SLUGS)
    data=compute(work-1,validate_lazy=(work==7213))
    checks=common_checks(work,data) if work==7213 else synthesis_checks(data)
    if work==7213: checks["prefix142"]=data["assurance"]["chain"]["count"]==142
    if write: (PANEL if work==7213 else SYNTHESIS_PANEL).write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks,write=write)
    if result["failures"]: raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=(7213,7214),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
