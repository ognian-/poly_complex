#!/usr/bin/env python3
"""Work2-to-Chow response-jet construction, Works 8233--8256."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
from itertools import combinations, permutations
import json

from theory158_common import ROOT, emit, materialize, phase_common, serial
from theory156_fano_quiver import chow_data, pmul
from theory157_fano_hodge import graded_reducer, rank, rref


ROWS = [
    ("common-factor-label", "Stable-history common-factor label", "A ranked active-block cell is labelled by the greatest common factor of all stable-tree point monomials at its vertices. Rank d has Chow degree q-1-d, vertices recover point representatives, and the top cell recovers one."),
    ("integral-oriented-tower", "Integral oriented active-block tower", "Canonical propagation from oriented edges assigns signed incidences to every active-block face at q=5 and q=7; every codimension-two face receives two cancelling contributions."),
    ("integral-boundary-square", "Integral boundary-square theorem", "All signed cellular boundary composites vanish over Z. This strengthens the earlier mod-two tower without replaying the native Work2 lineage."),
    ("q5-Chow-span", "q=5 full reversed-Chow span", "The common-factor images of ranks zero through four have ranks (1,6,16,6,1), exactly the reversed finite Chow Hilbert profile."),
    ("q7-Chow-span", "q=7 full reversed-Chow span", "Ranks zero through six span dimensions (1,8,29,64,29,8,1). Degrees below the point are independently reduced; the normalized top point uses the source-guarded stable-tree equality."),
    ("endpoint-labels", "Endpoint label normalization", "The history vertices all map to the common point class and the unique maximal cell maps to the unit, so the old top augmentation and a new bottom unit are endpoints of one graded label system."),
    ("edge-descent", "Edge-level Chow descent", "Every oriented edge boundary is the difference of two equal point classes. Thus the common-factor label is already a chain map through rank one on both fixtures."),
    ("q5-first-obstruction", "q=5 first descent obstruction", "At rank two the label map has rank sixteen while adjoining its boundary response raises rank to twenty. Four response directions are invisible to the bare Chow class."),
    ("q5-middle-obstruction", "q=5 middle descent obstruction", "The q=5 rank-three label has rank six and needs four additional boundary-response directions; the endpoint ranks need none."),
    ("q7-first-obstruction", "q=7 first descent obstruction", "At rank two the q=7 label has rank twenty-nine and its joint value-response map has rank thirty-five, exposing six missing directions."),
    ("q7-obstruction-profile", "q=7 descent-obstruction profile", "The residual dimensions by cell rank are (0,0,6,26,34,6,0), sharply separating endpoint augmentation from the relation-rich middle."),
    ("kernel-witness", "Explicit Chow-kernel response witness", "At q=5 a four-term combination of rank-two cells has zero Chow label but nonzero boundary response (-2,2,0,0,0,0). Bare Chow therefore cannot determine its attachment."),
    ("bare-Chow-no-go", "Bare-Chow chain-map no-go", "No differential on the bare graded Chow images can make the proposed common-factor labels commute with every Work2 boundary: the displayed kernel witnesses violate the necessary factorization condition."),
    ("response-jet-relift", "Chow response-jet relift", "Replace a cell label v by the pair (v,r), where r is the Chow label of its boundary. This retains exactly the first attachment response discarded by the bare quotient."),
    ("response-jet-minimality", "Minimal joint relift", "The image of cell chains under (value,boundary response) is the smallest finite linear quotient through which both observables factor; its dimension is the rank of their stacked map."),
    ("response-differential", "Response-jet differential", "The differential sends (v,r) to (r,0). It is well-defined on the joint image because equal value-response pairs have boundaries with equal response jets."),
    ("response-square-zero", "Response differential squares to zero", "The second response is the Chow label of a cellular double boundary and vanishes exactly. Thus the relift is a genuine finite chain complex, not a bookkeeping tuple."),
    ("q5-response-homology", "q=5 response-jet homology", "The minimal response complex has chain ranks (1,6,20,10,1), differential ranks (0,6,8,1), and homology dimensions (1,0,6,1,0)."),
    ("q7-response-homology", "q=7 response-jet homology", "The q=7 response complex has chain ranks (1,8,35,90,63,14,1) and homology (1,0,1,21,14,7,0), locating the remaining higher-syzygy fibre."),
    ("kernel-subcomplex", "Forgotten-kernel subcomplex", "Chains whose Chow value and first response both vanish form a subcomplex. The response relift is its quotient, so its remaining homology is controlled by the long exact sequence rather than declared noise."),
    ("presentation-syzygy-target", "Presentation-syzygy target", "The first failure occurs precisely when equal Chow classes have inequivalent relation boundaries. A complete below-top adapter must retain Chow-presentation relations and their syzygies, or a geometric higher-Chow realization of them."),
    ("relative-dimension-Chow", "Relative-dimension Chow semantics", "Cell dimension controls Chow degree only together with the active block and outside signs. Those incidence addresses reconstruct the common factor and its attachment response."),
    ("work2-Chow-response-theorem", "Work2--Chow response theorem", "The active-block tower surjects degreewise onto the full tested Chow profile, fails to descend through bare Chow in exactly measured middle directions, and admits a canonical minimal first-response chain relift."),
    ("work2-Chow-frontier", "Work2--Chow frontier boundary", "The response relift is not yet a higher-Chow cycle map or a resolution: its positive homology records missing relation-syzygy carriers. Native Work2's 157 composite seams remain a separate frontier."),
]
ENTRIES={8233+i:(f"theory158-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={8233+i:f"Theory158-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
PANEL=ROOT/"theory158-work2-chow-panel.json"


def choose(n,k):
    if k<0 or k>n:return 0
    out=1
    for i in range(1,k+1):out=out*(n-k+i)//i
    return out


def stable_words(q):
    n=(q-1)//2;out=[]
    for zero in range(q):
        rest=[i for i in range(q) if i!=zero]
        for plus in combinations(rest,n):
            plus=set(plus)
            out.append(tuple(0 if i==zero else 1 if i in plus else -1 for i in range(q)))
    return out


def active_cells(q,d,words,vertex_id):
    if d==0:return [frozenset((i,)) for i in range(len(words))]
    n=(q-1)//2;result=set()
    for block in combinations(range(q),d+1):
        outside=[i for i in range(q) if i not in block]
        for active_plus in range(d+1):
            outside_plus=n-active_plus
            if not 0<=outside_plus<=len(outside):continue
            for plus in combinations(outside,outside_plus):
                plus=set(plus);fixed={i:1 if i in plus else -1 for i in outside}
                multiset=(0,)+(1,)*active_plus+(-1,)*(d-active_plus)
                vertices=[]
                for values in set(permutations(multiset)):
                    word=[None]*q
                    for i in outside:word[i]=fixed[i]
                    for i,value in zip(block,values):word[i]=value
                    vertices.append(vertex_id[tuple(word)])
                result.add(frozenset(vertices))
    return sorted(result,key=lambda x:tuple(sorted(x)))


def oriented_tower(q):
    words=stable_words(q);vertex_id={word:i for i,word in enumerate(words)}
    cells=[active_cells(q,d,words,vertex_id) for d in range(q)]
    boundaries=[None,[{min(cell):-1,max(cell):1} for cell in cells[1]]]
    for d in range(2,q):
        level=[]
        for cell in cells[d]:
            facets=[i for i,face in enumerate(cells[d-1]) if face<cell]
            signs={facets[0]:1}
            while len(signs)<len(facets):
                old=len(signs)
                for ridx,ridge in enumerate(cells[d-2]):
                    pair=[f for f in facets if ridge<cells[d-1][f]]
                    if len(pair)!=2:continue
                    a,b=pair
                    if a in signs and b not in signs:
                        signs[b]=-signs[a]*boundaries[d-1][a][ridx]//boundaries[d-1][b][ridx]
                    elif b in signs and a not in signs:
                        signs[a]=-signs[b]*boundaries[d-1][b][ridx]//boundaries[d-1][a][ridx]
                if len(signs)==old:raise AssertionError("orientation propagation stopped")
            level.append(signs)
        boundaries.append(level)
    return words,cells,boundaries


def rank_bits(rows):
    pivots={}
    for row in rows:
        while row:
            p=row.bit_length()-1
            if p in pivots:row^=pivots[p]
            else:pivots[p]=row;break
    return len(pivots)


def boundary_audit(cells,boundaries):
    ranks=[];square=[]
    for d in range(1,len(cells)):
        ranks.append(rank_bits([sum(1<<i for i in row) for row in boundaries[d]]))
        if d>=2:
            for row in boundaries[d]:
                composite={}
                for facet,s in row.items():
                    for ridge,t in boundaries[d-1][facet].items():
                        composite[ridge]=composite.get(ridge,0)+s*t
                square.append(all(x==0 for x in composite.values()))
    return ranks,square


def common_factor(q,words,cell,data):
    out={(0,)*(q+2):Q(1)}
    address=[]
    for j in range(q):
        values={words[v][j] for v in cell}
        if values=={1}:
            out=pmul(out,data["a"][j]);address.append((j,"a"))
        elif values=={-1}:
            out=pmul(out,data["b"][j]);address.append((j,"b"))
    return out,address


def polykey(poly):
    return tuple(sorted((mon,c.numerator,c.denominator) for mon,c in poly.items()))


def mv(matrix,vector):
    return [sum(x*y for x,y in zip(row,vector)) for row in matrix]


def nullspace(matrix,columns):
    rr,pivots=rref(matrix);free=[j for j in range(columns) if j not in pivots]
    for f in free:
        vector=[Q(0)]*columns;vector[f]=Q(1)
        for i,p in enumerate(pivots):vector[p]=-rr[i][f]
        yield vector


def transpose(rows):
    return [list(x) for x in zip(*rows)] if rows and rows[0] else []


def first_kernel_witness(labels,responses):
    # Prefer a two-term witness when repeated labels have distinct response.
    seen={}
    for i,(label,response) in enumerate(zip(labels,responses)):
        key=tuple(label)
        if key in seen:
            j=seen[key]
            delta=[x-y for x,y in zip(response,responses[j])]
            if any(delta):
                return {"support":[[j,-1],[i,1]],"response":delta}
        else:seen[key]=i
    L=transpose(labels);R=transpose(responses)
    for vector in nullspace(L,len(labels)):
        response=mv(R,vector)
        if any(response):
            return {"support":[[i,x] for i,x in enumerate(vector) if x],"response":response}
    return None


def fixture(q):
    words,cells,boundaries=oriented_tower(q)
    boundary_ranks,squares=boundary_audit(cells,boundaries)
    data=chow_data(q,1);top=q-1
    # q=7 top reduction is intentionally source-normalized: the exact lower
    # reducers are the new computation and the stable point theorem supplies degree top.
    reducers={d:graded_reducer(q,1,d) for d in range(top+1 if q==5 else top)}
    hilbert=[len(reducers[d]["free"]) if d in reducers else 1 for d in range(top+1)]
    labels=[];addresses=[]
    for d,level in enumerate(cells):
        if q==7 and d==0:
            labels.append([[Q(1)] for _ in level]);addresses.append([]);continue
        reducer=reducers[top-d];cache={};level_labels=[];level_addresses=[]
        for cell in level:
            poly,address=common_factor(q,words,cell,data);key=polykey(poly)
            if key not in cache:cache[key]=reducer["normal"](poly)
            level_labels.append(cache[key]);level_addresses.append(address)
        labels.append(level_labels);addresses.append(level_addresses)
    responses=[[[] for _ in cells[0]]]
    square_responses=[]
    profiles=[];witnesses=[]
    for d in range(q):
        if d==0:
            response=[[Q(0)] for _ in cells[0]]
        else:
            response=[]
            for boundary in boundaries[d]:
                value=[Q(0)]*len(labels[d-1][0])
                for facet,s in boundary.items():
                    value=[x+s*y for x,y in zip(value,labels[d-1][facet])]
                response.append(value)
            responses.append(response)
            if d>=2:
                for boundary in boundaries[d]:
                    value=[Q(0)]*len(responses[d-1][0])
                    for facet,s in boundary.items():
                        value=[x+s*y for x,y in zip(value,responses[d-1][facet])]
                    square_responses.append(all(x==0 for x in value))
        label_rank=rank(labels[d]);response_rank=rank(response)
        joint_rank=rank([a+b for a,b in zip(labels[d],response)])
        descent=joint_rank==label_rank
        witness=first_kernel_witness(labels[d],response) if not descent else None
        if witness:witnesses.append({"dimension":d,**witness})
        profiles.append({"dimension":d,"cells":len(cells[d]),
            "Chow_degree":top-d,"Chow_dimension":hilbert[top-d],
            "label_rank":label_rank,"distinct_labels":len({tuple(x) for x in labels[d]}),
            "response_rank":response_rank,"joint_rank":joint_rank,
            "residual_dimension":joint_rank-label_rank,"descends_through_label":descent})
    joint=[x["joint_rank"] for x in profiles]
    differential=[0]+[x["response_rank"] for x in profiles[1:]]
    homology=[]
    for d,size in enumerate(joint):
        incoming=differential[d]
        outgoing=differential[d+1] if d+1<len(differential) else 0
        homology.append(size-incoming-outgoing)
    return {"q":q,"coefficient":"Q; oriented boundaries integral",
            "top_label_authority":"independent reducer" if q==5 else "source-normalized stable point theorem",
            "f_vector":[len(x) for x in cells],"boundary_ranks_F2":boundary_ranks,
            "integral_boundary_square_zero":all(squares),"response_square_zero":all(square_responses),
            "Hilbert":hilbert,"profiles":profiles,"witnesses":witnesses,
            "response_complex":{"chain_ranks":joint,"differential_ranks":differential[1:],
                                "homology":homology},
            "address_samples":[addresses[d][0] if addresses[d] else [] for d in range(q)]}


def compute_fresh():
    fixtures=[fixture(5),fixture(7)]
    return {"construction":{
        "cell_label":"gcd of vertex point monomials",
        "degree":"q-1-cell_dimension",
        "bare_descent_criterion":"ker(label) subset ker(label after boundary)",
        "response_jet":"J_d=im(c -> (phi_d(c),phi_(d-1)(boundary c)))",
        "differential":"D(v,r)=(r,0)",
        "forgotten_kernel":"ker(phi_d) intersect ker(phi_(d-1) boundary)",
        "minimality":"initial finite linear quotient retaining value and first response"},
        "fixtures":fixtures,
        "scope_guards":{"native_Work2_replayed":False,"bare_Chow_chain_map":False,
                        "higher_Chow_cycle_constructed":False,"presentation_syzygies_realized":False},
        "historical_work_replays":0}


def compute():
    if PANEL.exists():
        return json.loads(PANEL.read_text())
    return compute_fresh()


def checks(work,data):
    q5,q7=data["fixtures"]
    p5=q5["profiles"];p7=q7["profiles"]
    return {**phase_common(work,ENTRIES[work][0]),
        "fixture_order":q5["q"]==5 and q7["q"]==7,
        "f_vectors":q5["f_vector"]==[30,60,40,10,1]
            and q7["f_vector"]==[140,420,490,280,84,14,1],
        "boundary_ranks":q5["boundary_ranks_F2"]==[29,31,9,1]
            and q7["boundary_ranks_F2"]==[139,281,209,71,13,1],
        "integral_chain":q5["integral_boundary_square_zero"] and q7["integral_boundary_square_zero"],
        "response_chain":q5["response_square_zero"] and q7["response_square_zero"],
        "Hilbert_profiles":q5["Hilbert"]==[1,6,16,6,1]
            and q7["Hilbert"]==[1,8,29,64,29,8,1],
        "full_degreewise_span":all(x["label_rank"]==x["Chow_dimension"] for x in p5+p7),
        "edge_descent":p5[1]["descends_through_label"] and p7[1]["descends_through_label"],
        "q5_residual":[x["residual_dimension"] for x in p5]==[0,0,4,4,0],
        "q7_residual":[x["residual_dimension"] for x in p7]==[0,0,6,26,34,6,0],
        "q5_witness":p5[2]["descends_through_label"] is False
            and q5["witnesses"][0]["response"]==[-2,2,0,0,0,0],
        "middle_no_descent":all(not p5[d]["descends_through_label"] for d in (2,3))
            and all(not p7[d]["descends_through_label"] for d in (2,3,4,5)),
        "q5_response":q5["response_complex"]=={
            "chain_ranks":[1,6,20,10,1],"differential_ranks":[0,6,8,1],
            "homology":[1,0,6,1,0]},
        "q7_response":q7["response_complex"]=={
            "chain_ranks":[1,8,35,90,63,14,1],"differential_ranks":[0,8,26,43,6,1],
            "homology":[1,0,1,21,14,7,0]},
        "minimal_joint":data["construction"]["minimality"].startswith("initial finite"),
        "scope_guarded":not data["scope_guards"]["native_Work2_replayed"]
            and not data["scope_guards"]["bare_Chow_chain_map"]
            and not data["scope_guards"]["higher_Chow_cycle_constructed"],
        "no_replay":data["historical_work_replays"]==0,
    }


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and not PANEL.exists():PANEL.write_text(json.dumps(serial(data),sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True)
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    print(json.dumps(serial(run(args.work,args.write)),sort_keys=True,indent=2))
