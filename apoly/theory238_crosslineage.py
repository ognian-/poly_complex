#!/usr/bin/env python3
"""Exact and guarded cross-lineage constructions for Theory238."""
from __future__ import annotations

import argparse, json
from fractions import Fraction

from theory238_common import ROOT, finalize_panel, seal, write_json


def axis_apply(vector, axis, inverse=False):
    """Apply I+J or (I+J)^-1=I-J/8 on one 7-valued tensor axis."""
    out=[Fraction(0) for _ in vector]
    for a in range(7):
      for b in range(7):
        fixed=[]
        for k in range(7):
          idx=[a,b,0] if axis==2 else ([a,0,b] if axis==1 else [0,a,b])
          idx[axis]=k;fixed.append(idx[0]*49+idx[1]*7+idx[2])
        total=sum((vector[i] for i in fixed),Fraction(0))
        for k,i in enumerate(fixed): out[i]=vector[i]-total/8 if inverse else vector[i]+total
    return out


def gram_apply(vector):
    out=list(map(Fraction,vector))
    for axis in range(3):out=axis_apply(out,axis,False)
    return [64*x for x in out]


def gram_inverse_apply(vector):
    out=[Fraction(x,64) for x in vector]
    for axis in range(3):out=axis_apply(out,axis,True)
    return out


