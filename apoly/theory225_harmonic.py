#!/usr/bin/env python3
"""Occurrence and relation-Hodge receivers for the Theory224 moment residual.

The occurrence complex from the first Theory225 pass is retained.  The second
receiver treats the native/Gram-adjoint disagreement itself as a differential,
computes its exact Hodge splitting, and keeps the reverse leakage rather than
calling harmonic compression a native Kähler arrow.
"""
from __future__ import annotations

import argparse
import json
import subprocess

from theory224_boundary import carrier_payload, transition_payload
from theory225_common import ROOT, finalize_panel, load, seal, write_json


def sage_analysis():
    carriers = [carrier_payload(n) for n in (3, 4)]
    transition = transition_payload(3)
    source = f'''import json
from sage.all import (QQ, matrix, vector, identity_matrix, block_matrix,
                      block_diagonal_matrix)
carriers={carriers!r}; transition={transition!r}; x=QQ(4)

def qstr(value):
 value=QQ(value)
 return str(value.numerator()) if value.denominator()==1 else str(value.numerator())+'/'+str(value.denominator())

def gram(packet): return matrix(QQ,[[x**e for e in row] for row in packet["gram_exponents"]])
def image_basis(M): return M.column_space().basis_matrix().transpose()
def augment(items):
 out=items[0]
 for item in items[1:]: out=out.augment(item)
 return out
def msum(items,nrows,ncols):
 out=matrix(QQ,nrows,ncols,0)
 for item in items: out+=item
 return out
def projector(H,G): return H*(H.transpose()*G*H).inverse()*H.transpose()*G
def coordinates(H,G): return (H.transpose()*G*H).inverse()*H.transpose()*G
def intersection(A,B): return A.column_space().intersection(B.column_space()).basis_matrix().transpose()
def preimage(F,T,S):
 K=(F*S).augment(-T).right_kernel().basis_matrix().transpose()
 C=K[:S.ncols(),:]
 return S*image_basis(C) if C.rank() else matrix(QQ,S.nrows(),0)
def char_factors(M):
 rows=[]
 for polynomial,multiplicity in M.charpoly('lambda').factor():
  rows.append({{"coefficients":[qstr(v) for v in polynomial.list()],
               "multiplicity":int(multiplicity)}})
 return sorted(rows,key=lambda row:(len(row["coefficients"]),row["coefficients"],row["multiplicity"]))
def rotation(packet):
 R=matrix(QQ,len(packet["basis"]),len(packet["basis"]),0)
 for column,row in enumerate(packet["rotation"]): R[row,column]=1
 return R
def profile(name,M,G):
 adjoint=M.transpose()*G
 lap0=M*adjoint; lap1=adjoint*M
 kernel=M.right_kernel().basis_matrix()
 return {{
  "name":name,"chain_dimensions":[M.ncols(),M.nrows()],"boundary_rank":int(M.rank()),
  "betti_1":int(M.ncols()-M.rank()),"betti_0":int(M.nrows()-M.rank()),
  "kernel_basis":[[qstr(v) for v in row] for row in kernel.rows()],
  "laplacian_nullities":[int(lap1.right_kernel().dimension()),int(lap0.right_kernel().dimension())],
  "Hodge_rank_balance":bool(M.rank()+lap0.right_kernel().dimension()==M.nrows()
                            and M.rank()+lap1.right_kernel().dimension()==M.ncols()),
  "chain_identity":True,
 }}
def block_rank_profile(operator,G,H,C):
 P=H.augment(C); metric=P.transpose()*G*P
 represented=metric.inverse()*P.transpose()*G*operator*P; h=H.ncols()
 return [[int(represented[:h,:h].rank()),int(represented[:h,h:].rank())],
         [int(represented[h:,:h].rank()),int(represented[h:,h:].rank())]]
def vecpair(left,right): return vector(QQ,list(left.list())+list(right.list()))

G3,G4=map(gram,carriers); R3rot,R4rot=map(rotation,carriers)
ns=len(transition["source"]); nt=len(transition["target"])
Us=[]; Ns=[]; As=[]; Ws=[]; Es=[]; Ds=[]; Ms=[]; Md=[]
Dimages=[]; lefts=[]; rights=[]; slot_rows=[]; factor_rows=[]
sum_left=matrix(QQ,ns,ns,0); sum_right=matrix(QQ,nt,nt,0)
for item in transition["slots"]:
 U=matrix(QQ,nt,ns,sparse=True); N=matrix(QQ,ns,nt,sparse=True)
 for row,column in item["cup"]: U[row,column]=1
 for row,column,loops in item["cap"]: N[row,column]=x**loops
 A=G3.inverse()*U.transpose()*G4; W=G4.inverse()*N.transpose()*G3
 E=U-W; D=A-N; midpoint=(U+W)/2; midpoint_adjoint=(A+N)/2
 left=A*U-N*W; right=-U*A+W*N
 d=image_basis(D); l=image_basis(left); r=image_basis(right)
 Us.append(U); Ns.append(N); As.append(A); Ws.append(W)
 Es.append(E); Ds.append(D); Ms.append(midpoint); Md.append(midpoint_adjoint)
 Dimages.append(d); lefts.append(l); rights.append(r)
 sum_left+=left; sum_right+=right
 slot_rows.append({{"slot":int(item["slot"]),"correction_rank":int(D.rank()),
                   "left_rank":int(left.rank()),"right_rank":int(right.rank())}})
 factor_rows.append({{
  "slot":int(item["slot"]),
  "relation_adjoint":bool(D==G3.inverse()*E.transpose()*G4),
  "source_is_negative_relation_laplacian":bool(left==-D*E),
  "target_Leibniz_factorization":bool(right==-(U*D+E*N)),
  "cup_Gram_isometry":bool(A*U==x*identity_matrix(QQ,ns)),
  "native_cap_cup":bool(N*U==x*identity_matrix(QQ,ns)),
  "adjoint_cap_cup":bool(A*W==x*identity_matrix(QQ,ns)),
  "relation_kills_cup":bool(D*U==0),
 }})

# Preserve the original occurrence-resolved two-term complexes.
MD=augment(Dimages); ML=augment(lefts); MR=augment(rights)
combined=block_diagonal_matrix(ML,MR); combined_metric=block_diagonal_matrix(G3,G4)
profiles=[profile("native-dagger-correction",MD,G3),
          profile("left-moment-occurrences",ML,G3),
          profile("right-moment-occurrences",MR,G4),
          profile("two-sided-moment-occurrences",combined,combined_metric)]

# Relation Hodge receiver.
L3=msum([D*E for D,E in zip(Ds,Es)],ns,ns)
L4=msum([E*D for D,E in zip(Ds,Es)],nt,nt)
H3=L3.right_kernel().basis_matrix().transpose()
H4=L4.right_kernel().basis_matrix().transpose()
P3=projector(H3,G3); P4=projector(H4,G4)
C3=image_basis(L3); C4=image_basis(L4)
c3=coordinates(H3,G3); c4=coordinates(H4,G4)
GH3=H3.transpose()*G3*H3; GH4=H4.transpose()*G4*H4

# Aggregate endpoint transgression for F_s(t)=M_s+tE_s/2.
T3=msum([md*E+D*m for md,E,D,m in zip(Md,Es,Ds,Ms)],ns,ns)
T4=-msum([m*D+E*md for m,D,E,md in zip(Ms,Ds,Es,Md)],nt,nt)

compressed=[]; compressed_forward=[]
for slot,(U,N,A,W,E,D) in enumerate(zip(Us,Ns,As,Ws,Es,Ds)):
 barU=c4*U*H3; barW=c4*W*H3
 barN=c3*N*H4; barA=c3*A*H4
 compressed_forward.append(barU)
 compressed.append({{
  "slot":slot,
  "U_forward_leakage_rank":int(((identity_matrix(QQ,nt)-P4)*U*H3).rank()),
  "W_forward_leakage_rank":int(((identity_matrix(QQ,nt)-P4)*W*H3).rank()),
  "native_dagger_forward_coincident":bool(barU==barW),
  "compressed_caps_equal":bool(barN==barA),
  "compressed_is_Gram_adjoint":bool(barN==GH3.inverse()*barU.transpose()*GH4),
  "compressed_cap_cup_scalar":bool(barN*barU==x*identity_matrix(QQ,H3.ncols())),
  "native_cap_reverse_leakage_rank":int(((identity_matrix(QQ,ns)-P3)*N*H4).rank()),
  "Gram_adjoint_reverse_leakage_rank":int(((identity_matrix(QQ,ns)-P3)*A*H4).rank()),
 }})

# Retain the reverse leakage as a two-term cone rather than suppressing it.
Cleft=(C3.transpose()*G3*C3).inverse()*C3.transpose()*G3
leakages=[Cleft*(identity_matrix(QQ,ns)-P3)*N*H4 for N in Ns]
Lambda=block_matrix(QQ,len(leakages),1,leakages)

def strict_pruning(with_rotation=False):
 S3,S4=H3,H4; rounds=[]
 for step in range(12):
  before=[int(S3.ncols()),int(S4.ncols())]
  for F in Us+Ws: S3=intersection(S3,preimage(F,S4,S3))
  for F in As+Ns: S4=intersection(S4,preimage(F,S3,S4))
  if with_rotation:
   S3=intersection(S3,preimage(R3rot,S3,S3))
   S4=intersection(S4,preimage(R4rot,S4,S4))
  after=[int(S3.ncols()),int(S4.ncols())]
  rounds.append({{"before":before,"after":after}})
  if after==before: break
 return {{"rounds":rounds,"terminal_dimensions":[int(S3.ncols()),int(S4.ncols())],
          "terminal_caps_zero":bool(all(N*S4==0 for N in Ns)),
          "terminal_adjoints_zero":bool(all(A*S4==0 for A in As))}}

# Positive relation weights preserve the common kernels.
E_stack=block_matrix(QQ,len(Es),1,Es); D_concat=block_matrix(QQ,1,len(Ds),Ds)
D_stack=block_matrix(QQ,len(Ds),1,Ds); E_concat=block_matrix(QQ,1,len(Es),Es)
Cweight=identity_matrix(QQ,7)+matrix(QQ,7,7,1)
L3_weighted=D_concat*Cweight.tensor_product(identity_matrix(QQ,nt))*E_stack
L4_weighted=E_concat*Cweight.tensor_product(identity_matrix(QQ,ns))*D_stack

# Full Hermitian arrow-metric obstruction.  Real symmetric and imaginary
# skew parts decouple because every displayed arrow matrix is rational.
common_symmetric=[]; independent_U_symmetric=[]; independent_W_symmetric=[]
for s in range(7):
 for t in range(s,7):
  if s==t:
   u=vecpair(As[s]*Us[s],-Us[s]*As[s])
   w=vecpair(Ns[s]*Ws[s],-Ws[s]*Ns[s])
  else:
   u=vecpair(As[s]*Us[t]+As[t]*Us[s],-(Us[s]*As[t]+Us[t]*As[s]))
   w=vecpair(Ns[s]*Ws[t]+Ns[t]*Ws[s],-(Ws[s]*Ns[t]+Ws[t]*Ns[s]))
  common_symmetric.append(u-w)
  independent_U_symmetric.append(u); independent_W_symmetric.append(w)
common_skew=[]; independent_U_skew=[]; independent_W_skew=[]
for s in range(7):
 for t in range(s+1,7):
  u=vecpair(As[s]*Us[t]-As[t]*Us[s],-(Us[s]*As[t]-Us[t]*As[s]))
  w=vecpair(Ns[s]*Ws[t]-Ns[t]*Ws[s],-(Ws[s]*Ns[t]-Ws[t]*Ns[s]))
  common_skew.append(u-w)
  independent_U_skew.append(u); independent_W_skew.append(w)
Mcs=matrix(QQ,common_symmetric).transpose(); Mck=matrix(QQ,common_skew).transpose()
Mis=matrix(QQ,independent_U_symmetric+[-v for v in independent_W_symmetric]).transpose()
Mik=matrix(QQ,independent_U_skew+[-v for v in independent_W_skew]).transpose()
I3vec=vecpair(identity_matrix(QQ,ns),matrix(QQ,nt,nt,0))
I4vec=vecpair(matrix(QQ,ns,ns,0),identity_matrix(QQ,nt))

# Hostile controls: metric erasure and relation deletion.
L4_euclidean=msum([E*E.transpose() for E in Es],nt,nt)
H4_euclidean=L4_euclidean.right_kernel().basis_matrix().transpose()
P4_euclidean=H4_euclidean*(H4_euclidean.transpose()*H4_euclidean).inverse()*H4_euclidean.transpose()
drop_rows=[]
for drop in range(7):
 keep=[i for i in range(7) if i!=drop]
 L3drop=msum([Ds[i]*Es[i] for i in keep],ns,ns)
 L4drop=msum([Es[i]*Ds[i] for i in keep],nt,nt)
 drop_rows.append({{"dropped_slot":drop,
                    "harmonic_dimensions":[int(ns-L3drop.rank()),int(nt-L4drop.rank())]}})

print(json.dumps({{
 "slots":slot_rows,"profiles":profiles,
 "arithmetic_sum_ranks":[int(sum_left.rank()),int(sum_right.rank())],
 "occurrence_span_ranks":[int(ML.rank()),int(MR.rank())],
 "fold_rank_losses":[int(ML.rank()-sum_left.rank()),int(MR.rank()-sum_right.rank())],
 "endpoint_correction_images_equal":bool(Dimages[0].column_space()==Dimages[-1].column_space()),
 "endpoint_left_images_equal":bool(lefts[0].column_space()==lefts[-1].column_space()),
 "relation_hodge":{{
  "Gram_positive":[bool(G3.is_positive_definite()),bool(G4.is_positive_definite())],
  "laplacian_ranks":[int(L3.rank()),int(L4.rank())],
  "harmonic_dimensions":[int(H3.ncols()),int(H4.ncols())],
  "laplacian_traces":[qstr(L3.trace()),qstr(L4.trace())],
  "characteristic_factors":{{"degree_3":char_factors(L3),"degree_4":char_factors(L4)}},
  "projector_identities":[bool(P3*P3==P3),bool(P4*P4==P4),
                          bool(G3*P3==P3.transpose()*G3),bool(G4*P4==P4.transpose()*G4)],
  "rotation_preserves_harmonic_spaces":[bool(P3*R3rot==R3rot*P3),bool(P4*R4rot==R4rot*P4)],
 }},
 "factorizations":factor_rows,
 "moment_path":{{
  "endpoint_transgression":[bool(sum_left==T3),bool(sum_right==T4)],
  "source_is_negative_relation_laplacian":bool(sum_left==-L3),
  "target_is_relation_laplacian":bool(sum_right==L4 or sum_right==-L4),
  "harmonic_compressions_zero":[bool(P3*sum_left*P3==0),bool(P4*sum_right*P4==0)],
  "source_kills_harmonics":bool(sum_left*H3==0),
  "Hodge_block_ranks":{{"degree_3":block_rank_profile(sum_left,G3,H3,C3),
                         "degree_4":block_rank_profile(sum_right,G4,H4,C4)}},
 }},
 "compressed_arrows":compressed,
 "cross_slot_forward_difference_ranks":[
   int((compressed_forward[s]-compressed_forward[0]).rank()) for s in range(7)],
 "reverse_leakage":{{
  "slot_ranks":[int(L.rank()) for L in leakages],
  "stack_rank":int(Lambda.rank()),"kernel_dimension":int(Lambda.right_kernel().dimension()),
  "cokernel_dimension":int(Lambda.nrows()-Lambda.rank()),
 }},
 "strict_pruning":{{"without_rotation":strict_pruning(False),"with_rotation":strict_pruning(True)}},
 "weighted_kernel":{{
  "weight_positive":bool(Cweight.is_positive_definite()),
  "weighted_ranks":[int(L3_weighted.rank()),int(L4_weighted.rank())],
  "same_kernels":[bool(L3_weighted.right_kernel()==L3.right_kernel()),
                  bool(L4_weighted.right_kernel()==L4.right_kernel())],
 }},
 "metric_obstruction":{{
  "common_Hermitian":{{"symmetric_variables":28,"symmetric_rank":int(Mcs.rank()),
                         "skew_variables":21,"skew_rank":int(Mck.rank()),
                         "central_augmented_rank":int(Mcs.augment(matrix(QQ,[I3vec,I4vec]).transpose()).rank())}},
  "independent_Hermitian_pair":{{"symmetric_variables":56,"symmetric_rank":int(Mis.rank()),
                                  "skew_variables":42,"skew_rank":int(Mik.rank()),
                                  "central_augmented_rank":int(Mis.augment(matrix(QQ,[I3vec,I4vec]).transpose()).rank())}},
 }},
 "hostile_controls":{{
  "Euclidean_target_harmonic_dimension":int(H4_euclidean.ncols()),
  "Euclidean_forward_leakage_ranks":[int(((identity_matrix(QQ,nt)-P4_euclidean)*U*H3).rank()) for U in Us],
  "drop_slot_harmonic_dimensions":drop_rows,
 }},
}},sort_keys=True))
'''
    run = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"),
                         input=source, text=True, capture_output=True,
                         check=False, timeout=900)
    if run.returncode:
        raise RuntimeError(run.stderr[-6000:] + run.stdout[-2000:])
    return json.loads(run.stdout.strip().splitlines()[-1])


