#!/usr/bin/env python3
"""Full Theory 150 assurance and synthesis, Works 6900--6901."""
from __future__ import annotations

import argparse
import json
import subprocess

from atlas_delta_adapter import digest_file
from theory150_assurance import compute as assurance_compute
from theory150_common import ROOT,emit,materialize,phase_common


ENTRIES={
 6900:("theory150-full-campaign-assurance.md","Theory 150 full campaign assurance","Works 6702--6899 have unique sequential commits and digest-valid zero-failure receipts. The 47-check read-free reconstruction, 65 warning-free Lean shadows, 32 hostile boundaries, append-only grammar/atlas, cumulative documents, and current-root zero-copy adapter agree."),
 6901:("theory-150.md","Theory 150 synthesis","")}
SLUGS={6900:"Theory150-full-campaign-assurance",6901:"Theory150-synthesis"}
PANEL=ROOT/"theory150-full-assurance-panel.json";SYNTHESIS_PANEL=ROOT/"theory150-synthesis-panel.json"

SYNTHESIS=r'''# Theory 150 -- Mixed response, log comparison, and integral attachment depth

Claim 150.200. **Scoped synthesis theorem.** Theory 150 replaces three
schematic interfaces by explicit, independently falsifiable constructions. A
degree-seven Fermat fourfold has a genuine rank-two infinitesimal variation
with a nonzero mixed response face; a two-dimensional logarithmic common cover
unifies residue, period, intersection, signed refinement, and metric data; and
the rank-216 Ramanujan coefficient packet has a complete integral Smith
calculation whose deepest torsion is created only by cross-block attachment.
In parallel, a regulator-nonzero Kummer higher cycle supplies a positive K2
control, the native modulus attempt yields a localized two-corner obstruction,
and a full superconnection pipeline is enclosed by rigorous complex balls up
to a sharply isolated derivative-remainder gap.

The conclusions below retain carrier, coefficient, branch, metric, authority,
and quantifier. They do not prove the classic Hodge conjecture, integral
Fermat Hodge saturation, a Fermat higher-Chow cap, the categorical Kähler
paper's open conjecture, or a universal weak-fan theorem.

## 1. Corrected trust boundary

Wave 21 contributed productive K2, log-cover, interval, and composition leads,
but three proposed casts were rejected before use. The product of six
projective coordinates has degree six and is not a septic deformation in
$\mathbf P^5$; an order-seven Kummer deck action is finite semisimple symmetry,
not a nilpotent logarithm of unipotent monodromy; and a product of chart discs
is not a genuine two-parameter variation without an independent
Kodaira--Spencer witness.

The corrupted presentation of `theory-149.md` was re-encoded without changing
its scope. Frozen evidence containing a stale boolean was not rewritten; its
replacement is represented by a supersession edge. Fibre and residual
adapters are dialect- and version-tagged lossless lenses: fields unused by a
client survive in a remainder, and unknown is distinct from absent.

## 2. A genuine septic bi-variation

Let

\[
 F=\sum_{i=0}^{5}x_i^7,\qquad
 G=x_0^5x_1x_2,\qquad H=x_3^5x_4x_5,
\]

and set $X_{u,v}=(F+uG+vH=0)\subset\mathbf P^5$. For the ternary block
$a^7+b^7+c^7+ua^5bc$, the projective gradient vanishes precisely when

\[
 5^5u^7+7^7=0.
\]

Indeed, a nonzero singular point has $(b/c)^7=1$ and $(a/c)^7=5$; eliminating
the ratios gives the equation, and the converse is obtained after choosing
the corresponding roots. Consequently the full family is smooth over

\[
 \operatorname{Spec}\mathbf Q[u,v,
 ((5^5u^7+7^7)(5^5v^7+7^7))^{-1}].
\]

The compactified base discriminant is a transverse union of vertical and
horizontal components. This is an SNC statement about the base divisor, not
an unsupported semistability theorem for the total hypersurface.

At the Fermat point,

\[
 R=\mathbf Q[x_0,\ldots,x_5]/(x_0^6,\ldots,x_5^6).
\]

The distinct classes $[G],[H]\in R_7$ give Kodaira--Spencer rank two.
Multiplication by either class from $R_1$ to $R_8$ has rank five, and their
joint map is injective. Yet $G^2=H^2=0$ in $R$, while $GH\ne0$ and
multiplication by $GH:R_1\to R_{15}$ has rank four. For example, with
$P=x_1$, the pure second responses vanish and $PGH$ survives. Griffiths'
residue derivative is

\[
 \partial_u\partial_v\operatorname{Res}\frac{P\Omega}{F+uG+vH}
 =2\operatorname{Res}\frac{PGH\Omega}{F^3}.
\]

Thus $\mathbf Q[g,h]/(g^2,h^2)$ occurs literally in the response algebra. The
point, two first-direction edges, and mixed face are an object-per-relative-
dimension witness: neither edge contains the interaction stored on the face.

The tensor-Jordan operators $N_1=N\otimes I$ and $N_2=I\otimes N$ have the
same square-zero multiplication table. This is an exact table adapter, not a
claim that the septic variation is a nilpotent orbit. A separate hybrid
$s x_0B_6+r(F+tG_-)=0$ keeps the known two-component semistable boundary while
adding a genuine transverse Kodaira--Spencer direction. It has one imported
rank-520 logarithm $N$ with $N^2=0$; the smooth direction is not a second $N$.

## 3. Surface residue--period--intersection geometry

On $\bar B=\mathbf P^1_s\times\mathbf P^1_t$, the coordinate boundary has
characteristic monoid $\mathbf N^2$ at a crossing. The double Čech cubical
index has four vertices, four edges, and one interaction face. It is kept
distinct from the ordinary nerve of the four product opens, which can contain
a 3-simplex.

For $\omega=d\log s\wedge d\log t$, three receivers agree:

\[
 \operatorname{res}_{s=0}\operatorname{res}_{t=0}(\omega)
 =\frac1{(2\pi i)^2}\int_{|s|=|t|=1}\omega
 =[s=0]\cdot[t=0]=1.
\]

Double inversion preserves $\omega$; one inversion reverses it. The product
Fubini--Study metric is exactly inversion-invariant. For coordinate Euclidean
cotangent norms on a radius-$R$ double annulus, the two-form distortion is
$[R^{-4},R^4]$: the upper bound improves from 16 to $81/16$ when $R$ changes
from 2 to $3/2$.

The oriented square maps to its $2\times2$ subdivision by sending each edge
to its two-edge path and its face to the sum of four faces. Sparse integral
calculation verifies $\partial f=f\partial$ in degrees one and two. The signs
are the Koszul signs in the tensor product of two interval complexes.

The local quadrant and its faces form a finite combinatorial fan. The product
of two semistable pencils supplies an actual two-log carrier, but its fibres
have dimension eight. Hodge admissibility on the new septic carrier, and
strong weak-fan compatibility beyond the sourced surface-base theorem, remain
open.

## 4. Positive and negative K2 controls

For a smooth complex surface, the operative interface is

\[
 K_2^M(\mathbf C(X))\longrightarrow
 \bigoplus_{C\in X^{(1)}}\mathbf C(C)^\times
 \longrightarrow\bigoplus_{p\in X^{(2)}}\mathbf Z.
\]

On Sato's desingularized Kummer cover, the strict-transform curve and an
exceptional curve meet in $p^+,p^-$. The functions

\[
 \psi_c=\frac{v+c}{v-c},\qquad \phi_c=\psi_c^{-1}
\]

have inverse divisors, so $(\widetilde C,\psi_c)+(Q,\phi_c)$ is closed. The
two affine charts glue by $v=1/w$, and the corresponding function formulas
agree on the overlap. A finite étale square-root cover marks the points.
Sato's sourced Picard--Fuchs/normal-function calculation proves
$\xi_1-\xi_0$ has nonzero transcendental regulator for very general
parameters, hence is indecomposable; its orbit packet has rank at least 18.
This receiver certifies that the cycle is not one global tame boundary.

By contrast, the native Theory 149 rational-surface pair remains the tame
boundary of one global symbol. At $\lambda=\infty$, the valuations of
$f=(t-a)/(t-b)$ on the two limiting components are $(1,-1)$. With
$q=1/\lambda$, the local determinant exponents of $\{f,q\}$ are $+1$ and
$-1$. Their sum is zero by reciprocity, but each corner fails the modulus-one
condition. Constants and parameter units have zero $t$-valuation and cannot
repair this within the tested ansatz. An explicit relative/modulus correction,
an explicit K2-valued Čech overlap representative for the Kummer class, and a
map to the Fermat response channels remain open.

## 5. Integral Fermat coefficient lattice

For 36 projective nonzero directions $k\in\mathbf F_7^3$ and six affine
levels $r$, form the 343-entry columns

\[
 c_{k,r}(I)=\begin{cases}6,&k\cdot I=r,\\-1,&k\cdot I\ne r.\end{cases}
\]

Every column sums to zero and has norm 2,058. Within one direction the Gram
block is $343(7I-J)$; different projective directions are rationally
orthogonal. Exact Smith reduction over $\mathbf Z$ gives

\[
 1^{\times1},\qquad 7^{\times80},\qquad
 49^{\times125},\qquad343^{\times10}.
\]

Hence the rank is 216, the saturation index is $7^{360}$, the quotient
exponent is 343, and the saturated inherited metric has discriminant
$7^{828-720}=7^{108}$. Each six-column direction block has Smith factors
$(1,7,7,7,7,7)$, so separate block saturation accounts for only $7^{180}$.
The other $7^{180}$ is a cross-block incidence effect, and no individual
block has the factors 49 or 343. This is the campaign's strongest exact
fold/factorization surprise.

The ambient integral object is the coefficient lattice in $\mathbf Z^{343}$.
Computing the integral kernel, cokernel, torsion, and primitive normalization
of the geometric plane cycle-class map is still required before any statement
about the integral Fermat Hodge lattice.

## 6. Interaction, search, and validated numerics

The fifteen prior interaction rules now form a guarded partial composition
algebra on their linear fragment. Composition replaces one matching input,
retains all other obligations, and unions guards and residuals. Refine followed
by coarsen returns to the same sort but is not an identity without its
retraction residual. Copy and erase live on a separately typed nonlinear PROP
boundary. Lossless lenses preserve opaque dialect fields. On the mixed
response fixture, proof-tree cost is 53 and shared-DAG cost is 32; both paths
remain stored.

Reflection recovered four strict routes and retained three relaxed routes with
their debts. Two candidates ranked as genuine surprises: the square-zero
jet/nilpotent table and the extra $7^{180}$ cross-block saturation. Search
made these relations visible; it supplied no authority beyond the native
checks.

The full polar-repaired superconnection was independently evaluated in
160-bit Arb complex balls. The graded $36\times36$ regular-representation
exponential, two-by-two polar square root, principal logarithm, metric flow,
and nuclear mass all remain enclosed. At coupling steps $1/25,1/50,1/100$,
the centered second stencils are rigorously negative near
$-46.5566,-46.4099,-46.3705$. Singular-value and minus-one branch distances
have positive lower bounds. These are validated finite differences, not yet a
validated derivative: uniform third metric-time and fourth coupling-derivative
bounds are missing. The original source flow also remains distinct from the
polar repair.

## 7. Global integration and assurance

The append-only grammar grows from 6,259 to 6,491 productions. The Theory 150
atlas root has

\[
\begin{array}{c|r}
\text{nodes}&7,133\\
\text{edges}&8,360\\
\text{higher cells}&4,528\\
\text{proof routes}&149,600\\
\text{residual signatures}&2,107
\end{array}
\]

for 171,728 addressable records across 54 manifests. Recursive JSONL,
disposable SQLite, and lazy federation have equal semantic digest, with zero
copied payloads. A 25-record current-root store keeps eight handles, two
lossless adapters, one interaction schema, seven proof-route handles, and six
client addresses.

A read-free reconstruction has 47 passing checks. Lean compiles 65 uniquely
named theorem shadows, including eleven explicit scope stops, with warnings as
errors. Thirty-two phase-specific hostile casts are rejected. Works
6702--6901 are contiguous, have one commit and one digest-valid zero-failure
receipt each, and replay no historical Work.

## 8. Consequence

Theory 150 supplies a concrete general pattern: components can be independent
in a coarse shadow while their attachment creates a new relative-dimensional
object. It appears as a mixed period face after two square-zero directions, as
a logarithmic residue/period/intersection face, as two reciprocal but locally
nonzero K2 corner symbols, and as deeper 7-adic saturation across rationally
orthogonal blocks. This is a mathematically testable strengthening of the
typed-complex idea, not a global ontology.

The next campaign should target the missing comparison maps rather than add
names: a polarized two-log septic carrier, the explicit K2 Čech/modulus
correction and regulator, the integral plane cycle-class map, and a true
Taylor/Fréchet enclosure of the coupled response jet. Those are the shortest
routes by which the new interaction principle can affect the classic Hodge,
categorical Kähler, and higher-cycle benchmarks.

> **Freeze evidence, not ontology.**
'''

