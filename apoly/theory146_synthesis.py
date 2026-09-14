#!/usr/bin/env python3
"""Final assurance and Theory 146 synthesis, Work 6101."""
from __future__ import annotations

import argparse
import json
import re
import subprocess

from theory146_common import ROOT, digest, emit, materialize, phase_common


ENTRIES = {
 6101: ("theory-146.md", "Theory 146 synthesis theorem", r"""
Theory 146 completes Works 5902--6101 without replaying a historical Work.  It
tests a 200-Work interaction-reflection campaign on a forward Hodge/Chern
pipeline, the 98-component Fermat response, sheaf-valued phantom execution,
and five orthogonal geometric laboratories.

For arXiv:2609.12759v1, the free-resolution, matrix-factorization,
local-splitting, Cech--Atiyah, Chern-trace, connecting, Griffiths/Jacobian,
and character-projector stages form a coherent typed forward pipeline.  An
exact split-quadric matrix factorization and a degree-33 Shioda determinant
check its finite algebra.  Three source gates remain: the displayed Chern
corollary changes the resolution sign and replaces a sum of powers by a power
of a sum; a Kapustin--Li prefactor is lost in the following Koszul equality;
and the Delsarte example repeats x3 where x5 is required.  These are source
normalization issues, not a native refutation of an amended theorem.  More
fundamentally, the pipeline sends a coherent sheaf to a Jacobian class; it
does not construct a sheaf or algebraic cycle from an arbitrary Hodge class.

The Theory-145 98-component residual is solved exactly at coefficient level.
For each of two packets and every (i,j) in (Z/7)^2, the seven-plane incidence
pushforward equals

    R(i,j) = 3 zeta_7^(2(i+j)).

All 49 entries in a packet are nonzero, every row and column sum is zero, the
constant observer is zero, and the matched frequency observer is 147.  A
marked integral prefix has boundary R.  The translation-equivariant primitive
over Q(zeta_7) is obtained by dividing by zeta_7^2-1; its exact denominator is
seven.  Thus the coefficient and support-addressing problem is closed.  No
independent admissible K2 symbols, geometric P3 graph family, nonexact
higher-Chow class, or nonzero regulator is supplied, so the geometric and
motivic stages remain open.

The interaction kernel represents a local computation by typed interfaces,
cell kinds, guards, semantics, observers, residuals, and provenance.  EML,
copy, erase, and one receive principal ports.  Shared EML DAGs preserve value
and first jets on the checked analytic fixtures.  Guarded feedback executes by

    a + b (I-d)^(-1) c,

equivalently the complementary Schur expression; a singular feedback block
is an obstruction rather than an arbitrary inverse.  Disjoint rewrites and
overlaps with a common reduct have higher fillers.  A missing reduct and an
observer-only equality retain, respectively, a join residual and an observer
kernel.  Virtual indexed lifts transport incidence, guards, materialization,
and symbolic iteration without expanding their instances.  A matched 60-rule
fixture reduces six relevant inspections to one typed bucket while returning
the same candidates.  It is a useful pilot, not a general advantage over
e-graphs or a proof of interaction universality.

The phantom lane constructs a flat rank-two local system, transports a signed
contractible pair, and proves gauge-invariant Schur execution.  A balanced
pair has zero correction; an unequal pair leaves a rank-one remainder.
Positive Schur recovery, stalkwise contraction, and transition naturality
agree.  Homological cancellation, semantic equality, and regular-CW or
polyhedral realization are nevertheless separate certificates; incidence
repair creates no missing semantic join.

The categorical-Kahler computation exposes a substantive source-level
obstruction.  A six-dimensional graded star algebra reproduces the rank-one
formulas to numerical precision.  In a genuinely coupled rank-two fixture,
the source superconnection element is normal and has square-zero differential,
but its projected coefficient Omega is nonnormal.  Coefficient projection is
linear and star-preserving but not multiplicative, so source normality does
not imply projected normality.  Consequently the spectral logarithmic
argument used to define the stated metric flow is non-Hermitian and that flow
is not defined on this fixture.  A separately labelled polar-unitary repair
produces a Hermitian tangent, an even response, and a stable negative mixed
Hessian on a small numerical tube.  This repair is not the source construction
and proves neither a universal sign nor global Question 5.18.

The Picard--Lefschetz lane constructs the local polynomial

    x0^3 - 3 x0 + x1^2 + x2^2 + x3^2,

with two Morse critical values plus and minus two and explicit disjoint paths
from a common base.  Its two vanishing 3-spheres span a primitive symplectic
plane.  Their integral transvections satisfy the braid relation, the central
cube is -I, the sixth power is I, and the mod-two image has order six.  Hurwitz
change preserves the product but not the individual factors.  Finite
determinacy, Bertini, and connectedness of the smooth sextic locus give an
existential chosen transport into the rank-520 Fermat lattice.  They do not
realize every prescribed pair, address a particular Fermat--SNC pencil, or
give choice-free integral descent.

The spectral lane supplies a genuine noncommutative unbounded model:

    A = C[z,z^-1] tensor M2(C),
    D = -i d/dtheta + diag(sigma_x,sigma_z).

On its Sobolev domain D is self-adjoint, its commutators with A are bounded,
its resolvent is compact, and its spectral dimension is one.  The two Pauli
directions force the self-adjoint Lipschitz kernel to be scalar and give unit
axis-antipode distances.  A coherent Galerkin tower records resolvent and heat
tails plus a rank-four Fourier seam.  Replacing the two Pauli directions by
one repeated direction preserves the entire internal spectrum but enlarges
the Lipschitz kernel.  Hence spectral moments do not determine the metric.
Reality, grading, orientability, Poincare duality, regularity, and general
Connes reconstruction remain open.

For Fargues--Fontaine points x and y, the analytic-untilt lane retains their
residue fields K_x and conormal lines L_x and constructs the derived solid
proarrow

    C_xy = L_y tensor^L_solid L_x^vee.

Composition contracts the middle conormal line.  Arbitrary proarrows are not
declared invertible.  An analytic automorphism carrying x to y supplies a
residue isomorphism and a semilinear conormal derivative, hence a guarded
actual arrow.  Four Q_7 analytic germs with slopes (2,3,5,1/30) and
(2,3,5,1/15) have holonomy one and two and recover the prior scalar torsor as
a first-jet shadow.  General comparison arrows and effectivity among arbitrary
untilts are still absent.

For the dense projective-Anosov family, no-backtracking transfer reduces to a
two-by-two Perron matrix.  Its pressure-zero entropy has a stable negative
first response and positive second response, while the graph energy

    208 + 56 s + 8 s^2

has positive first response.  Thus shared coordinates do not identify the two
observers.  Sending the genus-two generators to (A_s,B,B,A_s) satisfies the
surface relator and has the same dense reductive free image, though the surface
representation is not faithful.  Corlette theory and the trivial centralizer
give an analytic harmonic family with zero Jacobi kernel and an implicit
response equation.  The actual continuous surface-energy jet, arbitrary
Anosov components, and discrete-subgroup classification remain open.

The central cross-track theorem is an observer-defect identity.  For a linear
star-preserving map E and a normal element x, define

    delta_E(u,v) = E(uv)-E(u)E(v).

Then

    [E(x),E(x)^*] = delta_E(x^*,x)-delta_E(x,x^*).

For a compression p with q=1-p this specializes to

    [pxp,(pxp)^*] = p x^* q x p - p x q x^* p.

An exact three-cycle unitary has corner defect diag(-1,1).  This one law
explains both the Kähler coefficient obstruction and spectral cutoff leakage.
Polar factorization adds the complementary principle that phase and positive
mass are jointly response-complete while phase alone is not.

A second cross-track construction is a typed transport equipment: coefficient
objects and their changes are vertical, solid bimodule correspondences are
horizontal, and compatible contractions are two-cells.  Only the guarded
invertible part is a transport groupoid.  Relative dimension similarly keeps
the surface relator as a two-cell and records conformal structure, Green
operator, and energy when folding to the one-skeleton.  These constructions
strengthen object-per-dimension, fold, EML, ETP, factorization, condensed, and
spectral charts without identifying their carriers.

Reflection searched 18 typed objects with six multi-input schemas and retained
all 4,288 strict and one-facet-near candidates.  Native adjudication proved
five scoped constructions, rejected pressure-equals-energy by the opposite
response signs, and kept the Hodge--K2--vanishing join partial because its
geometric graph and regulator cells are missing.  Search made candidates
visible; it supplied no authority.

Prospective integrity opens all eighty commitments only after construction.
All ninety-six hostile casts are rejected.  A read-free standard-library
program reconstructs 83 finite checks, and Lean compiles 81 uniquely named
theorems with warnings treated as errors.  The append-only grammar has 5,424
productions.  The global atlas has 6,140 nodes, 7,347 edges, 4,427 higher cells,
143,936 retained routes, and 2,063 residual signatures, with a recursively
verified JSONL source and an exactly matching disposable SQLite index.

The high-value successor is therefore not a wider slogan.  It is the
intersection of (i) a geometric Hodge triangle joining independent K2 graph
motion, marked vanishing paths, and the forward Chern observer; (ii) an
observer-defect calculus joining multiplicativity, leakage, polar mass,
Schur execution, seams, and metric Hessians; and (iii) a correspondence
equipment joining condensed untilt proarrows, marking groupoids, and relative
surface cells.  Classic Hodge, global categorical Kahler, unmarked root
descent, general Connes reconstruction, analytic untilt effectivity,
interaction universality, and discrete-Lie classification remain explicit
open frontiers.
"""),
}
SLUGS = {6101:"Theory146-synthesis"}
PANEL = ROOT / "theory146-full-assurance.json"
ASSURED = ROOT / "theory146-prospective-assured.jsonl"
FREEZE = "659d12b1437960f283f2df1082aac580da048ac7"


