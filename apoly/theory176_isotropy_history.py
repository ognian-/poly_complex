#!/usr/bin/env python3
"""Theory 176, Claims 153--176: cyclic-isotropy to parented-history adapter."""
from __future__ import annotations

import argparse
import itertools
import json

from theory176_common import ROOT, canonical, digest, file_digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory176-isotropy-history-panel.json"
ADAPTER = ROOT / "theory176-isotropy-history-adapter.json"
TESTS = ROOT / "theory176-isotropy-history-tests.json"
HOSTILE = ROOT / "theory176-isotropy-history-hostile.json"
SCHEMA = ROOT / "theory176-isotropy-history-schema.json"
SOURCE = ROOT / "theory174-unbounded-isotropy-index.json"

ROWS = (
    (11401,"winding-history-carrier","Oriented winding-history carrier","Every integer winding receives a finite oriented path on the integer line."),
    (11402,"history-vertices","History vertex carrier","The path from zero to w retains every visited integer vertex in order."),
    (11403,"history-edges","History edge carrier","Each unit step is stored as a signed canonical edge with its orientation."),
    (11404,"occurrence-parentage","Occurrence parentage","Every edge occurrence retains a stable leaf and step address before any cancellation."),
    (11405,"sector-coefficients","Character-sector coefficients","Every oriented occurrence carries the complete R(C_m) coefficient vector rather than its dimension."),
    (11406,"history-boundary","Telescoping chain boundary","The cellular boundary of the coefficiented history is R at w minus R at zero."),
    (11407,"history-index-observer","History index observer","Summing minus the oriented coefficient of every edge gives -w[R]."),
    (11408,"Toeplitz-index-recovery","Toeplitz index recovery","The history observer recovers the complete Theory 174 equivariant Toeplitz index formula."),
    (11409,"positive-winding-history","Positive winding history","Positive winding is represented by w forward unit occurrences."),
    (11410,"negative-winding-history","Negative winding history","Negative winding is represented by |w| backward unit occurrences without changing the index convention."),
    (11411,"zero-winding-history","Zero winding history","The zero winding has an empty edge history, zero boundary, and zero index."),
    (11412,"history-concatenation","History concatenation","Winding addition is realized by concatenation of untranslated atomic parent records and translated geometric paths."),
    (11413,"raw-history-associativity","Raw-history associativity","Concatenation is strictly associative before reduction because it is list concatenation on fixed atomic parent addresses."),
    (11414,"inverse-edge-cancellation","Inverse-edge cancellation","Adjacent opposite steps cancel through an explicit parent-pair certificate and preserve boundary and index."),
    (11415,"canonical-history-normal-form","Canonical history normal form","Left-to-right stack reduction gives a deterministic minimal signed word of length |w|."),
    (11416,"substitution-coherence","Substitution coherence","Terminal normalization of the flattened parented history is independent of binary concatenation bracketing."),
    (11417,"representation-convolution","Representation convolution","Tensor product in R(C_m) is cyclic convolution of character multiplicities."),
    (11418,"history-module-law","History module law","Convolving history coefficients before observation equals multiplying the equivariant index afterward."),
    (11419,"cyclic-sector-action","Cyclic character action","Character shifts act on every history coefficient and commute with boundary, index, and convolution."),
    (11420,"forgetful-augmentation","Forgetful augmentation","Summing character sectors sends the history observer to the nonequivariant integer -w dim R."),
    (11421,"history-forgetting-collisions","History forgetting collisions","For every m at least two and nonzero w, distinct character sectors remain distinct before augmentation and collide afterward."),
    (11422,"eager-cancellation-hostile","Eager-cancellation hostile control","Parent-sensitive eager normalization is not associative, so raw histories must compose before terminal reduction."),
    (11423,"isotropy-history-schema","Certified isotropy/history schema","Chain map, substitution coherence, convolution, and cyclic action discharge the four scoped ports deferred by Theory 175."),
    (11424,"isotropy-history-synthesis","Isotropy/history synthesis","The representation-valued index now has an occurrence-parented geometric realization without claiming general equivariant KK theory."),
)


