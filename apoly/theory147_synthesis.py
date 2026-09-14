#!/usr/bin/env python3
"""Full assurance and Theory 147 synthesis, Works 6300--6301."""
from __future__ import annotations

import argparse
import json
import re
import subprocess

from theory147_common import ROOT, digest, emit, materialize, phase_common, sha256


ENTRIES = {
 6300: ("theory147-full-assurance.md", "Theory 147 full assurance", r"""
The complete pre-synthesis prefix contains 198 sequential digest-valid Work
receipts.  All seven construction panels, reflection, read-free independent
reconstruction, warning-free Lean kernel, prospective and hostile controls,
recursive atlas, exact SQLite projection, typed-complex map, and roadmap
integration agree on their scoped outcomes.  Global conjectures and missing
comparison cells remain explicit false or open fields.
"""),
 6301: ("theory-147.md", "Theory 147 synthesis theorem", r"""
Theory 147 completes Works 6102--6301 without replaying a historical Work.  It
tests whether the mature relation atlas can convert multi-scale interaction
suggestions into actual comparison objects across classic Hodge, categorical
Kähler, noncommutative spectral geometry, EML/ETP/fold, tensor factorization,
condensed correspondences, and discrete subgroups of Lie groups.

The geometric Hodge lane begins with the exact 7-by-7 cyclotomic response

\[
R_{ij}=3\zeta_7^{2(i+j)}.
\]

It replaces its formal edge copies by seven distinct vertical divisors on
\(\mathbf P^1_t\times\mathbf P^1_u\) and actual Milnor symbols

\[
\tau_i=\left\{\frac{t-a_i}{t-a_{i+1}},u\right\}.
\]

An integral marked edge primitive has vertical tame boundary exactly \(R\).
The construction does not close absolutely: at \(u=0\) and \(u=\infty\) it
has opposite, supportwise nonzero horizontal divisors.  The corner residues
cancel, so this obstruction is forced by Gersten reciprocity rather than by a
coding artifact.  The result is a genuine relative \(K_2\) graph carrier, not
an absolute higher-Chow class and not a regulator value.

Localization followed by codimension-one Gysin supplies the correctly typed
conditional route from that relative boundary to codimension-two cycle data.
The direct regulator of \(CH^2(-,1)\) has Deligne degree three, while the
target Hodge class has degree four; the Gysin stage cannot be omitted.  The
forward matrix-factorization/Chern/Jacobian map still runs from a coherent
sheaf to a Hodge class.  Matching its character output does not reverse that
map or manufacture cycle provenance.

The marked Picard--Lefschetz plane also acquires a sharp correction.  A
primitive seventh-root action needs rational rank at least
\(\varphi(7)=6\), so no single rank-two \(A_2\) plane can receive the
frequency-two action.  Multiplication by \(\zeta_7\) on
\(\mathbb Z[\zeta_7]\) gives a minimal rank-six integral receiver.  It carries
an explicit invariant unimodular alternating form and is integrally three
hyperbolic planes, although the order-seven map necessarily mixes those
planes.  It embeds abstractly in the rank-520 Fermat symplectic lattice.  A
geometric Fermat--SNC monodromy realizing that action is still missing.

Thus the Hodge triangle advances from coefficient coincidence to two actual
geometric sides and one precisely missing face: an admissible horizontal cap,
a geometric rank-six marked monodromy, and a normalized comparison with the
forward Chern observer.  The unrestricted classic Hodge conjecture remains
open.

The observer lane produces a reusable theorem.  For a unital completely
positive observer \(E\),

\[
\Gamma_E(a,b)=E(a^*b)-E(a)^*E(b)
\]

is a positive Stinespring Gram kernel.  For composable observers its defect
splits as

\[
\Gamma_{E\circ F}=E(\Gamma_F)+\Gamma_E(F-,F-).
\]

For a normal source, the observed curvature is the difference between the
right and left Gram defects.  Compression makes these factors literal paths
through the complementary corner.  A normal output may have two equal,
nonzero defects, so normality is strictly weaker than membership in the
multiplicative domain.  Nested compressions retain additive shell defects,
giving a noncommutative total-variance law and an exact residual-complete
fold.  Schur self-energy and inverse-compression mismatch are further
instances: an observer can preserve a shadow while losing the correction
needed to invert or compose it.

The categorical-Kähler lane uses that diagnosis rather than identifying its
repair with the source formula.  On the invertible polar domain,
\(B=UH\) is analytic and the first response separates through a Sylvester
equation into a positive mass jet and a skew unitary-phase jet.  The pair is
response-complete; phase alone forgets the mass that carries nonnormal
curvature.  In the exact shear fixture, the phase-loss Hessian is \(1/4\) and
an explicit interval gives a quadratic lower bound \(1/40\).  The genuinely
coupled coefficient fixture is analytic and numerically has Hessian about
\(-46.357\), but no interval remainder certificate has been proved.  The
polar construction is a scoped replacement chart; it neither repairs the
source superconnection definition nor proves the global categorical-Kähler
conjecture.

The spectral lane constructs a two-axis real bimodule model over
\(C^\infty(S^1,M_2(\mathbb C))\).  Left and right actions satisfy order zero;
the two Pauli directions satisfy the finite first-order and reality tests,
force the Lipschitz kernel to be constant scalars, and give internal frame
spectrum \((0,4,4,8)\).  The circle direction has compact resolvent and
spectral dimension one.  A four-term Morita correction closes the initial
Hochschild candidate and makes its commutator representation the identity in
both axes.  The primitive \(K_1\) index pairing nevertheless has multiplicity
four.  Rational orientability is therefore constructed, while primitive
integral Poincaré duality and general Connes reconstruction remain open.

Transport across these lineages is organized by a correspondence equipment.
Typed algebras and coefficient objects are objects; algebra maps are vertical
arrows; derived bimodules, analytic relations, and solid correspondences are
horizontal proarrows; compatible bimodule maps are two-cells.  Companions,
conjoints, and mates compose without declaring arbitrary proarrows invertible.
The Beck--Chevalley comparison is an equivalence in an exact transverse
intersection and fails in self-intersection by a degree-one conormal
\(\operatorname{Tor}\).  A one-parameter family shows that this excess can
jump under specialization and therefore must remain a residual, not be erased
by ordinary base change.

This equipment gives earlier lineages stronger isolated meanings.  An EML
gate is a guarded analytic relation proarrow, so branch and domain data travel
with composition.  ETP homomorphisms extend from one magma law to typed
multi-operation and variable-arity structures.  Observers are Stinespring
proarrows whose laxity is their Gram defect.  Fold is horizontal contraction:
it may contract associators, unitors, and invertible marking companions, but
retains Tor cones, branch guards, surface relators, and observer defects.
Object-per-dimension becomes the vertical/horizontal/higher stratification of
the equipment rather than a fixed assignment of one operation to one
dimension.

The interaction lane performs a matched implementation test.  A native
union--find e-graph and a proof-relevant typed term reducer use the same eleven
rules, resource budget, and eight guarded queries.  They agree on all eight
answers, including positive and unknown cancellation or logarithm guards.
With eight independent redexes, the typed complex contains 256 terms, 1,792
commuting diamonds, and 40,320 maximal proof paths; congruence compresses the
same fixture to 24 e-nodes in 16 classes.  Neither dominates every purpose.
The promoted architecture stores alternatives in e-classes and attaches
typed boundary and higher cells for guards, proof routes, commuting rewrites,
and missing joins.

Factorization contributes a genuinely different degree of freedom.  The
\(2\times2\) matrix multiplication coefficient tensor is reconstructed
exactly both by its eight naive rank-one products and by the seven Strassen
products.  Because their operation sets have different cardinality, this is
an algebraic decomposition change, not a schedule permutation.  The exact
one-level cost difference is \(M-14A\), and virtual recursion retains the
parameterized family without scalar materialization.  Floating-point and
hardware equivalence are not inferred from exact rational tensor equality.

The discrete-Lie lane computes a thermodynamic response rather than relying
on analogy.  A two-state no-backtracking chain has centered eigenvalue
\(-1/3\), instantaneous variance \(1/4\), Green factor \(3/4\), and integrated
covariance \(1/8\).  Its pressure-zero entropy has negative first response and
positive second response on the selected arc.  This realizes the reflective
rule that a positive observer defect, propagated by a transfer Green
operator, produces integrated response.

For the genus-two surface presentation, exact Fox differentiation gives a
cochain complex of dimensions \(8\to32\to8\), both maps of rank eight, with
\(d^2=0\) and cohomology dimensions \((0,16,0)\).  An explicit logarithmic
deformation cocycle is closed and Frobenius-coclosed, with discrete energy
two.  Folding to the rose retains the represented subgroup and word pressure
but records energy one, so the relator two-cell, repeated occurrence, and
surface Hodge condition are measurable relative-dimension residuals.  A
convergent, normalized comparison with continuous Corlette energy and a
classification of discrete Lie subgroups remain open.

Reflection identifies a common boundary-square schema across the Gersten,
Hochschild, and Fox complexes without claiming a chain map between them.  It
also separates three residual calculi:

\[
\boxed{
\text{chain }(d^2=0),\qquad
\text{positive }(\Gamma\text{ cocycle}),\qquad
\text{derived }(\operatorname{Cone}/\operatorname{Tor}).
}
\]

A residual-complete fold dispatches by this type.  Minimal multi-input search
returns twelve exact and nine one-feature-near witnesses.  Native adjudication
promotes the boundary schema, positive residual cocycle, defect--Green
production, leakage--polar adapter, and proof-relevant e-class architecture;
it leaves the geometric Hodge comparison, integral spectral reconstruction,
and Fox--Corlette adapter open.  Search made the candidates visible and
provided no proof authority.

Prospective integrity accounts for all one hundred answer-blind commitments;
all 112 hostile casts in 28 classes are rejected.  A read-free
standard-library program reconstructs 62 finite checks and retains 12 global
scope stops.  Lean compiles 80 uniquely named scoped theorem shadows with
warnings treated as errors.  The append-only grammar has 5,704 productions.
The global atlas has 6,409 nodes, 7,616 edges, 4,459 higher cells, 144,587
retained proof and search routes, and 2,075 residual signatures.  Recursive
JSONL reconstruction and the default disposable SQLite query adapter agree
exactly; JSONL remains the source of truth.

The principal unification is therefore not that K2, Kähler geometry, spectral
triples, EML, ETP, folds, factorization, and Lie dynamics are the same object.
It is that each can be placed in a proof-relevant correspondence complex with
typed ports, an appropriate residual calculus, guarded observers, and higher
comparison cells.  Exact folds preserve what their type declares; relative
folds carry the missing information needed to relift.  This makes previously
loose similarities executable as construction requests and makes failures
reusable as typed frontier cones.

The highest-value successor is to construct one missing cell in each of four
cones: an admissible absolute \(K_2\) cap and regulator comparison; a primitive
integral Morita normalization; an interval-certified coupled polar Hessian;
and a normalized Fox--Corlette convergence map.  In parallel, the hybrid
e-class/higher-cell store should search for chain maps and mates rather than
feature overlap.  Classic Hodge, global categorical Kähler, general Connes
reconstruction, arbitrary perfectoid-untilt effectivity, interaction
universality, floating Strassen correctness, and discrete-Lie classification
remain explicit open frontiers.
"""),
}
SLUGS={6300:"Theory147-full-assurance",6301:"Theory147-synthesis"}
FULL=ROOT/"theory147-full-assurance.json"
SYNTHESIS=ROOT/"theory147-synthesis-panel.json"


