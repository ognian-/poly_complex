#!/usr/bin/env python3
"""Guarded comparison phase, Works 9353--9368."""
from __future__ import annotations
import argparse,json
from theory164_bridges import compute_bridges
from theory164_common import ROOT,emit,materialize,phase_common,serial,sha256


ROWS=[
 ("Gersten-higher-Chow-boundary","Branch-aware Gersten--higher-Chow boundary","For a coordinate z on the normalization P1, div(z)=[a]-[b] is an honest codimension-one Gersten/Bloch boundary precycle with its nonclosed status retained."),
 ("normalization-kernel-boundary","Normalization branch-kernel boundary","When a and b are the two preimages of one node, normalization pushforward kills [a]-[b] although the branch-addressed divisor remains nonzero upstairs."),
 ("nodal-quotient-loop","Nodal quotient loop","An oriented branch connector with boundary [a]-[b] becomes a one-cycle after the endpoints are identified at the node."),
 ("nearby-loop-candidate","Nearby vanishing-loop candidate","The quotient one-cycle is chain-isomorphic to a finite circle model for the local smoothing xy=t, but the geometric nearby-cycle comparison is left open."),
 ("higher-Chow-nearby-guard","Higher-Chow/nearby comparison guard","Specialization, nearby-cycle functoriality, monodromy orientation, and mixed-Hodge compatibility remain required before the shared boundary receiver becomes a theorem-level comparison."),
 ("occurrence-Coxeter-complex","Occurrence complex as type-A Coxeter complex","The proper Boolean occurrence order complex on Omega labels is exactly the spherical Coxeter complex of type A_{Omega-1}."),
 ("colour-Young-subgroup","Colour group as Young subgroup","The equal-colour permutation group embeds as the Young subgroup product S_{e_i} of the ambient Weyl group S_Omega, and the exponent grid is its orbit poset."),
 ("determinant-apartment-orientation","Determinant as apartment orientation","The alternating occurrence class is the Coxeter-apartment orientation and restricts to the product of colour-sign characters."),
 ("affine-apartment-link","Affine apartment link port","For Omega=3 the six-cycle occurrence complex is explicitly the link of a vertex in the thin triangular affine A2 apartment."),
 ("apartment-scope-negative","Apartment scope negative","A spherical link supplies neither affine translations, building thickness, a lattice action, nor higher-rank rigidity; those missing structures remain typed residuals."),
 ("condensed-finite-presentation","Condensed cyclic-multiplicity presentation","The finite-free presentation Z --p^e--> Z transports the cyclic multiplicity receiver to condensed abelian groups using the prior finite-free exactness theorem."),
 ("p-power-stabilization-tower","P-power stabilization tower","Tensoring with Z/p^n yields H0 of order p^min(e,n), whose first stabilization index recovers e in every tested prime-addressed tower."),
 ("derived-Tor-residual","Derived Tor residual","The same two-term resolution has Tor_1=Z/p^min(e,n); underived multiplicity transport that drops this channel is not a derived equivalence."),
 ("solid-finite-coefficient-comparison","Guarded solid finite-coefficient comparison","Under the previously source-bounded finite-coefficient solidity comparison, the two-term calculation survives in the solid channel; unrestricted solidification and completion are not identified."),
 ("bridge-benchmark-impacts","Guarded bridge benchmark impacts","Classic Hodge gains a genuine localization boundary, discrete-Lie gains an exact Coxeter apartment link, and condensed-perfectoid gains a finite torsion receiver, while their global conjectural maps stay open."),
 ("guarded-bridge-synthesis","Theory 164 guarded-bridge synthesis","Branch boundaries, Coxeter occurrence geometry, and p-primary coefficient towers now attach through exact finite maps with every nearby, affine, solid, and perfectoid hypothesis exposed."),
]
ENTRIES={9353+i:(f"theory164-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={9353+i:f"Theory164-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
PANEL=ROOT/"theory164-guarded-bridges-panel.json"
DEPENDENCIES=("theory143-condensed-finite-free-exactness.md","theory137-Schottky-open-cylinder.md","theory163-mobius-cancellation-proof.md")


def compute():
 p=compute_bridges();p.update({"scope":{"theory":164,"works":[9353,9368],"phase":"guarded-bridges"},
  "dependencies":{x:sha256(ROOT/x) for x in DEPENDENCIES},
  "benchmarks":{
   "classic_Hodge":{"gain":"branch-aware Gersten boundary and nodal kernel","missing":"cycle-class surjectivity and global period comparison"},
   "categorical_Kahler":{"gain":"local branch connector/nearby circle candidate","missing":"categorical specialization and dagger-compatible comparison"},
   "discrete_Lie":{"gain":"exact spherical type-A apartment and Young subgroup","missing":"affine translations, thickness, lattice action and rigidity"},
   "Langlands":{"gain":"Weyl/apartment orientation receiver","missing":"Hecke category, parameter and reciprocity"},
   "condensed_perfectoid":{"gain":"finite p-primary condensed/guarded-solid multiplicity tower","missing":"unrestricted solidification and perfectoid base change"},
   "prime_asymptotic":{"gain":"exponent recovered as stabilization threshold","missing":"analytic continuation and distribution"}},
  "historical_work_replays":0,"automatic_promotions":0})
 return p


def checks(work,p):
 h=p["higher_Chow_nearby"];a=p["A2"];c=p["coefficients"]
 return {**phase_common(work,ENTRIES[work][0]),
  "Gersten_boundary":h["Gersten_Bloch_boundary"]["degree_zero"],
  "normalization_kernel":h["normalization_pushforward"]["zero"] and h["interval_boundary_matches_divisor"],
  "chain_models":not h["normalization_chart"]["failures"] and not h["collapsed_chart"]["failures"] and not h["nearby_chart"]["failures"],
  "nearby_guard":not h["geometric_comparison"]["constructed_nearby_cycle_functor"] and not h["geometric_comparison"]["mixed_Hodge_compatibility"],
  "A2_hexagon":a["six_cycle"] and a["vertices"]==a["chambers"]==6,
  "A2_orientation":a["orientation_boundary_zero"] and a["S3_orientation_is_sign"],
  "type_A_census":all(x["maximal_chambers"]==x["expected_chambers"] and x["orientation_cycle"] for x in p["type_A"]),
  "Young_subgroups":all(x["ambient_order"]==x["index"]*x["colour_Young_subgroup_order"] for x in p["Young_subgroups"]),
  "condensed_exact":c["condensed"]["finite_free_presentation_exact"] and c["condensed"]["multiplicity_stabilization_preserved"],
  "Tor_retained":all(all(x["exact"] for x in row["rows"]) for row in c["towers"]),
  "solid_guard":not c["solid"]["unrestricted_solidification_computed"] and not c["solid"]["solidification_equals_derived_completion_claimed"],
  "perfectoid_open":not c["perfectoid_base_change_constructed"],
  "dependencies_pinned":all(len(x)==64 for x in p["dependencies"].values()),
  "zero_replays":p["historical_work_replays"]==0,"zero_promotions":p["automatic_promotions"]==0}


def run(work,write=False):
 if work not in ENTRIES:raise ValueError(work)
 if write:materialize(work,ENTRIES,SLUGS)
 p=json.loads(PANEL.read_text()) if write and PANEL.exists() else compute()
 if write:PANEL.write_text(json.dumps(serial(p),sort_keys=True,indent=2)+"\n")
 return emit(work,SLUGS[work],{"claim":work-9260,"document":ENTRIES[work][0],"panel":p,"source_files":[ENTRIES[work][0],PANEL.name]},checks(work,p),write=write)


def main():
 q=argparse.ArgumentParser();q.add_argument("work",type=int,choices=sorted(ENTRIES));q.add_argument("--write",action="store_true");a=q.parse_args();print(json.dumps(serial(run(a.work,a.write)),sort_keys=True,indent=2))
if __name__=="__main__":main()
