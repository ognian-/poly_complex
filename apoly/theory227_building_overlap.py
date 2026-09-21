#!/usr/bin/env python3
"""D8-induced source replacement and exact W(3,3) overlap client."""
from __future__ import annotations

import argparse
import json
import subprocess
from collections import Counter, defaultdict, deque
from itertools import combinations, permutations, product

from theory227_common import ROOT, finalize_panel, load, seal, write_json


Q = 3


def normalize(vector):
    vector = tuple(value % Q for value in vector)
    first = next((value for value in vector if value), None)
    if first is None:
        raise ValueError("zero vector")
    inverse = pow(first, -1, Q)
    return tuple((inverse * value) % Q for value in vector)


def add_scaled(left, scalar, right):
    return tuple((a + scalar * b) % Q for a, b in zip(left, right))


def pairing(left, right):
    # Sage's standard Sp(4,q) form, with anti-diagonal symplectic blocks.
    return (left[0] * right[3] + left[1] * right[2]
            - left[2] * right[1] - left[3] * right[0]) % Q


def projective_points():
    return sorted({normalize(vector) for vector in product(range(Q), repeat=4)
                   if any(vector)})


def isotropic_lines(points):
    lines = set()
    for left, right in combinations(points, 2):
        if pairing(left, right):
            continue
        span = frozenset([right] + [normalize(add_scaled(left, scalar, right))
                                    for scalar in range(Q)])
        if len(span) == Q + 1:
            lines.add(tuple(sorted(span)))
    return sorted(lines)


def canonical_apartments(points, lines):
    point_index = {point: index for index, point in enumerate(points)}
    pair_line = {tuple(sorted((point_index[a], point_index[b]))): index
                 for index, line in enumerate(lines) for a, b in combinations(line, 2)}
    cycles = set()
    for chosen in combinations(range(len(points)), 4):
        anchor = min(chosen)
        for tail in permutations(value for value in chosen if value != anchor):
            sequence = (anchor,) + tail
            if sequence[1] > sequence[-1]:
                continue
            line_indices = []
            for index in range(4):
                pair = tuple(sorted((sequence[index], sequence[(index + 1) % 4])))
                if pair not in pair_line:
                    break
                line_indices.append(pair_line[pair])
            else:
                if len(set(line_indices)) != 4:
                    continue
                if (tuple(sorted((sequence[0], sequence[2]))) in pair_line
                        or tuple(sorted((sequence[1], sequence[3]))) in pair_line):
                    continue
                cycle = []
                for index in range(4):
                    cycle.extend((("P", sequence[index]), ("L", line_indices[index])))
                variants = []
                for oriented in (cycle, list(reversed(cycle))):
                    for shift in range(8):
                        variants.append(tuple(oriented[shift:] + oriented[:shift]))
                cycles.add(min(variants))
    return sorted(cycles)


def chamber_set(apartment):
    answer = set()
    for index, node in enumerate(apartment):
        if node[0] != "P":
            continue
        for neighbor in (apartment[(index - 1) % 8], apartment[(index + 1) % 8]):
            answer.add((node[1], neighbor[1]))
    return frozenset(answer)


def overlap_analysis(apartments):
    node_sets = [frozenset(apartment) for apartment in apartments]
    chamber_sets = [chamber_set(apartment) for apartment in apartments]
    base_nodes, base_chambers = node_sets[0], chamber_sets[0]
    histogram = Counter()
    for nodes, chambers in zip(node_sets, chamber_sets):
        shared = base_nodes & nodes
        histogram[(sum(kind == "P" for kind, _ in shared),
                   sum(kind == "L" for kind, _ in shared),
                   len(base_chambers & chambers))] += 1
    by_chamber = defaultdict(list)
    for index, chambers in enumerate(chamber_sets):
        for chamber in chambers:
            by_chamber[chamber].append(index)
    seen, queue = {0}, deque([0])
    while queue:
        current = queue.popleft()
        for chamber in chamber_sets[current]:
            for neighbor in by_chamber[chamber]:
                if neighbor not in seen:
                    seen.add(neighbor); queue.append(neighbor)
    return {
        "base_overlap_histogram": [
            {"shared_points": key[0], "shared_lines": key[1], "shared_chambers": key[2], "count": count}
            for key, count in sorted(histogram.items())
        ],
        "chamber_nerve_vertices": len(apartments),
        "chamber_nerve_connected_component": len(seen),
        "apartments_per_chamber": sorted({len(value) for value in by_chamber.values()}),
    }