def receipt_for(work):
    doc=ROOT/f"work-{work}.md"
    if not doc.exists():return None
    match=re.search(r"\((evidence/[^)]+\.json)\)",doc.read_text())
    if not match:return None
    path=ROOT/match.group(1)
    if not path.exists():return None
    row=json.loads(path.read_text());copy=dict(row);expected=copy.get("archive_digest");copy["archive_digest"]=""
    return {"path":match.group(1),"work":row.get("work"),"failures":row.get("failures"),
            "digest_exact":expected==digest(copy)}


def chain(last):
    subjects=subprocess.check_output(["git","log","--format=%s"],cwd=ROOT,text=True).splitlines()
    rows=[]
    for work in range(6102,last+1):
        receipt=receipt_for(work);count=subjects.count(f"Work {work}")
        rows.append({"work":work,"subject_count":count,"receipt":receipt,
          "exact":count==1 and receipt is not None and receipt["work"]==work and
                  receipt["failures"]==0 and receipt["digest_exact"]})
    return {"range":[6102,last],"count":len(rows),"all_exact":all(x["exact"] for x in rows),
            "subjects_unique":all(x["subject_count"]==1 for x in rows),
            "digests_exact":all(x["receipt"] and x["receipt"]["digest_exact"] for x in rows)}


