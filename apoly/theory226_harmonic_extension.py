#!/usr/bin/env python3
"""Green-transgression and addressed metric enlargement for Theory226.

This module sharpens the bounded Theory225 relation-Hodge frontier without
turning its relation Laplacian into a chain differential.  It distinguishes:

* strict naturality of the native arrows (which fails),
* naturality modulo the two-sided relation-energy ideal (which is exact),
* rank-minimal block diagonalization (which changes the arrows), and
* an addressed seven-copy metric enlargement (which is non-native).
"""
from __future__ import annotations

import argparse
import json
import subprocess

from theory224_boundary import carrier_payload, transition_payload
from theory226_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


PARAMETERS = ((5, 2), (4, 1), (6, 1))


def sage_analysis():
    carriers = [carrier_payload(n) for n in (3, 4)]
    transition = transition_payload(3)
    source = f'''import json
from itertools import combinations
from sage.all import QQ, matrix, identity_matrix, block_matrix

carriers={carriers!r}; transition={transition!r}; parameters={PARAMETERS!r}
x=QQ(4)

def gram(packet,q):
 return matrix(QQ,[[q**e for e in row] for row in packet["gram_exponents"]])
def dgram(packet,q):
 return matrix(QQ,[[0 if e==0 else e*q**(e-1) for e in row]
                   for row in packet["gram_exponents"]])
def rotation(packet):
 R=matrix(QQ,len(packet["basis"]),len(packet["basis"]),0)
 for column,row in enumerate(packet["rotation"]): R[row,column]=1
 return R
def image_basis(M): return M.column_space().basis_matrix().transpose()
def rankcat(*items):
 out=items[0]
 for item in items[1:]: out=out.augment(item)
 return int(out.rank())
def projector(H,G): return H*(H.transpose()*G*H).inverse()*H.transpose()*G
def green_inverse(L,H,C):
 B=H.augment(C); represented=B.inverse()*L*B; h=H.ncols()
 Q=matrix(QQ,represented.nrows(),represented.ncols(),0)
 Q[h:,h:]=represented[h:,h:].inverse()
 return B*Q*B.inverse()
def standard_complement(B,ambient):
 out=B
 chosen=[]
 for j in range(ambient):
  e=matrix(QQ,ambient,1,{{(j,0):QQ(1)}})
  if out.augment(e).rank()>out.rank():
   chosen.append(e); out=out.augment(e)
 return chosen[0] if len(chosen)==1 else block_matrix(QQ,1,len(chosen),chosen)

G3,G4=[gram(packet,x) for packet in carriers]
R3,R4=map(rotation,carriers)
ns=len(transition["source"]); nt=len(transition["target"])
I3=identity_matrix(QQ,ns); I4=identity_matrix(QQ,nt)
Us=[]; Ns=[]; As=[]; Ws=[]; Es=[]; Ds=[]
for item in transition["slots"]:
 U=matrix(QQ,nt,ns,0); N=matrix(QQ,ns,nt,0)
 for row,column in item["cup"]: U[row,column]=1
 for row,column,loops in item["cap"]: N[row,column]=x**loops
 A=G3.inverse()*U.transpose()*G4
 W=G4.inverse()*N.transpose()*G3
 Us.append(U); Ns.append(N); As.append(A); Ws.append(W)
 Es.append(U-W); Ds.append(A-N)

L3=sum((D*E for D,E in zip(Ds,Es)),matrix(QQ,ns,ns,0))
L4=sum((E*D for E,D in zip(Es,Ds)),matrix(QQ,nt,nt,0))
H3=L3.right_kernel().basis_matrix().transpose()
H4=L4.right_kernel().basis_matrix().transpose()
C3=image_basis(L3); C4=image_basis(L4)
P3=projector(H3,G3); P4=projector(H4,G4)
Q3=I3-P3; Q4=I4-P4
K3=green_inverse(L3,H3,C3); K4=green_inverse(L4,H4,C4)

def order(R):
 current=identity_matrix(QQ,R.nrows())
 for value in range(1,100):
  current=current*R
  if current==identity_matrix(QQ,R.nrows()): return value
 raise RuntimeError("rotation order not found")
o3,o4=order(R3),order(R4)
L3bar=sum((R3**(-k)*L3*R3**k for k in range(o3)),matrix(QQ,ns,ns,0))
L4bar=sum((R4**(-k)*L4*R4**k for k in range(o4)),matrix(QQ,nt,nt,0))
C3bar=image_basis(L3bar); C4bar=image_basis(L4bar)
K3bar=green_inverse(L3bar,H3,C3bar); K4bar=green_inverse(L4bar,H4,C4bar)

# Native closure and the quotient-line matroid of the seven cup slots.
closure_rows=[]
for s,(U,N) in enumerate(zip(Us,Ns)):
 closure_rows.append({{
  "slot":s,
  "cap_on_H4_rank":int((N*H4).rank()),
  "source_closure_dimension":rankcat(H3,N*H4),
  "cup_correction_quotient_rank":int((Q4*U*C3).rank()),
  "single_slot_target_closure_dimension":rankcat(H4,U),
 }})
S3=H3
for N in Ns: S3=S3.augment(N*H4)
S3=image_basis(S3)
S4=H4
for U in Us: S4=S4.augment(U*S3)
S4=image_basis(S4)
subset_profile=[]
for size in range(8):
 counts={{}}
 witnesses={{}}
 for subset in combinations(range(7),size):
  M=H4
  for s in subset: M=M.augment(Us[s])
  dimension=int(M.rank()); counts[str(dimension)]=counts.get(str(dimension),0)+1
  witnesses.setdefault(str(dimension),list(subset))
 subset_profile.append({{"slot_count":size,"dimension_counts":counts,
                         "first_witness_by_dimension":witnesses}})

# Exact block profiles, minimal corrections, and Green factorizations.
block_rows=[]; corrected_Us=[]; corrected_Ns=[]; leakages=[]
for s,(U,N) in enumerate(zip(Us,Ns)):
 Ublocks=[P4*U*P3,P4*U*Q3,Q4*U*P3,Q4*U*Q3]
 Nblocks=[P3*N*P4,P3*N*Q4,Q3*N*P4,Q3*N*Q4]
 Uflat=Ublocks[0]+Ublocks[3]; Nflat=Nblocks[0]+Nblocks[3]
 Udef=P4*U-U*P3; Ndef=P3*N-N*P4
 corrected_Us.append(Uflat); corrected_Ns.append(Nflat); leakages.append(Nblocks[2])
 block_rows.append({{
  "slot":s,
  "cup_block_ranks":[int(M.rank()) for M in Ublocks],
  "cap_block_ranks":[int(M.rank()) for M in Nblocks],
  "native_naturality_defect_ranks":[int(Udef.rank()),int(Ndef.rank())],
  "Green_factorizations":[bool(Udef==P4*U*K3*L3),
                           bool(Ndef==-K3*L3*N*P4)],
  "rotation_saturated_Green_factorizations":[bool(Udef==P4*U*K3bar*L3bar),
                                              bool(Ndef==-K3bar*L3bar*N*P4)],
  "corrected_arrow_ranks":[int(Uflat.rank()),int(Nflat.rank())],
  "correction_ranks":[int((U-Uflat).rank()),int((N-Nflat).rank())],
  "corrected_naturality":[bool(P4*Uflat==Uflat*P3),
                           bool(P3*Nflat==Nflat*P4)],
  "corrected_cap_cup_defect_rank":int((Nflat*Uflat-x*I3).rank()),
  "harmonic_cap_cup_survives":bool(P3*(Nflat*Uflat-x*I3)*P3==0),
 }})

# The 7-slot leakage cone and a deterministic formal acyclic completion.
Cleft=(C3.transpose()*G3*C3).inverse()*C3.transpose()*G3
Lambda=block_matrix(QQ,7,1,[Cleft*leak*H4 for leak in leakages])
Ker=Lambda.right_kernel().basis_matrix().transpose()
DomComp=standard_complement(Ker,Lambda.ncols())
Coker=standard_complement(image_basis(Lambda),Lambda.nrows())
Selector=block_matrix(QQ,1,2,[identity_matrix(QQ,Ker.ncols()),
                              matrix(QQ,Ker.ncols(),DomComp.ncols(),0)])*(Ker.augment(DomComp)).inverse()
Extended=block_matrix(QQ,2,2,[[Lambda,Coker],[Selector,
                    matrix(QQ,Selector.nrows(),Coker.ncols(),0)]])

# Rotation exactness and the missing wrap-arrow guard.
def orbit(M,left,right):
 rows=[]; current=M
 for step in range(100):
  if any(current==old for old in rows): break
  rows.append(current); current=left*current*right.inverse()
 return rows,current==rows[0]
cup_orbit,cup_closes=orbit(Us[0],R4,R3)
cap_orbit,cap_closes=orbit(Ns[0],R3,R4)
registered_cup_covariance=[bool(R4*Us[s]*R3.inverse()==Us[s+1]) for s in range(6)]
registered_cap_covariance=[bool(R3*Ns[s]*R4.inverse()==Ns[s+1]) for s in range(6)]
rotation_cap_stack=block_matrix(QQ,len(cap_orbit),1,
 [Cleft*Q3*N*P4*H4 for N in cap_orbit])

# A general skew correction kills one shape tensor while preserving the metric.
metric_rows=[]
for numerator,denominator in parameters:
 q=QQ(numerator)/QQ(denominator)
 g3,g4=[gram(packet,q) for packet in carriers]
 dg3,dg4=[dgram(packet,q) for packet in carriers]
 gamma3=g3.inverse()*dg3/2; gamma4=g4.inverse()*dg4/2
 slots=[]
 corrections=[]
 for s,U in enumerate(Us):
  A=g3.inverse()*U.transpose()*g4
  shape=gamma4*U-U*gamma3-U/(2*q)
  shape_adjoint=g3.inverse()*shape.transpose()*g4
  correction=-(shape*A-U*shape_adjoint)/q
  corrected=gamma4+correction
  hostile=gamma4-shape*A/q
  corrections.append(correction)
  slots.append({{
   "slot":s,"shape_rank":int(shape.rank()),"correction_rank":int(correction.rank()),
   "correction_is_metric_skew":bool(correction.transpose()*g4+g4*correction==0),
   "corrected_metric_identity":bool(corrected.transpose()*g4+g4*corrected==dg4),
   "corrected_parallelism":bool(corrected*U-U*gamma3-U/(2*q)==0),
   "one_sided_hostile_metric_residual_rank":int(
       (hostile.transpose()*g4+g4*hostile-dg4).rank()),
  }})
 # Using slot zero's correction on the native target cannot repair the others.
 shared=gamma4+corrections[0]
 shared_residuals=[int((shared*U-U*gamma3-U/(2*q)).rank()) for U in Us]
 metric_rows.append({{"parameter":str(q),"slots":slots,
                     "slot_zero_connection_residual_ranks":shared_residuals}})

print(json.dumps({{
 "harmonic_dimensions":[int(H3.ncols()),int(H4.ncols())],
 "correction_dimensions":[int(C3.ncols()),int(C4.ncols())],
 "closure":{{"slots":closure_rows,"all_slot_dimensions":[int(S3.ncols()),int(S4.ncols())],
             "cup_quotient_matroid":subset_profile}},
 "blocks":block_rows,
 "Green":{{
   "identities":[bool(K3*L3==Q3),bool(L3*K3==Q3),bool(K4*L4==Q4),bool(L4*K4==Q4)],
   "projector_rotation_commutation":[bool(P3*R3==R3*P3),bool(P4*R4==R4*P4)],
   "native_Green_rotation_commutation":[bool(K3*R3==R3*K3),bool(K4*R4==R4*K4)],
   "native_Green_commutator_ranks":[int((K3*R3-R3*K3).rank()),int((K4*R4-R4*K4).rank())],
   "rotation_orders":[o3,o4],
   "saturated_laplacian_ranks":[int(L3bar.rank()),int(L4bar.rank())],
   "saturated_same_kernels":[bool(L3bar.right_kernel()==L3.right_kernel()),
                             bool(L4bar.right_kernel()==L4.right_kernel())],
   "saturated_identities":[bool(K3bar*L3bar==Q3),bool(L3bar*K3bar==Q3),
                           bool(K4bar*L4bar==Q4),bool(L4bar*K4bar==Q4)],
   "saturated_rotation_commutation":[bool(L3bar*R3==R3*L3bar),
                                     bool(L4bar*R4==R4*L4bar),
                                     bool(K3bar*R3==R3*K3bar),
                                     bool(K4bar*R4==R4*K4bar)]}},
 "leakage_completion":{{
   "Lambda_dimensions":[int(Lambda.nrows()),int(Lambda.ncols())],
   "rank":int(Lambda.rank()),"kernel":int(Ker.ncols()),
   "cokernel":int(Coker.ncols()),"added_domain":int(Coker.ncols()),
   "added_codomain":int(Ker.ncols()),"extended_dimensions":list(map(int,Extended.dimensions())),
   "extended_rank":int(Extended.rank())}},
 "rotation":{{
   "registered_cup_covariance":registered_cup_covariance,
   "registered_cap_covariance":registered_cap_covariance,
   "cup_orbit_size":len(cup_orbit),"cap_orbit_size":len(cap_orbit),
   "cup_orbit_closes":cup_closes,"cap_orbit_closes":cap_closes,
   "last_registered_cup_exits":bool(R4*Us[6]*R3.inverse()!=Us[0]),
   "last_registered_cap_exits":bool(R3*Ns[6]*R4.inverse()!=Ns[0]),
   "rotation_completed_cap_leakage_rank":int(rotation_cap_stack.rank()),
   "rotation_completed_cap_safe_dimension":int(H4.ncols()-rotation_cap_stack.rank())}},
 "metric_enlargement":metric_rows,
}},sort_keys=True))
'''
    run = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"),
                         input=source, text=True, capture_output=True,
                         check=False, timeout=900)
    if run.returncode:
        raise RuntimeError(run.stderr[-8000:] + run.stdout[-2000:])
    return json.loads(run.stdout.strip().splitlines()[-1])


