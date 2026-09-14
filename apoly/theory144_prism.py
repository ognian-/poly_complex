#!/usr/bin/env python3
"""Typed Fermat--node response-prism interface, Works 5607--5611."""
from __future__ import annotations

import argparse
import itertools
import json

from theory144_common import ROOT, emit, materialize, matmul, phase_common, rank_mod


ENTRIES = {
  5607: ("theory144-prism-vertex-cube.md", "Fermat--node prism vertex cube", """
The response prism is made precise as a partial typed 3-cube. Its axes are
geometry (Fermat/node), observer (cycle/period), and coefficient
(integral/Tate-realized). The eight vertices are not identified: the Fermat
cycle vertex is only a selected order-21 presentation jet, while the node
cycle vertex is a relative graph precycle. This prevents the desired
specialization from being smuggled into the notation.
"""),
  5608: ("theory144-prism-edge-ledger.md", "Response-prism edge ledger", """
The cube has twelve oriented comparison ports. Five are already native exact
on chosen data, two are guarded formal/local transports, and five are open
construction maps. In particular, coefficient extension of a finite
presentation and the node tame-to-period map exist, whereas Fermat-to-node
cycle specialization and the Fermat regulator edge do not. Edge status is
part of incidence.
"""),
  5609: ("theory144-prism-face-curvature.md", "Response-prism face curvature", """
Each of the six squares carries the difference between its two composite
boundary routes. The node cycle/period coefficient square is flat. The
Fermat realization face, two geometry faces, and the integral/Tate
specialization faces retain named curvature values rather than being
declared commutative. A face can therefore exist as a residual 2-cell before
its comparison theorem exists.
"""),
  5610: ("theory144-prism-Bianchi-coherence.md", "Prism Bianchi coherence", """
The oriented cubical boundary matrices have ranks 7, 5, and 1 and satisfy
d1 d2 = d2 d3 = 0 over three independent primes. Consequently the six face
curvatures of any genuine edge assignment obey the cubical Bianchi relation:
their oriented total boundary vanishes. This necessary coherence does not
make any individual open curvature zero.
"""),
  5611: ("theory144-prism-interface-verdict.md", "Response-prism interface verdict", """
The Fermat--node response prism is now a finite, rank-skipping search object:
eight typed vertices, twelve typed edges, six residual faces, and one
coherence 3-cell. Its topology is contractible, but its semantic closure has
five absent edge maps and five non-certified faces. The next phases must
construct geometry and Chow data, not add more formal incidence.
"""),
}
SLUGS = {w:"Theory144-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL = ROOT/"theory144-prism-interface-panel.json"
AXES = ("geometry","observer","coefficient")


def cube_complex():
    vertices = list(itertools.product((0,1), repeat=3))
    vi = {v:i for i,v in enumerate(vertices)}
    edges = []
    for v in vertices:
        for d in range(3):
            if v[d] == 0:
                target = tuple(1 if i==d else v[i] for i in range(3))
                edges.append((v,target,d))
    ei = {(u,v):i for i,(u,v,_d) in enumerate(edges)}
    faces = []
    for a,b in ((0,1),(0,2),(1,2)):
        fixed = ({0,1,2}-{a,b}).pop()
        for value in (0,1):
            faces.append((a,b,fixed,value))
    d1 = [[0]*len(edges) for _ in vertices]
    for j,(u,v,_d) in enumerate(edges):
        d1[vi[u]][j] = -1
        d1[vi[v]][j] = 1
    d2 = [[0]*len(faces) for _ in edges]
    for j,(a,b,fixed,value) in enumerate(faces):
        base = [0,0,0]; base[fixed] = value
        def edge(dim, other, other_value):
            u = list(base); u[other] = other_value; u[dim] = 0
            v = list(u); v[dim] = 1
            return ei[(tuple(u),tuple(v))]
        for index,sign in ((edge(b,a,1),1),(edge(b,a,0),-1),
                           (edge(a,b,1),-1),(edge(a,b,0),1)):
            d2[index][j] = sign
    d3 = [[0] for _ in faces]
    for j,(a,b,fixed,value) in enumerate(faces):
        d3[j][0] = ((-1)**fixed) * (1 if value==1 else -1)
    return vertices,edges,faces,d1,d2,d3


def vertex_name(v):
    return ("Fermat" if v[0]==0 else "node") + "-" + \
           ("cycle" if v[1]==0 else "period") + "-" + \
           ("integral" if v[2]==0 else "Tate")


EDGE_STATUS = {
 ("geometry","cycle","integral"):("open","Fermat-to-node higher-Chow specialization"),
 ("geometry","period","integral"):("open","only a formal filtered-degeneration target is known"),
 ("geometry","cycle","Tate"):("open","base-changed specialization requires source map"),
 ("geometry","period","Tate"):("open","global filtered period comparison"),
 ("observer","Fermat","integral"):("guarded","cycle class/IVHS, not regulator"),
 ("observer","node","integral"):("native-exact-local","tame-to-nearby logarithmic period"),
 ("observer","Fermat","Tate"):("open","Fermat regulator realization"),
 ("observer","node","Tate"):("native-exact-local","base-changed tame-period map"),
 ("coefficient","Fermat","cycle"):("native-exact-chosen","finite presentation coefficient extension"),
 ("coefficient","Fermat","period"):("guarded","chosen Tate period comparison"),
 ("coefficient","node","cycle"):("native-exact-chosen","finite-free graph base change"),
 ("coefficient","node","period"):("native-exact-chosen","chosen Tate logarithmic period"),
}

FACE_STATUS = {
 "node-observer-coefficient":("flat-local","finite-free base change of coefficient-one square"),
 "Fermat-observer-coefficient":("open-curvature","global regulator comparison"),
 "cycle-geometry-coefficient":("open-curvature","specialization before/after base change"),
 "period-geometry-coefficient":("open-curvature","filtered period degeneration"),
 "integral-geometry-observer":("open-curvature","integral Fermat-node regulator"),
 "Tate-geometry-observer":("open-curvature","Tate-realized Fermat-node regulator"),
}


def compute():
    vertices,edges,faces,d1,d2,d3 = cube_complex()
    zero12 = matmul(d1,d2)
    zero23 = matmul(d2,d3)
    edge_rows = []
    for u,v,d in edges:
        axis=AXES[d]
        if axis=="geometry":
            key=(axis,"cycle" if u[1]==0 else "period",
                 "integral" if u[2]==0 else "Tate")
        elif axis=="observer":
            key=(axis,"Fermat" if u[0]==0 else "node",
                 "integral" if u[2]==0 else "Tate")
        else:
            key=(axis,"Fermat" if u[0]==0 else "node",
                 "cycle" if u[1]==0 else "period")
        status,residual=EDGE_STATUS[key]
        edge_rows.append({"source":vertex_name(u),"target":vertex_name(v),
                          "axis":axis,"status":status,"residual":residual})
    return {
      "axes":AXES,
      "vertices":[{"coordinate":v,"name":vertex_name(v)} for v in vertices],
      "edges":edge_rows,
      "faces":[{"name":name,"status":status,"curvature":curvature}
               for name,(status,curvature) in FACE_STATUS.items()],
      "cell_counts":[len(vertices),len(edges),len(faces),1],
      "Euler":len(vertices)-len(edges)+len(faces)-1,
      "boundary":{"d1":d1,"d2":d2,"d3":d3,
                  "ranks":[[rank_mod(d,p) for d in (d1,d2,d3)]
                           for p in (1009,1013,1019)],
                  "d1d2_zero":all(x==0 for row in zero12 for x in row),
                  "d2d3_zero":all(x==0 for row in zero23 for x in row)},
      "edge_status_counts":{
        status:sum(row["status"]==status for row in edge_rows)
        for status in sorted({row["status"] for row in edge_rows})},
      "flat_faces":sum(row[0]=="flat-local" for row in FACE_STATUS.values()),
      "open_faces":sum(row[0]=="open-curvature" for row in FACE_STATUS.values()),
      "global_prism_complete":False,
      "historical_replays":0,
    }


def checks(work,data):
    base={"cells_8_12_6_1":data["cell_counts"]==[8,12,6,1],
          "Euler1":data["Euler"]==1,
          "ranks":data["boundary"]["ranks"]==[[7,5,1]]*3,
          "chain":data["boundary"]["d1d2_zero"] and data["boundary"]["d2d3_zero"],
          "no_replay":data["historical_replays"]==0}
    if work==5607:
        return {**base,"axes3":len(data["axes"])==3,
                "vertices_unique":len({x["name"] for x in data["vertices"]})==8}
    if work==5608:
        return {**base,"edges12":len(data["edges"])==12,
                "exact5":sum(k.startswith("native-exact") and v for k,v in data["edge_status_counts"].items())==5,
                "guarded2":data["edge_status_counts"].get("guarded")==2,
                "open5":data["edge_status_counts"].get("open")==5,
                "residuals":all(x["residual"] for x in data["edges"])}
    if work==5609:
        return {**base,"faces6":len(data["faces"])==6,
                "flat1":data["flat_faces"]==1,"open5":data["open_faces"]==5}
    if work==5610:
        return {**base,"boundary_square":data["boundary"]["d1d2_zero"],
                "Bianchi":data["boundary"]["d2d3_zero"]}
    return {**base,"five_absent":data["edge_status_counts"]["open"]==5,
            "five_nonflat":data["open_faces"]==5,
            "not_complete":not data["global_prism_complete"]}


def run(work:int,write:bool=False):
    if write:
        materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==5607:
        PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
          "authority":"new typed cubical interface and exact cellular calculation; missing maps retained"}
    result=emit(work,SLUGS[work],body,
                {**phase_common(work,ENTRIES[work][0]),**checks(work,data)},write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True)
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    run(args.work,args.write)
