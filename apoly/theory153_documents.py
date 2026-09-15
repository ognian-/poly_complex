#!/usr/bin/env python3
"""Cumulative documents and current-root federation, Works 7354--7356."""
from __future__ import annotations
import argparse,json
from theory153_common import ROOT,emit,materialize,phase_common
from theory153_multiscale import compute as multiscale_compute

ENTRIES={
 7354:("theory153-typed-complex-integration.md","Theory 153 typed-complex integration","The cumulative typed complex now contains separate A2 braid, Hecke, quiver-extension, collision, fusion, metric-wall, and search fibres linked by explicit receiver maps and residuals."),
 7355:("theory153-roadmap-integration.md","Theory 153 roadmap integration","The roadmap promotes a categorical braid--extension--collision filler, nearby base change, affine Iwahori translations, extension-sensitive sheaf receivers, and stratified metric wall completion as the next coupled frontier."),
 7356:("theory153-current-root-federation.md","Theory 153 current-root multiscale federation","The current root retains twenty-four lazy result handles, seven lossless lenses, eighteen positive routes, eight negatives, ten query handles, seven client panels, and a current-root smoke-tested default proposal driver without copying semantic payloads."),
}
SLUGS={w:"Theory153-"+d[10:-3] for w,(d,_,_) in ENTRIES.items()};PANEL=ROOT/"theory153-document-integration-panel.json";MSPANEL=ROOT/"theory153-multiscale-panel.json"

TYPED=r'''## Theory 153 -- braid, extension, collision, and default multiscale search

Theory 153 populates the first genuinely rank-two interaction chart.  Its
finite algebra fibre is the type-$A_2$ Iwahori--Hecke algebra

\[
(T_s-q)(T_s+1)=0,
\qquad T_sT_tT_s=T_tT_sT_t,
\]

verified on all $216$ basis triples and in a two-dimensional
Burau--Hecke receiver.  The full twist acts by $q^3$; at
$q=1+\epsilon$, $\epsilon^2=0$, its first response is $1+3\epsilon$.
Thus the Coxeter specialization forgets a detectable pure-braid/jet
residual.

The extension fibre is the one-arrow quiver $1\to2$.  The family
$M_a=(k\xrightarrow{a}k)$ has a nonsplit open orbit for $a\ne0$ and the
split object at $a=0$.  They have equal $K_0$ and additive trace but
endomorphism dimensions one and two.  Kernel and cokernel both jump by one
at the wall.  Underived BGP reflection is therefore valid on the surjective
open chart and fails at the wall; the sourced derived equivalence retains the
correction.  For the positive scalar moment equation
$\lambda=|a|^2$, the Kähler chart excludes that wall and its inverse
conditioning grows as $\lambda^{-1/2}$ toward it.

The collision fibre retains the five partitions of three points, their
three pairwise diagonals, $B_3$ path histories, the $S_3$ endpoint quotient,
Ran disjoint product, and sourced fusion.  A source-pinned Iwahori
distinguished triangle maps under alternating Frobenius trace to the Hecke
quadratic relation.  This is an exact source-plus-native adapter; it does not
identify the coefficient jet with categorical $\operatorname{Ext}^1$.

The resulting 24-field **BraidExtensionCollisionFibre** supports a residual
totalizer retaining pure braid, extension class, kernel/cokernel jump,
$q$-jet response, and collision base-change debt.  Relative dimension now
includes Coxeter length, partition rank, collision codimension, Ext degree,
cohomological degree, Hecke degree, jet order, and coherence rank.  Fold
groups the disjoint family, fusion fibre, extension triangle, and receiver;
ETP hosts their mixed-arity operation family.  Folded EML remains a
compiler-shape candidate only.

Finally, `AtlasSearchQuery` gives the atlas a common zero-copy search entry
point.  It stages strict, one-/two-axis relaxed, bounded multi-input, and
higher-cell search over an immutable root plus a current overlay.  A matched
ablation passed six gates, so this driver is now the default **proposal**
interface.  It has no promotion method: native or source-pinned external
checkers remain authoritative.

This finite chart does not construct categorical braid coherence,
nearby-cycle base change, affine Iwahori translations, a general geometric
Satake equivalence, or the classic Hodge conjecture.

> **Freeze evidence, not ontology.**

'''