def compute(last):
    gov=json.loads((ROOT/"theory147-governance-panel.json").read_text())
    hodge=json.loads((ROOT/"theory147-geometric-Hodge-triangle-panel.json").read_text())
    observer=json.loads((ROOT/"theory147-observer-defect-panel.json").read_text())
    kahler=json.loads((ROOT/"theory147-Kahler-repair-panel.json").read_text())
    spectral=json.loads((ROOT/"theory147-spectral-bimodule-panel.json").read_text())
    equipment=json.loads((ROOT/"theory147-correspondence-equipment-panel.json").read_text())
    interaction=json.loads((ROOT/"theory147-interaction-Strassen-panel.json").read_text())
    lie=json.loads((ROOT/"theory147-discrete-Lie-panel.json").read_text())
    reflection=json.loads((ROOT/"theory147-reflection-panel.json").read_text())
    assurance=json.loads((ROOT/"theory147-assurance-panel.json").read_text())
    atlas=json.loads((ROOT/"theory147-atlas-integration-panel.json").read_text())
    integration=json.loads((ROOT/"theory147-typed-roadmap-panel.json").read_text())
    return {"planned":{"range":gov["planned_range"],"works":gov["planned_works"],"replays":gov["historical_replays"]},
      "receipt_chain":chain(last),
      "Hodge":{"vertical_exact":hodge["graph"]["vertical_exact"],"relative":hodge["tame_square"]["relative_precycle"],
        "absolute":hodge["tame_square"]["absolute_unramified"],"corner_closed":hodge["tame_square"]["corner_sum_zero"],
        "matched":hodge["observers"]["matched"],"rank6":hodge["coefficient"]["rank"],
        "symplectic":hodge["cyclotomic_symplectic"]["invariant"],"classic":hodge["comparison"]["classic_Hodge"]},
      "observer":{"Gram_rank":observer["gram"]["rank"],"cyclic_identity":observer["cyclic"]["identity"],
        "nested_right":observer["nested"]["right_total"],"nested_left":observer["nested"]["left_total"],
        "composition":observer["laws"]["composition"]},
      "Kahler":{"phase_Hessian":kahler["shear"]["phase_loss_Hessian"],"tube":kahler["shear"]["tube"],
        "coupled_estimate":kahler["coupled_response"]["Richardson"],"coupled_certified":kahler["coupled_response"]["sign_certified"],
        "source_defined":kahler["source"]["defined_on_fixture"]},
      "spectral":{"order_zero":spectral["axioms"]["order_zero"],"first_order":spectral["axioms"]["first_order"],
        "reality":spectral["axioms"]["finite_reality"],"orientation":spectral["orientation"]["oriented"],
        "kernel_dimension":spectral["metric"]["joint_centralizer_dimension"],
        "index":spectral["Poincare"]["index_magnitude"],"integral_PD":spectral["Poincare"]["integrally_unimodular"]},
      "equipment":{"transverse":equipment["base_change"]["transverse"]["BC_equivalence"],
        "excess":equipment["base_change"]["excess"]["BC_equivalence"],
        "Tor1":equipment["base_change"]["excess"]["Tor_dimensions"][1],
        "all_proarrows_equivalences":equipment["claims"]["all_proarrows_equivalences"]},
      "interaction":{"agreement":interaction["benchmark"]["agreement"],"queries":len(interaction["benchmark"]["queries"]),
        "typed_terms":interaction["independence"]["typed_terms"],"diamonds":interaction["independence"]["diamonds"],
        "paths":interaction["independence"]["typed_paths"],"enodes":interaction["independence"]["egraph_enodes"],
        "Strassen":interaction["tensor"]["Strassen_exact"],"Strassen_terms":interaction["tensor"]["Strassen_terms"],
        "IEEE":interaction["tensor"]["IEEE_equivalence_certified"]},
      "Lie":{"covariance":lie["pressure"]["asymptotic_variance"],"H":lie["surface"]["H_dimensions"],
        "square_zero":lie["surface"]["d_squared_zero"],"harmonic":lie["surface"]["tangent"]["harmonic"],
        "surface_energy":lie["fold"]["surface_energy"],"rose_energy":lie["fold"]["rose_energy"],
        "continuous":lie["scope"]["continuous_Corlette_energy"],"classification":lie["scope"]["discrete_Lie_classification"]},
      "reflection":{"exact":reflection["search"]["minimal_exact"],"near":reflection["search"]["near_count"],
        "promoted":reflection["promoted"],"open":reflection["open"],"search_is_proof":reflection["search_is_proof"]},
      "prospective_hostile":assurance["prospective_hostile"],
      "independent":{"checks":assurance["independent"]["check_count"],"failures":assurance["independent"]["failures"],
        "stops":assurance["independent"]["excluded_count"],"clean":assurance["independent_audit"]["clean"]},
      "formal":{"theorems":assurance["formal"]["theorem_count"],"warning_free":assurance["formal"]["warning_free"]},
      "atlas":{"grammar":atlas["grammar"]["target"],"counts":atlas["atlas"]["global_counts"],
        "recursive":atlas["recursive_exact"],"sqlite_digest":atlas["sqlite"]["semantic_digest"]==atlas["atlas"]["digest"],
        "sqlite_counts":{("proof_routes" if k=="routes" else k):v for k,v in atlas["sqlite"]["counts"].items()}==atlas["atlas"]["global_counts"]},
      "integration":{"typed":integration["typed_complex"]["Theory147"],"roadmap":integration["roadmap"]["Theory147"],
        "opens":integration["open_intersections"]},
      "panel_digests":{x:sha256(ROOT/x) for x in (
        "theory147-geometric-Hodge-triangle-panel.json","theory147-observer-defect-panel.json",
        "theory147-Kahler-repair-panel.json","theory147-spectral-bimodule-panel.json",
        "theory147-correspondence-equipment-panel.json","theory147-interaction-Strassen-panel.json",
        "theory147-discrete-Lie-panel.json","theory147-reflection-panel.json")},
      "scope_stops":{"classic_Hodge":False,"global_Kahler":False,"integral_spectral_PD":False,
        "general_Connes":False,"untilt_effectivity":False,"interaction_universality":False,
        "IEEE_Strassen":False,"continuous_Corlette":False,"discrete_Lie_classification":False},
      "historical_work_replays":0,
      "authority":"native, analytic, exact, independent, formal, prospective, negative, append-only, and scoped assurance"}


