"""Bounded independent Theory351 reconstruction; never overwrites evidence.

The continuous mathematical arguments are retained in the review Markdown.
This producer checks selected newly needed incidences and complete simplex
maps. It does not replay the old campaign or the constructor's pair census.
"""
from argparse import ArgumentParser
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "apoly"))
import theory351_period as p
import theory351_geometry as g

POINTS = tuple(product(range(3), repeat=4))
INDEX = {v: i for i, v in enumerate(POINTS)}
AXES = {d: tuple(combinations(range(4), d)) for d in range(5)}


def cubical_boundary(degree, chain):
    result = defaultdict(Q)
    for address, coefficient in chain.items():
        origin, slot = divmod(address, len(AXES[degree]))
        v, axes = POINTS[origin], AXES[degree][slot]
        for i, axis in enumerate(axes):
            face = axes[:i] + axes[i + 1:]
            plus = tuple((x + (j == axis)) % 3 for j, x in enumerate(v))
            for point, sign in ((plus, (-1)**i), (v, -(-1)**i)):
                a = len(AXES[degree - 1]) * INDEX[point] + AXES[degree - 1].index(face)
                result[a] += coefficient * sign
    return {a: q for a, q in result.items() if q}


def pair(cochain, chain):
    return sum((Q(cochain.get(a, 0)) * q for a, q in chain.items()), Q(0))


def actual_periods(cochain):
    result = {("attachment", v): pair(cochain, cubical_boundary(4, {v: 1})) for v in range(81)}
    for j in range(4):
        axes = tuple(i for i in range(4) if i != j)
        result[("torus", axes)] = sum((cochain.get(4*INDEX[v]+AXES[3].index(axes), 0)
                                      for v in POINTS if v[j] == 0), Q(0))
    return result


def delta2(cochain):
    return {a: q for a in range(324) if (q := pair(cochain, cubical_boundary(3, {a: 1})))}


def nearest_phase(q):
    fraction = q - q.numerator // q.denominator
    return min(fraction, 1 - fraction)


def independent_primes31(count):
    """Deterministic Miller-Rabin bases2,7,61 on these32-bit integers."""
    primes=[]
    value=(1<<30)+1
    while len(primes)<count:
        d,power=value-1,0
        while not d%2: d//=2;power+=1
        prime=True
        for base in (2,7,61):
            residue=pow(base,d,value)
            if residue in (1,value-1): continue
            for _ in range(power-1):
                residue=residue*residue%value
                if residue==value-1: break
            else:
                prime=False;break
        if prime: primes.append(value)
        value+=2
    return primes


def complete_key(factors):
    """Only sufficient whole-map identities; never target-vertex equality."""
    result = []
    for factor in factors:
        values = tuple(tuple(Q(v) for v in vertex) for vertex in factor)
        if all(u == 0 for u, _, _ in values):
            result.append(("pole", 0))
        elif all(u == 1 for u, _, _ in values):
            result.append(("pole", 1))
        else:
            shift = values[0][2].numerator // values[0][2].denominator
            result.append(("whole-affine-map", tuple(u for u, _, _ in values),
                           tuple(e for _, e, _ in values), tuple(t-shift for _, _, t in values)))
    return len(factors[0])-1, tuple(result)


def collect(chain):
    result = defaultdict(int)
    for coefficient, factors in chain:
        result[complete_key(factors)] += coefficient
    return {key: c for key, c in result.items() if c}


def singular_boundary(chain):
    result = defaultdict(int)
    for coefficient, factors in chain:
        for omitted in range(len(factors[0])):
            face = tuple(f[:omitted] + f[omitted+1:] for f in factors)
            result[complete_key(face)] += coefficient * (-1)**omitted
    return {key: c for key, c in result.items() if c}


def domain_boundary(chain):
    result = defaultdict(int)
    for c, vs in chain:
        for omitted in range(len(vs)):
            result[vs[:omitted]+vs[omitted+1:]] += c*(-1)**omitted
    return {vs: c for vs, c in result.items() if c}


