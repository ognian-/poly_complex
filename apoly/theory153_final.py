#!/usr/bin/env python3
"""Full Theory 153 assurance and synthesis, Works 7357--7358."""
from __future__ import annotations
import argparse,json,subprocess

from atlas_delta_adapter import digest_file
from federated_atlas import FederatedAtlas
from theory153_assurance import compute as assurance_compute
from theory153_common import ROOT,emit,materialize,phase_common

SYNTHESIS=r'''
The campaign constructs the first exact rank-two meeting of braid,
extension, and collision semantics, while keeping five uses of the label
\(A_2\) distinct.  The finite Iwahori--Hecke client has the six-element
\(H_q(S_3)\) basis, verifies

\[
 (T_s-q)(T_s+1)=0,
 \qquad T_sT_tT_s=T_tT_sT_t,
\]

and checks associativity on all 216 basis triples.  Its two-dimensional
Burau--Hecke receiver satisfies the same relations, with the full twist
acting by \(q^3\).  The specialization \(q=1\) is an honest algebra quotient
to the Coxeter group algebra, while the lift \(q=1+\epsilon\),
\(\epsilon^2=0\), retains the central response \(1+3\epsilon\).

The extension client is the quiver \(1\to2\).  In
\(M_a=(k\xrightarrow a k)\), nonzero \(a\) gives the nonsplit projective and
\(a=0\) gives the split sum.  Both have class \([S_1]+[S_2]\), but their
endomorphism dimensions are one and two.  At the collision wall, kernel and
cokernel each jump by one.  Underived BGP reflection therefore agrees with
the root-lattice formula only on the surjective locus.  The source-pinned
derived equivalence retains the correction.  The positive scalar Kähler
chart \(\lambda=|a|^2\) excludes the wall, and inverse conditioning grows as
\(\lambda^{-1/2}\) toward it.

The collision client retains all five partitions of three points, three
pairwise diagonals, alternative \(B_3\) histories, the \(S_3\) endpoint
quotient, and Ran-space fusion.  Its strongest cross-lineage result is a
source-plus-native adapter: the sourced simple-Iwahori distinguished triangle
maps under alternating Frobenius trace to the native Hecke quadratic
relation.  This makes categorical extension the structure above the lower
Hecke terms.  It does not identify that Ext class with the coefficient
\(q\)-jet: full-twist and endomorphism observers separate the two.

A 24-field BraidExtensionCollisionFibre and its residual totalizer retain
pure braid, extension class, rank-drop kernel/cokernel, coefficient jet, and
collision base-change debt together.  The positive Kähler/BGP chart and the
collision residual are complementary open and boundary charts.  Braid
homotopy, extension triangle, and collision base change now form three faces
of a precise higher horn whose categorical filler remains open.  Fold, ETP,
factorization, metrics, relative dimension, Langlands level, and the EML DAG
shape all acquire guarded ports to this object.

The campaign also turns multiscale interaction search into a common
operational interface.  Ten typed queries exercise strict, one- and two-axis
relaxation, bounded multi-input combination, and higher-cell continuation
against the immutable Theory 152 root plus a finite Theory 153 overlay.  The
matched ablation preserves all seeded anchors, produces complete
three-lineage candidates, retains informative rejected casts, reconstructs
deterministically, and copies zero semantic payloads.  A current-root smoke
test passes after atlas publication.  Consequently the common driver is now
the default proposal entry point; it has no promotion authority and every
candidate still names an external checker.

Nine strict routes, nine debt-bearing routes, and eight catalytic negatives
survive.  One hundred eleven read-free checks and seventy-nine warning-free
Lean shadows, including twenty scope stops, guard the campaign.  The
append-only grammar has 7,103 productions.  The lazy atlas has 7,666 nodes,
8,950 edges, 4,571 higher cells, 150,836 proof routes, and 2,129 residual
signatures: 174,152 addressable records without semantic-payload copying.

This finite and source-bounded chart does not construct categorical A2 braid
coherence, nearby-cycle collision base change, an affine Iwahori category,
metric completion across the unstable wall, local Langlands, or the classic
Hodge conjecture.
'''

ENTRIES={
 7357:("theory153-full-campaign-assurance.md","Theory 153 full campaign assurance","Works 7215--7356 have unique sequential commits and digest-valid zero-failure receipts. Independent, formal, hostile, source, driver, append-only grammar/atlas, cumulative-document, and zero-copy multiscale checks agree."),
 7358:("theory-153.md","Theory 153 synthesis","Scoped synthesis theorem. "+SYNTHESIS),
}
SLUGS={7357:"Theory153-full-campaign-assurance",7358:"Theory153-synthesis"};PANEL=ROOT/"theory153-full-assurance-panel.json";SYNTHESIS_PANEL=ROOT/"theory153-synthesis-panel.json"
def load(name):return json.loads((ROOT/name).read_text())