def _factor_set(rows):
    return {(tuple(row["coefficients"]), row["multiplicity"]) for row in rows}


def build(write=False):
    boundary = load("theory224-boundary.json")
    deep = load("theory224-deep-checks.json")
    data = sage_analysis()
    profiles = {row["name"]: row for row in data["profiles"]}
    hodge = data["relation_hodge"]
    moment = data["moment_path"]
    leakage = data["reverse_leakage"]
    pruning = data["strict_pruning"]
    metric = data["metric_obstruction"]
    hostiles = data["hostile_controls"]
    result = seal({
        "schema": "Theory225-addressed-relation-harmonic-receiver-v2",
        "parents": {"relative_boundary": boundary["digest"], "deep_attack": deep["digest"]},
        "occurrence_receiver": {
            "definition": {
                "degree_one": "one generator for each independent column of every addressed residual occurrence",
                "degree_zero": "the common ambient Gram carrier",
                "boundary": "the occurrence generator's exact ambient residual vector",
                "metric": "standard metric on generators and G_3(4) or G_4(4) on ambient states",
                "adjoint": "partial_1^dagger=partial_1^T G_0",
                "laplacians": ["Delta_1=partial_1^dagger partial_1", "Delta_0=partial_1 partial_1^dagger"],
                "scope": "two-term x=4 addressed receiver; not the conjecture's native geometric complex",
            },
            "slot_profile": data["slots"], "complexes": data["profiles"],
            "harmonic_theorem": (
                "The seven rank-one native/dagger correction occurrences form a 7->12 complex "
                "of rank six with (b1,b0)=(1,6). The left moment complex has the same profile. "
                "The fourteen-generator right moment complex maps to dimension 55 with rank eleven "
                "and (b1,b0)=(3,44). Their direct sum has rank seventeen and (b1,b0)=(4,50)."),
            "fold_comparison": {
                "arithmetic_sum_ranks": data["arithmetic_sum_ranks"],
                "occurrence_span_ranks": data["occurrence_span_ranks"],
                "rank_losses": data["fold_rank_losses"],
                "statement": "The sum fold loses three right-hand image directions; the occurrence complex retains them.",
            },
            "endpoint_relation": {
                "correction_images_equal": data["endpoint_correction_images_equal"],
                "left_images_equal": data["endpoint_left_images_equal"],
                "meaning": "the one-dimensional left syzygy is the addressed endpoint identification, not zero data",
            },
        },
        "relation_hodge_receiver": {
            "definition": {
                "arrows": "E_s=U_s-N_s^dagger, D_s=E_s^dagger=A_s-N_s",
                "laplacians": "L_3=sum_s D_sE_s and L_4=sum_s E_sD_s",
                "harmonics": "H_i=ker L_i with the positive x=4 Gram metrics",
                "compression": "P_i is the Gram-orthogonal projector onto H_i",
            },
            **hodge, "Hodge_splittings": {"degree_3": [6, 6], "degree_4": [51, 4]},
            "weighted_kernel_lemma": {
                "general_statement": (
                    "For every positive-definite slot metric C, the quadratic relation energies "
                    "have kernels intersection ker E_s and intersection ker D_s."),
                "exact_nondiagonal_control": data["weighted_kernel"],
            },
        },
        "slotwise_factorizations": data["factorizations"],
        "moment_path": {
            "family": "F_s(t)=M_s+tE_s/2, with M_s=(U_s+N_s^dagger)/2",
            "identity": "mu(+1)-mu(-1)=(sum(M^dagger E+DM),-sum(MD+EM^dagger))",
            **moment,
            "interpretation": (
                "The source residual is exactly minus relation energy; the target is a relation-decorated "
                "Leibniz boundary with genuine harmonic/correction leakage."),
        },
        "compressed_common_arrows": {
            "slots": data["compressed_arrows"],
            "cross_slot_difference_ranks_from_slot_zero": data[
                "cross_slot_forward_difference_ranks"],
            "theorem": (
                "For each of the seven addressed slots, the compressed native cup equals its "
                "compressed dagger counterpart. In the same slot, compressed caps agree with "
                "their Gram adjoints and compressed-cap after cup equals 4I. No cross-slot "
                "equality is asserted."),
            "guard": "compression is metric-dependent and is not a native restriction of the reverse arrows",
        },
        "reverse_leakage_cone": {
            **leakage, "map": "Lambda:H_4 -> (H_3^perp)^7",
            "two_term_homology": [leakage["kernel_dimension"], leakage["cokernel_dimension"]],
        },
        "strict_common_subrepresentation": pruning,
        "metric_repair_obstruction": {
            **metric,
            "conclusion": (
                "The common 49-parameter and independent 98-parameter Hermitian moment-defect maps "
                "are injective; no nonzero positive full-carrier arrow metric repairs this comparison."),
        },
        "hostile_controls": hostiles,
        "authority_split": {
            "algebraic": ["midpoint transgression", "weighted-kernel lemma",
                          "zero harmonic compression", "compressed-adjoint formula"],
            "finite_exact_x4": ["ranks and characteristic polynomials", "forward invariance and leakage",
                                "strict pruning", "Hermitian injectivity", "hostile controls"],
            "not_formalized": "Sage exact rational computations are not Lean kernel proofs",
        },
        "benchmark_delta": {
            "client": "categorical-kahler",
            "advance": "bounded RelationHarmonicCompression and ReverseLeakageCone(14,5)",
            "hard_discharges": [],
            "partial_routes": ["same bounded harmonic subcarrier",
                               "slotwise native/dagger-coincident compressed arrows"],
            "named_blocker": "rank-six reverse leakage in every addressed slot",
            "next_input": "a source-licensed native harmonic projection or a theorem killing the leakage cone",
        },
        "not_claimed": ["Kähler conjecture", "native geometric arrow", "full off-diagonal response",
                        "nonlinear moment correspondence", "all-degree harmonic receiver",
                        "universal completion or all-Hilbert comparison"],
        "automatic_promotions": 0,
    })

    expected_l3 = {
        (("0", "1"), 6), (("-10/3", "1"), 1), (("-4/3", "1"), 3),
        (("80/9", "-20/3", "1"), 1),
    }
    expected_l4 = {
        (("0", "1"), 51), (("-7", "1"), 1), (("-1", "1"), 1),
        (("7/2", "-6", "1"), 1),
    }
    checks = {
        "seven_addressed_slots": len(data["slots"]) == 7,
        "slot_rank_profile": all(row["correction_rank"] == 1 and row["left_rank"] == 1
                                  and row["right_rank"] == 2 for row in data["slots"]),
        "correction_homology_profile": [profiles["native-dagger-correction"][key]
                                         for key in ("boundary_rank", "betti_1", "betti_0")] == [6, 1, 6],
        "left_homology_profile": [profiles["left-moment-occurrences"][key]
                                   for key in ("boundary_rank", "betti_1", "betti_0")] == [6, 1, 6],
        "right_homology_profile": [profiles["right-moment-occurrences"][key]
                                    for key in ("boundary_rank", "betti_1", "betti_0")] == [11, 3, 44],
        "combined_homology_profile": [profiles["two-sided-moment-occurrences"][key]
                                       for key in ("boundary_rank", "betti_1", "betti_0")] == [17, 4, 50],
        "all_occurrence_Hodge_balances": all(row["Hodge_rank_balance"] for row in data["profiles"]),
        "three_direction_fold_loss": data["fold_rank_losses"] == [0, 3],
        "endpoint_relation_visible": data["endpoint_correction_images_equal"] and data["endpoint_left_images_equal"],
        "positive_Gram_metrics": hodge["Gram_positive"] == [True, True],
        "relation_laplacian_ranks": hodge["laplacian_ranks"] == [6, 4],
        "harmonic_dimensions": hodge["harmonic_dimensions"] == [6, 51],
        "relation_laplacian_traces": hodge["laplacian_traces"] == ["14", "14"],
        "degree3_characteristic_polynomial": _factor_set(hodge["characteristic_factors"]["degree_3"]) == expected_l3,
        "degree4_characteristic_polynomial": _factor_set(hodge["characteristic_factors"]["degree_4"]) == expected_l4,
        "orthogonal_projectors": all(hodge["projector_identities"]),
        "rotation_preserves_harmonics": all(hodge["rotation_preserves_harmonic_spaces"]),
        "slotwise_relation_factorizations": all(
            all(row[key] for key in ("relation_adjoint", "source_is_negative_relation_laplacian",
                                     "target_Leibniz_factorization", "cup_Gram_isometry",
                                     "native_cap_cup", "adjoint_cap_cup", "relation_kills_cup"))
            for row in data["factorizations"]),
        "moment_endpoint_transgression": all(moment["endpoint_transgression"]),
        "source_is_negative_relation_energy": moment["source_is_negative_relation_laplacian"],
        "target_not_naive_relation_laplacian": not moment["target_is_relation_laplacian"],
        "harmonic_compressions_vanish": all(moment["harmonic_compressions_zero"]),
        "source_residual_kills_harmonics": moment["source_kills_harmonics"],
        "moment_Hodge_block_profiles": moment["Hodge_block_ranks"] == {
            "degree_3": [[0, 0], [0, 6]], "degree_4": [[0, 4], [4, 4]]},
        "compressed_slotwise_scaled_dagger_arrows": all(
            row["U_forward_leakage_rank"] == row["W_forward_leakage_rank"] == 0
            and row["native_dagger_forward_coincident"] and row["compressed_caps_equal"]
            and row["compressed_is_Gram_adjoint"] and row["compressed_cap_cup_scalar"]
            for row in data["compressed_arrows"]),
        "distinct_slots_not_conflated": data["cross_slot_forward_difference_ranks"][0] == 0
            and all(rank in (5, 6) for rank in data["cross_slot_forward_difference_ranks"][1:]),
        "native_reverse_leakage": all(
            row["native_cap_reverse_leakage_rank"] == 6
            and row["Gram_adjoint_reverse_leakage_rank"] == 6 for row in data["compressed_arrows"]),
        "leakage_cone_profile": leakage["slot_ranks"] == [6] * 7
            and [leakage["stack_rank"], leakage["kernel_dimension"], leakage["cokernel_dimension"]] == [37, 14, 5],
        "strict_pruning_profile": pruning["without_rotation"]["terminal_dimensions"] == [0, 4]
            and pruning["with_rotation"]["terminal_dimensions"] == [0, 3],
        "positive_weight_kernel_stability": data["weighted_kernel"]["weight_positive"]
            and data["weighted_kernel"]["weighted_ranks"] == [6, 4]
            and all(data["weighted_kernel"]["same_kernels"]),
        "common_Hermitian_metric_injective": metric["common_Hermitian"] == {
            "symmetric_variables": 28, "symmetric_rank": 28,
            "skew_variables": 21, "skew_rank": 21, "central_augmented_rank": 30},
        "independent_Hermitian_pair_injective": metric["independent_Hermitian_pair"] == {
            "symmetric_variables": 56, "symmetric_rank": 56,
            "skew_variables": 42, "skew_rank": 42, "central_augmented_rank": 58},
        "Euclidean_metric_erasure_fails": hostiles["Euclidean_target_harmonic_dimension"] == 51
            and hostiles["Euclidean_forward_leakage_ranks"] == [2] * 7,
        "drop_slot_control": [row["harmonic_dimensions"] for row in hostiles["drop_slot_harmonic_dimensions"]]
            == [[6, 51], [7, 51], [7, 51], [7, 52], [7, 51], [7, 51], [6, 51]],
        "benchmark_hard_state_unchanged": not result["benchmark_delta"]["hard_discharges"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory225-relation-harmonic-panel-v2",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory225-harmonic.json", result)
        write_json(ROOT / "theory225-harmonic-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "checks": panel["check_count"],
        "occurrence_fold": result["occurrence_receiver"]["fold_comparison"],
        "relation_harmonics": result["relation_hodge_receiver"]["harmonic_dimensions"],
        "leakage_cone": result["reverse_leakage_cone"]["two_term_homology"],
        "metric_obstruction": result["metric_repair_obstruction"]["conclusion"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