def independent_product_cycle():
    square = ((-1, ((Q(0), Q(0)), (Q(0), Q(1)), (Q(1), Q(1)))),
              (1, ((Q(0), Q(0)), (Q(1), Q(0)), (Q(1), Q(1)))))
    sphere = square + ((1, ((Q(0), Q(0)),)*3), (-1, ((Q(1), Q(0)),)*3))
    result = []
    for ca, a in sphere:
        for cb, b in sphere:
            for word in product((0, 1), repeat=4):
                if sum(word) != 2:
                    continue
                sign = (-1)**sum(word[i] > word[j] for i in range(4) for j in range(i+1, 4))
                i = j = 0
                vertices = [(a[0], b[0])]
                for step in word:
                    if step == 0: i += 1
                    else: j += 1
                    vertices.append((a[i], b[j]))
                first = tuple((v[0], Q(1), v[1]) for v, _ in vertices)
                second = tuple((v[0], Q(1), v[1]) for _, v in vertices)
                result.append((ca*cb*sign, (first, second)))
    return tuple(result)


def reject(callable_, packet):
    try:
        callable_(packet)
    except (ValueError, TypeError):
        return True
    raise AssertionError("hostile input unexpectedly accepted")


def period_review():
    # Rational region stress supplements, rather than replaces, the all-real
    # case proof. Keep counts as checks, not independent mathematical samples.
    shift_counts = set()
    branch_calls = 0
    for fluxes in product((Q(-1,2), Q(-1,4), Q(0), Q(1,4), Q(49,100)), repeat=4):
        for tail in product((-1, 1), repeat=3):
            signs = (1,) + tail
            branch = p.phase_branches(fluxes, signs)
            chosen = branch["chosen_signed_flux_representatives"]
            total = sum(chosen, Q(0))
            assert abs(total) == nearest_phase(sum((s*q for s, q in zip(signs, fluxes)), Q(0)))
            assert all((u-s*q).denominator == 1 for u, s, q in zip(chosen, signs, fluxes))
            assert all(abs(12*u-2*total) <= 9+abs(total) for u in chosen)
            shift_counts.add(branch["total_integer_shift"])
            branch_calls += 1
    assert shift_counts == {-2, -1, 0, 1, 2}

    examples = []
    vectors = ((Q(3,10), Q(3,10), Q(3,10), Q(1,100)),
               (Q(1,2), Q(0), Q(0), Q(0)),
               (Q(-1,2), Q(-1,2), Q(-1,2), Q(-1,2)))
    for fluxes, polarity, root in zip(vectors, (1, -1, 1), (37, 80, 0)):
        original = p.family_input(fluxes, polarity)
        # Independently create a harmless representative change; this verifies
        # the all-entered-cochain claim, not only the displayed axis-only input.
        primitive = {0: Q(2,7), 137: Q(-5,11), 485: Q(3,13)}
        perturbation = delta2(primitive)
        for a, q in perturbation.items(): original[a] = original.get(a, 0) + q
        original[19] = original.get(19, 0) + 5
        result = p.lift(original, root)
        comparison = result["class_comparison"]
        before, after = actual_periods(original), actual_periods(result["lifted_cochain"])
        assert len(before) == 85
        assert before == comparison["input_periods"] and after == comparison["output_periods"]
        assert all((after[label]-before[label]).denominator == 1 for label in before)
        J, h = comparison["integral_period_cochain"], comparison["coboundary_primitive"]
        assert all(type(q) is int for q in J.values())
        delta = delta2(h)
        assert all(result["lifted_cochain"].get(a, 0)-original.get(a, 0)-J.get(a, 0) == delta.get(a, 0)
                   for a in range(324))
        expected = Q(1,12)+min(nearest_phase(sum((s*q for s,q in zip(signs,fluxes)),Q(0)))
                              for signs in product((-1,1),repeat=4))/108
        assert max(map(abs,result["lifted_cochain"].values())) == expected == result["actual_norm"]
        for z, pairing in zip(result["actual_layer_cycles"], result["actual_layer_pairings"]):
            assert not cubical_boundary(3,z)
            assert sum(map(abs,z.values())) == 108
            assert pair(result["lifted_cochain"], z) == pairing
        assert result["retained_four_cells"] == 0 and not result["full_rank84_optimum_claimed"]
        examples.append({"fluxes": list(map(str,fluxes)), "polarity": polarity, "root": root,
                         "exact_distance": str(expected), "all85_periods_and324_primitive_equalities": True})

    adjacent = {a:q for a,q in cubical_boundary(4,{0:1,27:1}).items() if q}
    assert sum(map(abs,adjacent.values())) == 14
    packet = p.fixture()
    hostiles = []
    for key,value in (("receiver",p.old.COMPLETED),("root",True),("root",81),("schema","wrong")):
        bad=deepcopy(packet);bad[key]=value
        assert reject(p.receive_packet,bad)
        hostiles.append(key+":"+str(value))
    duplicate=deepcopy(packet);duplicate["cochain"].append(deepcopy(duplicate["cochain"][0]))
    assert reject(p.receive_packet,duplicate)
    hostiles.append("duplicate-address")
    for value in (True,0.1):
        bad=deepcopy(packet);bad["cochain"][0][1]=value
        assert reject(p.receive_packet,bad)
        hostiles.append("coefficient:"+str(value))
    native=p.receive_packet(json.loads(json.dumps(packet)))
    assert native["accepted"] and native["automatic_promotions"] == 0
    assert native["analysis"]["result"]["output_sort"] == p.OUTPUT_SORT
    # A fresh permuted cochain stress keeps entered coefficients under the
    # ingress limit while forcing the constructed contraction beyond it.
    primitive={(5*i)%486:Q((-1)**i,q) for i,q in enumerate(independent_primes31(486))}
    stressed=p.family_input(vectors[0])
    for a,q in delta2(primitive).items(): stressed[a]=stressed.get(a,0)+q
    ingress_bits=max(max(abs(q.numerator).bit_length(),q.denominator.bit_length()) for q in stressed.values())
    assert ingress_bits<=256
    stress_result=p.lift(stressed,root=37)
    stress_h=stress_result["class_comparison"]["coboundary_primitive"]
    derived_bits=max(q.denominator.bit_length() for q in stress_h.values())
    assert derived_bits>256
    assert delta2(stress_h)==stress_result["class_comparison"]["literal_coboundary"]
    stress_packet=p.fixture();stress_packet["cochain"]=p.prior.cochain_rows(stressed)
    stress_native=p.receive_packet(json.loads(json.dumps(stress_packet)))
    assert stress_native["accepted"] and json.loads(json.dumps(stress_native))==stress_native
    return {"branch_checks":branch_calls,"integer_shift_cases":sorted(shift_counts),
            "selected_actual_representatives":examples,"literal_adjacent_cut_l1":14,
            "hostile_inputs_rejected":hostiles,"native_json_roundtrip":True,
            "permuted_derived_arithmetic_stress":{"independent31_bit_prime_denominators":486,
                "entered_max_bits":ingress_bits,"constructed_primitive_denominator_max_bits":derived_bits,
                "independent324_cell_delta_verified":True,"native_json_roundtrip":True},
            "continuous_branch_and_Latin_lower_proof":"independently reconstructed in the accompanying review; bounded stress is not a proof"}