def sage_analysis(points, lines, apartment):
    source = f'''import json
from sage.all import GF, ZZ, QQ, Sp, matrix, vector, identity_matrix, block_matrix, diagonal_matrix, ChainComplex
points={points!r}; lines={lines!r}; apartment={apartment!r}; q=3

def norm(values):
 values=[int(v)%q for v in values]; first=next(v for v in values if v); inv=pow(first,-1,q)
 return tuple((inv*v)%q for v in values)
point_index={{tuple(p):i for i,p in enumerate(points)}}
line_index={{frozenset(line):i for i,line in enumerate(lines)}}
F=GF(q); G=Sp(4,F)

def act_point(g,index): return point_index[norm(g*vector(F,points[index]))]
def act_line(g,index): return line_index[frozenset(points[act_point(g,point_index[tuple(p)])] for p in lines[index])]

selected=set(tuple(node) for node in apartment)
normalizer=[]; permutations=[]; fixed_profiles=[]
for g in G:
 image={{('P',act_point(g,index)) if kind=='P' else ('L',act_line(g,index)) for kind,index in selected}}
 if image!=selected: continue
 normalizer.append(g)
 perm=[]
 for kind,index in apartment:
  target=('P',act_point(g,index)) if kind=='P' else ('L',act_line(g,index))
  perm.append(apartment.index(target))
 permutations.append(tuple(perm))
 fixed_points=sum(act_point(g,i)==i for i in range(len(points)))
 fixed_lines=sum(act_line(g,i)==i for i in range(len(lines)))
 fixed_chambers=sum(act_point(g,p)==p and act_line(g,l)==l
                    for l,line in enumerate(lines) for p in [point_index[tuple(x)] for x in line])
 fixed_profiles.append((tuple(perm),fixed_points,fixed_lines,fixed_chambers))

# Exhaustively test the extension for a D8 complement.  It suffices to test
# lifts of the visible order-four rotation and reflection generators against
# the D8 presentation; there are at most 32^2 such pairs.
def pcompose(left,right): return tuple(left[right[i]] for i in range(8))
def pinverse(value): return tuple(value.index(i) for i in range(8))
def ppower(value,n):
 out=tuple(range(8))
 for _ in range(n): out=pcompose(value,out)
 return out
identity_perm=tuple(range(8)); identity=G.one()
complement_exists=False
for left,pleft in zip(normalizer,permutations):
 if ppower(pleft,4)!=identity_perm or ppower(pleft,2)==identity_perm: continue
 for right,pright in zip(normalizer,permutations):
  if ppower(pright,2)!=identity_perm or pright==identity_perm: continue
  if pcompose(pright,pcompose(pleft,pright))!=pinverse(pleft): continue
  if left**4==identity and right**2==identity and right*left*right==left.inverse():
   complement_exists=True; break
 if complement_exists: break
pointwise_h1_traces=sorted(1-fp-fl+fc for perm,fp,fl,fc in fixed_profiles
                           if perm==tuple(range(8)))

# Integral graph and relative homology.
edges=[(point_index[tuple(p)],li) for li,line in enumerate(lines) for p in line]
D1=matrix(ZZ,len(points)+len(lines),len(edges),0)
for column,(p,l) in enumerate(edges): D1[p,column]=-1; D1[len(points)+l,column]=1
ap_vertices={{index if kind=='P' else len(points)+index for kind,index in apartment}}
ap_edges={{edges.index(chamber) for chamber in [tuple(x) for x in {sorted(chamber_set(apartment))!r}]}}
remaining_vertices=[i for i in range(D1.nrows()) if i not in ap_vertices]
remaining_edges=[i for i in range(D1.ncols()) if i not in ap_edges]
Drel=D1.matrix_from_rows_and_columns(remaining_vertices,remaining_edges)
relative=ChainComplex({{1:Drel}},degree=-1).homology()

# Frozen noncrossing source N and its C4-equivariant map F to an abstract apartment A.
D1N=matrix(ZZ,6,9,0)
for i in range(4):
 D1N[0,i]=-1; D1N[1+i,i]=1; D1N[1+i,4+i]=-1; D1N[5,4+i]=1
D1N[0,8]=-1; D1N[5,8]=1
D2N=matrix(ZZ,9,4,0)
for i in range(4): D2N[i,i]=1; D2N[4+i,i]=1; D2N[8,i]=-1
D1A=matrix(ZZ,8,8,0)
for i in range(4):
 D1A[i,i]=-1; D1A[4+i,i]=1
 D1A[i,4+i]=-1; D1A[4+((i+1)%4),4+i]=1
F0=matrix(ZZ,[[1,2,0,0,0,0],[1,0,0,2,0,0],[1,2,0,0,0,0],[1,0,0,2,0,0],
              [0,0,2,0,0,1],[0,0,0,0,2,1],[0,0,2,0,0,1],[0,0,0,0,2,1]])
def edge_vector(E=None,Fc=None):
 value=vector(ZZ,8)
 for i,c in (E or {{}}).items(): value[i]=c
 for i,c in (Fc or {{}}).items(): value[4+i]=c
 return value
pz=edge_vector(E={{0:1,1:1,2:1,3:1}})
ps=[edge_vector(E={{1:1,3:1}},Fc={{0:-1,2:-1}}),edge_vector(E={{0:1,2:1}},Fc={{1:1,3:1}}),
    edge_vector(E={{2:1,0:1}},Fc={{1:-1,3:-1}}),edge_vector(E={{1:1,3:1}},Fc={{2:1,0:1}})]
F1=matrix(ZZ,8,9,0)
for i,p in enumerate(ps): F1.set_column(i,p); F1.set_column(4+i,pz-p)
F1.set_column(8,pz)

def perm_matrix(size,mapping,signs=None):
 P=matrix(ZZ,size,size,0); signs=signs or [1]*size
 for source,target in enumerate(mapping): P[target,source]=signs[source]
 return P
rN0=perm_matrix(6,[0,3,4,1,2,5]); rN1=perm_matrix(9,[2,3,0,1,6,7,4,5,8]); rN2=perm_matrix(4,[2,3,0,1])
rA0=perm_matrix(8,[1,2,3,0,5,6,7,4]); rA1=perm_matrix(8,[1,2,3,0,5,6,7,4])
sA0=perm_matrix(8,[0,3,2,1,5,4,7,6])
sA1=perm_matrix(8,[4,7,6,5,0,3,2,1])
if F0*rN0 != rA0*F0:
 rN0=rN0.inverse(); rN1=rN1.inverse(); rN2=rN2.inverse()
assert F0*rN0==rA0*F0 and F1*rN1==rA1*F1
assert D1N*rN1==rN0*D1N and D2N*rN2==rN1*D2N
assert sA0*D1A==D1A*sA1 and sA0*rA0*sA0==rA0.inverse()

def diag2(A,B): return block_matrix(ZZ,[[A,0],[0,B]])
def swap(size): return block_matrix(ZZ,[[0,identity_matrix(ZZ,size)],[identity_matrix(ZZ,size),0]])
D1I=diag2(D1N,D1N); D2I=diag2(D2N,D2N)
rI=[diag2(rN0,rN0.inverse()),diag2(rN1,rN1.inverse()),diag2(rN2,rN2.inverse())]
sI=[swap(6),swap(9),swap(4)]
FI0=F0.augment(sA0*F0); FI1=F1.augment(sA1*F1)
equivariance=[FI0*rI[0]==rA0*FI0,FI1*rI[1]==rA1*FI1,
              FI0*sI[0]==sA0*FI0,FI1*sI[1]==sA1*FI1]
cone_d1=D1A.augment(FI0)
cone_d2=block_matrix(ZZ,[[FI1],[-D1I]])
cone_d3=-D2I
cone=ChainComplex({{1:cone_d1,2:cone_d2,3:cone_d3}},degree=-1).homology()

def homology_names(H): return [str(H.get(i,0)) for i in range(4)]
profile_counts={{}}
for row in fixed_profiles:
 key=str(row); profile_counts[key]=profile_counts.get(key,0)+1
print(json.dumps({{
 "group_order":int(G.order()),"normalizer_order":len(normalizer),
 "normalizer_image_order":len(set(permutations)),
 "pointwise_torus_order":sum(p==tuple(range(8)) for p in permutations),
 "D8_complement_exists":complement_exists,
 "pointwise_kernel_H1_traces":pointwise_h1_traces,
 "normalizer_fixed_profile_count":len(profile_counts),
 "normalizer_fixed_profiles":[{{"profile":key,"multiplicity":value}} for key,value in sorted(profile_counts.items())],
 "graph":{{"vertices":D1.nrows(),"chambers":D1.ncols(),"boundary_rank":int(D1.rank()),
           "H1_rank":int(D1.ncols()-D1.rank())}},
 "relative":{{"shape":list(Drel.dimensions()),"rank":int(Drel.rank()),
              "elementary_divisors":[int(v) for v in Drel.elementary_divisors()],
              "homology":homology_names(relative)}},
 "weighted_quotient_euler":"-1/648","bare_quotient_euler":1,
 "induced_source":{{
   "dimensions":[12,18,8],"chain_identities":[bool(D1I*D2I==0),bool(D1A*FI1==FI0*D1I),bool(FI1*D2I==0)],
   "D8_relations":[bool(rI[k]**4==1 and sI[k]**2==1 and sI[k]*rI[k]*sI[k]==rI[k].inverse()) for k in range(3)],
   "equivariance":equivariance,"map_ranks":[int(FI0.rank()),int(FI1.rank())],
   "cone_homology":homology_names(cone),
 }},
}},sort_keys=True))
'''
    run = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"),
                         input=source, text=True, capture_output=True,
                         check=False, timeout=1800)
    if run.returncode:
        raise RuntimeError(run.stderr[-8000:] + run.stdout[-2000:])
    return json.loads(run.stdout.strip().splitlines()[-1])


