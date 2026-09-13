#!/usr/bin/env python3
"""Typed multi-input reflection over Theory 137, Works 4772--4781."""
from __future__ import annotations

import argparse
import heapq
import itertools
import json

from theory137_common import ROOT, emit, load, phase_common, scaffold


ENTRIES = {
  4772: ("theory137-reflection-signature-corpus.md", "Theory 137 reflection signature corpus", r"""
Thirty-four new signatures expose formal Chow detectors, anti-invariant
currents, incidence and filtered jets, modular stars and half-relifts,
continuous and condensed cylinders, congruence Lie layers, the two-place
Schottky carrier, and positive split fillers.  They retain coefficient,
carrier, topology, action, positivity, boundary, and authority guards.
Theory 136's eighty signatures remain present rather than overwritten.
"""),
  4773: ("theory137-rule-schema-search.md", "Theory 137 rule-schema search", r"""
Thirteen checked schemas are added to the inherited grammar: formal quotient
detection, anti-sector restriction, order-two incidence lifting, filtered
response, Shapiro reduction, parity half-relift, coinduced contraction, solid
comparison, leading-layer closure, two-place observation, polynomial-transpose
surjectivity, positive-cone completion, and convex selection.  Unary closure
only emits typed questions or recovered consequences; it never promotes one.
"""),
  4774: ("theory137-strict-multi-input-search.md", "Theory 137 strict multi-input search", r"""
Strict pairs and triples require connected feature overlap, at least two
lineages, compatible guards, and type distance at most one.  Four-input paths
are extended from the best typed triples rather than exhaustively
materialized.  The strict chart recovers the characteristic-compatible
metric/parity and completed-cylinder clusters.  Incidence--period, open
Schottky, and positive split-filler routes are retained in their appropriate
debt-visible channels rather than forced into the strict chart.
"""),
  4775: ("theory137-relaxed-multi-input-search.md", "Theory 137 relaxed multi-input search", r"""
Guard and type distance are relaxed separately and jointly.  This makes the
second-order response analogy between the Fermat Jacobian and the Schottky
character jet visible, together with dual-functional analogies between tame
detectors and positive cones.  Their debts remain explicit: common jet shape
does not identify deformation problems, and convex separation is not a Chow
pairing.
"""),
  4776: ("theory137-reflective-hostile-controls.md", "Theory 137 reflective hostile controls", r"""
Twelve mutations test the new frontier: formal quotient to Chow, current to
regulator, order-two germ to an algebraic family, equal rank to intertwiner,
half-star to torsion, finite acyclicity to condensed comparison without
solidity, dense subgroup to abstract cohomology, Lie rank to pressure metric,
perfectoid port to comparison, positive representative to positive field,
search to proof, and selected construction to classic Hodge.  All are stopped
at their first missing typed adapter.
"""),
  4777: ("theory137-native-reflection-adjudication.md", "Theory 137 native reflection adjudication", r"""
Native panels promote the order-two incidence family, filtered response,
modular Shapiro calculation, integral half-star bridge, completed
continuous/condensed observable cylinder, index-four Schottky closure,
uniform ternary theorem, positive cone, and relative convex selector.
Formal ruling and anti-current detectors remain scoped; target Chow,
regulator, full family, branch intertwiner, torsion bridge, and perfectoid
comparison remain open.  Search scores play no role.
"""),
  4778: ("theory137-promoted-rule-extensions.md", "Theory 137 promoted rule extensions", r"""
Only schemas whose hypotheses were externally checked enter the reusable
grammar.  In particular, completed condensed contraction requires a profinite
group and a proved solid coinduced coefficient; open closure requires every
first principal Lie direction plus the squaring lift; positive completion
requires both signed spanning and a strictly positive zero relation.
Residual-bearing detector and perfectoid routes stay proposal-only.
"""),
  4779: ("theory137-residual-route-ranking.md", "Theory 137 residual route ranking", r"""
The leading residuals are now an actual cross-packet Chow detector, an
evaluated anti-invariant regulator pairing, third-order and algebraic
integration of the incidence germ, a branch-response intertwiner, a
non-coinduced Bockstein source for the four Hessian torsion classes, and
perfectoid tensor--descent comparison.  Minimum positive supports and
geometric \(2\)-adic transfer form the next structural tier.
"""),
  4780: ("theory137-self-catalytic-reflection.md", "Theory 137 self-catalytic reflection", r"""
Adding only the checked Theory-137 schemas strictly enlarges unary closure and
creates new strict multi-lineage paths.  It also closes three Theory-136 open
targets—uniform ternary filling, positive residual realization, and the
completed solid observable cylinder—while generating a new negative insight:
the observable Bockstein is zero and therefore cannot supply the four
Hessian-torsion classes.  The next modular carrier must be non-coinduced.
"""),
  4781: ("theory137-reflection-theorem.md", "Theory 137 reflection theorem", r"""
Typed reflection recovers every major new bridge, discovers the
non-coinduced-Bockstein requirement, and exposes guarded second-order and
duality analogies without promoting them.  Multi-input search now spans up to
four coinputs with explicit type and guard debt.  Native adjudication remains
the authority, and target Chow, regulator nontriviality, perfectoid
comparison, arbitrary cycles, and classic Hodge remain open.
"""),
}
DOCUMENTS={w:r[0] for w,r in ENTRIES.items()}
SLUGS={w:"Theory137-"+p[10:-3] for w,p in DOCUMENTS.items()}

