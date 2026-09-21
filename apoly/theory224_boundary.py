#!/usr/bin/env python3
"""Exact relative boundary-state geometry for the Fuss--Markov correction.

Theory223 found the correction images in degrees three and four.  This module
reconstructs them from the partition carrier, compares several exact rational
parameters, and asks the functorial question which the rank profile alone did
not answer: do rotation, cup, and cap preserve the degree-indexed correction
spaces?  When they do not, the nonzero quotient image is retained as a typed
transition residual.  The resulting object is therefore a relative/quiver
packet, not a prematurely asserted planar functor.
"""
from __future__ import annotations

import argparse
import json
import subprocess

from theory221_fuss_partition import even_noncrossing_partitions
from theory221_gram import gram_exponents
from theory221_planar import cap, cup, rotate
from theory223_common import ROOT, finalize_panel, load, seal, write_json


PARAMETERS = ((5, 2), (4, 1), (6, 1))


def carrier_payload(n: int) -> dict:
    """Serialize all data needed by the independent Sage reconstruction."""
    basis = even_noncrossing_partitions(n)
    return {
        "n": n,
        "basis": basis,
        "gram_exponents": gram_exponents(n),
        "rotation": [basis.index(rotate(partition, 1)) for partition in basis],
    }


def transition_payload(n: int) -> dict:
    """Address U_{n,s}: V_n -> V_{n+1} and N_{n,s}: V_{n+1} -> V_n."""
    source = even_noncrossing_partitions(n)
    target = even_noncrossing_partitions(n + 1)
    source_index = {partition: index for index, partition in enumerate(source)}
    target_index = {partition: index for index, partition in enumerate(target)}
    rows = []
    for slot in range(2 * n + 1):
        rows.append({
            "slot": slot,
            "endpoint": slot in (0, 2 * n),
            "parity": slot % 2,
            "boundary_colours": {"shade_0": slot % 2, "shade_1": (slot + 1) % 2},
            "cup": [(target_index[cup(partition, slot)], column)
                    for column, partition in enumerate(source)],
            "cap": [(source_index[lowered], column, loops)
                    for column, partition in enumerate(target)
                    for lowered, loops in [cap(partition, slot)]],
        })
    return {"n": n, "source": source, "target": target, "slots": rows}