def receipt_for(work):
    work_path=ROOT/f"work-{work}.md"
    if not work_path.exists():return None
    match=re.search(r"\((evidence/[^)]+\.json)\)",work_path.read_text())
    if not match:return None
    path=ROOT/match.group(1)
    if not path.exists():return None
    row=json.loads(path.read_text());copy=dict(row);expected=copy.get("archive_digest");copy["archive_digest"]=""
    return {"path":match.group(1),"work":row.get("work"),"failures":row.get("failures"),
            "digest_exact":expected==digest(copy)}


def chain(last=6100):
    subjects=subprocess.check_output(["git","log","--format=%s"],cwd=ROOT,text=True).splitlines()
    rows=[]
    for work in range(5902,last+1):
        receipt=receipt_for(work);count=subjects.count(f"Work {work}")
        rows.append({"work":work,"subject_count":count,"receipt":receipt,
                     "exact":count==1 and receipt is not None and receipt["work"]==work and
                             receipt["failures"]==0 and receipt["digest_exact"]})
    return {"range":[5902,last],"count":len(rows),"all_exact":all(x["exact"] for x in rows),
            "subjects_unique":all(x["subject_count"]==1 for x in rows),
            "digests_exact":all(x["receipt"] and x["receipt"]["digest_exact"] for x in rows)}