def validated_lazy():
 atlas=FederatedAtlas(ROOT,latest="atlas-deltas/theory153/atlas/manifest.json")
 try:return atlas.summary()
 finally:atlas.connection.close()

def integration_state(validate_lazy):
 grammar=load("atlas-deltas/theory153/grammar-manifest.json");manifest=load("atlas-deltas/theory153/atlas/manifest.json");atlas=load("theory153-atlas-integration-panel.json")["atlas"];documents=load("theory153-document-integration-panel.json");multiscale=load("theory153-multiscale-panel.json");search=load("theory153-search-panel.json")
 source_exact=digest_file(ROOT/grammar["delta_path"])==grammar["delta_sha256"] and all(digest_file(ROOT/x["path"])==x["file_sha256"] for x in manifest["deltas"].values())
 lazy=validated_lazy() if validate_lazy else {"counts":atlas["global_counts"],"indexed_records":sum(atlas["global_counts"].values()),"unique_ids":sum(atlas["global_counts"].values()),"semantic_payloads_copied":0}
 return {"grammar":{"count":grammar["target_length"],"digest":grammar["target_digest"]},"atlas":atlas,"documents":documents,"multiscale":multiscale,"search":search,"lazy":lazy,"source_digests_exact":source_exact}

def python_compile():
 files=sorted((ROOT/"apoly").glob("*theory153*.py"))+[ROOT/"apoly/atlas_search_driver.py"]
 run=subprocess.run(["python","-Werror","-m","py_compile",*map(str,files)],cwd=ROOT,text=True,capture_output=True)
 return {"returncode":run.returncode,"stdout":run.stdout,"stderr":run.stderr,"files":len(files),"clean":run.returncode==0 and not run.stdout and not run.stderr}

def compute(last,validate_lazy):return {"assurance":assurance_compute(last),"integration":integration_state(validate_lazy),"Python":python_compile(),"historical_work_replays":0,"authority":"native panels plus independent, formal, source, receipt, search, lazy-storage, and document assurance"}

def common_checks(work,d):
 a=d["assurance"];i=d["integration"];atlas=i["atlas"];lazy=i["lazy"]
 return {**phase_common(work,ENTRIES[work][0]),"all_prefix_receipts":a["chain"]["all_exact"],"independent111":a["independent"]["check_count"]==111 and a["independent"]["failures"]==0,"read_free":a["independent_audit"]["clean"],"formal79":a["formal"]["warning_free"] and a["formal"]["theorem_count"]==79 and a["formal"]["scope_count"]==20,"hostile28":a["hostiles"]["total"]==28 and a["hostiles"]["all_nonzero"],"sources4":len(a["sources"])==4 and all(x["exists"] and x["sha256"] for x in a["sources"]),"gaps_scoped":len(a["gaps"]["closed"])==8 and len(a["gaps"]["open"])==7 and not a["gaps"]["classic_Hodge"],"grammar7103":i["grammar"]["count"]==7103,"atlas_counts":atlas["global_counts"]=={"nodes":7666,"edges":8950,"higher_cells":4571,"proof_routes":150836,"residual_signatures":2129},"atlas_prefix":atlas["prefix_exact"],"lazy_exact":lazy["counts"]==atlas["global_counts"] and lazy["indexed_records"]==lazy["unique_ids"]==174152 and lazy["semantic_payloads_copied"]==0,"source_digests":i["source_digests_exact"],"typed_integrated":all(i["documents"]["documents"]["typed"].values()),"roadmap_integrated":all(i["documents"]["documents"]["roadmap"].values()),"driver_default":i["search"]["default_driver"] and i["multiscale"]["default_driver"],"multiscale":i["multiscale"]["recursive_exact"] and i["multiscale"]["SQLite_exact"] and i["multiscale"]["payloads_copied"]==0,"Python_warning_free":d["Python"]["clean"],"no_replay":d["historical_work_replays"]==0}

def synthesis_checks(d):
 text=" ".join((ROOT/"theory-153.md").read_text().split());required=("Claim 153.144","Scoped synthesis theorem","H_q(S_3)","216 basis triples","q^3","1+3\\epsilon","endomorphism dimensions","kernel and cokernel","lambda^{-1/2}","source-plus-native adapter","24-field BraidExtensionCollisionFibre","default proposal entry point","7,103","174,152","does not construct categorical A2 braid","classic Hodge conjecture","Freeze evidence, not ontology")
 return {**common_checks(7358,d),"prefix143":d["assurance"]["chain"]["count"]==143,"required_synthesis":all(x in text for x in required)}

def run(work,write=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute(work-1,validate_lazy=(work==7357));checks=common_checks(work,d) if work==7357 else synthesis_checks(d)
 if work==7357:checks["prefix142"]=d["assurance"]["chain"]["count"]==142
 if write:(PANEL if work==7357 else SYNTHESIS_PANEL).write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 r=emit(work,SLUGS[work],d,checks,write=write)
 if r["failures"]:raise SystemExit(r)
 return r
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=(7357,7358),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