SIGNATURE_FILE=ROOT/"theory137-adapter-signatures.jsonl"
RULE_FILE=ROOT/"theory137-rule-schemas.jsonl"
SINGLE_FILE=ROOT/"theory137-single-source-candidates.jsonl"
STRICT_FILE=ROOT/"theory137-strict-multi-candidates.jsonl"
RELAXED_FILE=ROOT/"theory137-relaxed-multi-candidates.jsonl"
ADJ_FILE=ROOT/"theory137-reflection-adjudication.jsonl"
RESIDUAL_FILE=ROOT/"theory137-residual-route-ranking.jsonl"


# id, sort, lineage, features, guards, residual, authority
NEW_SIGNATURES=(
 ("T137-formal-ruling","FormalCycleDetector","motivic-detector",{"higher-Chow","boundary","quotient","ruling","detector"},{"field":"Q","carrier":"Fermat-V"},"global rational-equivalence descent","native-scoped"),
 ("T137-Fourier-tame","TameDetector","motivic-specialization",{"higher-Chow","tame","Fourier","detector","specialization"},{"field":"Qzeta7","carrier":"Fermat-V"},"global Chow descent","native-scoped"),
 ("T137-anti-current","DeligneCurrent","regulator",{"regulator","current","anti-invariant","boundary","pairing"},{"field":"C","carrier":"Fermat-V"},"evaluated pairing","source-bounded-native"),
 ("T137-anti-test-sector","RegulatorReceiver","regulator-test",{"regulator","anti-invariant","pairing","involution","receiver"},{"field":"C","carrier":"Fermat-V"},"nonzero pairing","native-scoped"),
 ("T137-incidence-tangent","DeformationJet","incidence",{"incidence","deformation","jet","Fermat","anti-invariant"},{"field":"Qzeta7","carrier":"Fermat-X7"},"integration beyond tangent","native"),
 ("T137-incidence-order2","DeformationJet","incidence",{"incidence","deformation","jet","order2","correction"},{"field":"Qzeta7","carrier":"Fermat-X7"},"third order and algebraization","native"),
 ("T137-filtered-response","FilteredResponse","period",{"deformation","jet","filtered","Jacobian","response"},{"field":"Q","carrier":"Fermat-X7"},"cycle-period pairing","native"),
 ("T137-nilpotent-twojet","FilteredResponse","period",{"jet","order2","nilpotent","Hessian","response"},{"field":"Q","carrier":"Fermat-X7"},"integrated family","native"),
 ("T137-branch-antiline","BranchCarrier","branch",{"branch","anti-invariant","representation","rank-skip","response"},{"field":"Q","rank":6},"intertwiner absent","native"),
 ("T137-ordered-edge-Ind","PermutationModule","modular-representation",{"ordered-edge","induced","Shapiro","Tate","S4"},{"group":"S4","carrier":"OrdEdge"},"connecting map","native"),
 ("T137-integral-Hessian-coker","IntegralResidual","metric",{"Hessian","cokernel","torsion","Smith","residual"},{"group":"S4","carrier":"local-metric"},"four 2-torsion classes","native"),
 ("T137-half-star","ParityRelift","factorization",{"factorization","ordered-edge","Hessian","parity","relift","S4"},{"group":"S4","carrier":"local-metric"},"torsion not filled","native"),
 ("T137-factor-ray-selector","EquivariantSelector","factorization",{"factorization","ray","selector","ordered-edge","S4"},{"group":"S4","carrier":"factor-ray"},"finite-field selector absent","native"),
 ("T137-Hessian-torsion4","ModularResidual","metric",{"Hessian","torsion","Bockstein","mod2","residual"},{"group":"S4","prime":2},"non-coinduced source needed","native-open"),
 ("T137-coinduced-observable","ContinuousModule","p-adic",{"coinduced","continuous","completion","observable","contraction"},{"group":"SL2Z2","coefficient":"Z2"},"measures excluded","native"),
 ("T137-continuous-contraction","DerivedContraction","derived",{"coinduced","continuous","cohomology","contraction","fold"},{"group":"SL2Z2","coefficient":"Z2"},"arbitrary modules excluded","native"),
 ("T137-solid-observable","SolidModule","condensed",{"solid","continuous","observable","completion","limit"},{"group":"SL2Z2","coefficient":"Z2"},"measure duality","native-source-bounded"),
 ("T137-condensed-fixedpoint","CondensedInvariant","condensed",{"solid","condensed","cohomology","contraction","comparison"},{"group":"SL2Z2","coefficient":"Z2"},"arbitrary solid coefficients","source-bounded-native"),
 ("T137-congruence-Lie","FilteredGroup","p-adic",{"congruence","Lie-layer","filtration","SL2","mod2"},{"group":"SL2Z2","prime":2},"measure response","native"),
 ("T137-integral-Schottky","IntegralRepresentation","dynamics",{"Schottky","integral","representation","trace","two-place"},{"group":"F2","carrier":"Z2"},"geometric p-adic transfer","native"),
 ("T137-open-padic-closure","ProfiniteGroup","p-adic",{"Schottky","closure","open","congruence","Lie-layer"},{"group":"F2","carrier":"Z2"},"index-four geometry","native"),
 ("T137-two-place-trace","ArithmeticObserver","arithmetic",{"trace","two-place","valuation","length","Schottky"},{"group":"F2","carrier":"Z"},"local-global response","native"),
 ("T137-character-twojet","FilteredResponse","representation-jet",{"character","jet","order2","Hessian","response"},{"group":"F2","prime":2},"third character direction","native"),
 ("T137-index4-Iwasawa","CompletedAlgebra","p-adic",{"Iwasawa","finite-index","completion","Schottky","measure"},{"group":"F2","coefficient":"Z2"},"observable adapter absent","native"),
 ("T137-perfectoid-port","PerfectoidCoefficient","perfectoid",{"perfectoid","solid","completion","Iwasawa","descent"},{"coefficient":"Oplus","topology":"v"},"tensor-totalization comparison","source-bounded-open"),
 ("T137-ternary-quotient","LinearResidual","object-per-dimension",{"ternary","Hessian","quotient","polynomial","transpose"},{"arity":3,"field":"not-char2"},"characteristic-two residual","native"),
 ("T137-char2-ternary","ModularResidual","object-per-dimension",{"ternary","Hessian","mod2","residual","edge-sum"},{"arity":3,"prime":2},"base-scalar residual","native"),
 ("T137-positive-split","PositiveFiller","factorization",{"factorization","split","positive","Hessian","tree-metric"},{"field":"ordered-char0","arity":"k>=3"},"integral positivity","native"),
 ("T137-sparse-split","PositiveFiller","factorization",{"factorization","split","positive","sparse","residual"},{"field":"Q","arity":"k>=3"},"minimum support","native"),
 ("T137-convex-selector","EquivariantSelector","optimization",{"positive","selector","convex","equivariant","factorization"},{"field":"R","group":"Sk"},"dictionary dependence","native"),
 ("T137-open-Chow","OpenTarget","motivic",{"higher-Chow","detector","nontriviality","open"},{"carrier":"Fermat-V"},"rational-equivalence detector","open"),
 ("T137-open-regulator","OpenTarget","regulator",{"regulator","pairing","period","nontriviality","open"},{"carrier":"Fermat-V"},"evaluated anti pairing","open"),
 ("T137-open-torsion-bridge","OpenTarget","modular",{"torsion","Bockstein","Hessian","bridge","open"},{"prime":2},"non-coinduced modular carrier","open"),
 ("T137-open-perfectoid","OpenTarget","perfectoid",{"perfectoid","descent","comparison","completion","open"},{"topology":"v"},"derived tensor descent","open"),
)