def geometry_review():
    selected = []
    for k,l,realization in ((2,3,{"axis":0}),(3,2,{"axis":1}),
                            (3,5,{"reduced":(4,3)}),(1,7,{"axis":0})):
        filler=g.four_filler(k,l,**realization)
        # Frozen predecessor is needed as the actual new boundary input, not
        # rerun as a trust ritual.
        frozen=(g.old.degree_correction(k*l,**realization)+
                tuple((-c,s) for c,s in g.cover_push(g.old.degree_correction(l,**realization),k))+
                tuple((-l*c,s) for c,s in g.old.degree_correction(k,**realization)))
        assert singular_boundary(filler) == collect(frozen)
        assert not singular_boundary(frozen)
        assert all(len(factors[0])==5 and len(factors[1])==5 for _,factors in filler)
        assert all(0<=u<=1 and exponent>0 for _,factors in filler for f in factors for u,exponent,_ in f)
        assert all(u in (0,1) for _,factors in filler for f in factors for u,_,_ in f)
        selected.append({"degrees":[k,l],"realization":realization,
                         "simplex_count":len(filler),"complete_map_boundary_matches_frozen_B_formula":True})

    k,l=2,3
    raw=(g._angular_cone(k*l)+g._scale(g._angular_cone(l),-1)+
         tuple(item for j in range(l) for item in g._scale(g._strip(g._angular_cone(k),j,l),-1)))
    raw_boundary=domain_boundary(raw)
    assert raw_boundary
    domain=g.angular_composition_filler_domain(k,l)
    mapped_domain=g._mapped(domain,k*l,lambda _:Q(1),axis=0)
    mapped_raw=g._mapped(raw,k*l,lambda _:Q(1),axis=0)
    assert singular_boundary(mapped_domain)==collect(mapped_raw)
    # Coning the raw residual from a nonpole changes the full-map boundary:
    # no zero-map pole cancellation can be assumed after adding that apex.
    naive=tuple((c,((Q(1,2),Q(0)),)+vs) for c,vs in raw)
    naive_mapped=g._mapped(naive,k*l,lambda _:Q(1),axis=0)
    assert singular_boundary(naive_mapped)!=collect(mapped_raw)

    triple=g.triple_residual(2,3,2,reduced=(4,3))
    assert not singular_boundary(triple) and collect(triple)
    assert all(u in (0,1) for _,factors in triple for f in factors for u,_,_ in f)
    # Full affine factor relation gives an actual common P1 parameter map
    # throughout each simplex, including its interior.
    assert all(all(u1+u2==1 and e1*3==e2*4 and t1*3==-t2*4
                   for (u1,e1,t1),(u2,e2,t2) in zip(factors[0],factors[1]))
               for _,factors in triple)
    omega=g.fundamental_quadric_cycle()
    own=independent_product_cycle()
    assert len(omega)==96 and collect(omega)==collect(own) and not singular_boundary(omega)
    alternate=g.four_filler(2,3,axis=0)+tuple((-3*c,s) for c,s in omega)
    assert singular_boundary(alternate)==singular_boundary(g.four_filler(2,3,axis=0))
    assert collect(omega)

    original=g.four_filler(2,3,axis=0)
    flipped=((-original[0][0],original[0][1]),)+original[1:]
    assert singular_boundary(flipped)!=singular_boundary(original)
    capless=tuple(row for row in original if len({v[0] for v in row[1][0]})>1)
    assert singular_boundary(capless)!=singular_boundary(original)
    K=g.old.canonical_cycle(axis=0)
    c,factors=K[1]
    changed=deepcopy(factors)
    changed=list(changed);changed[0]=list(changed[0]);u,e,t=changed[0][1];changed[0][1]=(u,e,t+2)
    changed=tuple(tuple(f) for f in changed)
    assert complete_key(factors)!=complete_key(changed)

    hostiles=[]
    for key,value in (("cover_degrees",[True,2]),("cover_degrees",[0,2]),
                      ("cover_degrees",[9,2]),("receiver","retained Work2 C4"),
                      ("coefficient","F4"),("chain_convention","normalized chains"),
                      ("normalization_powers",[2,4]),("automatic_promotions",True)):
        packet=g.fixture();packet[key]=value
        assert reject(g.receive_packet,packet)
        hostiles.append(key+":"+str(value))
    native=g.receive_packet(g.fixture(g.MODES[2],realization="conic-normalization",
                                      normalization_powers=[4,3],postcomposition_powers=[3,2]))
    construction=native["analysis"]["result"]["construction"]
    assert construction["strict_double_postcomposition_verified"] and not construction["canonical_cycle_replacement"]
    return {"selected_pair_reconstructions":selected,
            "raw_angular_domain_boundary_nonzero":True,"naive_nonpole_cone_rejected":True,
            "corrected_parameter_cone_boundary_verified":True,
            "selected_triple":{"degrees":[2,3,2],"realization":{"reduced":[4,3]},
                               "nonzero_map_classes":len(collect(triple)),"closed":True,
                               "map_key_completeness_guard":"all u-vertex values0/1; mixed pole faces determine u, then exponents and integer phase-shift class",
                               "actual_shared_P1_factorization":True,"emitted_five_filler":False},
            "ambient_fundamental_cycle":{"simplex_count":96,"independent_shuffle_reconstruction":True,
                "closed":True,"normalized_product_area_period":"1 by independent integral of 2R/(1+R^2)^2 on R>=0, then oriented shuffle/Fubini"},
            "ambient_filler_choice":"Z-torsor modulo5-boundaries, not literal uniqueness",
            "first_ruling_extension_degrees":{"same_restriction":"p_k","f_k1": "k","f_kk":"k^2"},
            "cap_sign_and_vertex_only_hostiles_detected":True,"packet_hostiles_rejected":hostiles,
            "actual_postcomposition_json_roundtrip":True}