def integration():
    grammar=json.loads((ROOT/"theory150-grammar-integration-panel.json").read_text())["grammar"]
    atlas=json.loads((ROOT/"theory150-atlas-integration-panel.json").read_text())["atlas"]
    docs=json.loads((ROOT/"theory150-document-integration-panel.json").read_text())["documents"]
    ms=json.loads((ROOT/"theory150-multiscale-panel.json").read_text())
    manifest=json.loads((ROOT/atlas["path"]).read_text())
    source_exact=all(digest_file(ROOT/x["path"])==x["file_sha256"] for x in manifest["deltas"].values())
    return {"grammar":grammar,"atlas":atlas,"documents":docs,"multiscale":ms,"source_digests_exact":source_exact}

def compile_python():
    files=sorted((ROOT/"apoly").glob("*theory150*.py"))+[ROOT/"apoly/typed_interactions_v2.py"]
    run=subprocess.run(["python","-Werror","-m","py_compile",*map(str,files)],cwd=ROOT,text=True,capture_output=True)
    return {"files":len(files),"returncode":run.returncode,"stdout":run.stdout,"stderr":run.stderr,"clean":run.returncode==0 and not run.stdout and not run.stderr}

def compute(last):return {"assurance":assurance_compute(last),"integration":integration(),"Python":compile_python(),"historical_work_replays":0}