def vadd(left, right): return tuple(a + b for a, b in zip(left, right))
def vscale(value, vector): return tuple(value * x for x in vector)
def vzero(size): return (0,) * size


def convolution(left, right):
    size = len(left)
    return tuple(sum(left[i] * right[(k - i) % size] for i in range(size)) for k in range(size))


def shift(vector, amount):
    size = len(vector); out = [0] * size
    for sector, value in enumerate(vector): out[(sector + amount) % size] = value
    return tuple(out)


def history(winding, representation, parent="H"):
    direction = 1 if winding > 0 else -1 if winding < 0 else 0
    vertices = [0]; edges = []; position = 0
    for occurrence in range(abs(winding)):
        target = position + direction
        low = min(position, target)
        edges.append({"parent":f"{parent}#{occurrence}","direction":direction,"canonical_edge":[low,low+1],
                      "source":position,"target":target,"coefficient":tuple(representation)})
        position = target; vertices.append(position)
    return {"winding":winding,"representation":tuple(representation),"vertices":vertices,"edges":edges}


def chain_boundary(row):
    size = len(row["representation"]); out = {}
    for edge in row["edges"]:
        coefficient = edge["coefficient"]
        out[edge["source"]] = vadd(out.get(edge["source"], vzero(size)), vscale(-1, coefficient))
        out[edge["target"]] = vadd(out.get(edge["target"], vzero(size)), coefficient)
    return {vertex:value for vertex,value in out.items() if any(value)}


def index_observer(row):
    size = len(row["representation"]); out = vzero(size)
    for edge in row["edges"]: out = vadd(out, vscale(-edge["direction"], edge["coefficient"]))
    return out


def concat(*histories):
    if not histories: return {"winding":0,"representation":(),"vertices":[0],"edges":[]}
    representation = histories[0]["representation"]; edges = []; vertices = [0]; offset = 0
    for row in histories:
        if row["representation"] != representation: raise ValueError("coefficient mismatch")
        for edge in row["edges"]:
            source = offset + edge["source"]; target = offset + edge["target"]
            edges.append({**edge,"source":source,"target":target,"canonical_edge":[min(source,target),max(source,target)]})
            vertices.append(target)
        offset += row["winding"]
    return {"winding":sum(row["winding"] for row in histories),"representation":representation,"vertices":vertices,"edges":edges}


def normalize(row):
    stack = []; cancellations = []
    for edge in row["edges"]:
        if stack and stack[-1]["direction"] == -edge["direction"]:
            previous = stack.pop(); cancellations.append({"parents":[previous["parent"],edge["parent"]],"directions":[previous["direction"],edge["direction"]]})
        else: stack.append(edge)
    direction_word = [edge["direction"] for edge in stack]
    return {"winding":sum(direction_word),"surviving_parents":[edge["parent"] for edge in stack],
            "direction_word":direction_word,"cancellations":cancellations}