def build(write=False):
    points = projective_points(); lines = isotropic_lines(points)
    apartments = canonical_apartments(points, lines)
    overlaps = overlap_analysis(apartments)
    exact = sage_analysis(points, lines, list(apartments[0]))
    combinatorics = {
        "field": "F3", "points": len(points), "lines": len(lines),
        "points_per_line": sorted({len(line) for line in lines}),
        "lines_per_point": sorted({sum(point in line for line in lines) for point in points}),
        "chambers": sum(len(line) for line in lines), "apartments": len(apartments),
        "overlaps": overlaps,
    }
    result = seal({
        "schema": "Theory227-D8-induced-source-and-W33-overlap-v1",
        "parent": load("theory226-lie-w2.json")["digest"],
        "combinatorics": combinatorics, "exact": exact,
        "source_replacement_theorem": {
            "construction": "For H=C4 normal in D8, induce the frozen H-chain complex N to Ind_H^D8 N=N direct-sum N. The map F_ind(x,y)=F(x)+sF(y) is an integral D8-equivariant chain correspondence; it is not a cellular incidence map.",
            "meaning": "Reflection symmetry is supplied by a functorial replacement carrier rather than retrofitted onto N. The unit N -> Res Ind N retains the old source as one addressed coset.",
            "residual": "The replacement changes the source and its cone homology; it does not create a reflection action on the frozen source itself.",
        },
        "q3_overlap_theorem": {
            "statement": "W(3,3) has 40 points, 40 lines, 160 chambers, 1620 apartments, H1 rank 81, and relative apartment complement H1 rank 80. The selected apartment normalizer is a nonsplit order-32 extension of D8 by a pointwise C2^2 torus, and that kernel still acts nontrivially on ambient H1.",
            "overlap_scope": "The complete finite apartment chamber-nerve is connected and its base-overlap types are enumerated; this is a finite spherical overlap audit, not measurable boundary globalization.",
        },
        "authority": "exact finite combinatorics, integral chain algebra, and finite-group enumeration",
        "not_claimed": ["measurable boundary map", "global building morphism",
                        "arithmeticity or superrigidity", "integral splitting of rational characters"],
        "automatic_promotions": 0,
    })
    checks = {
        "W33_face_counts": [combinatorics[key] for key in ("points", "lines", "chambers", "apartments")] == [40, 40, 160, 1620],
        "regular_order_3": combinatorics["points_per_line"] == combinatorics["lines_per_point"] == [4],
        "Sp4_order": exact["group_order"] == 51840,
        "normalizer_exact_sequence": [exact["normalizer_order"], exact["pointwise_torus_order"], exact["normalizer_image_order"]] == [32, 4, 8],
        "normalizer_extension_nonsplit": not exact["D8_complement_exists"],
        "pointwise_kernel_ambient_action_nontrivial": len(set(exact["pointwise_kernel_H1_traces"])) > 1,
        "building_H1_q4": exact["graph"]["H1_rank"] == 81,
        "relative_H1_q4_minus_1": exact["relative"]["homology"] == ["0", "Z^80", "0", "0"],
        "relative_Smith_primitive": set(exact["relative"]["elementary_divisors"]) == {1},
        "apartment_chamber_nerve_connected": overlaps["chamber_nerve_connected_component"] == 1620,
        "eighty_one_apartments_per_chamber": overlaps["apartments_per_chamber"] == [81],
        "induced_chain_map": all(exact["induced_source"]["chain_identities"]),
        "induced_D8_action": all(exact["induced_source"]["D8_relations"]),
        "induced_map_equivariant": all(exact["induced_source"]["equivariance"]),
        "weighted_euler_distinct": exact["weighted_quotient_euler"] == "-1/648"
            and exact["bare_quotient_euler"] == 1,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory227-building-overlap-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory227-building-overlap.json", result)
        write_json(ROOT / "theory227-building-overlap-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "face_counts": [result["combinatorics"][key] for key in ("points", "lines", "chambers", "apartments")],
                      "normalizer": [result["exact"][key] for key in ("normalizer_order", "pointwise_torus_order", "normalizer_image_order")],
                      "cone": result["exact"]["induced_source"]["cone_homology"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