def checks(work,data):
    ph=data["prospective_hostile"]
    base={**phase_common(work,ENTRIES[work][0]),"planned200":data["planned"]=={"range":[6102,6301],"works":200,"replays":0},
      "chain_exact":data["receipt_chain"]["all_exact"],
      "prospective100":ph["commitments"]==ph["prospective"]==100 and ph["all_resolved"] and ph["commitments_frozen"],
      "hostile112":ph["controls"]==ph["hostile"]==112 and ph["classes"]==28 and ph["all_rejected"] and ph["controls_frozen"],
      "independent62":data["independent"]=={"checks":62,"failures":[],"stops":12,"clean":True},
      "formal80":data["formal"]=={"theorems":80,"warning_free":True},
      "Hodge_scoped":data["Hodge"]["vertical_exact"] and data["Hodge"]["relative"] and not data["Hodge"]["absolute"] and not data["Hodge"]["classic"],
      "observer_exact":data["observer"]["Gram_rank"]==2 and data["observer"]["cyclic_identity"],
      "Kahler_scoped":data["Kahler"]["phase_Hessian"]=="1/4" and not data["Kahler"]["coupled_certified"] and not data["Kahler"]["source_defined"],
      "spectral_scoped":data["spectral"]["orientation"] and data["spectral"]["index"]==4 and not data["spectral"]["integral_PD"],
      "equipment_separator":data["equipment"]["transverse"] and not data["equipment"]["excess"] and data["equipment"]["Tor1"]==1,
      "interaction_exact":data["interaction"]["agreement"] and data["interaction"]["queries"]==8 and data["interaction"]["Strassen"] and not data["interaction"]["IEEE"],
      "Lie_scoped":data["Lie"]["H"]==[0,16,0] and data["Lie"]["harmonic"] and not data["Lie"]["continuous"] and not data["Lie"]["classification"],
      "reflection":data["reflection"]["exact"]==12 and data["reflection"]["near"]==9 and len(data["reflection"]["promoted"])==5 and len(data["reflection"]["open"])==3 and not data["reflection"]["search_is_proof"],
      "atlas":data["atlas"]=={"grammar":5704,"counts":{"nodes":6409,"edges":7616,"higher_cells":4459,"proof_routes":144587,"residual_signatures":2075},"recursive":True,"sqlite_digest":True,"sqlite_counts":True},
      "integrated":data["integration"]["typed"] and data["integration"]["roadmap"] and len(data["integration"]["opens"])==4,
      "scope_stops":not any(data["scope_stops"].values()),"no_replay":data["historical_work_replays"]==0}
    base["prefix_count"] = data["receipt_chain"]["count"]==(198 if work==6300 else 199)
    return base


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute(6299 if work==6300 else 6300)
    if write:
        (FULL if work==6300 else SYNTHESIS).write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"panel":(FULL if work==6300 else SYNTHESIS).name,
          "result":data,"authority":data["authority"]}
    out=emit(work,SLUGS[work],body,checks(work,data),write=write)
    if out["failures"]:raise SystemExit({"work":work,"checks":out["checks"]})


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True)
    p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