def build(write=False):
    harmonic = load("theory225-harmonic.json")
    metric = load("theory225-metric.json")
    native = load("theory226-harmonic-native.json")
    data = sage_analysis()
    blocks = data["blocks"]
    metric_rows = data["metric_enlargement"]

    result = seal({
        "schema": "Theory226-Green-transgression-addressed-enlargement-v1",
        "parents": {
            "harmonic": harmonic["digest"], "metric": metric["digest"],
            "native_no_go": native["digest"],
        },
        "native_closure_theorem": {
            "statement": (
                "At x=4 every one of the seven native caps restricts to a surjection from H4 "
                "onto all twelve source directions.  The seven cup quotient lines then "
                "span the four-dimensional target correction quotient.  Hence the smallest "
                "native cup/cap-stable pair containing (H3,H4) is the full pair (V3,V4)."),
            "slot_profiles": data["closure"]["slots"],
            "all_slot_dimensions": data["closure"]["all_slot_dimensions"],
            "cup_quotient_matroid": data["closure"]["cup_quotient_matroid"],
            "projector_consequence": (
                "Any projector natural for all native cups and caps whose image contains the "
                "full relation-harmonic pair must be the identity, so it cannot be a nontrivial "
                "harmonic retraction."),
            "scope": "finite exact degree 3/4 receiver at x=4",
        },
        "Hodge_block_theorem": {
            "ordering": ["harmonic-to-harmonic", "correction-to-harmonic",
                         "harmonic-to-correction", "correction-to-correction"],
            "slots": blocks,
            "uniform_profiles": {
                "cup": [6, 6, 0, 1], "cap": [6, 0, 6, 1],
                "native_defects": [6, 6], "corrected_arrow_ranks": [7, 7],
            },
            "rank_minimality": (
                "Any change making the fixed Hodge projectors natural must cancel the displayed "
                "rank-six off-diagonal block, so rank six is a lower bound; block deletion attains it."),
            "canonical_modified_arrows": [
                "U_flat=P4 U P3+(1-P4)U(1-P3)",
                "N_flat=P3 N P4+(1-P3)N(1-P4)",
            ],
            "triangle_guard": (
                "The modified arrows retain N_flat U_flat=4I on H3 only.  They cannot retain it "
                "on the six-dimensional correction source because the correction target has "
                "dimension four; the exact full-carrier defect has rank six."),
        },
        "Green_transgression_theorem": {
            "definition": (
                "K_i is zero on H_i and the inverse of L_i on im L_i, so "
                "K_i L_i=L_i K_i=1-P_i."),
            "identities": data["Green"],
            "cup_defect": "P4 U_s-U_s P3=P4 U_s K3 L3",
            "cap_defect": "P3 N_s-N_s P4=-K3 L3 N_s P4",
            "rotation_saturated_variant": (
                "Let L_i^rot be the sum of all rotation conjugates of L_i and K_i^rot its "
                "Green inverse.  It has the same harmonic kernel, commutes with rotation, and "
                "the two defect formulas remain true with (K3,L3) replaced by "
                "(K3^rot,L3^rot)."),
            "conclusion": (
                "The Hodge projector is strictly natural for rotation and natural for every "
                "registered cup and cap after quotienting by the rotation-saturated two-sided "
                "relation-energy ideal generated by L3^rot."),
            "essential_guard": (
                "L3 is a positive relation Laplacian, not a licensed chain differential.  The "
                "factorizations are Green transgressions / ideal factorizations, not ordinary "
                "chain homotopies and not native geometric fillers.  The unsaturated Green "
                "inverse itself does not commute with rotation; saturation is essential."),
        },
        "formal_acyclic_leakage_completion": {
            **data["leakage_completion"],
            "construction": (
                "Choose splittings of ker and coker Lambda, add coker(Lambda) to the domain and "
                "ker(Lambda) to the codomain, and extend Lambda by the two identity blocks."),
            "minimal_added_dimensions": [5, 14],
            "guard": (
                "This kills the two-term cone algebraically.  The displayed deterministic "
                "splittings are not a source-licensed native realization; an orthogonal choice "
                "is metric-canonical only after the receiver metrics are accepted."),
            "relation_to_occurrence_completion": (
                "The (5,14) acyclic cone completion and the 37-dimensional im(Lambda) occurrence "
                "factor carrier solve different problems and are not interchangeable."),
        },
        "rotation_completion": {
            **data["rotation"],
            "statement": (
                "P_i and the saturated K_i^rot commute with rotation, while the unsaturated K_i "
                "do not.  The seven linearly addressed slots are not a rotation-closed family: "
                "six consecutive covariance identities hold and the last arrow exits to a wrap "
                "address.  The simultaneous conjugation orbit has 24 arrows, so a rotation-native "
                "arrow family must retain the 17 additional addresses."),
        },
        "addressed_metric_enlargement": {
            "shape_correction": (
                "For shape B_s=Gamma4 U_s-U_s Gamma3-U_s/(2x), adjoint A_s=U_s^dagger, "
                "set C_s=-(B_s A_s-U_s B_s^dagger)/x."),
            "general_lemma": (
                "Whenever U_s^dagger U_s=xI and U_s^dagger B_s=0, C_s is metric-skew and "
                "(Gamma4+C_s) makes x^(-1/2)U_s parallel."),
            "all_degree_addressed_corollary": (
                "Combining this lemma with Theory225's all-degree pure-normal theorem gives, "
                "in every nonsingular positive chamber, a (2n+1)-copy addressed target bundle "
                "on which all degree-n cup insertions are simultaneously parallel.  This is an "
                "address-preserving dilation, not a native-carrier connection."),
            "exact_degree_3_4_controls": metric_rows,
            "seven_copy_lift": {
                "source": "one copy of V3 with Gamma3",
                "target": "direct sum over seven addressed copies of V4",
                "connection": "diag(Gamma4+C_0,...,Gamma4+C_6)",
                "cups": "U_s lands in addressed target summand s",
                "theorem": (
                    "All seven lifted scaled cups are simultaneously parallel and the block "
                    "connection is metric-compatible."),
            },
            "guard": (
                "The lift has target dimension 7*55=385, remembers slot addresses, and is not "
                "a connection on the native 55-dimensional target.  Folding the seven copies "
                "back together restores the changing-angle obstruction."),
        },
        "hostile_controls": {
            "one_sided_shape_subtraction": (
                "Subtracting B_s A_s/x without its metric-adjoint partner makes the chosen cup "
                "parallel but has nonzero metric residual."),
            "reuse_one_slot_connection": (
                "Using C_0 for every native slot repairs slot zero only; the exact residual ranks "
                "for all slots are retained at each sampled parameter."),
            "rotation_address_erasure": (
                "Identifying the last registered slot with slot zero falsely shortens the exact "
                "24-arrow simultaneous-rotation orbit."),
        },
        "benchmark_delta": {
            "client": "categorical-kahler",
            "hard_discharges": [],
            "advance": (
                "strict native no-go sharpened to full native closure; exact quotient-naturality "
                "and rank-minimal modified arrows; formal cone and addressed metric enlargements"),
            "next_input": (
                "a source-licensed interpretation of the relation-energy ideal or of the added "
                "leakage/slot carriers; otherwise the constructions remain bounded receivers"),
        },
        "not_claimed": [
            "ordinary chain homotopy", "native filler", "all-degree harmonic theorem",
            "native 55-dimensional seven-slot connection", "categorical Kahler conjecture",
        ],
        "automatic_promotions": 0,
    })

    checks = {
        "parent_harmonic_digest": valid_digest(harmonic),
        "parent_metric_digest": valid_digest(metric),
        "parent_native_digest": valid_digest(native),
        "harmonic_profile": data["harmonic_dimensions"] == [6, 51],
        "correction_profile": data["correction_dimensions"] == [6, 4],
        "each_cap_generates_full_source": all(
            row["cap_on_H4_rank"] == row["source_closure_dimension"] == 12
            for row in data["closure"]["slots"]),
        "each_cup_adds_one_target_direction": all(
            row["cup_correction_quotient_rank"] == 1
            and row["single_slot_target_closure_dimension"] == 52
            for row in data["closure"]["slots"]),
        "all_slot_native_closure_full": data["closure"]["all_slot_dimensions"] == [12, 55],
        "uniform_cup_blocks": all(row["cup_block_ranks"] == [6, 6, 0, 1] for row in blocks),
        "uniform_cap_blocks": all(row["cap_block_ranks"] == [6, 0, 6, 1] for row in blocks),
        "uniform_native_defects": all(row["native_naturality_defect_ranks"] == [6, 6] for row in blocks),
        "all_Green_factorizations": all(all(row["Green_factorizations"]) for row in blocks),
        "native_Green_identities": all(data["Green"]["identities"]),
        "projectors_but_not_native_Green_rotate": all(
            data["Green"]["projector_rotation_commutation"])
            and not any(data["Green"]["native_Green_rotation_commutation"])
            and all(rank > 0 for rank in data["Green"]["native_Green_commutator_ranks"]),
        "rotation_saturation_preserves_harmonics": (
            data["Green"]["rotation_orders"] == [6, 8]
            and data["Green"]["saturated_laplacian_ranks"] == [6, 4]
            and all(data["Green"]["saturated_same_kernels"])),
        "saturated_Green_is_rotation_equivariant": all(
            data["Green"]["saturated_identities"])
            and all(data["Green"]["saturated_rotation_commutation"]),
        "all_saturated_Green_factorizations": all(
            all(row["rotation_saturated_Green_factorizations"]) for row in blocks),
        "minimal_block_corrections": all(
            row["corrected_arrow_ranks"] == [7, 7]
            and row["correction_ranks"] == [6, 6]
            and all(row["corrected_naturality"])
            for row in blocks),
        "triangle_survives_only_harmonically": all(
            row["corrected_cap_cup_defect_rank"] == 6
            and row["harmonic_cap_cup_survives"] for row in blocks),
        "leakage_cone_profile": [data["leakage_completion"][key]
                                  for key in ("rank", "kernel", "cokernel")] == [37, 14, 5],
        "formal_completion_isomorphism": data["leakage_completion"]["extended_dimensions"] == [56, 56]
            and data["leakage_completion"]["extended_rank"] == 56,
        "registered_covariance_chain": all(data["rotation"]["registered_cup_covariance"])
            and all(data["rotation"]["registered_cap_covariance"]),
        "wrap_address_not_erased": data["rotation"]["last_registered_cup_exits"]
            and data["rotation"]["last_registered_cap_exits"],
        "rotation_orbits_close_at_24": data["rotation"]["cup_orbit_size"] == 24
            and data["rotation"]["cap_orbit_size"] == 24
            and data["rotation"]["cup_orbit_closes"] and data["rotation"]["cap_orbit_closes"],
        "metric_sample_count": len(metric_rows) == 3,
        "all_metric_corrections_exact": all(
            all(row["shape_rank"] == 12 and row["correction_rank"] == 24
                and row["correction_is_metric_skew"] and row["corrected_metric_identity"]
                and row["corrected_parallelism"]
                and row["one_sided_hostile_metric_residual_rank"] > 0
                for row in sample["slots"])
            for sample in metric_rows),
        "one_connection_does_not_repair_all_slots": all(
            sample["slot_zero_connection_residual_ranks"][0] == 0
            and any(rank > 0 for rank in sample["slot_zero_connection_residual_ranks"][1:])
            for sample in metric_rows),
        "no_hard_discharge": not result["benchmark_delta"]["hard_discharges"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory226-Green-transgression-addressed-enlargement-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory226-harmonic-extension.json", result)
        write_json(ROOT / "theory226-harmonic-extension-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "checks": panel["check_count"],
        "closure": result["native_closure_theorem"]["all_slot_dimensions"],
        "Green": result["Green_transgression_theorem"]["conclusion"],
        "metric_lift": result["addressed_metric_enlargement"]["seven_copy_lift"]["theorem"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
