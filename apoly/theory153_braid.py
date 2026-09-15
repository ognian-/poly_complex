#!/usr/bin/env python3
"""Exact A2 Iwahori/Hecke braid client, Works 7229--7252."""
from __future__ import annotations
import argparse,json
from theory153_common import ROOT,emit,materialize,phase_common,serial
from theory153_exact import hecke_panel,jet_panel

ROWS=[
 ("A2-Coxeter-client","Finite A2 Coxeter client","The native client uses W=S3 with two simple reflections, inversion length, six basis elements, and the length-three braid relation."),
 ("S3-length-geometry","S3 length geometry","The six Coxeter lengths are 0,1,1,2,2,3. Length-increasing and length-decreasing chambers determine the two branches of Hecke multiplication."),
 ("Hq-basis","Symbolic H_q(S3) basis","One basis vector T_w is retained for every w in S3 over Q[q]; no commutative polynomial encoding replaces the noncommutative product."),
 ("Hq-multiplication","Length-recursive Hecke multiplication","Right multiplication by a simple generator is T_ws when length rises and qT_ws+(q-1)T_w when length falls."),
 ("Hq-quadratic","Iwahori quadratic relation","Both generators satisfy (T_s-q)(T_s+1)=0 exactly in the symbolic six-dimensional algebra."),
 ("Hq-braid","Iwahori braid relation","The two length-three products T_s T_t T_s and T_t T_s T_t are equal as symbolic Q[q]-linear combinations."),
 ("Hq-associativity","Hecke associativity census","All 216 triples of basis elements associate under the independently implemented length-recursive multiplication."),
 ("KL-extension-basis","Kazhdan--Lusztig rank-one extension basis","For C_s=T_s+1, C_s^2=(q+1)C_s, while the corrected A2 relation C_s C_t C_s-qC_s=C_t C_s C_t-qC_t retains its lower term."),
 ("Burau-Hecke-representation","Two-dimensional Burau--Hecke receiver","The negative reduced Burau matrices have eigenvalues q and -1 and therefore factor the braid representation through H_q(S3)."),
 ("matrix-quadratic","Matrix quadratic certificate","Both two-dimensional generator matrices satisfy the same symbolic quadratic relation as the regular Hecke client."),
 ("matrix-braid","Matrix braid certificate","The two matrix words of length three coincide over Q[q], supplying an orthogonal finite receiver for the algebra computation."),
 ("full-twist","Full-twist scalar","The central B3 word (st)^3 acts by q^3 times the identity in the two-dimensional receiver; this records information erased at q=1."),
 ("q1-specialization","q=1 Coxeter specialization","At q=1 the Hecke basis specializes to the group algebra of S3 and the simple generators become involutions. This is an algebra specialization, not a finite residue field."),
 ("dual-number-lift","First-order q=1 lift","Substitution q=1+epsilon with epsilon squared zero retains the tangent of the Hecke deformation instead of flattening immediately to the Coxeter quotient."),
 ("jet-braid","First-jet braid relation","The length-three braid relation survives simultaneously in value and epsilon coefficient."),
 ("jet-full-twist","First-jet full twist","The full twist becomes (1+3epsilon) times the identity, making the infinitesimal central response visible."),
 ("sign-root-shadow","Sign-twisted root-lattice shadow","The q=1 two-dimensional Hecke receiver is the sign twist of the standard A2 reflection representation; equal dimensions alone do not identify their integral markings."),
 ("character-shadow","A2 character shadow","Simple reflections have trace zero, three-cycles trace minus one, and the full twist becomes trivial after q=1 specialization."),
 ("Iwahori-source-relation","Source-pinned Iwahori relation","The motivic affine-flag source identifies the quadratic function relation as the Frobenius-trace shadow of geometric convolution at Iwahori level."),
 ("Tate-triangle-source","Source-pinned Tate extension triangle","The same source supplies a distinguished triangle for convolution by a simple stratum; its shifts and Tate twists are retained above the Hecke function identity."),
 ("trace-decategorification","Trace decategorification map","Alternating Frobenius trace sends the sourced triangle to T_s^2=(q-1)T_s+q while forgetting its extension class."),
 ("Iwahori-level-receiver","Iwahori-level receiver","Theory 152's spherical rank-one port now has a native finite Iwahori A2 receiver, guarded by level, q, length, and normalization."),
 ("braid-extension-port","Braid-to-extension successor port","The KL lower term and sourced distinguished triangle identify where extension data enters the braid client; equality in H_q remains only its decategorified shadow."),
 ("A2-braid-theorem","Theory 153 A2 braid theorem","The regular Hecke algebra, the Burau--Hecke receiver, q=1 Coxeter specialization, and first jet agree on their guarded common relations and disagree exactly where coefficient or categorical information is forgotten."),
]
ENTRIES={7229+i:(f"theory153-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={7229+i:f"Theory153-{s}" for i,(s,_,_) in enumerate(ROWS)};PANEL=ROOT/"theory153-braid-panel.json"

def compute():return {"Hecke":hecke_panel(),"jet":jet_panel(),"historical_work_replays":0}
def checks(work,d):
 h=d["Hecke"];j=d["jet"]
 return {**phase_common(work,ENTRIES[work][0]),"basis6":len(h["basis"])==6,"lengths":h["lengths"]==[0,1,1,2,2,3],
  "quadratic":all(h["quadratic"].values()),"braid":h["braid"],"associative216":h["associativity_checks"]==216,
  "KL":all(h["KL"].values()),"matrix":all(h["matrix"].values()),"q1":all(h["specialization_q1"].values()),
  "jet_braid":j["braid_first_jet"],"jet_twist":j["full_twist_1_plus_3epsilon"],"trace_jet":j["generator_trace"]==(0,1),
  "no_replay":d["historical_work_replays"]==0}
def run(work,write=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write:PANEL.write_text(json.dumps(serial(d),sort_keys=True,indent=2)+"\n")
 r=emit(work,SLUGS[work],d,checks(work,d),write=write)
 if r["failures"]:raise SystemExit(r)
 return r
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(serial(run(a.work,a.write)),sort_keys=True,indent=2))
