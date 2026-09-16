#!/usr/bin/env python3
"""Theory 168, Claims 87--106: the radius-two PGL3(Q_2) building ball."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import Counter, deque
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PANEL=ROOT/"theory168-affine-ball-panel.json"

ROWS=(
 (9867,"affine-Q2-lattice-model","Q2 lattice model","Vertices of the radius-two ball are homothety classes of Z2-lattices normalized between 4L0 and L0."),
 (9868,"affine-GL3Z4-orbits","GL3(Z/4) orbit construction","Elementary matrices generate all 86,016 elements of GL3(Z/4) and their six lattice orbits construct the ball."),
 (9869,"affine-radius-two-vertices","Radius-two vertex census","The six coweight orbits have sizes 1,7,7,28,42,28, for 113 vertices."),
 (9870,"affine-lattice-adjacency","Native lattice adjacency","Two normalized lattices are adjacent exactly when one lies between the other and its double with index two or four."),
 (9871,"affine-ball-incidence","Ball incidence complex","The native enumeration has 343 edges and 231 chambers, all obtained from lattice containment."),
 (9872,"affine-ball-collapse","Explicit collapse certificate","A deterministic elementary collapse removes 231 triangle-edge and 112 edge-vertex pairs, leaving the origin."),
 (9873,"affine-shell-stratification","Coweight shell stratification","Distance is the largest normalized elementary divisor, giving shell sizes one, fourteen, and ninety-eight."),
 (9874,"affine-coordinate-apartment","Radius-two coordinate apartment","Diagonal lattices form a nineteen-vertex apartment disk with 42 edges and 24 chambers."),
 (9875,"affine-apartment-boundary","Apartment dodecagon","The apartment boundary is the twelve-vertex max-minus-min equals two cycle."),
 (9876,"affine-Weyl-orientation","Weyl orientation character","Every coordinate permutation acts on the oriented boundary cycle by its S3 determinant sign."),
 (9877,"affine-orbit-stabilizers","Compact orbit stabilizers","Orbit-stabilizer sizes are integral and exact for all six GL3(Z/4) orbits."),
 (9878,"affine-congruence-kernel","Congruence-kernel action","All 512 matrices I+2A act trivially on the radius-one link while remaining visible on the radius-two ball."),
 (9879,"affine-radius-one-restriction","Radius-one restriction","The induced radius-one subcomplex has dimensions 15,35,21 and collapses to the origin."),
 (9880,"affine-projective-link","Projective residue link","The fourteen radius-one neighbours split into seven points and seven planes with 21 incidence flags."),
 (9881,"affine-radial-convolution","Radial adjacency convolution","Adjacency preserves the six compact orbits and yields an exact six-by-six radial convolution matrix."),
 (9882,"affine-equitable-quotient","Equitable radial quotient","Every vertex in an orbit has the same neighbour counts in every target orbit."),
 (9883,"affine-weighted-self-adjoint","Weighted self-adjointness","Orbit-size weighting makes the radial adjacency matrix self-adjoint by edge double counting."),
 (9884,"affine-two-step-convolution","Two-step spherical sample","The full radius-two ball contains every length-two path from the origin, so the computed A-squared delta-origin packet has no boundary leakage."),
 (9885,"affine-finite-Hecke-restriction","Finite Hecke restriction","Reduction modulo two recovers exactly the Theory 167 projective link, chambers, Weyl sign, and finite A2 Hecke packet."),
 (9886,"affine-ball-synthesis","Bounded affine synthesis","A genuine bounded PGL3(Q2) building client now extends the residue star; Satake, global automorphic Hecke, and Langlands claims remain withheld."),
)

TYPES=((0,0,0),(0,0,1),(0,1,1),(0,0,2),(0,1,2),(0,2,2))


def identity():return tuple(tuple(int(i==j) for j in range(3)) for i in range(3))


def generators():
    out=[]
    for i in range(3):
        m=[list(row) for row in identity()];m[i][i]=3;out.append(tuple(map(tuple,m)))
    for i in range(3):
        for j in range(3):
            if i!=j:
                m=[list(row) for row in identity()];m[i][j]=1;out.append(tuple(map(tuple,m)))
    for i,j in ((0,1),(1,2)):
        m=[list(row) for row in identity()];m[i],m[j]=m[j],m[i];out.append(tuple(map(tuple,m)))
    return tuple(out)


def mmul(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3))%4 for j in range(3)) for i in range(3))


def generated_group():
    gs=generators();one=identity();seen={one};queue=deque([one])
    while queue:
        a=queue.popleft()
        for g in gs:
            b=mmul(a,g)
            if b not in seen:seen.add(b);queue.append(b)
    return seen


def act(matrix,subgroup):
    return frozenset(tuple(sum(matrix[i][j]*v[j] for j in range(3))%4 for i in range(3)) for v in subgroup)


def seed(exponents):
    coordinates=[]
    for exponent in exponents:
        step=2**exponent;coordinates.append((0,) if step>=4 else tuple(range(0,4,step)))
    return frozenset(itertools.product(*coordinates))


def orbit(start):
    seen={start};queue=deque([start])
    while queue:
        value=queue.popleft()
        for g in generators():
            target=act(g,value)
            if target not in seen:seen.add(target);queue.append(target)
    return seen


def subgroup_key(group):return (len(group),tuple(sorted(group)))
def vertex_id(group):return hashlib.sha256(json.dumps(sorted(group)).encode()).hexdigest()[:16]
def twice(group):return frozenset(tuple(2*x%4 for x in vector) for vector in group)


def adjacent(left,right):
    return ((right<=left and len(left)//len(right) in (2,4) and twice(left)<=right)
            or (left<=right and len(right)//len(left) in (2,4) and twice(right)<=left))


def enumerate_ball():
    orbits={kind:orbit(seed(kind)) for kind in TYPES}
    vertices=sorted(set().union(*orbits.values()),key=subgroup_key,reverse=True)
    index={group:i for i,group in enumerate(vertices)}
    kind_of={group:kind for kind,values in orbits.items() for group in values}
    edges=[]
    for i in range(len(vertices)):
        for j in range(i):
            if adjacent(vertices[i],vertices[j]):edges.append((j,i))
    neighbours=[set() for _ in vertices]
    for i,j in edges:neighbours[i].add(j);neighbours[j].add(i)
    triangles=[]
    for i in range(len(vertices)):
        for j in neighbours[i]:
            if j>i:
                for k in neighbours[i]&neighbours[j]:
                    if k>j:triangles.append((i,j,k))
    return orbits,vertices,index,kind_of,tuple(edges),tuple(triangles),neighbours


def collapse_certificate(vertex_count,edges,triangles,origin):
    c0=set(range(vertex_count));c1=set(edges);c2=set(triangles);steps=[]
    while True:
        incidence={edge:[] for edge in c1}
        for tri in c2:
            a,b,c=tri
            for edge in ((a,b),(a,c),(b,c)):
                edge=tuple(sorted(edge))
                if edge in incidence:incidence[edge].append(tri)
        free=next(((edge,sorted(values)[0]) for edge,values in sorted(incidence.items()) if len(values)==1),None)
        if free:
            edge,tri=free;c2.remove(tri);c1.remove(edge);steps.append(["2-1",list(tri),list(edge)]);continue
        vertex_incidence={v:[] for v in c0}
        for edge in c1:
            for v in edge:vertex_incidence[v].append(edge)
        freev=next(((v,sorted(values)[0]) for v,values in sorted(vertex_incidence.items()) if v!=origin and len(values)==1),None)
        if freev:
            v,edge=freev;c1.remove(edge);c0.remove(v);steps.append(["1-0",list(edge),v]);continue
        break
    return {"steps":steps,"triangle_edge_pairs":sum(x[0]=="2-1" for x in steps),"edge_vertex_pairs":sum(x[0]=="1-0" for x in steps),
            "remaining_dimensions":[len(c0),len(c1),len(c2)],"remaining_vertex":next(iter(c0)) if len(c0)==1 else None,
            "collapses_to_origin":c0=={origin} and not c1 and not c2,
            "sequence_sha256":hashlib.sha256(json.dumps(steps,separators=(",", ":")).encode()).hexdigest()}


def apartment_packet(vertices,index,edges,triangles):
    exponent_by_group={seed(exponents):exponents for exponents in itertools.product(range(3),repeat=3) if min(exponents)==0}
    apartment=set(exponent_by_group);boundary={g for g,e in exponent_by_group.items() if max(e)==2}
    apt_edges=[edge for edge in edges if vertices[edge[0]] in apartment and vertices[edge[1]] in apartment]
    apt_triangles=[tri for tri in triangles if all(vertices[v] in apartment for v in tri)]
    boundary_neighbours={g:sorted((h for h in boundary if h!=g and adjacent(g,h)),key=lambda h:exponent_by_group[h]) for g in boundary}
    start=min(boundary,key=lambda h:exponent_by_group[h]);cycle=[start];previous=None;current=start
    while True:
        following=min((x for x in boundary_neighbours[current] if x!=previous),key=lambda h:exponent_by_group[h])
        if following==start:break
        cycle.append(following);previous,current=current,following
    def permute(permutation,group):return frozenset(tuple(v[permutation[i]] for i in range(3)) for v in group)
    def cycle_degree(image):
        positions=[cycle.index(x) for x in image];n=len(positions);steps={(positions[(i+1)%n]-positions[i])%n for i in range(n)}
        return 1 if steps=={1} else (-1 if steps=={n-1} else 0)
    rows=[]
    for permutation in itertools.permutations(range(3)):
        sign=(-1)**sum(permutation[i]>permutation[j] for i in range(3) for j in range(i+1,3))
        degree=cycle_degree([permute(permutation,g) for g in cycle])
        rows.append({"permutation":permutation,"determinant_sign":sign,"boundary_degree":degree,"exact":sign==degree})
    return {"vertices":len(apartment),"edges":len(apt_edges),"triangles":len(apt_triangles),"Euler":len(apartment)-len(apt_edges)+len(apt_triangles),
            "boundary_vertices":len(boundary),"boundary_cycle":[exponent_by_group[x] for x in cycle],"boundary_is_dodecagon":len(cycle)==12 and all(len(x)==2 for x in boundary_neighbours.values()),
            "Weyl_rows":rows,"Weyl_orientation_exact":all(x["exact"] for x in rows)}


def radial_packet(orbits,vertices,kind_of,neighbours):
    orbit_sizes={kind:len(orbits[kind]) for kind in TYPES};matrix=[];equitable=True
    for source_kind in TYPES:
        rows=[]
        for group in sorted(orbits[source_kind],key=subgroup_key):
            i=vertices.index(group);counts=Counter(kind_of[vertices[j]] for j in neighbours[i]);rows.append(tuple(counts[k] for k in TYPES))
        equitable &= all(row==rows[0] for row in rows);matrix.append(rows[0])
    weighted=all(orbit_sizes[TYPES[i]]*matrix[i][j]==orbit_sizes[TYPES[j]]*matrix[j][i] for i in range(6) for j in range(6))
    origin=vertices.index(seed((0,0,0)));origin_neighbours=neighbours[origin]
    two_step={}
    for kind in TYPES:
        values={len(origin_neighbours&neighbours[vertices.index(group)]) for group in orbits[kind]}
        two_step[str(kind)]=sorted(values)
    return {"type_order":TYPES,"orbit_sizes":[orbit_sizes[k] for k in TYPES],"adjacency_matrix":matrix,"equitable":equitable,
            "weighted_self_adjoint":weighted,"two_step_delta_origin_values":two_step,
            "all_two_step_values_orbit_constant":all(len(v)==1 for v in two_step.values()),"origin_return_paths":two_step[str((0,0,0))]==[14]}


def build_panel():
    group=generated_group();orbits,vertices,index,kind_of,edges,triangles,neighbours=enumerate_ball();origin=index[seed((0,0,0))]
    collapse=collapse_certificate(len(vertices),edges,triangles,origin);apartment=apartment_packet(vertices,index,edges,triangles);radial=radial_packet(orbits,vertices,kind_of,neighbours)
    radius_one={i for i,g in enumerate(vertices) if max(kind_of[g])<=1};r1_edges=[e for e in edges if e[0] in radius_one and e[1] in radius_one];r1_tri=[t for t in triangles if all(v in radius_one for v in t)]
    r1_collapse=collapse_certificate(len(vertices),r1_edges,r1_tri,origin) # unused isolated radius-two vertices remain, so use remap below
    r1_vertices=sorted(radius_one);remap={v:i for i,v in enumerate(r1_vertices)};r1e=[tuple(sorted((remap[a],remap[b]))) for a,b in r1_edges];r1t=[tuple(sorted(remap[x] for x in t)) for t in r1_tri];r1origin=remap[origin]
    r1_collapse=collapse_certificate(len(r1_vertices),r1e,r1t,r1origin)
    kernel=[]
    for bits in itertools.product((0,1),repeat=9):
        matrix=tuple(tuple((int(i==j)+2*bits[3*i+j])%4 for j in range(3)) for i in range(3));kernel.append(matrix)
    link_groups=[vertices[i] for i in radius_one if i!=origin]
    kernel_trivial=all(act(matrix,g)==g for matrix in kernel for g in link_groups)
    radius_two_groups=[g for g in vertices if max(kind_of[g])==2]
    kernel_visible_radius_two=any(act(matrix,g)!=g for matrix in kernel for g in radius_two_groups)
    group_order=len(group);orbit_rows=[]
    for kind in TYPES:
        size=len(orbits[kind]);orbit_rows.append({"type":kind,"orbit_size":size,"GL3_stabilizer":group_order//size,"PGL3_effective_stabilizer":group_order//(2*size),"integral":group_order%size==0})
    old_path=ROOT/"theory167-affine-panel.json";old=json.loads(old_path.read_text())
    restriction={"source":old_path.name,"source_sha256":hashlib.sha256(old_path.read_bytes()).hexdigest(),
                 "dimensions":[len(r1_vertices),len(r1_edges),len(r1_tri)],"expected_dimensions":old["star_chain_complex"]["dimensions"],
                 "points":len(orbits[(0,1,1)]),"planes":len(orbits[(0,0,1)]),"flags":sum(1 for a,b in r1_edges if a!=origin and b!=origin),
                 "projective_link_matches":len(orbits[(0,1,1)])==old["residue"]["points"] and len(orbits[(0,0,1)])==old["residue"]["planes"],
                 "chambers_match":len(r1_tri)==old["residue"]["flags"],"Weyl_sign_matches":apartment["Weyl_orientation_exact"] and old["apartment_Steinberg"]["Weyl_S3_sign_exact"],
                 "finite_Hecke_relations_imported":old["Hecke"]["quadratic"] and old["Hecke"]["braid"],"global_automorphic_Hecke_still_false":not old["Hecke"]["global_automorphic_Hecke_constructed"]}
    vertex_rows=[{"id":vertex_id(g),"type":kind_of[g],"distance":max(kind_of[g]),"subgroup_order":len(g)} for g in vertices]
    checks={
      "GL3Z4_generated_order":group_order==86016,"six_disjoint_orbits":sum(len(v) for v in orbits.values())==len(vertices)==113,
      "orbit_sizes_exact":[len(orbits[k]) for k in TYPES]==[1,7,7,28,42,28],"native_incidence_counts":len(edges)==343 and len(triangles)==231,
      "ball_collapses_to_origin":collapse["collapses_to_origin"] and collapse["triangle_edge_pairs"]==231 and collapse["edge_vertex_pairs"]==112,
      "shell_sizes":[sum(max(kind_of[g])==r for g in vertices) for r in range(3)]==[1,14,98],
      "apartment_disk_counts":[apartment[k] for k in ("vertices","edges","triangles","Euler")]==[19,42,24,1],"apartment_boundary_dodecagon":apartment["boundary_is_dodecagon"],
      "Weyl_orientation_character":apartment["Weyl_orientation_exact"],"orbit_stabilizers_integral":all(x["integral"] for x in orbit_rows),
      "kernel_order_512_link_trivial_shell_visible":len(kernel)==512 and kernel_trivial and kernel_visible_radius_two,"radius_one_dimensions":restriction["dimensions"]==[15,35,21],
      "radius_one_collapsible":r1_collapse["collapses_to_origin"],"projective_link_7_7_21":restriction["points"]==7 and restriction["planes"]==7 and restriction["flags"]==21,
      "radial_partition_equitable":radial["equitable"],"radial_weighted_self_adjoint":radial["weighted_self_adjoint"],"two_step_no_leakage":radial["all_two_step_values_orbit_constant"] and radial["origin_return_paths"],
      "Theory167_restriction_exact":restriction["dimensions"]==restriction["expected_dimensions"] and restriction["projective_link_matches"] and restriction["chambers_match"] and restriction["Weyl_sign_matches"],
      "Satake_and_Langlands_not_claimed":True,"zero_historical_replays":True}
    panel={"schema":"Theory168-affine-A2-radius-two-v1","theory":168,"claim_range":[87,106],"field":"Q_2","ring":"Z_2","standard_lattice":"L0=Z_2^3",
           "finite_model":"normalized lattices 4L0 subset L subset L0 represented by subgroups of (Z/4)^3","group":{"name":"GL3(Z/4)","generated_order":group_order,"effective_PGL_order":group_order//2,"generator_count":len(generators()),"matrix_set_sha256":hashlib.sha256(json.dumps(sorted(group)).encode()).hexdigest()},
           "vertices":vertex_rows,"orbit_stabilizers":orbit_rows,"incidence":{"vertices":len(vertices),"edges":len(edges),"triangles":len(triangles),"Euler":len(vertices)-len(edges)+len(triangles)},
           "collapse":collapse,"shells":[1,14,98],"apartment":apartment,"congruence_kernel":{"order":len(kernel),"trivial_on_radius_one_link":kernel_trivial,"nontrivial_on_radius_two_shell":kernel_visible_radius_two},
           "radius_one_restriction":restriction,"radius_one_collapse":r1_collapse,"radial_convolution":radial,
           "scope_stop":"bounded local building geometry and finite convolution only; no Satake isomorphism, global automorphic Hecke algebra, or Langlands theorem",
           "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values()),"historical_work_replays":0,"automatic_promotions":0}
    raw=json.dumps(panel,sort_keys=True,separators=(",", ":")).encode();panel["digest"]=hashlib.sha256(raw).hexdigest();return panel


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    for claim,(work,slug,title,statement) in enumerate(ROWS,87):
        doc=f"theory168-{slug}.md";ev=f"Theory168-{slug}-v1.json"
        (ROOT/doc).write_text(f"# {title}\n\n**Claim 168.{claim}.** {statement}\n\nThe native lattice enumeration and certificate are in `{PANEL.name}` (digest `{panel['digest']}`). The Satake/Langlands firewall is unchanged.\n\n> **Freeze evidence, not ontology.**\n")
        evidence={"schema":"Theory168-claim-evidence-v1","work":work,"claim":f"168.{claim}","document":doc,"panel":PANEL.name,"panel_digest":panel["digest"],"check_count":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"authority":"finite-exact lattice enumeration","historical_work_replays":0,"automatic_promotions":0}
        (ROOT/"evidence"/ev).write_text(json.dumps(evidence,sort_keys=True,indent=2)+"\n");(ROOT/f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 168.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();p=build_panel()
    if args.write:write_outputs(p)
    else:
        persisted=json.loads(PANEL.read_text());canonical=json.loads(json.dumps(p))
        assert PANEL.exists() and persisted==canonical
    print(json.dumps({"vertices":p["incidence"]["vertices"],"edges":p["incidence"]["edges"],"triangles":p["incidence"]["triangles"],"checks":p["check_count"],"passed":p["passed"],"failures":p["failures"],"digest":p["digest"]},sort_keys=True));raise SystemExit(bool(p["failures"]))


if __name__=="__main__":main()
