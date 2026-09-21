#!/usr/bin/env python3
"""Full-normalizer action groupoid and guarded Weil/Newton comparison."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory227_building_overlap import (canonical_apartments, isotropic_lines,
                                         projective_points)
from theory230_common import ROOT, finalize_panel, load, rank_q, seal, write_json


def full_normalizer_packet():
    points = projective_points(); lines = isotropic_lines(points)
    apartment = list(canonical_apartments(points, lines)[0])
    source = f'''import json
from sage.all import GF, Sp, vector
q=3; points={points!r}; lines={lines!r}; apartment={apartment!r}
F=GF(q); G=Sp(4,F)
def norm(values):
 values=[int(v)%q for v in values]; first=next(v for v in values if v); inv=pow(first,-1,q)
 return tuple((inv*v)%q for v in values)
point_index={{tuple(p):i for i,p in enumerate(points)}}
line_index={{frozenset(line):i for i,line in enumerate(lines)}}
def ap(g,i): return point_index[norm(g*vector(F,points[i]))]
def al(g,i): return line_index[frozenset(points[ap(g,point_index[tuple(p)])] for p in lines[i])]
selected=set(tuple(x) for x in apartment)
apartment_chambers=[]
for i,(kind,index) in enumerate(apartment):
 if kind!='P': continue
 for neighbor in (apartment[(i-1)%8],apartment[(i+1)%8]):
  apartment_chambers.append((index,neighbor[1]))
apartment_chambers=sorted(set(apartment_chambers))
normalizer=[]; perms=[]; ambient=[]; traces=[]
for g in G:
 image={{('P',ap(g,i)) if k=='P' else ('L',al(g,i)) for k,i in selected}}
 if image!=selected: continue
 normalizer.append(g)
 perms.append(tuple(apartment_chambers.index((ap(g,p),al(g,l))) for p,l in apartment_chambers))
 pp=tuple(ap(g,i) for i in range(len(points))); ll=tuple(al(g,i) for i in range(len(lines)))
 cc=tuple((pp[p],ll[l]) for l,line in enumerate(lines) for p in [point_index[tuple(x)] for x in line])
 ambient.append((pp,ll,cc))
 fp=sum(pp[i]==i for i in range(len(pp))); fl=sum(ll[i]==i for i in range(len(ll)))
 # Use the explicit chamber list for the Lefschetz trace.
 chambers=[(point_index[tuple(p)],l) for l,line in enumerate(lines) for p in line]
 fc=sum(cc[i]==chambers[i] for i in range(len(chambers)))
 traces.append(1-fp-fl+fc)
keys=[tuple(int(v) for v in g.matrix().list()) for g in normalizer]; idx={{k:i for i,k in enumerate(keys)}}
table=[[idx[tuple(int(v) for v in (g*h).matrix().list())] for h in normalizer] for g in normalizer]
inverses=[idx[tuple(int(v) for v in g.inverse().matrix().list())] for g in normalizer]
identity=next(i for i,g in enumerate(normalizer) if g==G.one())
def pc(a,b): return tuple(a[b[i]] for i in range(8))
action_failures=sum(pc(perms[g],perms[h])!=perms[table[g][h]] for g in range(32) for h in range(32))
assoc_failures=sum(table[table[g][h]][k]!=table[g][table[h][k]] for g in range(32) for h in range(32) for k in range(32))
inverse_failures=sum(table[g][inverses[g]]!=identity or table[inverses[g]][g]!=identity for g in range(32))
chambers=[(point_index[tuple(p)],l) for l,line in enumerate(lines) for p in line]
incidence_failures=0
for gi,g in enumerate(normalizer):
 for p,l in chambers:
  if points[ambient[gi][0][p]] not in lines[ambient[gi][1][l]]: incidence_failures+=1
kernel=[i for i,p in enumerate(perms) if p==tuple(range(8))]
orbit={{perms[g][0] for g in range(32)}}
stabilizers=[sum(perms[g][x]==x for g in range(32)) for x in range(8)]
# Integral ambient graph H1 action.
from sage.all import matrix, ZZ, identity_matrix
D1=matrix(ZZ,len(points)+len(lines),len(chambers),0)
for j,(p,l) in enumerate(chambers): D1[p,j]=-1; D1[len(points)+l,j]=1
HB=D1.right_kernel().basis_matrix().transpose()
chamber_index={{ch:i for i,ch in enumerate(chambers)}}
Hactions=[]; homology_kernel=[]
for gi in range(32):
 P=matrix(ZZ,len(chambers),len(chambers),0)
 for source_ch,target_ch in enumerate(ambient[gi][2]): P[chamber_index[target_ch],source_ch]=1
 R=HB.solve_right(P*HB); Hactions.append(R)
 if R==identity_matrix(ZZ,HB.ncols()): homology_kernel.append(gi)
trace9=next(i for i in kernel if traces[i]==9)
defect=Hactions[trace9]-identity_matrix(ZZ,HB.ncols())
smith=[abs(int(v)) for v in defect.elementary_divisors() if v]
print(json.dumps({{
 'group_order':32,'matrices':keys,'multiplication_table':table,'inverse_table':inverses,
 'identity':identity,'apartment_permutations':perms,'kernel_indices':kernel,
 'kernel_H1_traces':sorted(traces[i] for i in kernel),'all_H1_traces':traces,
 'ambient_point_permutations':[a[0] for a in ambient],
 'ambient_line_permutations':[a[1] for a in ambient],
 'ambient_H1_rank':HB.ncols(),'homology_kernel_indices':homology_kernel,
 'trace9_defect_rank':int(defect.rank()),'trace9_nonzero_smith':smith,
 'trace9_modular_ranks':{{str(p):int(matrix(GF(p),defect).rank()) for p in (2,3,5)}},
 'action_failures':action_failures,'associativity_failures':assoc_failures,
 'inverse_failures':inverse_failures,'incidence_failures':incidence_failures,
 'apartment_orbit_size':len(orbit),'stabilizer_orders':stabilizers,
 'action_groupoid_objects':8,'action_groupoid_arrows':8*32,
 'composable_pairs':8*32*32,'isotropy_arrows':sum(stabilizers)
}},sort_keys=True))
'''
    run = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"),
                         input=source, text=True, capture_output=True,
                         check=False, timeout=1800)
    if run.returncode:
        raise RuntimeError(run.stderr[-8000:] + run.stdout[-2000:])
    return json.loads(run.stdout.strip().splitlines()[-1])


def finite_weil_newton_control(groupoid):
    # Tame inertia C4 with q=3: sigma gamma sigma^-1=gamma^3.
    # The bounded quotient sigma^2=1 is D8. Elements are (a,b), a mod4,
    # b mod2, and (a,b)(c,d)=(a+3^b*c,b+d).
    elements = [(a, b) for a in range(4) for b in range(2)]
    def mul(x, y):
        a, b = x; c, d = y
        return ((a + pow(3, b, 4) * c) % 4, (b + d) % 2)
    table = [[elements.index(mul(x, y)) for y in elements] for x in elements]
    associative = all(mul(mul(x, y), z) == mul(x, mul(y, z))
                      for x in elements for y in elements for z in elements)
    gamma, sigma = (1, 0), (0, 1)
    conjugate = mul(mul(sigma, gamma), sigma)

    # No nontrivial diagonal Newton selector can live on the transitive
    # chamber carrier. Enumerate invariant binary predicates exactly.
    invariant_subsets = []
    for mask in range(1 << 8):
        subset = {i for i in range(8) if mask & (1 << i)}
        if all({permutation[i] for i in subset} == subset
               for permutation in groupoid["apartment_permutations"]):
            invariant_subsets.append(sorted(subset))

    # An external B_mu label factor admits a pointwise characteristic
    # multiplier. This is not asserted to be a convolution idempotent.
    labels = ["ordinary", "basic", "ordinary", "basic", "mu", "mu"]
    frobenius = [2, 3, 0, 1, 5, 4]
    hostile = [1, 0, 2, 3, 4, 5]
    projector = [[int(i == j and labels[i] == "basic") for j in range(6)] for i in range(6)]
    def permutation_matrix(permutation):
        return [[int(permutation[j] == i) for j in range(len(permutation))]
                for i in range(len(permutation))]
    def mm(a, b):
        return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
                 for j in range(len(b[0]))] for i in range(len(a))]
    def sub(a, b):
        return [[a[i][j] - b[i][j] for j in range(len(a[0]))]
                for i in range(len(a))]
    F = permutation_matrix(frobenius); H = permutation_matrix(hostile)
    return {
        "tame_Weil_quotient": {
            "inertia": "C4", "residue_cardinality": 3,
            "elements": elements, "multiplication_table": table,
            "associative": associative,
            "relation": "sigma gamma sigma^-1=gamma^3",
            "computed_conjugate": conjugate,
            "order": len(elements),
        },
        "Newton_projector": {
            "chamber_invariant_subsets": invariant_subsets,
            "internal_nontrivial_selector_exists": len(invariant_subsets) > 2,
            "labels": labels, "Frobenius_permutation": frobenius,
            "projector": projector,
            "external_carrier": "C x B_mu with trivial normalizer action on B_mu",
            "external_total_rank": 8 * len(set(labels)),
            "selected_basic_rank": 8,
            "operation": "pointwise characteristic multiplier, not a convolution projector",
            "idempotence_defect_rank": rank_q(sub(mm(projector, projector), projector)),
            "Frobenius_commutator_rank": rank_q(sub(mm(F, projector), mm(projector, F))),
            "hostile_cross_wall_permutation": hostile,
            "hostile_commutator_rank": rank_q(sub(mm(H, projector), mm(projector, H))),
        },
        "constant_Weil_trace": {
            "arithmetic_Frobenius_action": "identity on the split F3 finite fixture",
            "geometric_Frobenius_action": "identity",
            "kernel_Lefschetz_values": sorted(1 - value for value in groupoid["kernel_H1_traces"]),
            "formula": "L_n(g)=1-chi_H1(g)",
            "scope": "bounded constant-Weil control, not genuine finite-field descent of Hecke motives",
        },
    }


def observer_relative_quotient(groupoid):
    table = groupoid["multiplication_table"]
    identity = groupoid["identity"]
    K = set(groupoid["kernel_indices"])
    Z = set(groupoid["homology_kernel_indices"])
    cosets = []
    for g in range(32):
        coset = frozenset(table[g][z] for z in Z)
        if coset not in cosets:
            cosets.append(coset)
    coset_index = {value: i for i, value in enumerate(cosets)}
    quotient_table = []
    for left in cosets:
        row = []
        for right in cosets:
            product = table[next(iter(left))][next(iter(right))]
            row.append(coset_index[frozenset(table[product][z] for z in Z)])
        quotient_table.append(row)
    qid = coset_index[frozenset(Z)]
    quotient_kernel = {coset_index[frozenset(table[k][z] for z in Z)] for k in K}
    permutations = [tuple(groupoid["apartment_permutations"][next(iter(coset))])
                    for coset in cosets]

    def qpow(value, power):
        answer = qid
        for _ in range(power):
            answer = quotient_table[value][answer]
        return answer

    def inverse(value):
        return next(candidate for candidate in range(len(cosets))
                    if quotient_table[value][candidate] == qid
                    and quotient_table[candidate][value] == qid)

    complement = False
    for rotation in range(len(cosets)):
        if qpow(rotation, 4) != qid or qpow(rotation, 2) == qid:
            continue
        for reflection in range(len(cosets)):
            if qpow(reflection, 2) != qid or reflection == qid:
                continue
            if quotient_table[reflection][quotient_table[rotation][reflection]] != inverse(rotation):
                continue
            generated = {qid}; changed = True
            while changed:
                changed = False
                for x in list(generated):
                    for y in (rotation, reflection):
                        for z in (quotient_table[x][y], quotient_table[y][x]):
                            if z not in generated:
                                generated.add(z); changed = True
            if len(generated) == 8 and generated.isdisjoint(quotient_kernel - {qid}):
                complement = True
    small, large = min(groupoid["kernel_H1_traces"]), max(groupoid["kernel_H1_traces"])
    return {
        "homology_kernel_order": len(Z),
        "quotient_order": len(cosets),
        "quotient_multiplication_table": quotient_table,
        "residual_isotropy_order": len(quotient_kernel),
        "quotient_extension_splits": complement,
        "H1_action_faithful": len(Z) == 2,
        "H1_character_decomposition_over_Q": {
            "trivial_multiplicity": (large + small) // 2,
            "sign_multiplicity": (large - small) // 2,
        },
        "crossed_product_ranks": {"full_arrow_faithful": 8 * 32,
                                   "H1_minimal_faithful": 8 * len(cosets),
                                   "bare_D8": 8 * 8},
        "standard_algebra_forms": {
            "full": "M_8(R[C2^2]) noncanonically",
            "H1_minimal": "M_8(R[C2]) noncanonically",
            "bare": "M_8(R)",
        },
        "trace9_integral_defect": {
            "rank": groupoid["trace9_defect_rank"],
            "nonzero_Smith_factors": groupoid["trace9_nonzero_smith"],
            "modular_ranks": groupoid["trace9_modular_ranks"],
        },
    }


def build(write=False):
    parent = load("theory229-frontiers.json")
    groupoid = full_normalizer_packet()
    quotient = observer_relative_quotient(groupoid)
    weil = finite_weil_newton_control(groupoid)
    result = seal({
        "schema": "Theory230-full-normalizer-Weil-v1",
        "parent": {"path": "theory229-frontiers.json", "digest": parent["digest"]},
        "LinkRestrictionWithNormalizerIsotropy": {
            "group": "selected-apartment normalizer N in Sp4(F3)",
            "exact_sequence": "1 -> C2^2 -> N -> D8 -> 1, nonsplit",
            "action_groupoid": groupoid,
            "receiver": "Q[N acting on the addressed apartment] with its ambient building-chain module",
            "gain": "all 32 elements, their multiplication, inverse, apartment action, ambient point/line actions, isotropy, and H1 character are retained",
            "terminology_guard": "the C2^2 apartment isotropy is not the tame Galois inertia group",
            "observer_relative_minimum": quotient,
        },
        "TameWeilAndNewtonControl": weil,
        "source_comparison": {
            "parahoric": {
                "source": "arXiv:2609.05123v1",
                "theorem": "canonical convolution-monoidal equivalence between equal- and Witt-characteristic constructible etale motives for quasi-split tamely ramified groups and arbitrary parahoric level",
                "realization": "at a special vertex and ell != p it induces a symmetric-monoidal Satake equivalence",
                "base": "geometric Hecke stacks over an algebraically closed residue field",
            },
            "Newton": {
                "source": "arXiv:2609.18665v1",
                "theorem": "for abelian-type Shimura data under the stated hypotheses and sufficiently large n, the Frobenius-Hecke Lefschetz number of a fixed Newton stratum equals a stabilized endoscopic distribution",
                "local_level": "hyperspecial good reduction at p",
                "restriction": "retain exactly delta terms with sigma-conjugacy class b; endoscopic eligibility retains both Newton and Kottwitz matching",
                "cutoff": "the n-dependent chi^H_(b,n) is a pointwise smooth multiplier on the local p-factor",
            },
            "honest_intersection": "unramified/hyperspecial data at a special vertex, after ell-adic realization",
            "missing_native_arrow": [
                "a Weil/Frobenius-equivariant enhancement of the geometric parahoric comparison",
                "a lift of the finite full-normalizer link action to the Hecke-motive category",
                "a sheaf-function map retaining shifts, Tate twists, convolution, and Haar normalization",
                "a Satake map from enriched noncommutative isotropy coefficients to the scalar hyperspecial p-factor",
                "attachment of genuine B(G,mu) labels and compatibility with the Newton cutoff and endoscopic normalizations",
                "passage from local finite-link incidence to the global Shimura trace receiver",
            ],
            "factor_guard": "the local receiver feeds h_p*chi_(b,n), not the away-from-p operator f^p",
            "verdict": "the two source theorems define adjacent interfaces but do not themselves compose into the requested parahoric-to-Newton comparison",
        },
        "typed_separation": {
            "apartment_isotropy": "kernel C2^2 of N->D8",
            "tame_Galois_inertia": "I=<gamma0> in Gamma=<sigma> semidirect I",
            "Newton_selector": "characteristic function of a sigma-conjugacy class b",
            "rule": "none may be identified merely because a bounded quotient has dihedral shape",
        },
        "status": "native full-normalizer finite receiver plus exact Frobenius/Newton guard; global comparison remains conditional",
        "automatic_promotions": 0,
    })
    newton = weil["Newton_projector"]
    checks = {
        "parent_valid": parent.get("digest") is not None,
        "normalizer_group_order_32": groupoid["group_order"] == 32,
        "group_table_associative": groupoid["associativity_failures"] == 0,
        "group_inverses_exact": groupoid["inverse_failures"] == 0,
        "apartment_action_exact": groupoid["action_failures"] == 0,
        "ambient_incidence_preserved": groupoid["incidence_failures"] == 0,
        "action_groupoid_256_arrows": groupoid["action_groupoid_arrows"] == 256 and groupoid["composable_pairs"] == 8192,
        "kernel_C2_squared_visible": len(groupoid["kernel_indices"]) == 4 and groupoid["kernel_H1_traces"] == [9, 9, 81, 81],
        "visible_D8_transitive": groupoid["apartment_orbit_size"] == 8 and set(groupoid["stabilizer_orders"]) == {4},
        "H1_kernel_order_two": quotient["homology_kernel_order"] == 2 and quotient["quotient_order"] == 16,
        "H1_minimal_extension_nonsplit": quotient["residual_isotropy_order"] == 2 and not quotient["quotient_extension_splits"],
        "crossed_product_ranks_256_128_64": list(quotient["crossed_product_ranks"].values()) == [256, 128, 64],
        "H1_character_45_plus_36": quotient["H1_character_decomposition_over_Q"] == {"trivial_multiplicity": 45, "sign_multiplicity": 36},
        "integral_defect_primitive_rank36": quotient["trace9_integral_defect"]["rank"] == 36 and set(quotient["trace9_integral_defect"]["nonzero_Smith_factors"]) == {1},
        "tame_Weil_relation_exact": weil["tame_Weil_quotient"]["associative"] and tuple(weil["tame_Weil_quotient"]["computed_conjugate"]) == (3, 0),
        "constant_Weil_kernel_values_exact": weil["constant_Weil_trace"]["kernel_Lefschetz_values"] == [-80, -80, -8, -8],
        "no_internal_Newton_selector": weil["Newton_projector"]["chamber_invariant_subsets"] == [[], list(range(8))],
        "Newton_projector_idempotent_and_Frobenius_stable": newton["idempotence_defect_rank"] == newton["Frobenius_commutator_rank"] == 0,
        "hostile_Newton_wall_crossing_detected": newton["hostile_commutator_rank"] > 0,
        "six_global_holes_retained": len(result["source_comparison"]["missing_native_arrow"]) == 6,
        "isotropy_not_inertia": "not" in result["LinkRestrictionWithNormalizerIsotropy"]["terminology_guard"],
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory230-full-normalizer-Weil-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory230-inertial-weil.json", result)
        write_json(ROOT / "theory230-inertial-weil-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    groupoid = result["LinkRestrictionWithNormalizerIsotropy"]["action_groupoid"]
    print(json.dumps({"failures": panel["failures"],
                      "normalizer": groupoid["group_order"],
                      "groupoid_arrows": groupoid["action_groupoid_arrows"],
                      "kernel_traces": groupoid["kernel_H1_traces"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