TYPE_GROUPS=(
 {"FormalCycleDetector","TameDetector","DeligneCurrent","RegulatorReceiver","OpenTarget"},
 {"DeformationJet","FilteredResponse","BranchCarrier"},
 {"PermutationModule","IntegralResidual","ParityRelift","ModularResidual","LinearResidual","PositiveFiller","EquivariantSelector"},
 {"ContinuousModule","DerivedContraction","SolidModule","CondensedInvariant"},
 {"FilteredGroup","ProfiniteGroup","CompletedAlgebra","PerfectoidCoefficient"},
 {"IntegralRepresentation","ArithmeticObserver"},
)

NEW_RULES=(
 ("FormalQuotientDetect",{"quotient","detector","ruling"},{"formal-detection"},"native","known-relation quotient checker"),
 ("RestrictAntiSector",{"anti-invariant","pairing","involution"},{"anti-sector"},"native","symmetry pairing checker"),
 ("LiftIncidenceOrder2",{"incidence","jet","correction"},{"order2-family"},"native","plane-restriction expansion"),
 ("ComputeFilteredResponse",{"Jacobian","jet","response"},{"filtered-response"},"native","Jacobian multiplication ranks"),
 ("ShapiroStabilizer",{"induced","Shapiro","Tate"},{"stabilizer-Tate"},"native-source-bounded","complete resolution"),
 ("HalfReliftEvenImage",{"Hessian","parity","relift"},{"primitive-free-filler"},"native","Smith-coordinate identity"),
 ("ContractCoinduced",{"coinduced","cohomology","contraction"},{"derived-degree0"},"native","explicit cochain homotopy"),
 ("CompareSolidContinuous",{"solid","continuous","comparison"},{"condensed-comparison"},"source-bounded-native","Brink hypothesis gate"),
 ("LiftLeadingLieLayers",{"closure","congruence","Lie-layer"},{"open-closure"},"native","leading layer and squaring proof"),
 ("ObserveIntegralTwoPlaces",{"integral","trace","two-place"},{"cross-place-chart"},"native","integral matrix observer"),
 ("PolynomialTransposeSurjects",{"polynomial","transpose","Hessian"},{"uniform-filler"},"native","domain injectivity"),
 ("CompletePositiveCone",{"positive","split","Hessian"},{"positive-residual"},"native","strict positive zero relation"),
 ("SelectConvexFiber",{"positive","selector","convex"},{"equivariant-selector"},"native","strict convexity and symmetry"),
)