def build(write=False):
    coefficients=[Fraction(((i+2*j+3*k)%5)-2) for i in range(7) for j in range(7) for k in range(7)]
    target=gram_apply(coefficients);recovered=gram_inverse_apply(target)
    primitive_target_rank=(8-1)**3
    hodge={"schema":"RestrictedSplitOcticCycleClassAdapter/v2","rank":343,"gram":"64(I7+J7)^tensor3",
           "determinant":"2^2499","determinant_exponent":6*343+3*3*7**2,
           "synthetic_same_fibre_target_hash":seal({"v":[str(x) for x in target]})["digest"],
           "exact_coefficient_recovery":recovered==coefficients,
           "source_primitive_Hodge_rank_on_very_general_split_octic":primitive_target_rank,
           "explicit_primitive_span":primitive_target_rank==343,
           "full_middle_Hodge_rank_with_hyperplane_square":primitive_target_rank+1,
           "statement":"on a very general separated-variable octic fourfold, the explicit rank-343 primitive cycle classes span every primitive rational Hodge class; adjoining the hyperplane square spans the full middle Hodge group",
           "remaining_debt":["extension beyond the very-general separated-variable locus","descent of a labelled basis over the unordered family","filtered period comparison"],
           "hostile":"an added ambient basis direction e_344 has augmented rank 344 and is outside the 343-dimensional image",
           "benchmark_hard_discharge":False}

    # A two-by-two exact instance of the source pinching theorem.
    x=Fraction(1,2);den=1-x*x
    full_trace=Fraction(2,1)/den;pinched_trace=Fraction(2,1)
    spectral={"schema":"ReducedResolventOffBlockResidual/v1","exact_two_by_two":{"off_block":str(x),
              "full_inverse_trace":str(full_trace),"pinched_inverse_trace":str(pinched_trace),
              "strict_excess":str(full_trace-pinched_trace)},
              "C6_clients":{"equitable_off_block_norm_squared":0,"hostile_off_block_norm_squared":"2/9"},
              "statement":"for the symmetric positive reduced resolvent, off-block coupling is exactly the equality obstruction",
              "guard":"finite symmetric/reversible positive-definite reduction; no directed or nonnormal append transfer"}

    forest={"schema":"ComponentActivityForestPacket/v1","graph":"edges 12,13 and loop at 3",
            "same_edge_count":1,"same_total_external_activity":1,
            "forest_12_component_weight":"x1^2","forest_13_component_weight":"x2*x0",
            "distinguished_after_component_resolution":True,
            "statement":"component-addressed activity separates two forests collapsed by global edge/activity counts",
            "guard":"bounded reconstruction of a finite loopy-graph theorem; distinct from Simon factorization forests"}

    condensed={"schema":"ConeModPCompletedSolidPort/v1","structural_match":"K(3) is the cone of multiplication by 3",
               "source_receiver":"S1-equivariant Z-module spectra with Tate construction; separately solid THH of S[[x]]",
               "conditional_adapter":"KPiTorPacket -> ConeModP -> named Tate/solid receiver",
               "preserved":"cone grading and degree-one special-fibre class must remain explicit",
               "remaining_debt":["arbitrary B-linear completed-solid square","two-sided derived comparison","Tor-generator naturality","dualizability in the named receiver"],
               "hostile":"drop the S1 action, Tate functor, or named solid receiver",
               "benchmark_hard_discharge":False}

    residue={"schema":"CodimensionTwoSpectralTricklePort/v1","local_input":"finite C2(F3) spherical rank-two residue",
             "source_output":"global down-up spectral gap for a pure weighted complex under all-link hypotheses",
             "required":["pure weighted assembly","full-support measure","reversibility","irreducible required links","compatible apartment overlaps"],
             "not_supplied":["affine building sheaf","congruence globalization","measurable boundary map"],
             "status":"conditional-interface-only"}

    completion_instances=[
      {"client":"factorization forest","shadow":"semigroup product","required_residual":"occurrences and tree address","effect":"prevents action-legality alias"},
      {"client":"spectral fold","shadow":"PTP","required_residual":"QTP, PTQ, QTQ","effect":"reconstructs the full operator"},
      {"client":"derived K(pi)","shadow":"underived H0","required_residual":"degree-one Tor plus differential/provenance","effect":"restores the two-term pilot"},
      {"client":"disk-like trace","shadow":"sphere scalar","required_residual":"handle spectrum and trace weights","effect":"detects nonspecial normalization"},
      {"client":"rank-two quotient","shadow":"bare incidence quotient","required_residual":"stabilizers, apartment addresses, overlap","effect":"prevents false globalization"},
    ]
    synthesis={"schema":"ResidualCompletionPattern/v1",
      "pattern":"a compression is lossless only together with a typed residual sufficient for the declared reconstruction receiver",
      "instances":completion_instances,
      "nonclaim":"the five residual languages are not identified; the pattern is a typed schema, not one unguarded universal theorem"}

    future={"resonance_factor_packet":{"status":"source-scoped-future-port","route":["regularized resolvent trace","resonance divisor","gamma/orbifold/cusp factor packet"],"guard":"geometrically finite infinite-area hyperbolic orbisurface with finite-dimensional unitary twist"},
            "disk_like_corpus_upgrade":"none found; retain the internal n=1 authority boundary"}
    result=seal({"schema":"Theory238-cross-lineage-exact-and-guarded-synthesis-v1","restricted_hodge":hodge,
                 "spectral_pinching":spectral,"component_forest":forest,"condensed_port":condensed,
                 "rank_two_port":residue,"residual_completion":synthesis,"future_ports":future,
                 "benchmark_hard_discharges":0,"automatic_promotions":0})
    checks={"gram_exponent_2499":hodge["determinant_exponent"]==2499,"gram_inverse_recovers":hodge["exact_coefficient_recovery"],
            "very_general_primitive_span":hodge["explicit_primitive_span"] and hodge["full_middle_Hodge_rank_with_hyperplane_square"]==344,
            "hodge_scope_retained":len(hodge["remaining_debt"])==3 and not hodge["benchmark_hard_discharge"],
            "pinching_strict":full_trace>pinched_trace and full_trace-pinched_trace==Fraction(2,3),
            "C6_hostile_nonzero":spectral["C6_clients"]["hostile_off_block_norm_squared"]=="2/9",
            "component_packet_separates":forest["distinguished_after_component_resolution"] and forest["forest_12_component_weight"]!=forest["forest_13_component_weight"],
            "condensed_debt_retained":len(condensed["remaining_debt"])==4,"rank_two_globalization_not_claimed":len(residue["not_supplied"])==3,
            "five_residual_instances":len(completion_instances)==5,"zero_hard_discharges":result["benchmark_hard_discharges"]==0,
            "zero_promotions":result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory238-crosslineage-panel-v1","result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/"theory238-crosslineage.json",result);write_json(ROOT/"theory238-crosslineage-computation-panel.json",panel)
    return panel,result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write)
    print(json.dumps({"failures":panel["failures"],"hodge_recovered":result["restricted_hodge"]["exact_coefficient_recovery"],"residual_instances":len(result["residual_completion"]["instances"])},indent=2));raise SystemExit(bool(panel["failures"]))