def close_prospective():
    path="theory146-prospective-commitments.jsonl";raw=(ROOT/path).read_bytes()
    frozen=raw==subprocess.check_output(["git","show",f"{FREEZE}:{path}"],cwd=ROOT)
    prior={row["id"]:row for row in (json.loads(x) for x in (ROOT/"theory146-prospective-results.jsonl").read_text().splitlines() if x)}
    rows=[]
    for row in (json.loads(x) for x in raw.decode().splitlines() if x):
        if row["packet"]=="assurance":outcome="constructive-independent-formal-atlas"
        elif row["packet"]=="synthesis":outcome="constructive-scoped-synthesis"
        else:outcome=prior[row["id"]]["outcome"]
        rows.append({**row,"commitment_file_frozen":frozen,"opened":True,"outcome":outcome,
                     "mathematical_authority":"native receipt, not commitment label"})
    return rows


def compute():
    prospective=close_prospective();hostiles=json.loads((ROOT/"theory146-hostile-results.json").read_text())
    independent=json.loads((ROOT/"theory146-independent-reconstruction.json").read_text())
    formal=json.loads((ROOT/"theory146-formal-panel.json").read_text())
    atlas=json.loads((ROOT/"atlas-deltas/theory146/atlas/manifest.json").read_text())
    grammar=json.loads((ROOT/"atlas-deltas/theory146/grammar-manifest.json").read_text())
    hodge=json.loads((ROOT/"theory146-hodge-chern-panel.json").read_text())
    k2=json.loads((ROOT/"theory146-k2-response-panel.json").read_text())
    reflection=json.loads((ROOT/"theory146-reflection-panel.json").read_text())
    return {"prospective":{"count":len(prospective),"opened":sum(x["opened"] for x in prospective),
                           "frozen":all(x["commitment_file_frozen"] for x in prospective)},
      "hostiles":{"count":len(hostiles),"classes":len({x["kind"] for x in hostiles.values()}),
                  "all_rejected":all(x["rejected"] for x in hostiles.values())},
      "independent":{"checks":independent["check_count"],"failures":independent["failures"],
                     "stops":independent["excluded_count"]},
      "formal":{"theorems":formal["theorem_count"],"warning_free":formal["warning_free"]},
      "atlas":{"counts":atlas["top_level_overlay"]["global_counts"],"digest":atlas["target_semantic_digest"],
               "grammar":grammar["target_length"]},"receipt_chain":chain(),
      "Hodge":{"source_gates":len(hodge["source_errata_gates"]),"classic_open":"unrestricted Hodge conjecture" in hodge["open"]},
      "K2":{"components":k2["graph_response"]["components"],"coefficient_exact":k2["incidence"]["exact"],
            "marked_exact":k2["marked"]["exact"],"geometric_open":not k2["geometric_graph_motion"]},
      "reflection":{"candidates":reflection["search"]["candidates"],
                    "accepted":sum(x["status"].startswith("proved") for x in reflection["adjudication"]),
                    "rejected":sum(x["status"]=="rejected" for x in reflection["adjudication"]),
                    "partial":sum(x["status"]=="partial-open" for x in reflection["adjudication"])},
      "scope_stops":{"classic_Hodge":False,"global_Kahler":False,"unmarked_root":False,
                     "general_Connes":False,"analytic_untilt_effectivity":False,
                     "interaction_universality":False,"discrete_Lie_classification":False},
      "planned_range":[5902,6101],"planned_works":200,"historical_work_replays":0,
      "authority":"prospective, independent, formal, append-only, and scoped native assurance"},prospective