def _sage_analysis() -> dict:
    carriers = [carrier_payload(n) for n in range(6)]
    transitions = [transition_payload(n) for n in range(5)]
    source = f'''import json
from sage.all import QQ, matrix

carriers={carriers!r}
transitions={transitions!r}
parameters={PARAMETERS!r}

def qstr(value):
    value=QQ(value)
    return str(value.numerator()) if value.denominator()==1 else str(value.numerator())+'/'+str(value.denominator())

def canonical_rows(M):
    # Sage's row-space basis is canonical reduced echelon data for the subspace.
    if M.ncols()==0 or M.nrows()==0 or M.rank()==0:
        return matrix(QQ,0,M.nrows())
    return M.transpose().row_space().basis_matrix()

def columns(rows):
    return rows.transpose()

def augment_basis(matrices, ambient):
    matrices=[M for M in matrices if M.ncols()]
    if not matrices:
        return matrix(QQ,ambient,0)
    M=matrices[0]
    for N in matrices[1:]: M=M.augment(N)
    return columns(canonical_rows(M))

def subspace_signature(B):
    rows=canonical_rows(B)
    return {{"dimension":int(rows.nrows()),
             "pivot_columns":[int(v) for v in rows.pivots()],
             "rref_rows":[[qstr(v) for v in row] for row in rows.rows()]}}

def intersection_dimension(A,B):
    return int(A.rank()+B.rank()-A.augment(B).rank())

def quotient_residual(target_basis,image):
    return int(target_basis.augment(image).rank()-target_basis.rank())

def quotient_residual_packet(target_basis,image):
    # Choose deterministic ambient representatives for a basis of
    # (im(image)+B)/B by scanning the canonical image basis.
    span=target_basis; representatives=[]
    for row in canonical_rows(image).rows():
        vector=matrix(QQ,len(row),1,list(row))
        if span.augment(vector).rank()>span.rank():
            representatives.append([qstr(v) for v in row])
            span=span.augment(vector)
    return {{"rank":len(representatives),"ambient_representatives":representatives}}

def make_carrier(packet, parameter):
    dim=len(packet["basis"])
    G=matrix(QQ,[[parameter**e for e in row] for row in packet["gram_exponents"]])
    R=matrix(QQ,dim,dim,sparse=True)
    for column,row in enumerate(packet["rotation"]): R[row,column]=1
    return G,R

def make_transition(packet, parameter):
    ns=len(packet["source"]); nt=len(packet["target"]); rows=[]
    for item in packet["slots"]:
        U=matrix(QQ,nt,ns,sparse=True); N=matrix(QQ,ns,nt,sparse=True)
        for row,column in item["cup"]: U[row,column]=1
        for row,column,loops in item["cap"]: N[row,column]=parameter**loops
        rows.append((item,U,N))
    return rows

def parameter_analysis(num,den):
    x=QQ(num)/QQ(den)
    gram=[]; rotation=[]
    for packet in carriers:
        G,R=make_carrier(packet,x); gram.append(G); rotation.append(R)
    assert all(G.rank()==G.nrows() for G in gram[:6])
    ops=[make_transition(packet,x) for packet in transitions]

    correction=[]; boundary=[]
    for n in range(5):
        slot_rows=[]; slot_images=[]; differences=[]
        for item,U,N in ops[n]:
            A=gram[n].inverse()*U.transpose()*gram[n+1]
            D=A-N
            image=columns(canonical_rows(D))
            support=[c for c in range(D.ncols()) if any(D[r,c] for r in range(D.nrows()))]
            slot_rows.append({{
                "slot":int(item["slot"]), "endpoint":bool(item["endpoint"]),
                "parity":int(item["parity"]), "boundary_colours":item["boundary_colours"],
                "rank":int(D.rank()), "support_size":len(support),
                "support_indices":support,
                "image":subspace_signature(image),
                "gram_adjoint_identity":bool(gram[n]*A==U.transpose()*gram[n+1]),
                "correction_identity":bool(A==N+D),
            }})
            slot_images.append(image); differences.append(D)
        B=augment_basis(slot_images,gram[n].nrows())
        pairwise=[[intersection_dimension(a,b) for b in slot_images] for a in slot_images]
        cumulative=[]; cumulative_space=matrix(QQ,gram[n].nrows(),0)
        for image in slot_images:
            cumulative_space=augment_basis([cumulative_space,image],gram[n].nrows())
            cumulative.append(int(cumulative_space.rank()))
        parity_spaces={{str(parity):augment_basis(
            [slot_images[i] for i,item in enumerate(transitions[n]["slots"])
             if item["parity"]==parity],gram[n].nrows()) for parity in (0,1)}}
        rot_image=rotation[n]*B
        rotation_slot_transport=[]; rotation_orbit_closure=[]
        period=2*n if n else 1
        for i,image in enumerate(slot_images):
            moved=rotation[n]*image
            rotation_slot_transport.append({{
                "slot":i,
                "matching_slot_images":[j for j,other in enumerate(slot_images)
                    if moved.column_space()==other.column_space()],
                "residual_to_joint_space":quotient_residual(B,moved),
            }})
            orbit=[(rotation[n]**power)*image for power in range(period)]
            rotation_orbit_closure.append({{
                "slot":i,
                "closure_rank":int(augment_basis(orbit,gram[n].nrows()).rank()),
            }})
        boundary.append(B)
        correction.append({{
            "degree":n, "ambient_dimension":gram[n].nrows(), "slots":slot_rows,
            "joint_image":subspace_signature(B),
            "pairwise_intersection_dimensions":pairwise,
            "cumulative_image_ranks":cumulative,
            "parity_subspaces":{{key:subspace_signature(value)
                                  for key,value in parity_spaces.items()}},
            "parity_intersection_dimension":intersection_dimension(
                parity_spaces["0"],parity_spaces["1"]),
            "rotation_image_rank":int(rot_image.rank()),
            "rotation_quotient_residual":quotient_residual(B,rot_image),
            "rotation_invariant":quotient_residual(B,rot_image)==0,
            "rotation_slot_transport":rotation_slot_transport,
            "slot_rotation_orbit_closure":rotation_orbit_closure,
            "endpoint_images_equal":bool(slot_images[0].column_space()==slot_images[-1].column_space()),
            "shaded_direct_sum_dimension":2*int(B.rank()),
        }})

    # Transition defects for B_n under every addressed cup and cap.
    transition_rows=[]
    for n in range(4):
        for item,U,N in ops[n]:
            cup_image=U*boundary[n]
            cap_image=N*boundary[n+1]
            cup_residual=quotient_residual_packet(boundary[n+1],cup_image)
            cap_residual=quotient_residual_packet(boundary[n],cap_image)
            transition_rows.append({{
                "degree":n, "slot":int(item["slot"]),
                "endpoint":bool(item["endpoint"]), "parity":int(item["parity"]),
                "boundary_colours":item["boundary_colours"],
                "cup_image_rank":int(cup_image.rank()),
                "cup_quotient_residual":cup_residual["rank"],
                "cup_residual_packet":cup_residual,
                "cup_descends_on_quotient":cup_residual["rank"]==0,
                "cap_image_rank":int(cap_image.rank()),
                "cap_quotient_residual":cap_residual["rank"],
                "cap_residual_packet":cap_residual,
                "cap_descends_on_quotient":cap_residual["rank"]==0,
                "cap_cup_scalar_identity":bool(N*U==x*matrix.identity(QQ,U.ncols())),
            }})

    # Minimal closure under all rotations and all addressed cup/cap arrows in
    # the degree-three/four subquiver.  A growth step is itself an obstruction
    # to treating B as a subrepresentation.
    S3=boundary[3]; S4=boundary[4]; rounds=[]
    while True:
        old=(int(S3.rank()),int(S4.rank()))
        candidates3=[S3,rotation[3]*S3]
        candidates4=[S4,rotation[4]*S4]
        for item,U,N in ops[3]:
            candidates3.append(N*S4); candidates4.append(U*S3)
        S3n=augment_basis(candidates3,gram[3].nrows())
        S4n=augment_basis(candidates4,gram[4].nrows())
        new=(int(S3n.rank()),int(S4n.rank()))
        rounds.append({{"before":list(old),"after":list(new)}})
        S3,S4=S3n,S4n
        if new==old: break
        assert len(rounds)<10

    # The same closure on the complete bounded quiver V_0 <-> ... <-> V_4.
    global_spaces=list(boundary); global_rounds=[]
    while True:
        old=[int(space.rank()) for space in global_spaces]
        candidates=[[global_spaces[n],rotation[n]*global_spaces[n]] for n in range(5)]
        for n in range(4):
            for item,U,N in ops[n]:
                candidates[n+1].append(U*global_spaces[n])
                candidates[n].append(N*global_spaces[n+1])
        new_spaces=[augment_basis(candidates[n],gram[n].nrows()) for n in range(5)]
        new=[int(space.rank()) for space in new_spaces]
        global_rounds.append({{"before":old,"after":new}})
        global_spaces=new_spaces
        if new==old: break
        assert len(global_rounds)<12

    diagrams=[]
    for n in (2,3):
        for item,U,N in ops[n]:
            diagrams.append({{
                "diagram":"cap-after-matching-cup", "degree":n,
                "slot":int(item["slot"]), "parity":int(item["parity"]),
                "commutes_up_to_loop_scalar":bool(N*U==x*matrix.identity(QQ,U.ncols())),
            }})
    diagrams.extend({{
        "diagram":"rotation-period", "degree":n,
        "period":2*n if n else 1,
        "commutes_exactly":bool(rotation[n]**(2*n if n else 1)==matrix.identity(QQ,rotation[n].nrows()))
    }} for n in range(5))

    return {{
        "parameter":qstr(x),
        "gram_ranks":[int(G.rank()) for G in gram],
        "correction_objects":correction,
        "transitions":transition_rows,
        "operation_saturation":{{
            "initial_ranks":[int(boundary[3].rank()),int(boundary[4].rank())],
            "rounds":rounds,
            "terminal_ranks":[int(S3.rank()),int(S4.rank())],
            "ambient_ranks":[gram[3].nrows(),gram[4].nrows()],
            "terminal_spaces":{{"degree_3":subspace_signature(S3),
                               "degree_4":subspace_signature(S4)}},
            "global_bounded_quiver":{{
                "initial_ranks":[int(space.rank()) for space in boundary],
                "rounds":global_rounds,
                "terminal_ranks":[int(space.rank()) for space in global_spaces],
                "ambient_ranks":[gram[n].nrows() for n in range(5)],
            }},
        }},
        "operational_diagrams":diagrams,
    }}, boundary

analyses=[]; boundary_by_parameter={{}}
for num,den in parameters:
    row,boundary=parameter_analysis(num,den)
    analyses.append(row); boundary_by_parameter[row["parameter"]]=boundary

# Inter-parameter comparison is an exact test of whether the correction state
# can be frozen independently of the loop parameter.
comparisons=[]
for i,left in enumerate(analyses):
  for right in analyses[i+1:]:
    degrees=[]
    for n in (3,4):
      A=boundary_by_parameter[left["parameter"]][n]
      B=boundary_by_parameter[right["parameter"]][n]
      degrees.append({{"degree":n,"left_rank":int(A.rank()),"right_rank":int(B.rank()),
                      "intersection_dimension":intersection_dimension(A,B),
                      "same_subspace":bool(A.column_space()==B.column_space())}})
    comparisons.append({{"left":left["parameter"],"right":right["parameter"],
                        "degrees":degrees}})

parameter_family=[]
for n in (3,4):
    spaces=[boundary_by_parameter[row["parameter"]][n].column_space() for row in analyses]
    common=spaces[0]
    for space in spaces[1:]: common=common.intersection(space)
    union=augment_basis([boundary_by_parameter[row["parameter"]][n] for row in analyses],
                        len(carriers[n]["basis"]))
    parameter_family.append({{"degree":n,"common_core_dimension":int(common.dimension()),
                             "three_parameter_span_dimension":int(union.rank()),
                             "ambient_dimension":len(carriers[n]["basis"])}})

print(json.dumps({{"parameters":analyses,"parameter_comparisons":comparisons,
                  "parameter_family":parameter_family}},sort_keys=True))
'''
    answer = subprocess.run(
        ("sage", "-c", "exec(open('/dev/stdin').read())"), input=source,
        text=True, capture_output=True, check=True, timeout=1800,
    )
    return json.loads(answer.stdout.strip().splitlines()[-1])