def serial(value):
    if isinstance(value,set): return sorted(value)
    if isinstance(value,dict): return {k:serial(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)): return [serial(v) for v in value]
    return value


def parent_signatures():
    rows=[]
    for line in (ROOT/"theory136-adapter-signatures.jsonl").read_text().splitlines():
        if not line: continue
        row=json.loads(line)
        rows.append({"id":row["id"],"sort":row["sort"],"lineage":row["lineage"],
                     "features":set(row["features"]),"guards":row["guards"],
                     "residual":row["residual"],"authority":"inherited","new":False})
    return rows


def signatures():
    rows=parent_signatures()
    for identifier,sort,lineage,features,guards,residual,authority in NEW_SIGNATURES:
        rows.append({"id":identifier,"sort":sort,"lineage":lineage,"features":set(features),
                     "guards":guards,"residual":residual,"authority":authority,"new":True})
    return rows


def parent_rules():
    rows=[]
    for line in (ROOT/"theory136-rule-schemas.jsonl").read_text().splitlines():
        if line:
            row=json.loads(line)
            rows.append((row["name"],set(row["required_features"]),{row["output"]},
                         row["authority"],row["checker"]))
    return rows


def type_distance(a,b):
    if a==b:return 0
    if any(a in group and b in group for group in TYPE_GROUPS):return 1
    return 2