def envelope_review():
    audit=json.loads((ROOT/"theory351-geometry-envelope-audit.json").read_text())
    assert audit["mathematical_domain_narrowed"] is False
    assert audit["derived_results_are_raw_input_packets"] is False
    for pin in audit["pins"]:
        assert sha256((ROOT/pin["path"]).read_bytes()).hexdigest()==pin["sha256"]
    cases=audit["cases"] if "cases" in audit else audit["case_receipts"]
    assert len(cases)==12 and all(c["actual_native_status"]=="constructed" for c in cases)
    return {"audit_pins_verified":True,"maximal_prospective_cases":12,
            "max_derived_serialized_bytes":max(c["derived_result_serialized_bytes"] for c in cases),
            "separate_raw_reingress_limit_retained":True,
            "native_input_domain_not_narrowed":True,"final_activation_audit_pending":True,
            "constructor_maximum_census_not_replayed":True}


def publication_scope_review():
    specification=json.loads((ROOT/"theory351-publication-spec.json").read_text())
    assert specification["automatic_promotions"]==0 and specification["coherences"]==[]
    main=specification["main_review"]
    assert main["path"]=="theory351-main-integration.md"
    assert sha256((ROOT/main["path"]).read_bytes()).hexdigest()==main["sha256"]
    assert "all85primitiveperiods" not in " ".join(specification["guards"])
    schemas=specification["schemas"]
    assert [(s["inputs"],s["output"]) for s in schemas]==[
        ([p.INPUT_SORT],p.OUTPUT_SORT),([g.INPUT_SORT],g.OUTPUT_SORT)]
    source=json.loads((ROOT/"theory351-source-packet.json").read_text())
    assert source["automatic_promotions"]==0 and source["full_papers_absorbed"] is False
    assert source["mirrors_read_only"] is True and source["mirror_mutations"]==0
    assert all(s["composable"] is False and s["automatic_promotions"]==0 for s in source["sources"])
    return {"root_main_digest_verified":True,"schemas_match_actual_native_input_output_sorts":True,
            "no_generated_higher_coherence_cells":True,"all85_entered_periods_have_primitive_rank84":True,
            "source_packet_advisory_and_bounded":True,
            "nonclaims_preserved":["no explicit5filler","no universalrank84 optimum","no Work2C4 cast",
                "no whole-carrier extension from ruling alone","no automatic raw reingress","no native Gamma/RDIC promotion"]}


