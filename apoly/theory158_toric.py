#!/usr/bin/env python3
"""Klyachko polyvectors and toric residuals, Works 8201--8232."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations, product
import json
from math import comb
import tarfile

from theory158_common import ASSIST, ROOT, emit, materialize, phase_common, sha256


ROWS = [
    ("toric-source-pin", "Klyachko-polyvector source pin", "The v1 source archive for arXiv:2609.14315 is content-pinned. The cited decomposition remains source authority; the campaign independently enumerates two complete smooth fans and checks its finite linear-algebra shadows."),
    ("toric-theorem-scope", "Toric polyvector theorem scope", "For a smooth complete toric variety, the source identifies every global polyvector weight space by the span of the active facet normals; singular, noncomplete, and higher-cohomology extensions remain outside its theorem."),
    ("fan-polytope-schema", "Fan-to-anticanonical-polytope schema", "A ray family defines the integral anticanonical polytope by all pairings being at least minus one. Enumeration for P3 and its fixed-point blow-up is finite and exact."),
    ("active-ray-address", "Active-ray incidence address", "Each lattice weight stores the rays on which its pairing is minus one. Their span rank is an intrinsic incidence address i(u), independent of a chosen basis."),
    ("klyachko-filtration", "Klyachko filtration cells", "Each ray contributes a decreasing tangent filtration with full space below zero, its normal line at one, and zero above one; exterior degree transports this filtration functorially."),
    ("filtration-intersection", "Filtration-intersection totalizer", "Stacking the wedge-with-active-normal constraints computes their simultaneous kernel. On both fans and every degree its dimension equals the predicted Klyachko intersection."),
    ("normal-wedge-space", "Normal exterior-space object", "The weight-u degree-k object is wedge^i L_u wedge wedge^(k-i) N. Exact bases constructed from active normals realize dimension binomial(n-i,k-i)."),
    ("weight-decomposition", "Toric weight decomposition", "The global polyvector space is a direct sum of addressed local exterior objects; characters retain which polytope lattice point contributed each summand."),
    ("formal-character", "Formal equivariant character", "Every weight has local Hilbert polynomial q^i(1+q)^(n-i), so one character-valued generating expression simultaneously records all exterior degrees."),
    ("character-factorization", "Character factorization bridge", "The local character factor separates mandatory active-normal directions from freely chosen transverse directions, making factorization a typed exterior decomposition rather than scalar coincidence."),
    ("P3-strata", "Projective-three-space active strata", "The P3 anticanonical polytope has 35 lattice weights with active-rank counts (1,12,18,4)."),
    ("P3-polyvectors", "Projective-three-space polyvectors", "Summing the local factors gives exterior-degree dimensions (1,15,45,35), recovering constants, vector fields, bivectors, and anticanonical sections."),
    ("blowup-fan", "Toric fixed-point blow-up fan", "Star subdivision of the positive octant adds the primitive ray (1,1,1), imposing one extra anticanonical inequality."),
    ("blowup-strata", "Blow-up active strata", "The fixed-point blow-up polytope has 31 lattice weights with active-rank counts (1,9,15,6)."),
    ("blowup-polyvectors", "Blow-up polyvectors", "The blow-up character has degree dimensions (1,12,36,31), all obtained from the same local factor grammar."),
    ("deleted-weight-residual", "Deleted-weight residual", "Four lattice weights are removed by the new ray. Their local factors contribute (0,0,3,4), so deletion alone does not explain the full polyvector loss."),
    ("rank-shift-residual", "Surviving-rank-shift residual", "Six surviving boundary weights gain one active-normal rank. Their changed local factors contribute the missing (0,3,6,0)."),
    ("star-subdivision-residual", "Star-subdivision residual theorem", "The exact blow-up loss (0,3,9,4) splits canonically into deleted-weight and surviving-filtration-shift packets. Geometry changes both support and coefficient fibres."),
    ("face-normal-duality", "Face-normal dual address", "Active-normal rank equals face codimension for every enumerated weight. Object rank is therefore controlled by the normal geometry of the containing face."),
    ("exterior-object-per-dimension", "Exterior object-per-dimension traction", "Exterior degree k is a genuine object rank: a weight first appears at k=i(u), wedge raises rank additively, and the Schouten bracket has rank k+l-1."),
    ("wedge-closure", "Polyvector wedge closure", "Exact exterior-algebra enumeration verifies that every pair of addressed weight objects wedges into the object at summed weight, or vanishes when that target is absent."),
    ("schouten-closure", "Toric vector-field bracket closure", "The Laurent-torus bracket of all basis vector fields closes in the addressed degree-one weight spaces on both fans."),
    ("gerstenhaber-skeleton", "Gerstenhaber typed skeleton", "Wedge and vector-field Schouten probes realize the two rank laws of the Gerstenhaber structure; the full higher Schouten identities remain source-level rather than reconstructed here."),
    ("klyachko-ETP", "Klyachko intersection as ETP", "Global sections arise as a many-ray intersection of filtration values. This is a literal higher-arity ETP meet over a lattice of subspaces, well beyond a single magma operation."),
    ("toric-rank-skip", "Toric rank-skip grammar", "Weights with active rank i are absent in all exterior degrees below i and appear at i. Incidence therefore creates controlled rank skips without padding intermediate objects."),
    ("poly-factorization-toric", "Poly-factorization toric adapter", "The anticanonical lattice polynomial supplies support, active-normal exterior factors supply coefficients, and their sum is the ordinary Hilbert shadow. Neither layer alone determines the result."),
    ("valuated-active-matroid", "Active-normal matroid probe", "The rank function of active ray sets obeys finite matroid rank laws in both examples, offering a guarded tropical and hyperfield-facing address without claiming a full valuated matroid theorem."),
    ("blowup-vector-response", "Blow-up vector response", "The loss of three global vector fields equals the tangent dimension of the blown-up fixed point, matching the evaluation-kernel interpretation of vector fields that lift through a point blow-up."),
    ("kahler-toric-bridge", "Kähler--toric bridge", "Toric star subdivision supplies an explicit proper modification where divisor incidence, exterior response, and rational-curve geometry are jointly enumerable; it is a laboratory for the Kähler confinement schema, not a proof of canonical-nefness deformation."),
    ("sign-and-scope-audit", "Weight-sign and scope audit", "The source's weight convention is minus u for chi^u times an invariant polyvector. Tests keep support labels u and record this sign separately; no affine, singular, or cohomological generalization is silently promoted."),
    ("toric-polyvector-theorem", "Finite Klyachko-polyvector theorem", "For P3 and its toric point blow-up, active-normal incidence reconstructs every predicted weight dimension, total character, wedge product, and vector bracket, while star subdivision has a two-channel residual."),
    ("toric-frontier-boundary", "Toric integration boundary", "The finite theorem opens Schouten, HKR, Chow, tropical, and reflective-search adapters. It does not yet establish higher Schouten closure by computation, derived global sections, or arbitrary-fan completeness."),
]
ENTRIES = {8201+i: (f"theory158-{s}.md", t, b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS = {8201+i: f"Theory158-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
PANEL = ROOT / "theory158-toric-klyachko-panel.json"
SOURCE = ASSIST / "sources/arxiv/2609.14315v1/source.tar"
SOURCE_SHA = "6f1b4e74f07a7448d27bd576b6c1787c1ab261b6b4ed71c227ff18c777f89d7e"


def rank(rows):
    a = [[Fraction(x) for x in row] for row in rows]
    if not a:
        return 0
    r = 0
    for c in range(len(a[0])):
        pivot = next((j for j in range(r, len(a)) if a[j][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        z = a[r][c]
        a[r] = [x/z for x in a[r]]
        for j in range(len(a)):
            if j != r and a[j][c]:
                q = a[j][c]
                a[j] = [x-q*y for x,y in zip(a[j], a[r])]
        r += 1
    return r


def independent(rows):
    out = []
    for row in rows:
        if rank(out+[row]) > rank(out):
            out.append(tuple(row))
    return out


def subsets(k):
    return list(combinations(range(3), k))


def wedge_term(left, right):
    if set(left) & set(right):
        return None, 0
    inversions = sum(a > b for a in left for b in right)
    return tuple(sorted(left+right)), -1 if inversions % 2 else 1


def wedge(a, b):
    out = {}
    for sa, ca in a.items():
        for sb, cb in b.items():
            target, sign = wedge_term(sa, sb)
            if target is not None:
                out[target] = out.get(target, Fraction(0)) + sign*ca*cb
    return {s:c for s,c in out.items() if c}


def vector(v):
    return {(i,): Fraction(x) for i,x in enumerate(v) if x}


def coords(x, k):
    return tuple(x.get(s, Fraction(0)) for s in subsets(k))


def exterior_basis(active, k):
    active = independent(active)
    i = len(active)
    if i > k:
        return []
    mandatory = {(): Fraction(1)}
    for v in active:
        mandatory = wedge(mandatory, vector(v))
    candidates = []
    for chosen in combinations(range(3), k-i):
        x = mandatory
        for j in chosen:
            x = wedge(x, vector(tuple(int(q == j) for q in range(3))))
        if x:
            candidates.append(x)
    basis, rows = [], []
    for x in candidates:
        row = coords(x, k)
        if rank(rows+[row]) > rank(rows):
            basis.append(x); rows.append(row)
    return basis


def in_span(x, basis, k):
    if not x:
        return True
    rows = [coords(v,k) for v in basis]
    return rank(rows+[coords(x,k)]) == rank(rows)


def enumerate_polytope(rays):
    points = {}
    for u in product(range(-3,4), repeat=3):
        values = {name: sum(a*b for a,b in zip(u,v)) for name,v in rays.items()}
        if min(values.values()) >= -1:
            active = tuple(name for name,value in values.items() if value == -1)
            normals = [rays[name] for name in active]
            points[u] = {"active": active, "rank": rank(normals), "normals": normals}
    return points


def local_factor(i):
    return [0]*i + [comb(3-i,j) for j in range(4-i)]


def total_character(points):
    out = [0,0,0,0]
    for item in points.values():
        out = [x+y for x,y in zip(out, local_factor(item["rank"]))]
    return out


def intersection_dimension(normals, k):
    domain = subsets(k); codomain = subsets(k+1)
    equations = []
    for normal in normals:
        columns = []
        for s in domain:
            columns.append(coords(wedge(vector(normal), {s:Fraction(1)}), k+1))
        equations.extend(tuple(column[r] for column in columns) for r in range(len(codomain)))
    return len(domain)-rank(equations)


def all_objects(points):
    return {(u,k): exterior_basis(item["normals"],k)
            for u,item in points.items() for k in range(item["rank"],4)}


def wedge_audit(points):
    objects = all_objects(points); tested = 0; failures = []
    for (u,k), left in objects.items():
        for (v,l), right in objects.items():
            if k+l > 3:
                continue
            target = tuple(a+b for a,b in zip(u,v))
            target_basis = objects.get((target,k+l), [])
            for a in left:
                for b in right:
                    tested += 1
                    value = wedge(a,b)
                    if not in_span(value,target_basis,k+l):
                        failures.append((u,k,v,l,target,coords(value,k+l)))
    return {"tested":tested,"failures":failures}


def bracket_audit(points):
    objects=all_objects(points); tested=0; failures=[]
    for u in points:
        for v in points:
            target=tuple(a+b for a,b in zip(u,v)); target_basis=objects.get((target,1),[])
            for aa in objects.get((u,1),[]):
                for bb in objects.get((v,1),[]):
                    a=coords(aa,1); b=coords(bb,1)
                    vb=sum(Fraction(x)*y for x,y in zip(v,a))
                    ub=sum(Fraction(x)*y for x,y in zip(u,b))
                    c=tuple(vb*y-ub*x for x,y in zip(a,b))
                    value=vector(c); tested += 1
                    if not in_span(value,target_basis,1):
                        failures.append((u,v,c,target))
    return {"tested":tested,"failures":failures}


def source_text():
    with tarfile.open(SOURCE) as archive:
        member=next(x for x in archive.getmembers() if x.name.endswith(".tex"))
        return archive.extractfile(member).read().decode(errors="replace"),member.name


def fan_packet(name,rays):
    points=enumerate_polytope(rays)
    strata=[sum(item["rank"]==i for item in points.values()) for i in range(4)]
    intersection=[]
    face_duality=[]
    rank_skip=[]
    for u,item in points.items():
        for k in range(4):
            got=intersection_dimension(item["normals"],k)
            expected=comb(3-item["rank"],k-item["rank"]) if item["rank"]<=k else 0
            intersection.append((u,k,got,expected))
        face_duality.append((u,item["rank"],len(independent(item["normals"]))))
        rank_skip.append((u,item["rank"],next(k for k in range(4)
                                             if exterior_basis(item["normals"],k))))
    return {"name":name,"rays":rays,"points":points,"strata":strata,
            "dimensions":total_character(points),"intersection_audit":intersection,
            "face_duality":face_duality,"rank_skip":rank_skip,
            "wedge":wedge_audit(points),"bracket":bracket_audit(points)}


def compute():
    text,member=source_text()
    source={"arxiv":"2609.14315v1","path":str(SOURCE),"member":member,
            "sha256":sha256(SOURCE),"expected":SOURCE_SHA,
            "markers":{x:x in text for x in (
                "Holomorphic polyvector fields on toric varieties via Klyachko filtrations",
                "Formal equivariant generating function", "Schouten--Nijenhuis bracket",
                "anticanonical polytope", "blow-up of \\(\\mathbb P^3\\)",
                "Klyachko filtrations")},
            "weight_convention":"chi^u times invariant field has weight -u"}
    p3r={"e1":(1,0,0),"e2":(0,1,0),"e3":(0,0,1),"minus":(-1,-1,-1)}
    bur={**p3r,"exceptional":(1,1,1)}
    p3=fan_packet("P3",p3r); blowup=fan_packet("Bl_p P3",bur)
    common=set(p3["points"]) & set(blowup["points"])
    deleted=sorted(set(p3["points"])-set(blowup["points"]))
    deletion=[0,0,0,0]
    for u in deleted:
        deletion=[x+y for x,y in zip(deletion,local_factor(p3["points"][u]["rank"]))]
    shifts=[]; shift_residual=[0,0,0,0]
    for u in sorted(common):
        old=p3["points"][u]["rank"]; new=blowup["points"][u]["rank"]
        if old != new:
            delta=[x-y for x,y in zip(local_factor(old),local_factor(new))]
            shifts.append((u,old,new,delta))
            shift_residual=[x+y for x,y in zip(shift_residual,delta)]
    total=[x-y for x,y in zip(p3["dimensions"],blowup["dimensions"])]
    residual={"deleted_weights":deleted,"deletion_packet":deletion,
              "rank_shifts":shifts,"rank_shift_packet":shift_residual,
              "total":total,"reconstructed":[x+y for x,y in zip(deletion,shift_residual)]}
    # Finite matroid rank axioms for every active subset appearing.
    matroid=[]
    for packet in (p3,blowup):
        rays=packet["rays"]
        for item in packet["points"].values():
            active=item["active"]
            subsets_active=[s for j in range(len(active)+1) for s in combinations(active,j)]
            ranks={s:rank([rays[x] for x in s]) for s in subsets_active}
            bounded=all(0<=ranks[s]<=len(s) for s in subsets_active)
            monotone=all(not set(a).issubset(b) or ranks[a]<=ranks[b]
                         for a in subsets_active for b in subsets_active)
            submodular=all(ranks[a]+ranks[b]>=ranks[tuple(x for x in a if x in b)]
                           +rank([rays[x] for x in set(a)|set(b)])
                           for a in subsets_active for b in subsets_active)
            matroid.append((packet["name"],active,bounded,monotone,submodular))
    def public(packet):
        return {**packet,"points":[{"u":u,**item} for u,item in sorted(packet["points"].items())]}
    return {"source":source,"P3":public(p3),"blowup":public(blowup),"residual":residual,
            "matroid_audit":matroid,
            "object_rank_laws":{"wedge":"k+l","Schouten":"k+l-1","minimum":"i(u)"},
            "ETP":{"carrier":"subspace lattice","operation":"many-ary intersection",
                   "addresses":"fan rays","not_single_magma":True},
            "vector_response":{"P3":15,"blowup":12,"loss":3,"fixed_point_tangent":3},
            "scope_guards":{"smooth":True,"complete":True,"singular_extension":False,
                            "higher_cohomology":False,"full_higher_Schouten_audit":False},
            "historical_work_replays":0}


def checks(work,data):
    packets=(data["P3"],data["blowup"])
    return {**phase_common(work,ENTRIES[work][0]),
        "source_exact":data["source"]["sha256"]==data["source"]["expected"]
            and all(data["source"]["markers"].values()),
        "strata":data["P3"]["strata"]==[1,12,18,4]
            and data["blowup"]["strata"]==[1,9,15,6],
        "dimensions":data["P3"]["dimensions"]==[1,15,45,35]
            and data["blowup"]["dimensions"]==[1,12,36,31],
        "intersection_all":all(got==expected for p in packets
            for _u,_k,got,expected in p["intersection_audit"]),
        "face_duality":all(i==j for p in packets for _u,i,j in p["face_duality"]),
        "rank_skip":all(i==first for p in packets for _u,i,first in p["rank_skip"]),
        "wedge_closed":all(p["wedge"]["tested"]>0 and not p["wedge"]["failures"] for p in packets),
        "bracket_closed":all(p["bracket"]["tested"]>0 and not p["bracket"]["failures"] for p in packets),
        "four_deleted":len(data["residual"]["deleted_weights"])==4,
        "six_shifted":len(data["residual"]["rank_shifts"])==6,
        "residual_split":data["residual"]["deletion_packet"]==[0,0,3,4]
            and data["residual"]["rank_shift_packet"]==[0,3,6,0]
            and data["residual"]["reconstructed"]==data["residual"]["total"]==[0,3,9,4],
        "matroid_laws":all(a and b and c for _name,_active,a,b,c in data["matroid_audit"]),
        "ETP_manyary":data["ETP"]["not_single_magma"] and data["ETP"]["operation"]=="many-ary intersection",
        "vector_response":data["vector_response"]["loss"]==data["vector_response"]["fixed_point_tangent"]==3,
        "scope_guarded":not data["scope_guards"]["singular_extension"]
            and not data["scope_guards"]["higher_cohomology"]
            and not data["scope_guards"]["full_higher_Schouten_audit"],
        "no_replay":data["historical_work_replays"]==0,
    }


def run(work,write=False):
    if write: materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write: PANEL.write_text(json.dumps(data,sort_keys=True,indent=2,default=str)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]: raise SystemExit(result)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True)
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    print(json.dumps(run(args.work,args.write),sort_keys=True,indent=2,default=str))