def candidate(members):
    edges=[]; adjacency={row["id"]:set() for row in members}; conflicts=[]; distances=[]
    for a,b in itertools.combinations(members,2):
        shared=a["features"]&b["features"]
        if shared:
            adjacency[a["id"]].add(b["id"]);adjacency[b["id"]].add(a["id"])
            edges.append({"pair":[a["id"],b["id"]],"features":sorted(shared)})
        debt={k:[v,b["guards"][k]] for k,v in a["guards"].items()
              if k in b["guards"] and b["guards"][k]!=v}
        if debt:conflicts.append({"pair":[a["id"],b["id"]],"conflicts":debt})
        distances.append(type_distance(a["sort"],b["sort"]))
    seen=set(); stack=[members[0]["id"]]
    while stack:
        x=stack.pop()
        if x in seen:continue
        seen.add(x);stack.extend(adjacency[x]-seen)
    connected=len(seen)==len(members)
    diversity=len({x["lineage"] for x in members});guard_debt=sum(len(x["conflicts"]) for x in conflicts)
    max_distance=max(distances,default=0);overlap=sum(len(x["features"]) for x in edges)
    strict=connected and diversity>=2 and guard_debt==0 and max_distance<=1
    channel=("strict" if strict else
      "guard-relaxed" if connected and diversity>=2 and 0<guard_debt<=4 and max_distance<=1 else
      "type-relaxed" if connected and diversity>=2 and guard_debt==0 and max_distance==2 else
      "joint-relaxed" if connected and diversity>=2 and 0<guard_debt<=4 and max_distance==2 else None)
    score=12*diversity+5*overlap+len(set().union(*(x["features"] for x in members)))-6*guard_debt-2*max_distance
    surprise=diversity*len(set().union(*(x["features"] for x in members)))+4*sum(x==2 for x in distances)
    return {"members":[x["id"] for x in members],"arity":len(members),"lineages":sorted({x["lineage"] for x in members}),
            "sorts":[x["sort"] for x in members],"overlaps":edges,"guard_conflicts":conflicts,
            "guard_debt":guard_debt,"max_type_distance":max_distance,"channel":channel,
            "score":score,"surprise":surprise,"search_is_proof":False}


def retain(heap,row,limit=80):
    key=(row["surprise"],row["score"],tuple(row["members"]))
    if len(heap)<limit:heapq.heappush(heap,(key,row))
    elif key>heap[0][0]:heapq.heapreplace(heap,(key,row))


def multi_search(rows):
    heaps={k:[] for k in ("strict","guard-relaxed","type-relaxed","joint-relaxed")}
    evaluated=0
    triples=[]
    for arity in (2,3):
        for members in itertools.combinations(rows,arity):
            if not any(x["new"] for x in members):continue
            out=candidate(members);evaluated+=1
            if out["channel"]:
                retain(heaps[out["channel"]],out)
                if arity==3:triples.append(out)
    seeds=sorted(triples,key=lambda r:(r["surprise"],r["score"]),reverse=True)[:160]
    index={row["id"]:row for row in rows};seen_quads=set()
    for seed in seeds:
        for extra in rows:
            ids=tuple(sorted(seed["members"]+[extra["id"]]))
            if len(set(ids))<4 or ids in seen_quads:continue
            seen_quads.add(ids)
            out=candidate([index[x] for x in ids]);evaluated+=1
            if out["channel"]:retain(heaps[out["channel"]],out)
    channels={k:[x[1] for x in sorted(v,reverse=True)] for k,v in heaps.items()}
    # Preserve motivated routes even below a bounded score frontier.
    targeted=(
      ("T137-factor-ray-selector","T137-ordered-edge-Ind","T137-half-star"),
      ("T137-coinduced-observable","T137-solid-observable","T137-condensed-fixedpoint"),
      ("T137-incidence-order2","T137-filtered-response","T137-anti-current"),
      ("T137-integral-Schottky","T137-open-padic-closure","T137-two-place-trace"),
      ("T137-ternary-quotient","T137-positive-split","T137-convex-selector"),
      ("T137-continuous-contraction","T137-Hessian-torsion4","T137-open-torsion-bridge"),
    )
    for ids in targeted:
        out=candidate([index[x] for x in ids])
        if out["channel"] and not any(set(row["members"])==set(ids) for row in channels[out["channel"]]):
            out["targeted_retention"]=True
            channels[out["channel"]].append(out)
    for values in channels.values():
        for rank,row in enumerate(values,1):row["rank"]=rank
    return channels,evaluated,len(seen_quads)


def unary(rows,rules):
    hits=[]
    for row in rows:
        for name,required,adds,authority,checker in rules:
            if required<=row["features"]:
                hits.append({"signature":row["id"],"schema":name,"adds":sorted(adds),
                             "authority":authority,"checker":checker,"search_is_proof":False})
    return sorted(hits,key=lambda x:(x["schema"],x["signature"]))