def run():
    paths=("apoly/theory351_period.py","theory351-period.md","theory351-period-evidence.json",
           "apoly/theory351_geometry.py","theory351-geometry.md","theory351-geometry-evidence.json",
           "tests/test_theory351_period.py","tests/test_theory351_geometry.py",
           "theory351-geometry-envelope-audit.json","theory351-geometry-literal-first-failure.json",
           "theory351-scope.md","theory351-baseline.json","theory351-main-integration.md",
           "theory351-publication-spec.json","theory351-source-packet.json",
           "theory351-independent-review.md","apoly/theory351_interfaces.py",
           "campaign-code/theory351/independent-review.py")
    return {"schema":"Theory351IndependentReview-v1","baseline_commit":"7e8b24b60cf16e7ae44a801cecb7752e6b986376",
            "automatic_promotions":0,"authority":"independent mathematical reconstruction and exact bounded checks; advisory root promotion only",
            "status":"PASS within the written receiver scopes; service activation is a separate later review",
            "period":period_review(),"geometry":geometry_review(),"derived_output_transport":envelope_review(),
            "publication_scope":publication_scope_review(),
            "pins":[{"path":path,"sha256":sha256((ROOT/path).read_bytes()).hexdigest()} for path in paths]}


if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--output",required=True)
    args=parser.parse_args()
    destination=Path(args.output)
    if destination.exists(): raise SystemExit("refuse to overwrite frozen review")
    result=run()
    destination.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print("PASS independent branch,85period/324primitive, literal4filler, triple/P1 and ambient-H4 reconstruction")