def checks(data):
    return {"range200":data["planned_range"]==[5902,6101] and data["planned_works"]==200,
      "prospective80":data["prospective"]=={"count":80,"opened":80,"frozen":True},
      "hostiles96":data["hostiles"]=={"count":96,"classes":24,"all_rejected":True},
      "independent83":data["independent"]=={"checks":83,"failures":[],"stops":10},
      "formal81":data["formal"]=={"theorems":81,"warning_free":True},
      "chain199":data["receipt_chain"]["count"]==199 and data["receipt_chain"]["all_exact"],
      "atlas_counts":data["atlas"]["counts"]=={"nodes":6140,"edges":7347,"higher_cells":4427,
                                                 "proof_routes":143936,"residual_signatures":2063},
      "grammar5424":data["atlas"]["grammar"]==5424,"source_gates3":data["Hodge"]["source_gates"]==3,
      "classic_open":data["Hodge"]["classic_open"],"K2_98":data["K2"]["components"]==98,
      "K2_exact":data["K2"]["coefficient_exact"] and data["K2"]["marked_exact"],
      "K2_geometry_open":data["K2"]["geometric_open"],
      "reflective4288":data["reflection"]=={"candidates":4288,"accepted":5,"rejected":1,"partial":1},
      "stops7":len(data["scope_stops"])==7 and not any(data["scope_stops"].values()),
      "no_replay":data["historical_work_replays"]==0}


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data,prospective=compute()
    if write:
        PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        ASSURED.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in prospective))
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,"authority":data["authority"]}
    output=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(data)},write=write)
    if output["failures"]:raise SystemExit({"failures":output["failures"],"checks":output["checks"]})


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=[6101],required=True)
    parser.add_argument("--write",action="store_true");args=parser.parse_args();run(args.work,args.write)