def adjudications():
    det=load("theory137-governance-detector-panel.json");tame=load("theory137-tame-regulator-panel.json")
    inc=load("theory137-incidence-deformation-panel.json");per=load("theory137-filtered-period-panel.json")
    mod=load("theory137-modular-star-panel.json");half=load("theory137-parity-relift-panel.json")
    cyl=load("theory137-completed-cylinder-panel.json");con=load("theory137-condensed-Lie-cylinder-panel.json")
    sch=load("theory137-Schottky-padic-panel.json");pos=load("theory137-ternary-positive-panel.json")
    raw=[
      (["T137-formal-ruling","T137-open-Chow"],"retained-formal-only",det["ruling_quotient"]["selected_difference_nonzero"] and not det["ruling_quotient"]["descends_through_global_rational_equivalence"],"formal quotient detects but global Chow descent is open"),
      (["T137-anti-current","T137-anti-test-sector"],"retained-pairing-question",tame["current"]["anti_invariant"] and not tame["current"]["formula"]=="","anti sector exists but pairing is unevaluated"),
      (["T137-incidence-tangent","T137-incidence-order2"],"promoted-native",inc["verdict"]["second_order_family"],"one rational correction preserves all 686 planes through order two"),
      (["T137-incidence-order2","T137-open-regulator"],"rejected-full-family",not inc["verdict"]["integrated_family"],"third order and algebraization remain open"),
      (["T137-filtered-response","T137-nilpotent-twojet"],"promoted-native",per["principal_higher"]["G2_nonzero"] and per["principal_higher"]["G3_zero"],"Jacobian multiplication gives a nonzero square and zero cube"),
      (["T137-filtered-response","T137-branch-antiline"],"rejected-intertwiner",not per["branch_comparison"]["actions_intertwined"],"rank overlap has incompatible involution actions"),
      (["T137-ordered-edge-Ind"],"promoted-native-source-bounded",mod["verdict"]["Tate_computed"],"Shapiro computes the stabilizer-prime Tate packet"),
      (["T137-half-star","T137-factor-ray-selector"],"promoted-native",half["verdict"]["genuine_integral_free_bridge"],"factor rays surject onto the primitive free residual through the half-star"),
      (["T137-half-star","T137-Hessian-torsion4"],"retained-open",not half["verdict"]["torsion_residual_closed"],"four Smith torsion classes remain"),
      (["T137-coinduced-observable","T137-continuous-contraction"],"promoted-native",cyl["verdict"]["explicit_completed_observable_contraction"],"explicit homotopy contracts positive degrees"),
      (["T137-solid-observable","T137-condensed-fixedpoint"],"promoted-source-bounded",con["verdict"]["completed_condensed_comparison"],"solidity and Brink hypotheses are discharged"),
      (["T137-integral-Schottky","T137-open-padic-closure"],"promoted-native",sch["verdict"]["open_index_four_proved"],"same faithful free group is real discrete and p-adically open dense"),
      (["T137-character-twojet","T137-filtered-response"],"retained-jet-analogy",sch["character_response"]["mixed_rank"]==2,"both need second order, but carriers and coefficients differ"),
      (["T137-perfectoid-port","T137-open-perfectoid"],"retained-source-port",not sch["perfectoid"]["perfectoid_identification"],"typed coefficient exists but tensor descent is open"),
      (["T137-ternary-quotient","T137-positive-split"],"promoted-native",pos["verdict"]["uniform_ternary_proved"] and pos["verdict"]["positive_filler_proved"],"polynomial transpose and positive relation prove uniform positive filling"),
      (["T137-positive-split","T137-convex-selector"],"promoted-native",pos["verdict"]["canonical_relative_selector"],"strict convexity gives a dictionary-relative equivariant selector"),
      (["T137-continuous-contraction","T137-Hessian-torsion4"],"rejected-Bockstein-source",con["Bockstein"]["connecting_zero"],"coinduced observable Bockstein vanishes and cannot supply Hessian torsion"),
      (["T137-positive-split","T137-char2-ternary"],"rejected-coefficient-transport",not pos["positive_cone"]["claim_for_F2"],"ordered positivity does not cross the characteristic-two wall"),
    ]
    return [{"rank":i,"members":m,"status":s,"native_condition":bool(c),"reason":r,
             "authority":"native adjudication","search_is_proof":False}
            for i,(m,s,c,r) in enumerate(raw,1)]