def _select(result: dict, parameter: str, degree: int) -> dict:
    row = next(item for item in result["parameters"] if item["parameter"] == parameter)
    return next(item for item in row["correction_objects"] if item["degree"] == degree)


def build(write: bool = False):
    parent = load("theory223-markov-memory.json")
    raw = _sage_analysis()
    # Resolve every support index to its addressed target basis occurrence.
    for parameter in raw["parameters"]:
        for obj in parameter["correction_objects"]:
            target = even_noncrossing_partitions(obj["degree"] + 1)
            for slot in obj["slots"]:
                slot["support_occurrences"] = [target[index]
                                                for index in slot["support_indices"]]
    p4 = next(row for row in raw["parameters"] if row["parameter"] == "4")
    d3 = _select(raw, "4", 3)
    d4 = _select(raw, "4", 4)

    # The receiver does not erase a failed transition.  It stores its image in
    # V_target/B_target as an addressed arrow residual.
    result = seal({
        "schema": "Theory224-relative-Markov-boundary-state-v1",
        "parent": parent["digest"],
        "parameters": [
            {"value": row["parameter"],
             "guard": "all Gram matrices G_0 through G_5 have full rank over Q",
             "gram_ranks": row["gram_ranks"],
             "correction_objects": row["correction_objects"],
             "transition_residuals": row["transitions"],
             "operation_saturation": row["operation_saturation"],
             "operational_diagrams": row["operational_diagrams"]}
            for row in raw["parameters"]
        ],
        "parameter_comparisons": raw["parameter_comparisons"],
        "parameter_family": raw["parameter_family"],
        "relative_receiver": {
            "objects": "B_n(x) = sum_s im(G_n(x)^(-1) U_(n,s)^T G_(n+1)(x)-N_(n,s)) inside V_n",
            "ambient_objects": "V_n(x), with a separate copy for each root shade epsilon in Z/2",
            "vertices": "(n, epsilon); correction occurrences additionally retain slot, endpoint, and boundary colour epsilon+slot mod 2",
            "arrows": "rotation flips epsilon; addressed cups and caps preserve root shade and retain their quotient residual",
            "relative_arrow": "f:B_n -> V_m followed by V_m -> V_m/B_m; its exact rank is the transition residual",
            "quotient_rule": "V_n/B_n carries an induced arrow only when that residual rank is zero",
            "saturation_rule": "adjoin all rotation, cup, and cap images until ranks stabilize",
            "shading_consequence": "the formal two-shade direct sum doubles B_n and every nonzero cup/cap residual; rotation exchanges the two shade copies, so shading preserves addresses but does not by itself repair descent",
            "status": "constructed exact finite relative/quiver receiver; not asserted to be a planar functor",
        },
        "theorems": [
            {
                "name": "three-parameter reproduction",
                "statement": "At x=5/2,4,6 the degree-three slot ranks are all one with joint rank six, while degree-four slot ranks are all eight with joint rank forty-five.",
                "scope": "exact rational specializations with G_0,...,G_5 nonsingular",
            },
            {
                "name": "relative transition obstruction",
                "statement": "At all three parameters B_3 and B_4 are rotation invariant, but each of the seven B_3-to-B_4 cups has quotient residual rank one and each reverse cap has quotient residual rank five. Thus B is not a cup/cap subrepresentation; every missing quotient class is retained by an explicit ambient representative.",
                "scope": "degrees zero through four, transitions through degree three, at the three guarded parameters",
            },
            {
                "name": "operation-saturation theorem",
                "statement": "The smallest degree-three/four pair containing B_3 and B_4 and closed under rotations and all addressed cups/caps is the full ambient pair V_3,V_4: ranks (6,45) grow through (12,47) to (12,55). Closure on the whole bounded quiver then fills every V_0,...,V_4. Hence the corresponding operation-saturated quotient is zero.",
                "scope": "exact bounded degree-zero-through-four quiver at each guarded parameter",
            },
            {
                "name": "parameter-relative boundary state",
                "statement": "Under the ambient basis identification, distinct tested parameters meet in dimensions four inside B_3 and forty inside B_4, strictly below ranks six and forty-five. Boundary memory therefore depends nontrivially on the loop parameter even though its rank profile is constant.",
                "scope": "pairwise exact comparison of x=5/2,4,6; no generic bundle claim",
            },
            {
                "name": "cyclic generation and endpoint duplication",
                "statement": "Every addressed slot image cyclically generates B_n in degrees three and four. Rotation shifts slot images, with the two endpoint cuts representing the same image; the cyclic closure ranks are six and forty-five respectively.",
                "scope": "exact at x=5/2,4,6 with the root-cut occurrence address retained",
            },
        ],
        "hostile_controls": {
            "parity_erasure": {
                "mutation": "identify even and odd addressed slot families before testing transition descent",
                "rejected_when": "their canonical subspaces, intersection data, or quotient residual profiles differ",
            },
            "false_functoriality": {
                "mutation": "declare every cup/cap/rotation to induce a map V_n/B_n -> V_m/B_m",
                "rejected_by": "any positive exact transition quotient residual",
            },
            "parameter_freezing": {
                "mutation": "identify B_n(x) at distinct loop parameters by the ambient basis identity",
                "rejected_by": "an inter-parameter intersection smaller than the common rank",
            },
        },
        "authority": "exact Sage rational linear algebra reconstructed from the Fuss partition carrier; no generic claim outside displayed minors/specializations",
        "not_claimed": [
            "a generic-in-x transition theorem beyond the Theory223 degree-three calculation",
            "an all-degree planar boundary-state functor",
            "a positive Markov trace, standard invariant, tube algebra, or analytic completion",
        ],
        "automatic_promotions": 0,
    })

    # Evaluate hostile controls from the actual exact rows.
    positive_residuals = [row for row in p4["transitions"]
                          if row["cup_quotient_residual"] or row["cap_quotient_residual"]]
    parity_distinguished = []
    for parameter in result["parameters"]:
        for degree in (3, 4):
            obj = next(item for item in parameter["correction_objects"]
                       if item["degree"] == degree)
            even = obj["parity_subspaces"]["0"]
            odd = obj["parity_subspaces"]["1"]
            parity_distinguished.append(
                even["rref_rows"] != odd["rref_rows"] or
                obj["parity_intersection_dimension"] < min(even["dimension"], odd["dimension"])
            )
    parameter_frozen = all(
        degree["same_subspace"]
        for comparison in result["parameter_comparisons"]
        for degree in comparison["degrees"]
    )
    result["hostile_controls"]["parity_erasure"]["rejected"] = any(parity_distinguished)
    result["hostile_controls"]["false_functoriality"]["rejected"] = bool(positive_residuals)
    result["hostile_controls"]["false_functoriality"]["witness_count_at_x4"] = len(positive_residuals)
    result["hostile_controls"]["parameter_freezing"]["rejected"] = not parameter_frozen
    # Reseal after materializing hostile outcomes.
    result.pop("digest")
    result = seal(result)

    checks = {
        "parent_is_theory223_memory": parent["schema"].startswith("Theory223-minimal-Markov"),
        "three_guarded_parameters": len(result["parameters"]) == 3
            and all(row["gram_ranks"] == [1, 1, 3, 12, 55, 273]
                    for row in result["parameters"]),
        "degree_three_reproduced": all(
            [slot["rank"] for slot in next(obj for obj in row["correction_objects"]
                                           if obj["degree"] == 3)["slots"]] == [1] * 7
            and next(obj for obj in row["correction_objects"]
                     if obj["degree"] == 3)["joint_image"]["dimension"] == 6
            for row in result["parameters"]),
        "degree_four_reproduced": all(
            [slot["rank"] for slot in next(obj for obj in row["correction_objects"]
                                           if obj["degree"] == 4)["slots"]] == [8] * 9
            and next(obj for obj in row["correction_objects"]
                     if obj["degree"] == 4)["joint_image"]["dimension"] == 45
            for row in result["parameters"]),
        "x4_agrees_with_theory223": d3["joint_image"]["dimension"]
            == parent["generic_degree_three"]["combined_image_rank"]
            and d4["joint_image"]["dimension"]
            == parent["degree_four_specialization"]["combined_image_rank"]
            and d4["pairwise_intersection_dimensions"]
            == parent["degree_four_specialization"]["pairwise_image_intersections"]
            and d4["cumulative_image_ranks"]
            == parent["degree_four_specialization"]["cumulative_image_ranks"],
        "all_adjoint_and_correction_identities": all(
            slot["gram_adjoint_identity"] and slot["correction_identity"]
            for row in result["parameters"] for obj in row["correction_objects"]
            for slot in obj["slots"]),
        "all_basic_coherence_diagrams_execute": all(
            (diagram.get("commutes_up_to_loop_scalar") is True or
             diagram.get("commutes_exactly") is True)
            for row in result["parameters"] for diagram in row["operational_diagrams"]),
        "rotation_invariant_but_slot_address_sensitive": all(
            next(obj for obj in row["correction_objects"] if obj["degree"] == degree)["rotation_invariant"]
            for row in result["parameters"] for degree in (3, 4)),
        "each_slot_cyclically_generates_joint_memory": all(
            all(item["closure_rank"] == obj["joint_image"]["dimension"]
                for item in obj["slot_rotation_orbit_closure"])
            for row in result["parameters"]
            for obj in row["correction_objects"] if obj["degree"] in (3, 4)),
        "parity_profiles_exact": all(
            (obj3["parity_subspaces"]["0"]["dimension"],
             obj3["parity_subspaces"]["1"]["dimension"],
             obj3["parity_intersection_dimension"]) == (3, 3, 0)
            and (obj4["parity_subspaces"]["0"]["dimension"],
                 obj4["parity_subspaces"]["1"]["dimension"],
                 obj4["parity_intersection_dimension"]) == (23, 23, 1)
            for row in result["parameters"]
            for obj3, obj4 in [(next(obj for obj in row["correction_objects"] if obj["degree"] == 3),
                                next(obj for obj in row["correction_objects"] if obj["degree"] == 4))]),
        "relative_transition_profile_exact": all(
            [(item["cup_quotient_residual"], item["cap_quotient_residual"])
             for item in row["transition_residuals"] if item["degree"] == 3]
            == [(1, 5)] * 7
            for row in result["parameters"]),
        "residual_representatives_complete": all(
            item["cup_quotient_residual"] == len(item["cup_residual_packet"]["ambient_representatives"])
            and item["cap_quotient_residual"] == len(item["cap_residual_packet"]["ambient_representatives"])
            for row in result["parameters"] for item in row["transition_residuals"]),
        "saturation_terminates": all(
            row["operation_saturation"]["rounds"][-1]["before"]
            == row["operation_saturation"]["rounds"][-1]["after"]
            for row in result["parameters"]),
        "saturation_is_full_ambient_pair": all(
            row["operation_saturation"]["terminal_ranks"] == [12, 55]
            and [step["after"] for step in row["operation_saturation"]["rounds"]]
                == [[12, 47], [12, 55], [12, 55]]
            for row in result["parameters"]),
        "global_bounded_saturation_is_full": all(
            row["operation_saturation"]["global_bounded_quiver"]["terminal_ranks"]
            == [1, 1, 3, 12, 55]
            and row["operation_saturation"]["global_bounded_quiver"]["terminal_ranks"]
            == row["operation_saturation"]["global_bounded_quiver"]["ambient_ranks"]
            for row in result["parameters"]),
        "parameter_relative_intersections_exact": all(
            [(degree["intersection_dimension"], degree["same_subspace"])
             for degree in comparison["degrees"]] == [(4, False), (40, False)]
            for comparison in result["parameter_comparisons"]),
        "parameter_family_core_and_span_exact": result["parameter_family"] == [
            {"degree": 3, "common_core_dimension": 4,
             "three_parameter_span_dimension": 8, "ambient_dimension": 12},
            {"degree": 4, "common_core_dimension": 40,
             "three_parameter_span_dimension": 50, "ambient_dimension": 55},
        ],
        "endpoint_duplication_retained": all(
            next(obj for obj in row["correction_objects"] if obj["degree"] == degree)["endpoint_images_equal"]
            for row in result["parameters"] for degree in (3, 4)),
        "false_functoriality_rejected": result["hostile_controls"]["false_functoriality"]["rejected"],
        "parity_erasure_rejected": result["hostile_controls"]["parity_erasure"]["rejected"],
        "parameter_comparison_explicit": len(result["parameter_comparisons"]) == 3,
        "bounded_authority": len(result["not_claimed"]) == 3 and result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory224-relative-boundary-state-panel-v1",
        "result_digest": result["digest"],
        "summary": {
            "x4_transition_positive_residuals": len(positive_residuals),
            "x4_saturation_terminal_ranks": p4["operation_saturation"]["terminal_ranks"],
            "parameter_freezing_rejected": not parameter_frozen,
        },
    }, checks)
    if write:
        write_json(ROOT / "theory224-boundary.json", result)
        write_json(ROOT / "theory224-boundary-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "summary": panel["summary"],
        "profiles": [{
            "parameter": row["value"],
            "ranks": {str(obj["degree"]): obj["joint_image"]["dimension"]
                      for obj in row["correction_objects"]},
            "saturation": row["operation_saturation"]["terminal_ranks"],
        } for row in result["parameters"]],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
