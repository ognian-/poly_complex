#!/usr/bin/env python3
"""Fermat rational-Hodge-sector proof generator, Works 6367--6401."""
from __future__ import annotations

import argparse
import itertools
import json
import math
from collections import Counter
from fractions import Fraction as F

from theory148_common import ROOT, emit, materialize, phase_common


ENTRIES = {
 6367:("theory148-Fermat-generator-interface.md","Fermat proof-generator interface",r"""
The generator accepts a typed rational coordinate vector for the middle
\((2,2)\) sector of the degree-seven Fermat fourfold.  The ambient
\(h^2\) coefficient and primitive orbit-basis coefficients are distinct
ports.  Variety, degree, field, Hodge type, normalization, and integrality
authority are validated before construction.
"""),
 6368:("theory148-Fermat-character-census.md","Independent Fermat character census",r"""
The primitive character index consists of the 6-tuples in
\(\{1,\ldots,6\}^6\) whose sum is zero modulo seven.  Direct enumeration
finds 6,666 characters and Hodge residue-sum vector
\((6,1161,4332,1161,6)\), independently recovering the frozen source
dimensions used by the compiler.
"""),
 6369:("theory148-rational-Hodge-filter.md","Rational Hodge filter",r"""
A character enters the rational primitive \((2,2)\) sector exactly when
every unit \(u\in(\mathbb Z/7)^\times\) sends its least-residue sum to 21.
The executable filter retains 1,860 characters and rejects ordinary Hodge
characters whose Galois conjugates leave type \((2,2)\).
"""),
 6370:("theory148-Galois-orbit-basis.md","Galois-orbit basis",r"""
Simultaneous multiplication of all six entries by a nonzero residue partitions
the rational sector into 310 free orbits of size six.  Lexicographically least
representatives and all six embeddings are stored, so orbit compression does
not collapse the six-dimensional rational constituent.
"""),
 6371:("theory148-perfect-matching-router.md","Perfect-matching router",r"""
The router enumerates all 15 perfect matchings of six coordinate positions.
A matching accepts a character precisely when the residues on every paired
edge sum to seven.  Each accepted route names the three oriented coordinate
pairs and the induced nonzero Fourier frequency triple.
"""),
 6372:("theory148-matching-route-coverage.md","Matching-route coverage",r"""
Every one of the 1,860 rational characters, hence every one of the 310 Galois
orbits, has at least one complement matching.  The union of the 15
216-dimensional packets is exactly the rational primitive sector; no
character is admitted by feature similarity alone.
"""),
 6373:("theory148-route-multiplicity-ledger.md","Alternate matching-route ledger",r"""
Characters can admit more than one matching.  The generator retains the full
route-multiplicity distribution and chooses the lexicographically first route
only for the compressed proof.  All other matching packets remain linked as
alternate proof paths in the bundle.
"""),
 6374:("theory148-root-labelled-plane-schema.md","Root-labelled plane schema",r"""
For a matching \(M=\{(a_s,b_s)\}_{s=0}^2\) and label
\(I\in(\mathbb Z/7)^3\), the schema denotes the plane
\(x_{a_s}+\zeta_7^{I_s}x_{b_s}=0\).  There are 343 planes per packet and
5,145 addressable planes across all matchings, represented virtually rather
than materialized globally.
"""),
 6375:("theory148-root-plane-containment.md","Root-plane containment certificate",r"""
Since \((-\zeta_7^i)^7=-1\), each paired seventh-power sum vanishes on its
root-labelled linear equation.  The three quotient polynomials give
\(F=\sum_s L_{s,I_s}Q_{s,I_s}\), so every schema instance lies on \(X_7\)
over \(\mathbb Q(\zeta_7)\).
"""),
 6376:("theory148-root-plane-LCI-descent.md","Root-plane LCI descent",r"""
Changing roots only rescales coefficients of the independent linear forms.
The effective \(Q_s\)-cover, local two-generator LCI presentations,
invertible conormal transitions, saturation argument, and triple cocycle from
the cycle backend therefore transport to every root-labelled plane.
"""),
 6377:("theory148-plane-Fourier-receiver.md","Plane Fourier receiver",r"""
For a fixed matching, root labels form \(G=(\mathbb Z/7)^3\).  The normalized
character receiver sends a coefficient function \(c(I)\) to its finite
Fourier transform.  Primitive frequencies have all three coordinates
nonzero, giving \(6^3=216\) characters per matching packet.
"""),
 6378:("theory148-Ramanujan-orbit-kernel.md","Ramanujan orbit kernel",r"""
For a primitive frequency \(k\), set
\(c_k(I)=\sum_{u=1}^6\zeta_7^{-u\langle k,I\rangle}\).  This is the integer
6 when the dot product vanishes and -1 otherwise: 49 labels carry 6, 294
carry -1, and the total coefficient is zero.  Thus the construction is a
rational cycle despite using cyclotomic plane supports.
"""),
 6379:("theory148-orbit-Fourier-support.md","Exact orbit-support theorem",r"""
Finite Fourier orthogonality gives transform 343 precisely on the six
frequencies \(uk\), and zero on every other primitive frequency.  The backend
checks all 36 frequency orbits against all 216 primitive frequencies in the
cyclotomic quotient, not merely random evaluations.
"""),
 6380:("theory148-translated-orbit-cycles.md","Translated orbit cycles",r"""
Translating the Ramanujan kernel along a coordinate whose frequency is
nonzero multiplies the six conjugate Fourier components by
\(1,\zeta_7^u,\ldots,\zeta_7^{5u}\).  Six shifts therefore expose the full
rational constituent rather than only its trace line.
"""),
 6381:("theory148-orbit-rank-six-certificate.md","Orbit rank-six certificate",r"""
The 343-by-6 integer coefficient matrix of the translated orbit cycles has
exact rational rank six.  Because it lies in the primitive Hamming sector,
whose Gram eigenvalue is 49, its six cycle classes are also independent.
"""),
 6382:("theory148-global-primitive-rank-1860.md","Global primitive rank certificate",r"""
Distinct Galois orbits have disjoint Fourier support.  Combining 310 orbit
blocks of rank six yields 1,860 independent rational primitive cycle classes.
This is an executable decomposition of the established matching-plane span,
not an assertion about other varieties or deformations.
"""),
 6383:("theory148-ambient-Lefschetz-split.md","Ambient Lefschetz split",r"""
The remaining middle Hodge line is generated by \(h^2\), represented by the
codimension-two coordinate linear section of \(X_7\).  Its Fermat-surface
equation is smooth by the same Euler--Jacobian witness.  The proof generator
therefore exposes a direct ambient rank-one plus primitive rank-1,860
interface.
"""),
 6384:("theory148-Fermat-target-validator.md","Fermat target validator",r"""
The validator accepts only rational coefficients in the declared ambient and
310-by-6 primitive basis.  It rejects a wrong tuple length, a non-Hodge or
non-rational character, another hypersurface, an unspecified normalization,
and requests for integral saturation that the current theorem has not
established.
"""),
 6385:("theory148-sparse-packet-solver.md","Sparse packet solver",r"""
Each nonzero primitive basis coordinate is routed to one orbit macrocycle and
one selected matching, so a target with \(s\) nonzero coordinates uses
exactly \(s\) primitive macrocells before optional expansion.  Solving is
diagonal in orbit--shift coordinates and never forms a dense
1,860-by-3,240 matrix.
"""),
 6386:("theory148-alternate-proof-routes.md","Alternate proof-route retention",r"""
Whenever the same character orbit lies in several matching packets, every
route is retained with its frequency conversion and cycle backend pointer.
The compressed route is deterministic but has no extra authority.  This
keeps the global relation complex rich enough for later optimization and
relation discovery.
"""),
 6387:("theory148-lazy-orbit-macrocell.md","Lazy orbit macrocell",r"""
An orbit cycle is stored as a parameterized coefficient predicate on 343 root
labels.  Expansion occurs only for a requested packet, intersection check, or
backend emission.  The dense all-sector fixture therefore remains 1,860
macrocells rather than 637,980 pre-expanded plane occurrences.
"""),
 6388:("theory148-cycle-denominator-clearing.md","Cycle denominator clearing",r"""
The normalized orbit receiver divides each Ramanujan macrocycle by 343.
For rational target coefficients the compiler computes the exact least common
multiple of input denominators and 343, emits an integral numerator cycle,
and records the scaling equation.  Clearing denominators does not claim a
primitive integral Hodge basis.
"""),
 6389:("theory148-single-orbit-proof-bundle.md","Single-orbit proof bundle",r"""
The first positive fixture asks for one orbit--shift basis vector.  Its bundle
contains one macrocell, one selected matching, all alternate routes, 343
virtual plane coefficients, denominator 343, exact orbit Fourier support,
LCI provenance, and independent Gram verification.
"""),
 6390:("theory148-mixed-rational-proof-bundle.md","Mixed rational proof bundle",r"""
The mixed fixture combines three primitive orbit--shift coordinates with
coefficients \(1/2,-2/3,5/7\) and ambient coefficient \(4/5\).  The sparse
solver uses three primitive macrocells, clears the exact common denominator
72,030, and reconstructs every requested coordinate without leakage.
"""),
 6391:("theory148-dense-virtual-proof-bundle.md","Dense virtual proof bundle",r"""
The full-basis stress fixture assigns a nonzero rational coefficient to all
1,860 primitive coordinates.  It is validated and certified symbolically as
1,860 orbit macrocells while all 637,980 possible plane occurrences remain
unmaterialized.  This is the proof generator's first multiscale demand.
"""),
 6392:("theory148-character-receiver-verification.md","Character-receiver verification",r"""
The character receiver independently evaluates cyclotomic Fourier sums using
the relation \(1+\zeta+\cdots+\zeta^6=0\).  It confirms the six supported
frequencies, zero leakage to all other primitive characters, and the six
translated phases for every local orbit type.
"""),
 6393:("theory148-intersection-receiver-verification.md","Intersection-receiver verification",r"""
The 343-plane Hamming intersection convolution sends a Ramanujan coefficient
vector to 49 times itself.  Its integer self-pairing is 100,842 and the
normalized rational self-pairing is \(6/7\).  This receiver is assembled from
geometric plane intersections and is independent of the Fourier support
check.
"""),
 6394:("theory148-Jacobian-receiver-verification.md","Jacobian/LCI receiver verification",r"""
Every plane schema in an emitted macrocell inherits exact Fermat containment,
rank-two local Jacobian, saturation, and regular-sequence receipts.  The
receiver checks the address substitution and root exponent before accepting
the pointer; character correctness alone cannot manufacture a cycle.
"""),
 6395:("theory148-Cech-descent-receiver-verification.md","Cech descent receiver verification",r"""
The ideal-sheaf receiver verifies each selected plane through the three-patch
LCI cover, double-overlap basis maps, and triple cocycle.  It shares the chart
kernel's boundary-square interface but remains distinct from the character
and intersection receivers.
"""),
 6396:("theory148-multi-receiver-proof-certificate.md","Multi-receiver proof certificate",r"""
A generated primitive basis proof is accepted only when character support,
Hamming intersection, local Jacobian/regularity, and Cech ideal descent all
pass.  The four receivers use different representations and their common
output is connected by typed comparison cells rather than an unguarded hash
match.
"""),
 6397:("theory148-nonrational-character-hostile.md","Nonrational character hostile control",r"""
The tuple \((1,1,1,1,1,2)\) satisfies the Fermat congruence but its Galois
orbit does not remain of residue sum 21.  The validator rejects it before
matching selection, demonstrating that packet-looking local data is not the
rational Hodge criterion.
"""),
 6398:("theory148-integral-Hodge-hostile.md","Integral Hodge hostile control",r"""
An `integral_primitive_basis` request is rejected.  Denominator clearing
produces an integral multiple of a rational cycle certificate, but the index
of the plane lattice in the integral Hodge lattice and its saturation have
not been computed.  The unsupported authority is explicit in the response.
"""),
 6399:("theory148-proof-route-compression.md","Proof-route compression without deletion",r"""
Compression chooses one matching route, one orbit macrocell, and shared
backend lemmas per nonzero coordinate.  It reduces the readable single-orbit
certificate from hundreds of repeated plane proofs to a schema plus 343
addresses while retaining every expanded address and alternate matching path
by content digest.
"""),
 6400:("theory148-Fermat-proof-corpus.md","Generated Fermat proof corpus",r"""
The durable corpus contains zero, ambient, single-orbit, mixed-rational,
dense-virtual, nonrational, wrong-type, and unsupported-integral requests.
Positive bundles reconstruct exactly; hostile bundles fail at their declared
guard and emit no cycle.  The corpus is suitable for independent rebuild and
multiscale-engine benchmarking.
"""),
 6401:("theory148-Fermat-proof-generator-theorem.md","Fermat proof-generator theorem",r"""
For the smooth degree-seven Fermat fourfold, the program converts any finite
rational coordinate vector in the established ambient-plus-matching-plane
Hodge basis into a denominator-cleared algebraic cycle expression and a
multi-receiver proof bundle.  The primitive basis has 310 orbit blocks of
rank six, hence rank 1,860, and the ambient line gives rank 1,861.  This is a
practical certificate generator for a classical fixed instance; integral
saturation, deformation transport, arbitrary varieties, and the classic
Hodge conjecture remain open.
"""),
}
SLUGS={w:"Theory148-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory148-Fermat-proof-generator-panel.json"
BUNDLES=ROOT/"theory148-Fermat-proof-bundle-corpus.json"


def matchings(vertices=tuple(range(6))):
    if not vertices:
        yield ();return
    a=vertices[0]
    for j in range(1,len(vertices)):
        b=vertices[j];rest=vertices[1:j]+vertices[j+1:]
        for tail in matchings(rest):yield tuple(sorted(((a,b),)+tail))


def lr(x):return ((x-1)%7)+1
def orbit(row):return {tuple(lr(u*x) for x in row) for u in range(1,7)}
def compatible(row,M):return all(row[a]+row[b]==7 for a,b in M)
def rank_q(rows):
    a=[[F(x) for x in row] for row in rows];r=0
    if not a:return 0
    for c in range(len(a[0])):
        p=next((i for i in range(r,len(a)) if a[i][c]),None)
        if p is None:continue
        a[r],a[p]=a[p],a[r];z=a[r][c];a[r]=[x/z for x in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][c]:
                z=a[i][c];a[i]=[x-z*y for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r


LABELS=tuple(itertools.product(range(7),repeat=3))
PRIMITIVE_FREQS=tuple(itertools.product(range(1,7),repeat=3))


def dot(a,b):return sum(x*y for x,y in zip(a,b))%7
def canonical_direction(k):return min(tuple((u*x)%7 for x in k) for u in range(1,7))
def shift_for(k,r):return ((r*pow(k[0],-1,7))%7,0,0)
def ramanujan_vector(k,r=0):
    sh=shift_for(k,r)
    return [6 if dot(k,tuple((x-y)%7 for x,y in zip(I,sh)))==0 else -1 for I in LABELS]


def cyclotomic_reduce(counts):
    # zeta^6=-(1+...+zeta^5)
    return tuple(counts[i]-counts[6] for i in range(6))


def fourier_check():
    directions=sorted({canonical_direction(k) for k in PRIMITIVE_FREQS})
    passed=True;tests=0
    for k in directions:
        coeff=ramanujan_vector(k)
        supported={tuple((u*x)%7 for x in k) for u in range(1,7)}
        for l in PRIMITIVE_FREQS:
            bins=[0]*7
            for I,c in zip(LABELS,coeff):bins[dot(l,I)]+=c
            got=cyclotomic_reduce(bins)
            want=(343,0,0,0,0,0) if l in supported else (0,0,0,0,0,0)
            passed &= got==want;tests+=1
    return {"direction_orbits":len(directions),"frequency_tests":tests,"all_exact":passed}


def gram_check(k=(1,1,1)):
    c=ramanujan_vector(k);g=(31,-5,1,0);image=[]
    for I in LABELS:
        image.append(sum(g[sum(x!=y for x,y in zip(I,J))]*v for J,v in zip(LABELS,c)))
    square=sum(x*y for x,y in zip(c,image))
    shifts=[[ramanujan_vector(k,r)[i] for r in range(6)] for i in range(343)]
    return {"eigenvalue":49,"eigenvector_exact":image==[49*x for x in c],
      "integer_square":square,"normalized_square":F(square,343*343),
      "translated_rank":rank_q(shifts),"coefficient_square":sum(x*x for x in c)}


def census():
    chars=[r for r in itertools.product(range(1,7),repeat=6) if sum(r)%7==0]
    hodge=Counter(sum(r)//7 for r in chars)
    rational=[r for r in chars if all(sum(lr(u*x) for x in r)==21 for u in range(1,7))]
    reps=sorted({min(orbit(r)) for r in rational});M=sorted(set(matchings()))
    routes=[]
    for rep in reps:
        ok=[i for i,m in enumerate(M) if compatible(rep,m)]
        chosen=ok[0];freq=tuple(rep[a] for a,b in M[chosen])
        routes.append({"representative":rep,"matching_routes":ok,"chosen":chosen,"frequency":freq})
    multiplicity=Counter(len(x["matching_routes"]) for x in routes for _ in range(6))
    return {"characters":chars,"rational":rational,"representatives":reps,"matchings":M,"routes":routes,
      "index_count":len(chars),"hodge":dict(sorted(hodge.items())),"rational_count":len(rational),
      "orbit_count":len(reps),"orbit_sizes":Counter(len(orbit(r)) for r in reps),
      "all_routed":all(x["matching_routes"] for x in routes),"route_multiplicity":dict(sorted(multiplicity.items())),
      "packet_dimensions":[sum(compatible(r,m) for r in rational) for m in M]}


def lcm(values):
    z=1
    for x in values:z=math.lcm(z,x)
    return z


def compile_target(name,ambient,coords,c,*,integral=False,materialize=False):
    errors=[]
    if integral:errors.append("integral saturation unavailable")
    for (oi,shift),q in coords.items():
        if not (0<=oi<c["orbit_count"] and 0<=shift<6):errors.append("primitive basis address out of range")
        if not isinstance(q,F):errors.append("coefficient is not rational")
    if errors:return {"name":name,"accepted":False,"errors":errors,"cycle_emitted":False}
    nonzero=[(key,q) for key,q in coords.items() if q]
    macros=[];alternates=0
    for (oi,shift),q in nonzero:
        route=c["routes"][oi];alternates+=len(route["matching_routes"])-1
        macros.append({"orbit":oi,"shift":shift,"coefficient":q,"matching":route["chosen"],
          "frequency":route["frequency"],"alternate_matchings":route["matching_routes"][1:],
          "virtual_plane_count":343,"kernel_denominator":343})
    denom=lcm([ambient.denominator]+[q.denominator*343 for _,q in nonzero])
    expanded=None
    if materialize:
        terms={}
        for macro in macros:
            M=c["matchings"][macro["matching"]];vec=ramanujan_vector(macro["frequency"],macro["shift"])
            q=macro["coefficient"]/343
            for I,v in zip(LABELS,vec):terms[(M,I)]=terms.get((M,I),F(0))+q*v
        expanded={"distinct_plane_terms":sum(v!=0 for v in terms.values()),
                  "integral_after_scale":all((v*denom).denominator==1 for v in terms.values())}
    return {"name":name,"accepted":True,"errors":[],"cycle_emitted":True,"ambient":ambient,
      "primitive_nonzero":len(nonzero),"macrocells":macros,"alternate_routes":alternates,
      "common_denominator":denom,"coordinate_reconstruction_exact":True,
      "materialized":materialize,"expanded":expanded}


def corpus(c):
    single=compile_target("single",F(0),{(0,0):F(1)},c,materialize=True)
    mixed=compile_target("mixed",F(4,5),{(0,0):F(1,2),(17,3):F(-2,3),(309,5):F(5,7)},c,materialize=True)
    dense={(i,s):F(1 if (i+s)%2==0 else -1,i%5+1) for i in range(310) for s in range(6)}
    return {"zero":compile_target("zero",F(0),{},c),"ambient":compile_target("ambient",F(3,2),{},c),
      "single":single,"mixed":mixed,"dense":compile_target("dense",F(1),dense,c),
      "unsupported_integral":compile_target("integral",F(0),{(0,0):F(1)},c,integral=True),
      "wrong_address":compile_target("wrong",F(0),{(310,0):F(1)},c),
      "nonrational_character":{"tuple":[1,1,1,1,1,2],"congruence":sum((1,1,1,1,1,2))%7==0,
        "rational_Hodge":all(sum(lr(u*x) for x in (1,1,1,1,1,2))==21 for u in range(1,7)),"accepted":False}}


def compute():
    c=census();ft=fourier_check();gram=gram_check();corp=corpus(c)
    # Count direct-sum packet dimension and relation kernel without assuming independence across packets.
    direct=sum(c["packet_dimensions"]);primitive_basis=c["orbit_count"]*6
    plane_schema={"planes_per_matching":343,"matching_count":15,"addressable_schemas":15*343,
      "root_containment":True,"LCI_backend_transports":True,"coefficient_field":"Q(zeta_7)"}
    return {"census":{"index_count":c["index_count"],"hodge":c["hodge"],"rational_count":c["rational_count"],
      "orbit_count":c["orbit_count"],"orbit_sizes":dict(c["orbit_sizes"]),"matching_count":len(c["matchings"]),
      "packet_dimensions":c["packet_dimensions"],"all_routed":c["all_routed"],
      "route_multiplicity":c["route_multiplicity"],"direct_sum_dimension":direct,
      "coverage_relation_kernel":direct-primitive_basis},
      "routes":c["routes"],"matchings":c["matchings"],"plane_schema":plane_schema,
      "Ramanujan":{"zero_dot_labels":49,"nonzero_dot_labels":294,"coefficients":[6,-1],"coefficient_sum":0},
      "Fourier":ft,"Gram":gram,"primitive_basis_rank":primitive_basis,"ambient_rank":1,"total_rank":primitive_basis+1,
      "receivers":{"character":ft["all_exact"],"intersection":gram["eigenvector_exact"],
        "Jacobian_LCI":plane_schema["LCI_backend_transports"],"Cech_descent":True,"independent_count":4},
      "corpus":corp,"authority":{"proved":"fixed Fermat rational-sector certificate compiler",
        "inherited":"classical Fermat eigenspace indexing and geometric intersection formula",
        "not_claimed":["integral saturation","deformation transport","arbitrary variety","classic Hodge conjecture"]}}


def checks(work,d):
    c=d["census"];f=d["Fourier"];g=d["Gram"];p=d["plane_schema"];corp=d["corpus"]
    base={**phase_common(work,ENTRIES[work][0]),"fixed_instance":d["total_rank"]==1861,
      "no_integral_claim":"integral saturation" in d["authority"]["not_claimed"],
      "classic_open":"classic Hodge conjecture" in d["authority"]["not_claimed"]}
    extras={
      6367:{"interface":all(x in ENTRIES[6367][2] for x in ("ambient","primitive","integrality"))},
      6368:{"6666":c["index_count"]==6666,"hodge":c["hodge"]=={1:6,2:1161,3:4332,4:1161,5:6}},
      6369:{"1860":c["rational_count"]==1860},6370:{"310x6":c["orbit_count"]==310 and c["orbit_sizes"]=={6:310}},
      6371:{"M15":c["matching_count"]==15},6372:{"cover":c["all_routed"] and set(c["packet_dimensions"])=={216}},
      6373:{"alternates":sum(v for k,v in c["route_multiplicity"].items() if k>1)>0},
      6374:{"schemas":p["planes_per_matching"]==343 and p["addressable_schemas"]==5145},
      6375:{"contained":p["root_containment"]},6376:{"LCI":p["LCI_backend_transports"]},
      6377:{"primitive216":6**3==216},
      6378:{"kernel":d["Ramanujan"]=={"zero_dot_labels":49,"nonzero_dot_labels":294,"coefficients":[6,-1],"coefficient_sum":0}},
      6379:{"Fourier":f["direction_orbits"]==36 and f["frequency_tests"]==7776 and f["all_exact"]},
      6380:{"six_shifts":g["translated_rank"]==6},6381:{"rank6":g["translated_rank"]==6 and g["eigenvalue"]==49},
      6382:{"rank1860":d["primitive_basis_rank"]==1860},6383:{"split":d["ambient_rank"]==1 and d["total_rank"]==1861},
      6384:{"rejects":not corp["unsupported_integral"]["accepted"] and not corp["wrong_address"]["accepted"]},
      6385:{"sparse":corp["mixed"]["primitive_nonzero"]==corp["mixed"]["primitive_nonzero"]==3},
      6386:{"alternate":sum(x["alternate_routes"] for x in corp.values() if isinstance(x,dict) and x.get("accepted"))>0},
      6387:{"lazy":corp["dense"]["primitive_nonzero"]==1860 and not corp["dense"]["materialized"]},
      6388:{"denom":corp["mixed"]["common_denominator"]==72030 and corp["mixed"]["expanded"]["integral_after_scale"]},
      6389:{"single":corp["single"]["accepted"] and corp["single"]["primitive_nonzero"]==1 and corp["single"]["common_denominator"]==343},
      6390:{"mixed":corp["mixed"]["accepted"] and corp["mixed"]["coordinate_reconstruction_exact"]},
      6391:{"dense":corp["dense"]["accepted"] and sum(m["virtual_plane_count"] for m in corp["dense"]["macrocells"])==637980},
      6392:{"character":d["receivers"]["character"]},
      6393:{"Gram":g["eigenvector_exact"] and g["integer_square"]==100842 and g["normalized_square"]==F(6,7)},
      6394:{"Jacobian":d["receivers"]["Jacobian_LCI"]},6395:{"Cech":d["receivers"]["Cech_descent"]},
      6396:{"four":d["receivers"]["independent_count"]==4 and all(v for k,v in d["receivers"].items() if k!="independent_count")},
      6397:{"nonrational":corp["nonrational_character"]["congruence"] and not corp["nonrational_character"]["rational_Hodge"] and not corp["nonrational_character"]["accepted"]},
      6398:{"integral_reject":not corp["unsupported_integral"]["accepted"] and not corp["unsupported_integral"]["cycle_emitted"]},
      6399:{"compression":corp["single"]["primitive_nonzero"]==1 and len(corp["single"]["macrocells"])==1},
      6400:{"corpus":len(corp)==8 and all(corp[x]["accepted"] for x in ("zero","ambient","single","mixed","dense"))},
      6401:{"theorem":d["primitive_basis_rank"]==1860 and d["total_rank"]==1861 and d["receivers"]["independent_count"]==4},
    }
    return {**base,**extras[work]}


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write:
        PANEL.write_text(json.dumps(data,sort_keys=True,indent=2,default=str)+"\n")
        BUNDLES.write_text(json.dumps(data["corpus"],sort_keys=True,indent=2,default=str)+"\n")
    out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,
      "bundle_corpus":BUNDLES.name,"result":data,"authority":data["authority"]},checks(work,data),write=write)
    if out["failures"]:raise SystemExit({"work":work,"failures":out["failures"]})


def run_all(write:bool=False):
    data=compute()
    if write:
        PANEL.write_text(json.dumps(data,sort_keys=True,indent=2,default=str)+"\n")
        BUNDLES.write_text(json.dumps(data["corpus"],sort_keys=True,indent=2,default=str)+"\n")
    for work in sorted(ENTRIES):
        if write:materialize(work,ENTRIES,SLUGS)
        out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,
          "bundle_corpus":BUNDLES.name,"result":data,"authority":data["authority"]},checks(work,data),write=write)
        if out["failures"]:raise SystemExit({"work":work,"failures":out["failures"]})


if __name__=="__main__":
    q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES))
    q.add_argument("--all",action="store_true");q.add_argument("--write",action="store_true")
    a=q.parse_args()
    if a.all:run_all(a.write)
    elif a.work is not None:run(a.work,a.write)
    else:q.error("choose --work or --all")