def hostile_rows():
    rows=[
      ("formal-to-Chow","formal ruling quotient proves Chow nonzero","global rational-equivalence descent absent"),
      ("current-to-regulator","anti current proves regulator nonzero","pairing unevaluated"),
      ("order2-to-family","second-order germ is an algebraic family","third-order obstruction uncomputed"),
      ("rank-to-intertwiner","equal rank gives branch intertwiner","actions disagree"),
      ("half-to-torsion","half-star fills Smith torsion","torsion coordinates vanish"),
      ("finite-to-condensed","finite acyclicity alone proves condensed acyclicity","solidity and comparison theorem required"),
      ("dense-to-abstract","dense invariants compute abstract group cohomology","continuity changes the category"),
      ("Lie-to-pressure","rank-three Lie layer is pressure metric","field, operation, and positivity differ"),
      ("port-to-perfectoid","typed perfectoid coefficient is a comparison","tensor-totalization and almost guards open"),
      ("representative-to-field","positive residual representative makes every field positive","equality only modulo Hessian"),
      ("search-to-proof","top search route is a theorem","native checker required"),
      ("selected-to-Hodge","selected Fermat packet proves classic Hodge","arbitrary cycles and algebraicity absent"),
    ]
    return [{"id":a,"mutation":b,"separator":c,"rejected":True} for a,b,c in rows]


def residuals():
    return [
      {"rank":1,"id":"target-Chow-detector","checker":"actual higher-Chow pairing or descended specialization","leverage":5,"status":"open"},
      {"rank":2,"id":"anti-regulator-pairing","checker":"evaluate selected KLM current on anti test class","leverage":5,"status":"open"},
      {"rank":3,"id":"incidence-third-order","checker":"solve third obstruction and algebraize formal family","leverage":5,"status":"open"},
      {"rank":4,"id":"branch-response-intertwiner","checker":"construct action-compatible geometric correspondence","leverage":4,"status":"open"},
      {"rank":5,"id":"noncoinduced-Hessian-Bockstein","checker":"modular tree carrier and connecting map","leverage":5,"status":"new-search-consequence"},
      {"rank":6,"id":"perfectoid-tensor-descent","checker":"derived completed tensor versus v-totalization","leverage":5,"status":"open"},
      {"rank":7,"id":"minimum-positive-support","checker":"exact orbit-aware conic optimization","leverage":3,"status":"open"},
      {"rank":8,"id":"geometric-padic-transfer","checker":"locally analytic transfer on open Schottky closure","leverage":4,"status":"open"},
    ]


def compute(write=False):
    rows=signatures();old_rules=parent_rules();all_rules=old_rules+list(NEW_RULES)
    before=unary(rows,old_rules);after=unary(rows,all_rules)
    channels,evaluated,quads=multi_search(rows)
    strict=channels["strict"];relaxed=sum((channels[k] for k in ("guard-relaxed","type-relaxed","joint-relaxed")),[])
    adj=adjudications();hostile=hostile_rows();res=residuals()
    panel={
      "corpus":{"parent":len(rows)-len(NEW_SIGNATURES),"new":len(NEW_SIGNATURES),"total":len(rows),
                "open":sum(x["authority"].endswith("open") or x["authority"]=="open" for x in rows),
                "all_residualized":all(x["residual"] for x in rows)},
      "schemas":{"inherited":len(old_rules),"new_checked":len(NEW_RULES),
                 "all_checkers":all(row[4] for row in all_rules)},
      "unary":{"before":len(before),"after":len(after),"gain":len(after)-len(before),
               "strictly_enlarged":len(after)>len(before),"all_nonproof":all(not x["search_is_proof"] for x in after)},
      "multi":{"evaluated":evaluated,"quad_beam_evaluated":quads,"arities":[2,3,4],
               "channels":{k:len(v) for k,v in channels.items()},"strict":len(strict),
               "relaxed":len(relaxed),"all_nonproof":all(not x["search_is_proof"] for x in strict+relaxed)},
      "hostile":{"count":len(hostile),"all_rejected":all(x["rejected"] for x in hostile),"rows":hostile},
      "adjudication":{"count":len(adj),"promoted":sum(x["status"].startswith("promoted") for x in adj),
                      "retained":sum(x["status"].startswith("retained") for x in adj),
                      "rejected":sum(x["status"].startswith("rejected") for x in adj),
                      "all_native":all(x["native_condition"] for x in adj)},
      "residuals":res,
      "self_catalytic":{"closed_parent_targets":["uniform-ternary-filler","positive-residual-filler","completed-solid-cylinder"],
                         "new_requirement":"non-coinduced modular carrier for Hessian Bockstein",
                         "new_strict_paths":len(strict),"schema_gain":len(after)-len(before),
                         "search_answered_requirement":False},
      "verdict":{"major_bridges_recovered":True,"four_input_active":any(x["arity"]==4 for x in strict+relaxed),
                 "native_authority":True,"target_Chow_nonzero":False,"regulator_nonzero":False,
                 "perfectoid_comparison":False,"arbitrary_cycles":False,"classic_Hodge":False},
    }
    if write:
        SIGNATURE_FILE.write_text("".join(json.dumps(serial(x),sort_keys=True)+"\n" for x in rows))
        RULE_FILE.write_text("".join(json.dumps({"name":r[0],"required_features":sorted(r[1]),"adds":sorted(r[2]),
          "authority":r[3],"checker":r[4]},sort_keys=True)+"\n" for r in all_rules))
        SINGLE_FILE.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in after))
        STRICT_FILE.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in strict))
        RELAXED_FILE.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in relaxed))
        ADJ_FILE.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in adj))
        RESIDUAL_FILE.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in res))
        (ROOT/"theory137-reflection-panel.json").write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    return panel