def common(work,data):
    a=data["assurance"];i=data["integration"];atlas=i["atlas"]
    return {**phase_common(work,ENTRIES[work][0]),"receipts":a["chain"]["all_exact"],
      "independent47":a["independent"]["check_count"]==47 and a["independent"]["failures"]==0,
      "read_free":a["independent_audit"]["clean"],"formal65":a["formal"]["warning_free"] and a["formal"]["theorem_count"]==65,
      "hostile32":a["hostiles"]["total"]==32 and a["hostiles"]["all_nonzero"],"grammar6491":i["grammar"]["target"]==6491,
      "atlas_counts":atlas["global_counts"]=={"nodes":7133,"edges":8360,"higher_cells":4528,"proof_routes":149600,"residual_signatures":2107},
      "atlas_recursive":atlas["recursive_exact"] and atlas["prefix_exact"],"SQLite_exact":atlas["SQLite"]["semantic_digest"]==atlas["digest"],
      "lazy_exact":atlas["lazy"]["counts"]==atlas["global_counts"] and atlas["lazy"]["semantic_payloads_copied"]==0,
      "source_digests":i["source_digests_exact"],"typed":all(i["documents"]["typed"].values()),"roadmap":all(i["documents"]["roadmap"].values()),
      "multiscale":i["multiscale"]["recursive_exact"] and i["multiscale"]["SQLite_exact"] and i["multiscale"]["payloads_copied"]==0,
      "Python":data["Python"]["clean"],"no_replay":data["historical_work_replays"]==0}