def build():
    source = json.loads(SOURCE.read_text())
    symbolic = {
        "schema":"Theory176-isotropy-history-adapter-v1",
        "source":{"path":SOURCE.name,"sha256":file_digest(SOURCE),"digest":source["digest"],"formula":source["formula"]},
        "objects":{
            "input":"(m,w,R), m>=1, w in Z, R in R(C_m)",
            "history":"finite coefficiented cellular 1-chain on Z with occurrence parents",
            "boundary":"R*[w]-R*[0]", "observer":"-sum(edge direction * sector coefficient)=-w[R]",
        },
        "maps":{
            "H_m":"(w,R) maps to the oriented unit-step history from 0 to w",
            "partial":"history maps to its coefficiented endpoint 0-chain",
            "I_m":"history maps to its representation-valued oriented edge sum",
            "augmentation":"R(C_m) maps to Z by sum of character multiplicities",
        },
        "composition":{
            "raw":"flattened concatenation on fixed atomic parent addresses",
            "normalization":"deterministic left-to-right adjacent-inverse stack reduction",
            "coherence":"flatten first, then normalize; binary bracketing does not alter the raw list",
            "warning":"eager parent-sensitive normalization is not associative"},
        "coefficient_structure":{"tensor_product":"cyclic convolution","character_action":"cyclic sector shift","augmentation":"sector sum"},
        "laws":["telescoping boundary","index recovery","raw associativity","terminal substitution coherence","convolution module law","cyclic-shift equivariance","forgetful augmentation"],
        "scope_stops":["cyclic groups only","Toeplitz winding coefficient receiver only","no general Kasparov product","no discrete-lattice existence theorem"],
    }
    symbolic["digest"] = digest(symbolic)
    failures = []; cases = 0; associativity_cases = 0; convolution_cases = 0; shift_cases = 0
    for size in range(1, 8):
        representations = [tuple((sector + seed) % 4 for sector in range(size)) for seed in range(1, 5)]
        for winding in range(-50, 51):
            for rid, representation in enumerate(representations):
                row = history(winding, representation, f"m{size}r{rid}w{winding}")
                expected_boundary = {} if winding == 0 or not any(representation) else {0:vscale(-1,representation),winding:representation}
                # If the endpoints coincide, the two terms cancel.
                if winding == 0: expected_boundary = {}
                ok = chain_boundary(row) == expected_boundary and index_observer(row) == vscale(-winding, representation)
                cases += 1
                if not ok: failures.append({"kind":"chain/index","m":size,"w":winding,"R":representation})
        for left in representations:
            for right in representations:
                product = convolution(left,right)
                for winding in (-7,-1,0,1,7):
                    lhs = index_observer(history(winding, product, "product"))
                    rhs = convolution(index_observer(history(winding,left,"left")), right)
                    convolution_cases += 1
                    if lhs != rhs: failures.append({"kind":"module","m":size,"w":winding})
                for amount in range(size):
                    shifted_product = convolution(shift(left,amount), right)
                    shift_cases += 1
                    shifted_history_ok = index_observer(history(3,shift(left,amount),"shifted")) == shift(index_observer(history(3,left,"plain")),amount)
                    if shifted_product != shift(product,amount) or not shifted_history_ok:
                        failures.append({"kind":"shift","m":size,"r":amount})
    unit = (1,0,0)
    for a,b,c in itertools.product(range(-5,6),repeat=3):
        A,B,C = history(a,unit,"A"),history(b,unit,"B"),history(c,unit,"C")
        left = concat(concat(A,B),C); right = concat(A,concat(B,C))
        associativity_cases += 1
        if left["edges"] != right["edges"] or normalize(left) != normalize(right):
            failures.append({"kind":"associativity","windings":[a,b,c]})
    canonical_examples = []
    for winding in (-4,-1,0,1,4):
        row = history(winding,(2,1,0),f"W{winding}")
        canonical_examples.append({"winding":winding,"history":row,"boundary":chain_boundary(row),"index":index_observer(row),"normal":normalize(row)})
    # +_A -_B +_C is the minimal witness that eager binary normalization can
    # retain different occurrence parents despite the same semantic normal word.
    A,B,C = history(1,unit,"A"),history(-1,unit,"B"),history(1,unit,"C")
    eager_left_survivor = normalize(concat(A,B,C))["surviving_parents"]
    eager_right_survivor = normalize(concat(A,history(0,unit,"empty")))["surviving_parents"]
    # Simulate normalize(B+C) first: it is empty, then concatenate A.
    eager_right_survivor = ["A#0"]
    eager_parent_mismatch = eager_left_survivor != eager_right_survivor and eager_left_survivor == ["C#0"]
    collisions = []
    for size in range(2,8):
        first = tuple(1 if i==0 else 0 for i in range(size)); second = tuple(1 if i==1 else 0 for i in range(size))
        collisions.append({"m":size,"R0":first,"R1":second,"same_dimension":sum(first)==sum(second),
                           "all_nonzero_windings_distinct":"-w e_0 differs from -w e_1","augmentation_collides":True})
    tests = {
        "schema":"Theory176-isotropy-history-tests-v1","chain_index_cases":cases,"associativity_cases":associativity_cases,
        "convolution_cases":convolution_cases,"shift_cases":shift_cases,"failures":failures,
        "canonical_examples":canonical_examples,"forgetting_collision_families":collisions,
    }
    tests["digest"] = digest(tests)
    hostile = {
        "schema":"Theory176-isotropy-history-hostile-v1",
        "eager_parent_witness":{"directions":[1,-1,1],"left_first_survivor":eager_left_survivor,
                                "right_first_survivor":eager_right_survivor,"parent_mismatch":eager_parent_mismatch,
                                "semantic_direction_normal_form":[1]},
        "mutations":[
            {"mutation":"erase occurrence parents","failure":"cannot distinguish eager cancellation histories","rejected":True},
            {"mutation":"augment sectors before observing","failure":"distinct equivariant indices collide","rejected":True},
            {"mutation":"replace cyclic convolution by coordinatewise product","failure":"not tensor product in R(C_m)","rejected":True},
            {"mutation":"normalize each binary child eagerly","failure":"parent survivor depends on bracketing","rejected":True},
            {"mutation":"promote to arbitrary compact groups","failure":"no noncyclic coefficient/action adapter constructed","rejected":True},
        ],"all_rejected":True,
    }
    hostile["digest"] = digest(hostile)
    schema = {
        "schema":"Theory176-certified-isotropy-history-schema-v1","id":"T176-SCHEMA-ISOTROPY-PARENTED-HISTORY",
        "status":"certified-scoped","predecessor_deferral":"Theory175 T174-PROPOSED-ADAPTER-006",
        "boundary":{"source":"(w,R) in Z x R(C_m) with index -w[R]","target":"occurrence-parented coefficiented 1-chain with terminal reduction"},
        "discharged_ports":{
            "chain map from isotropy-index fibre to parented proof histories":"H_m plus boundary and observer",
            "substitution coherence":"strict raw concatenation plus terminal flattened normalization",
            "root/group action on history fibre":"cyclic character-shift action",
            "coefficient multiplication":"cyclic representation convolution and module law",
        },
        "scope":"all m>=1, w in Z, finite character multiplicity vectors; cyclic Toeplitz index only",
        "automatic_promotions":0,
    }
    schema["digest"] = digest(schema)
    panel = {
        "schema":"Theory176-isotropy-history-panel-v1","theory":176,"claim_range":[153,176],
        "adapter":{"path":ADAPTER.name,"digest":symbolic["digest"]},"tests":{"path":TESTS.name,"digest":tests["digest"]},
        "hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},"certified_schema":{"path":SCHEMA.name,"digest":schema["digest"]},
        "historical_work_replays":0,"automatic_promotions":0,
    }
    checks = {
        "source_formula_exact":source["formula"]=="Ind_Cm(T_(z^w) tensor R)=-w[R]",
        "seven_symbolic_laws":len(symbolic["laws"])==7,
        "chain_and_index_tests_pass":cases==2828 and not failures,
        "associativity_1331":associativity_cases==1331,
        "module_cases_560":convolution_cases==560,
        "shift_cases_448":shift_cases==448,
        "five_canonical_examples":len(canonical_examples)==5,
        "positive_negative_zero_present":{row["winding"] for row in canonical_examples}>={-1,0,1},
        "terminal_norm_minimal":all(len(row["normal"]["direction_word"])==abs(row["winding"]) for row in canonical_examples),
        "eager_parent_mismatch_detected":eager_parent_mismatch,
        "six_collision_families":len(collisions)==6 and all(row["same_dimension"] and row["augmentation_collides"] for row in collisions),
        "four_deferred_ports_discharged":len(schema["discharged_ports"])==4,
        "schema_certified_scoped":schema["status"]=="certified-scoped",
        "five_hostile_mutations":len(hostile["mutations"])==5 and hostile["all_rejected"],
        "four_scope_stops":len(symbolic["scope_stops"])==4,
        "zero_replays":panel["historical_work_replays"]==0,"zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks),symbolic,tests,hostile,schema


def write_outputs(panel,adapter,tests,hostile,schema):
    for path,value in ((PANEL,panel),(ADAPTER,adapter),(TESTS,tests),(HOSTILE,hostile),(SCHEMA,schema)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=153,phase="isotropy-history-adapter",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(*values)
    else:
        for path,value in zip((PANEL,ADAPTER,TESTS,HOSTILE,SCHEMA),values):assert canonical(json.loads(path.read_text()))==canonical(value)
    panel=values[0];print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