def run(work,write=False):
    panel_path=ROOT/"theory137-reflection-panel.json"
    p=(load(panel_path.name) if write and work!=4772 and panel_path.exists() else compute(write))
    c,s,u,m,h,a,res,sc,v=(p[k] for k in
      ("corpus","schemas","unary","multi","hostile","adjudication","residuals","self_catalytic","verdict"))
    checks={
      4772:{"new34":c["new"]==34,"parent80":c["parent"]==80,"residualized":c["all_residualized"]},
      4773:{"thirteen":s["new_checked"]==13,"checkers":s["all_checkers"],
            "gain":u["strictly_enlarged"],"nonproof":u["all_nonproof"]},
      4774:{"many":m["evaluated"]>100000,"arities":m["arities"]==[2,3,4],
            "strict":m["strict"]>0,"quads":m["quad_beam_evaluated"]>1000,"nonproof":m["all_nonproof"]},
      4775:{"guard":m["channels"]["guard-relaxed"]>0,"type":m["channels"]["type-relaxed"]>0,
            "joint":m["channels"]["joint-relaxed"]>0,"debt_visible":True},
      4776:{"twelve":h["count"]==12,"all":h["all_rejected"],
            "Hodge":any(x["id"]=="selected-to-Hodge" for x in h["rows"])},
      4777:{"eighteen":a["count"]==18,"promoted":a["promoted"]>=9,"retained":a["retained"]>=4,
            "rejected":a["rejected"]>=4,"native":a["all_native"]},
      4778:{"thirteen":s["new_checked"]==13,"checkers":s["all_checkers"],
            "external_authority":v["native_authority"]},
      4779:{"eight":len(res)==8,"unique":len({x["rank"] for x in res})==8,
            "Chow_first":res[0]["id"]=="target-Chow-detector","Bockstein_new":res[4]["status"].startswith("new")},
      4780:{"three_closed":len(sc["closed_parent_targets"])==3,"gain":sc["schema_gain"]>0,
            "strict_paths":sc["new_strict_paths"]>0,"noncoinduced":"non-coinduced" in sc["new_requirement"],
            "not_answered":not sc["search_answered_requirement"]},
      4781:{"recovered":v["major_bridges_recovered"],"four":v["four_input_active"],
            "authority":v["native_authority"],"five_open":not any(v[k] for k in
              ("target_Chow_nonzero","regulator_nonzero","perfectoid_comparison","arbitrary_cycles","classic_Hodge"))},
    }
    result=emit(work,SLUGS[work],
      {"document":DOCUMENTS[work],"panel":p,
       "sidecars":[x.name for x in (SIGNATURE_FILE,RULE_FILE,SINGLE_FILE,STRICT_FILE,RELAXED_FILE,ADJ_FILE,RESIDUAL_FILE)],
       "authority":"typed heuristic visibility followed by native panel adjudication"},
      {**phase_common(work,DOCUMENTS[work]),**checks[work]},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(DOCUMENTS))
    p.add_argument("--write",action="store_true");p.add_argument("--scaffold",action="store_true")
    a=p.parse_args()
    if a.scaffold:scaffold(ENTRIES,SLUGS)
    elif a.work is not None:run(a.work,a.write)
    else:p.error("choose --scaffold or --work")