def synthesis_checks(data):
    text=(ROOT/"theory-150.md").read_text();required=("Claim 150.200","5^5u^7+7^7","rank four","rank at least 18","7^{360}","7^{108}","160-bit Arb","6,491","171,728","classic Hodge conjecture","Freeze evidence, not ontology")
    return {**common(6901,data),"prefix199":data["assurance"]["chain"]["count"]==199,"synthesis_terms":all(x in text for x in required),"scope_stops":all(x in text for x in ("do not prove the classic Hodge conjecture","integral Fermat Hodge saturation","Fermat higher-Chow cap","universal weak-fan"))}

def run(work,write=False):
    if write and work==6900:materialize(work,ENTRIES,SLUGS)
    if write and work==6901:
        (ROOT/"theory-150.md").write_text(SYNTHESIS)
        (ROOT/"work-6901.md").write_text("# Work 6901 -- Theory 150 synthesis\n\nClaim 150.200 is established in [theory-150.md](theory-150.md). Machine-checkable scoped evidence: [Theory150-synthesis-v1.json](evidence/Theory150-synthesis-v1.json).\n\n> **Freeze evidence, not ontology.**\n")
    data=compute(work-1);checks=common(work,data) if work==6900 else synthesis_checks(data)
    if work==6900:checks["prefix198"]=data["assurance"]["chain"]["count"]==198
    if write:(PANEL if work==6900 else SYNTHESIS_PANEL).write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks,write=write)
    if result["failures"]:raise SystemExit({"work":work,"checks":result["checks"]})
    return result

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=(6900,6901),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
