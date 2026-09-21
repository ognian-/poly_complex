#!/usr/bin/env python3
"""Exact 24-address relation-Dirac and receiver trilemma for Theory227."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory224_boundary import carrier_payload, transition_payload
from theory227_common import ROOT, finalize_panel, load, seal, write_json


def sage_analysis():
    carriers = [carrier_payload(n) for n in (3, 4)]
    transition = transition_payload(3)
    source = f'''import json
from sage.all import QQ, matrix, identity_matrix, block_matrix
carriers={carriers!r}; transition={transition!r}; x=QQ(4)

def gram(packet): return matrix(QQ,[[x**e for e in row] for row in packet["gram_exponents"]])
def rotation(packet):
 R=matrix(QQ,len(packet["basis"]),len(packet["basis"]),0)
 for column,row in enumerate(packet["rotation"]): R[row,column]=1
 return R
def image_basis(M): return M.column_space().basis_matrix().transpose()
def intersection(A,B): return A.column_space().intersection(B.column_space()).basis_matrix().transpose()
def preimage(F,T,S):
 K=(F*S).augment(-T).right_kernel().basis_matrix().transpose(); C=K[:S.ncols(),:]
 return S*image_basis(C) if C.rank() else matrix(QQ,S.nrows(),0)
def projector(H,G): return H*(H.transpose()*G*H).inverse()*H.transpose()*G
def coordinates(H,G): return (H.transpose()*G*H).inverse()*H.transpose()*G
def zero(r,c): return matrix(QQ,r,c,0)

G3,G4=map(gram,carriers); R3,R4=map(rotation,carriers)
ns=len(transition["source"]); nt=len(transition["target"])
seed=transition["slots"][0]
U0=zero(nt,ns); N0=zero(ns,nt)
for row,column in seed["cup"]: U0[row,column]=1
for row,column,loops in seed["cap"]: N0[row,column]=x**loops

Us=[]; Ns=[]; As=[]; Ws=[]; Es=[]; Ds=[]; Ms=[]; Mds=[]
for t in range(24):
 U=R4**t*U0*R3**(-t); N=R3**t*N0*R4**(-t)
 A=G3.inverse()*U.transpose()*G4; W=G4.inverse()*N.transpose()*G3
 E=U-W; D=A-N; M=(U+W)/2; Md=(A+N)/2
 Us.append(U); Ns.append(N); As.append(A); Ws.append(W)
 Es.append(E); Ds.append(D); Ms.append(M); Mds.append(Md)

L3=sum((D*E for D,E in zip(Ds,Es)),zero(ns,ns))
L4=sum((E*D for E,D in zip(Es,Ds)),zero(nt,nt))
H3=L3.right_kernel().basis_matrix().transpose(); H4=L4.right_kernel().basis_matrix().transpose()
P3=projector(H3,G3); P4=projector(H4,G4); Q3=identity_matrix(QQ,ns)-P3
C3=image_basis(L3); Cleft=(C3.transpose()*G3*C3).inverse()*C3.transpose()*G3

# Native occurrence complexes: honest two-term differentials with the relation
# defects as their only nonzero boundary.
B3=block_matrix(QQ,len(Es),1,[[E] for E in Es])
B4=block_matrix(QQ,len(Ds),1,[[D] for D in Ds])

# The 24 cap leakage and its maximal cap-safe harmonic core.
leaks=[Cleft*Q3*N*H4 for N in Ns]
Lambda=block_matrix(QQ,len(leaks),1,[[L] for L in leaks])
safe_coordinates=Lambda.right_kernel().basis_matrix().transpose()
Safe=H4*safe_coordinates

# Full nonlinear endpoint transgression as a signed odd anticommutator.
T3=sum((Md*E+D*M for Md,E,D,M in zip(Mds,Es,Ds,Ms)),zero(ns,ns))
T4=-sum((M*D+E*Md for M,D,E,Md in zip(Ms,Ds,Es,Mds)),zero(nt,nt))
Qfamily=[]; Mfamily=[]
for E,D,M,Md in zip(Es,Ds,Ms,Mds):
 Qfamily.append(block_matrix(QQ,[[zero(ns,ns),D],[E,zero(nt,nt)]]))
 Mfamily.append(block_matrix(QQ,[[zero(ns,ns),Md],[M,zero(nt,nt)]]))
curvature=sum((Q*Q for Q in Qfamily),zero(ns+nt,ns+nt))
J=block_matrix(QQ,[[identity_matrix(QQ,ns),zero(ns,nt)],
                    [zero(nt,ns),-identity_matrix(QQ,nt)]])
moment=J*sum((Q*M+M*Q for Q,M in zip(Qfamily,Mfamily)),zero(ns+nt,ns+nt))

# Universal nilpotentization of each curved address.  It is canonical and
# equivariant, but exact/contractible, so it is a formal completion rather
# than the desired harmonic receiver.
nilpotent=[]
for Q in Qfamily:
 Dhat=block_matrix(QQ,[[Q,-Q*Q],[identity_matrix(QQ,ns+nt),-Q]])
 nilpotent.append({{"square_zero":bool(Dhat*Dhat==0),"rank":int(Dhat.rank()),
                    "kernel":int(Dhat.right_kernel().dimension()),
                    "homology_dimension":int(Dhat.right_kernel().dimension()-Dhat.rank())}})

def strict_pruning():
 S3,S4=H3,H4; rounds=[]
 for step in range(20):
  before=[int(S3.ncols()),int(S4.ncols())]
  for F in Us+Ws: S3=intersection(S3,preimage(F,S4,S3))
  for F in As+Ns: S4=intersection(S4,preimage(F,S3,S4))
  S3=intersection(S3,preimage(R3,S3,S3)); S4=intersection(S4,preimage(R4,S4,S4))
  after=[int(S3.ncols()),int(S4.ncols())]; rounds.append({{"before":before,"after":after}})
  if after==before: break
 return {{"rounds":rounds,"terminal_dimensions":[int(S3.ncols()),int(S4.ncols())]}}

# Smallest full native arrow closure containing the harmonic pair.
S3,S4=H3,H4; closure=[]
for step in range(10):
 before=[int(S3.ncols()),int(S4.ncols())]
 for N,A in zip(Ns,As): S3=image_basis(S3.augment(N*S4).augment(A*S4))
 for U,W in zip(Us,Ws): S4=image_basis(S4.augment(U*S3).augment(W*S3))
 S3=image_basis(S3.augment(R3*S3)); S4=image_basis(S4.augment(R4*S4))
 after=[int(S3.ncols()),int(S4.ncols())]; closure.append({{"before":before,"after":after}})
 if after==before: break

safe_cup_quotients=[int(Safe.augment(U*H3).rank()-Safe.ncols()) for U in Us]
result={{
 "orbit":{{
   "size":24,"cup_unique":len({{str(U) for U in Us}}),"cap_unique":len({{str(N) for N in Ns}}),
   "closes":[bool(R4*Us[-1]*R3.inverse()==Us[0]),bool(R3*Ns[-1]*R4.inverse()==Ns[0])],
   "relation_adjoint_all":all(D==G3.inverse()*E.transpose()*G4 for D,E in zip(Ds,Es)),
   "cup_cap_scalar_all":all(N*U==x*identity_matrix(QQ,ns) for N,U in zip(Ns,Us)),
   "relation_kills_cup_all":all(D*U==0 for D,U in zip(Ds,Us)),
 }},
 "occurrence_complexes":{{
   "source":{{"dimensions":[ns,24*nt],"boundary_rank":int(B3.rank()),
              "H0":int(ns-B3.rank()),"H1":int(24*nt-B3.rank())}},
   "target":{{"dimensions":[nt,24*ns],"boundary_rank":int(B4.rank()),
              "H0":int(nt-B4.rank()),"H1":int(24*ns-B4.rank())}},
   "kernels_equal_harmonics":[bool(B3.right_kernel()==H3.column_space()),
                               bool(B4.right_kernel()==H4.column_space())],
 }},
 "curved_relation_Dirac":{{
   "carrier_dimension":ns+nt,"address_count":24,
   "aggregate_curvature_ranks":[int(L3.rank()),int(L4.rank())],
   "aggregate_curvature_kernel":int(curvature.right_kernel().dimension()),
   "curvature_is_nonzero":bool(curvature!=0),
   "rotation_covariance":all(
      block_matrix(QQ,[[R3,zero(ns,nt)],[zero(nt,ns),R4]])*Qfamily[t]
      *block_matrix(QQ,[[R3,zero(ns,nt)],[zero(nt,ns),R4]]).inverse()==Qfamily[(t+1)%24]
      for t in range(24)),
 }},
 "nonlinear_moment":{{
   "signed_anticommutator_identity":bool(moment==block_matrix(QQ,[[T3,zero(ns,nt)],[zero(nt,ns),T4]])),
   "source_is_negative_curvature":bool(T3==-L3),
   "target_is_signed_curvature":bool(T4==L4 or T4==-L4),
   "block_ranks":[int(T3.rank()),int(T4.rank())],
   "harmonic_compressions_zero":[bool(P3*T3*P3==0),bool(P4*T4*P4==0)],
   "target_harmonic_leakage_rank":int(((identity_matrix(QQ,nt)-P4)*T4*H4).rank()),
   "safe_core_image_rank":int((T4*Safe).rank()),
 }},
 "cap_safe_core":{{
   "leakage_map_dimensions":[int(Lambda.ncols()),int(Lambda.nrows())],
   "leakage_rank":int(Lambda.rank()),"dimension":int(Safe.ncols()),
   "leakage_cokernel_dimension":int(Lambda.nrows()-Lambda.rank()),
   "minimal_image_carrier_dimension":int(Lambda.rank()),
   "formal_acyclic_completion":{{"added_domain":int(Lambda.nrows()-Lambda.rank()),
                                  "added_codomain":int(Lambda.ncols()-Lambda.rank()),
                                  "square_matrix_dimension":int(Lambda.ncols()+Lambda.nrows()-Lambda.rank())}},
   "rotation_invariant":bool(Safe.augment(R4*Safe).rank()==Safe.ncols()),
   "all_caps_land_in_H3":all(Q3*N*Safe==0 for N in Ns),
   "cup_quotient_ranks":safe_cup_quotients,
   "all_cups_land_in_safe_core":all(value==0 for value in safe_cup_quotients),
 }},
 "strict_native_subreceiver":strict_pruning(),
 "native_arrow_closure":{{"rounds":closure,"terminal_dimensions":[int(S3.ncols()),int(S4.ncols())]}},
 "universal_nilpotentization":{{
   "all_square_zero":all(row["square_zero"] for row in nilpotent),
   "rank_profile":sorted(set(row["rank"] for row in nilpotent)),
   "kernel_profile":sorted(set(row["kernel"] for row in nilpotent)),
   "homology_profile":sorted(set(row["homology_dimension"] for row in nilpotent)),
 }},
}}
print(json.dumps(result,sort_keys=True))
'''
    run = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"),
                         input=source, text=True, capture_output=True,
                         check=False, timeout=1800)
    if run.returncode:
        raise RuntimeError(run.stderr[-8000:] + run.stdout[-2000:])
    return json.loads(run.stdout.strip().splitlines()[-1])


def build(write=False):
    exact = sage_analysis()
    prior = load("theory226-harmonic-extension.json")
    result = seal({
        "schema": "Theory227-24-address-harmonic-receiver-audit-v2",
        "parent": prior["digest"], "parameter": "x=4", "coefficients": "QQ",
        "exact": exact,
        "receiver_theorem": {
            "positive": "The registered cup/cap matrices, their Gram adjoints, and all 24 rotation addresses define an exact curved relation-Dirac family. Its aggregate curvature has kernel H3 direct-sum H4, and the full nonlinear endpoint moment is exactly its signed odd anticommutator with the midpoint family.",
            "honest_chain_sector": "The stacked defect maps define honest algebraic two-term occurrence complexes with H0 dimensions (6,51), but their occurrence generators are freely introduced residual labels, not source DG generators, and native caps do not lift as homology-preserving maps on the full harmonic target.",
            "native_separator": "The all-address cap leakage has rank 39. Its maximal cap-safe harmonic core has dimension 12 and is rotation-invariant, but the native cups do not land in that core. Strict two-sided native pruning and full native closure are recorded separately.",
            "formal_completion": "Every curved address has a canonical square-zero doubled matrix [[Q,-Q^2],[1,-Q]], but it is acyclic and therefore a formal uncurving, not a native harmonic receiver.",
            "verdict": "The campaign constructs an exact moment-aware curved relation packet and occurrence complexes, while obstructing a same-carrier native harmonic receiver. None of the quotient, occurrence, formal-cone, modified-arrow, or dilation alternatives simultaneously has source license, native cups and caps, rotation, and the nonlinear moment.",
        },
        "source_license_verdict": {
            "status": "not supplied",
            "missing": ["vertex idempotents and fixed theta", "source relation or DG module with square/curvature law", "native action on auxiliary generators", "star compatibility", "positive-representation and universal-completion descent"],
            "bounded_obstruction": "Any same-carrier projector-natural arrow pair sends a six-dimensional source correction block into a four-dimensional target correction block, so its cap-cup composite cannot equal 4I on that block.",
        },
        "authority": "exact rational computation plus algebraic identities; source license and geometric/categorical realization remain open",
        "not_claimed": [
            "an ordinary differential on the 67-dimensional carrier",
            "a nontrivial same-carrier native harmonic chain receiver",
            "a source-licensed 24-address harmonic receiver",
            "geometric realization of the universal nilpotentization",
            "the categorical Kahler conjecture",
        ],
        "automatic_promotions": 0,
    })
    checks = {
        "twenty_four_unique_addresses": exact["orbit"]["cup_unique"] == exact["orbit"]["cap_unique"] == 24,
        "orbit_closes": all(exact["orbit"]["closes"]),
        "relation_adjoint": exact["orbit"]["relation_adjoint_all"],
        "occurrence_harmonics": exact["occurrence_complexes"]["kernels_equal_harmonics"] == [True, True],
        "harmonic_dimensions_6_51": [exact["occurrence_complexes"][side]["H0"] for side in ("source", "target")] == [6, 51],
        "curvature_nonzero_rank_6_4": exact["curved_relation_Dirac"]["aggregate_curvature_ranks"] == [6, 4]
            and exact["curved_relation_Dirac"]["curvature_is_nonzero"],
        "rotation_covariant": exact["curved_relation_Dirac"]["rotation_covariance"],
        "moment_anticommutator": exact["nonlinear_moment"]["signed_anticommutator_identity"],
        "source_moment_is_curvature": exact["nonlinear_moment"]["source_is_negative_curvature"],
        "target_moment_not_curvature": not exact["nonlinear_moment"]["target_is_signed_curvature"],
        "leakage_rank_39_safe_12": [exact["cap_safe_core"][key] for key in ("leakage_rank", "dimension")] == [39, 12],
        "leakage_completion_156": exact["cap_safe_core"]["leakage_map_dimensions"] == [51, 144]
            and exact["cap_safe_core"]["leakage_cokernel_dimension"] == 105
            and exact["cap_safe_core"]["formal_acyclic_completion"] == {
                "added_domain": 105, "added_codomain": 12, "square_matrix_dimension": 156},
        "safe_core_is_not_two_sided": exact["cap_safe_core"]["rotation_invariant"]
            and exact["cap_safe_core"]["all_caps_land_in_H3"]
            and not exact["cap_safe_core"]["all_cups_land_in_safe_core"],
        "full_native_closure": exact["native_arrow_closure"]["terminal_dimensions"] == [12, 55],
        "formal_uncurving_is_acyclic": exact["universal_nilpotentization"]["all_square_zero"]
            and exact["universal_nilpotentization"]["homology_profile"] == [0],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory227-harmonic-receiver-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory227-harmonic-receiver.json", result)
        write_json(ROOT / "theory227-harmonic-receiver-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "curvature": result["exact"]["curved_relation_Dirac"]["aggregate_curvature_ranks"],
                      "safe_core": result["exact"]["cap_safe_core"]["dimension"],
                      "strict": result["exact"]["strict_native_subreceiver"]["terminal_dimensions"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
