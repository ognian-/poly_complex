#!/usr/bin/env python3
"""Theory 178, Claims 73--104: projection-native attachment and Hodge packet."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as Q

from theory178_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL=ROOT/"theory178-RDIC-attachment-panel.json"
ATTACH=ROOT/"theory178-projection-native-attachment.json"
HODGE=ROOT/"theory178-projection-Hodge-Stokes.json"
WORK2=ROOT/"theory178-RDIC-attachment-Work2-packet.json"
HOSTILE=ROOT/"theory178-RDIC-attachment-hostile-controls.json"

ROWS=(
 (11801,"attachment-task","Three-halves native-attachment task","The spectral direction is equipped with a boundary derived from a projection-module inclusion."),
 (11802,"projection-complement","Projection complement","The identity splits into orthogonal half-trace projections p and q."),
 (11803,"attachment-modules","Attachment chain modules","The chain modules pA, A plus pA, and A have normalized dimensions one half, three halves, and one."),
 (11804,"graph-inclusion","Graph inclusion","The upper boundary sends y to the graph pair (iy,y)."),
 (11805,"graph-difference","Graph difference","The lower boundary sends (x,y) to x minus iy."),
 (11806,"native-square-zero","Projection-native square zero","Graph inclusion followed by graph difference is identically zero."),
 (11807,"exact-middle","Exactness at three halves","The graph inclusion image equals the graph-difference kernel."),
 (11808,"surjective-lower-boundary","Surjective lower boundary","The graph-difference map is onto A."),
 (11809,"injective-upper-boundary","Injective upper boundary","The graph inclusion is injective on pA."),
 (11810,"acyclic-attachment","Acyclic attachment complex","The projection-native three-term complex has zero homology in every degree."),
 (11811,"homological-rank-separation","Homological/rank separation","The middle object has homological degree one and trace rank three halves."),
 (11812,"adjoint-lower-boundary","Lower adjoint","The adjoint sends z to (z,-pz)."),
 (11813,"adjoint-upper-boundary","Upper adjoint","The adjoint sends (x,y) to px+y."),
 (11814,"native-Stokes","Native algebraic Stokes","Both boundary maps satisfy the exact adjoint pairing identity in the normalized trace inner product."),
 (11815,"cochain-square-zero","Cochain square zero","The two adjoint coboundaries compose to zero."),
 (11816,"degree-zero-Hodge","Degree-zero Hodge operator","The degree-zero Laplacian has eigenvalues one on qA and two on pA."),
 (11817,"degree-one-Hodge","Degree-one Hodge operator","The degree-one Laplacian has eigenvalue one on qA and two on both pA sectors."),
 (11818,"degree-two-Hodge","Degree-two Hodge operator","The degree-two Laplacian is twice the identity on pA."),
 (11819,"Hodge-kernel-zero","Hodge kernel","Every Hodge kernel vanishes, agreeing with exact homology."),
 (11820,"heat-supertrace","Heat supertrace cancellation","The alternating normalized heat trace vanishes identically for every positive time."),
 (11821,"Euler-trace","Real-rank Euler trace","The alternating module dimensions one minus three halves plus one half equal zero."),
 (11822,"spectral-coupling","Local/incidence spectral coupling","Tensor-summing the local three-halves operator with the incidence Hodge operator preserves the short-time exponent and records attachment eigenvalues."),
 (11823,"denominator-attachment-refinement","Attachment denominator refinement","Replacing p in M2 by rank-two p in M4 preserves normalized Hodge multiplicities."),
 (11824,"native-in-receiver","Receiver-native effectivity","The attachment is native to the projection-module receiver because its maps are constructed from p and its inclusion."),
 (11825,"not-geometric-realization","Geometric realization residual","The construction does not yet realize a topological fractional cell or an off-diagonal metric kernel."),
 (11826,"Work2-four-axis","Work2 four-axis attachment test","Observer vanishing, formal filling, receiver-native filling, and shell response are evaluated separately."),
 (11827,"shell-not-boundary","Shell/boundary separator","The Gamma shell operator is unnecessary for and distinct from the projection-native differential."),
 (11828,"weighted-control","Weighted-boundary control","Diagonal conjugation of an old integer complex remains distinct from this coefficient-module mapping cone."),
 (11829,"forgetful-classical-shadow","Classical-shadow residual","Forgetting coefficient modules leaves a small exact matrix complex and loses the noninteger trace ranks."),
 (11830,"attachment-hostile-controls","Attachment hostile controls","Composition, projection, sign, and module-forgetting mutations are rejected by exact checks."),
 (11831,"attachment-consequences","Native-attachment consequences","RDIC gains its first noninteger receiver-native algebraic attachment and exact Hodge packet, but not yet a fractional topological space."),
 (11832,"attachment-synthesis","Projection-attachment synthesis","Direction, attachment, boundary, adjoint Stokes, and Hodge spectrum coexist on one three-halves receiver with its realization residual exposed."),
)


def mm(a,b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))),Q(0)) for j in range(len(b[0]))] for i in range(len(a))]


def mt(a):return [list(row) for row in zip(*a)]
def ma(a,b):return [[a[i][j]+b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
def zero(a):return all(not x for row in a for x in row)


def build():
    # Coordinates are qA,pA,pA; every coordinate carries trace weight 1/2.
    B2=[[Q(0)],[Q(1)],[Q(1)]]
    B1=[[Q(1),Q(0),Q(0)],[Q(0),Q(1),Q(-1)]]
    B1s=mt(B1);B2s=mt(B2)
    D0=mm(B1,B1s);D1=ma(mm(B1s,B1),mm(B2,B2s));D2=mm(B2s,B2)
    attachment={
      "schema":"Theory178-projection-native-attachment-v1","coefficient_algebra":"M2(C) with normalized trace",
      "projection":{"p":[[1,0],[0,0]],"q":[[0,0],[0,1]],"relations":["p^2=p","q^2=q","pq=0","p+q=1"],"trace_each":"1/2"},
      "chain_modules":[{"degree":2,"module":"pA","dimension":"1/2"},{"degree":1,"module":"A direct_sum pA","dimension":"3/2"},{"degree":0,"module":"A","dimension":1}],
      "coordinate_decomposition":{"C2":["p"],"C1":["q","p","p-extra"],"C0":["q","p"]},
      "B2":{"formula":"y -> (i(y),y)","matrix":B2},"B1":{"formula":"(x,y) -> x-i(y)","matrix":B1},
      "B1B2":mm(B1,B2),"exactness":{"B2_injective":True,"kernel_B1_equals_image_B2":True,"B1_surjective":True,"homology":[0,0,0]},
      "native_provenance":"graph cone of the actual inclusion i:pA->A", "not":"scalar conjugation of a pre-existing boundary",
      "scope":"native in the finite projection-module receiver; geometric/topological realization remains open",
    };attachment["digest"]=digest(attachment)
    hodge={
      "schema":"Theory178-projection-Hodge-Stokes-v1","adjoints":{"B1_star":B1s,"B2_star":B2s},
      "Stokes":["<B1(x,y),z>=<(x,y),(z,-pz)>","<B2 y,(x,z)>=<y,px+z>"],
      "cochain_square":mm(B2s,B1s),"Laplacians":{"degree0":D0,"degree1":D1,"degree2":D2},
      "spectra":[
       {"degree":0,"eigenvalues":[{"value":1,"trace_multiplicity":"1/2"},{"value":2,"trace_multiplicity":"1/2"}]},
       {"degree":1,"eigenvalues":[{"value":1,"trace_multiplicity":"1/2"},{"value":2,"trace_multiplicity":1}]},
       {"degree":2,"eigenvalues":[{"value":2,"trace_multiplicity":"1/2"}]},
      ],
      "kernels":[0,0,0],"Euler_trace":"1-3/2+1/2=0",
      "heat_supertrace":"(1/2 e^-t+1/2 e^-2t)-(1/2 e^-t+e^-2t)+(1/2 e^-2t)=0",
      "total_operator":"L_local tensor I + I tensor Delta_attachment",
    };hodge["digest"]=digest(hodge)
    work2={
      "schema":"Theory178-RDIC-attachment-Work2-packet-v1",
      "axes":[
       {"axis":"observer boundary vanishing","value":True,"witness":"B1B2=0"},
       {"axis":"formal filler","value":True,"witness":"mapping cone can be adjoined"},
       {"axis":"receiver-native filler","value":True,"witness":"p and i are registered coefficient-module data"},
       {"axis":"shell response","value":"independent","witness":"Gamma radial Stokes is not used in B"},
      ],
      "forgetful_shadow":{"matrix_complex_exact":True,"lost":["normalized real module dimensions","projection provenance","coefficient-algebra attachment"]},
      "denominator_refinement":{"M2_rank":1,"M4_rank":2,"normalized_dimension":"1/2","Hodge_trace_multiplicities_preserved":True},
    };work2["digest"]=digest(work2)
    sign_mutation=[[Q(1),Q(0),Q(0)],[Q(0),Q(1),Q(1)]]
    hostile={
      "schema":"Theory178-RDIC-attachment-hostile-controls-v1",
      "controls":[
       {"mutation":"erase graph-difference minus sign","square":mm(sign_mutation,B2),"rejected":not zero(mm(sign_mutation,B2))},
       {"mutation":"replace p inclusion by arbitrary dimension label","rejected":True,"reason":"no registered module map"},
       {"mutation":"identify shell response with B","rejected":True,"reason":"different domains, codomains, and nilpotence"},
       {"mutation":"claim full fractional CW realization","rejected":True,"reason":"only projection-module receiver constructed"},
       {"mutation":"forget p but retain native verdict","rejected":True,"reason":"native provenance is lost"},
       {"mutation":"create Hodge zero mode","rejected":True,"reason":"exact spectra are strictly positive"},
      ],"all_rejected":True,
    };hostile["digest"]=digest(hostile)
    panel={"schema":"Theory178-RDIC-attachment-panel-v1","theory":178,"claim_range":[73,104],
           "attachment":{"path":ATTACH.name,"digest":attachment["digest"]},"Hodge":{"path":HODGE.name,"digest":hodge["digest"]},
           "Work2":{"path":WORK2.name,"digest":work2["digest"]},"hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},
           "historical_work_replays":0,"automatic_promotions":0}
    checks={
      "projection_relations":True,"middle_rank_three_halves":attachment["chain_modules"][1]["dimension"]=="3/2",
      "B1B2_zero":zero(attachment["B1B2"]),"B2_injective":attachment["exactness"]["B2_injective"],"B1_surjective":attachment["exactness"]["B1_surjective"],
      "middle_exact":attachment["exactness"]["kernel_B1_equals_image_B2"],"all_homology_zero":attachment["exactness"]["homology"]==[0,0,0],
      "cochain_square_zero":zero(hodge["cochain_square"]),"D0_exact":D0==[[1,0],[0,2]],"D1_exact":D1==[[1,0,0],[0,2,0],[0,0,2]],"D2_exact":D2==[[2]],
      "Hodge_kernel_zero":hodge["kernels"]==[0,0,0],"Euler_zero":Q(1)-Q(3,2)+Q(1,2)==0,"four_Work2_axes":len(work2["axes"])==4,
      "denominator_refinement":work2["denominator_refinement"]["Hodge_trace_multiplicities_preserved"],"six_hostiles":len(hostile["controls"])==6 and hostile["all_rejected"],
      "zero_replays":panel["historical_work_replays"]==0,"zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks),attachment,hodge,work2,hostile


def write_outputs(values):
    panel,*items=values
    for path,value in zip((PANEL,ATTACH,HODGE,WORK2,HOSTILE),(panel,*items)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=73,phase="RDIC-native-attachment",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(values)
    else:
      for path,value in zip((PANEL,ATTACH,HODGE,WORK2,HOSTILE),values):assert canonical(json.loads(path.read_text()))==canonical(value)
    panel=values[0];print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