ROAD=r'''## Theory 153 -- categorical wall transport after default search

Theory 153 closes the finite $A_2$/Iwahori client requested by Theory 152 and
turns multiscale interaction search into the default proposal interface.  Its
most useful mathematical discovery is not an unguarded identification: the
coefficient jet, categorical extension, and collision wall are three
different axes.  They meet through a source-pinned triangle-to-trace adapter,
while the positive Kähler/BGP chart and the rank-drop residual cover
complementary open and boundary strata.

The next campaign should attack this chart vertically rather than merely add
more finite analogies:

1. construct an explicit categorical $A_2$ braid client, preferably through
   Bott--Samelson/Rouquier or a small stratified-sheaf model, and compare its
   cone triangles with the current Hecke shadow;
2. calculate nearby/vanishing-cycle base change on one explicit collision
   family and retain an extension-sensitive sheaf receiver above $K_0$;
3. add affine translations, Bernstein/center data, and the spherical
   idempotent to the Iwahori fibre, keeping local-Langlands parameter debt;
4. seek a stratified or completed metric whose boundary object records the
   $\lambda^{-1/2}$ distortion instead of demanding a smooth extension;
5. let the default driver choose scale and query combinations adaptively,
   but benchmark every proposed promotion against native checkers and retain
   all negative residuals.

The prospective higher cell has braid homotopy, extension triangle, and
collision base change as faces.  Constructing its categorical filler would
turn the strongest current source-bounded route into a reusable theorem
schema and could feed the Langlands, Kähler, nearby-cycle, and Hodge
benchmarks simultaneously.

> **Freeze evidence, not ontology.**

'''

def integrate(path,marker,section,status_old,status_new):
 text=path.read_text()
 if marker not in text:
  text=text.replace(status_old,status_new).replace("## Theory 152",section+"## Theory 152",1);path.write_text(text)

def documents():
 typed=" ".join((ROOT/"typed-complex.md").read_text().split());road=" ".join((ROOT/"global-relation-complex-roadmap.md").read_text().split())
 return {"typed":{"status":"through Theory 153" in typed,"Hecke":all(x in typed for x in ("T_sT_tT_s","216","q^3")),"extension":all(x in typed for x in ("M_a","endomorphism dimensions","Kernel and cokernel")),"Kahler":"lambda^{-1/2}" in typed,"collision":all(x in typed for x in ("five partitions","B_3","distinguished triangle")),"fibre":"BraidExtensionCollisionFibre" in typed,"driver":"default **proposal**" in typed,"scope":"does not construct categorical braid" in typed},
 "roadmap":{"status":"through Theory 153" in road,"categorical":"categorical $A_2$ braid" in road,"nearby":"nearby/vanishing-cycle base change" in road,"affine":"affine translations" in road,"metric":"lambda^{-1/2}" in road,"adaptive":"choose scale and query combinations adaptively" in road,"benchmarks":all(x in road for x in ("Langlands","Kähler","Hodge"))}}

def checks(work,d):
 base=phase_common(work,ENTRIES[work][0])
 if work==7354:return {**base,**d["documents"]["typed"],"all_typed":all(d["documents"]["typed"].values())}
 if work==7355:return {**base,**d["documents"]["roadmap"],"all_roadmap":all(d["documents"]["roadmap"].values())}
 m=d["multiscale"];atlas=json.loads((ROOT/"theory153-atlas-integration-panel.json").read_text())["atlas"];total=sum(atlas["global_counts"].values())
 return {**base,"recursive":m["recursive_exact"],"SQLite":m["SQLite_exact"],"virtual":m["atlas_records_virtual"]==total,"zero_copy":m["payloads_copied"]==0,"handles24":m["lazy_handles"]==24,"routes18":m["routes"]==18,"negatives8":m["negative_routes"]==8,"queries10":m["queries"]==10,"clients7":m["clients"]==7,"lenses7":m["lossless_adapters"]==7,"default":m["default_driver"]}

def run(work,write=False):
 if write:materialize(work,ENTRIES,SLUGS)
 if write and work==7354:integrate(ROOT/"typed-complex.md","## Theory 153 -- braid, extension",TYPED,"through Theory 152","through Theory 153")
 if write and work==7355:integrate(ROOT/"global-relation-complex-roadmap.md","## Theory 153 -- categorical wall",ROAD,"through Theory 152","through Theory 153")
 d={"documents":documents(),"historical_work_replays":0}
 if work==7356:
  d["multiscale"]=multiscale_compute(write)
  if write:MSPANEL.write_text(json.dumps(d["multiscale"],sort_keys=True,indent=2)+"\n")
 if write:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 r=emit(work,SLUGS[work],d,checks(work,d),write=write)
 if r["failures"]:raise SystemExit(r)
 return r
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
