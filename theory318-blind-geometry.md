# Theory318 — blind metric/geometry reopening packet

Fresh skeptical/orthogonal advisory pass. Baseline
`bd5b584933c11071ea4db19db7654c45ce461434`. No Theory318 plan, successor,
proposed conclusion, external literature, or corpus mirror was read before
this packet was frozen. The requested internal Theory306 and Theory317
receivers were inspected directly. `automatic_promotions=0`; root alone
adjudicates. This packet changes no atlas, grammar, or benchmark authority.

## 1. Native nonlinear metric reduction is a concrete reopening

Theory306 retains a genuine second-order ruler obstruction, but its scalar
nonlinear elimination residual is not itself the reduced least-squares
metric. This distinction already has a small exact witness.

Use its original three equations F, declared energy E=F^t F/2, stop
p=(1,0,1), and tangent v=(0,1,1). Direct differentiation gives

    J=[[-1,1,-1],[-1,-3,3],[2,0,0]],
    r=D²F(v,v)/2=(1,-1,1), ell=(3,1,2), ell^t J=0.

For a path p+t v+t²w, the t^4 coefficient of E is
`||Jw+r||²/2`. Orthogonal projection to coker J therefore gives

    r_perp=(6,2,4)/7,
    min_w ||Jw+r||²/2 = 4/7.

One minimizer with fixed ruler parameter s=1+t is
`w=(-3/14,-5/14,0)`. By contrast, enforcing F1=F2=0 exactly gives the old
residual `F3=g(s)=2t²+O(t³)`, hence coefficient **2**, not 4/7, in the
same half-energy. Solving selected constraints exactly is not minimizing
the declared constraint energy. The normal-cokernel calculation proves the
displayed jet claim; a new exact SymPy probe independently checked all
entries and the minimizer. No old campaign suite was replayed.

Question: construct the actual local reduced energy at fixed s, its
positive quartic term, and the correctly transported residual metric under
redundant or invertible nonlinear constraint presentations. Give an
order-comparison theorem only on domains where the chosen local minimizers
and their branch guards exist. This is a concrete singular native receiver,
not a renamed arbitrary complex. Smooth pointwise transport
`W(x)=Q(x)^t Q(x)+I-L(x)Q(x)` satisfies `L(x)^t W(x)L(x)=I` and preserves
F-energy exactly; freezing W only at p preserves the leading tangent jet,
not necessarily the whole off-stop energy.

Hostile controls: the Hessian is zero on v while the quartic coefficient is
positive; unweighted redundant equations change the metric; the old exact
F1/F2 elimination yields the wrong coefficient if interpreted as an energy
minimum. Guards: real coefficients, the declared F/W and energy convention,
positive metric, fixed local branch and tangent parameterization. Changing
to the raw squared-circle constraints without metric transport changes the
question. A finite jet is neither a convergent motion nor an all-order
classification. A regular stop and scaled v provide positive/scaling controls.

Theory317's integral example independently sharpens the same *methodological*
warning without identifying its receiver with this one: the Schur quadratic
part omits a genuinely period-22 correction. The zero set of that correction
is exactly 22Z, so its least positive period is necessarily 22, despite
intermediate elimination labels modulo 3 and 5. A new exact check of its
22 frozen residue classes returned only period 22 and correction 75/11 at
n=1. An order-comparison must transport the complete residual/minimizer
relation, not identify the intermediate labels or equate it with nonlinear
ruler obstruction cohomology.

## 2. Removing the absolute Thom obstruction does not preserve support for free

Theory317 correctly excludes the proposed pullback of exact nested-simplex
decorations to the absolute Thom classes: each actual coordinate sphere has
period one. The absolute obstruction is not a universal ban on a new
comparison. A useful reopening is to construct local primitives and their
overlap data on the actual graph carrier, then test them on the first
non-product admissible chain, retaining the deleted support and normal
orientations throughout.

There is a sharp hostile for an overly easy reopening. In one factor,
`P1 minus {1}` is contractible, so ordinary degree-two cohomology no longer
obstructs a primitive. But a compactly supported pole Thom representative
still has integral one. It cannot be the differential of a compactly
supported primitive: the integral of such a differential is zero. Equally,
its normal relative class in `H²(C,C minus {pole};Z)` is nonzero. Thus an
ordinary primitive after deleting {1} does not automatically yield a
support-preserving primitive or a cap comparison. This is a single-factor
support argument; it does not conflate it with H² of the whole threefold
pair (Y,D).

Question: can a finite, explicit local/overlap construction carry those
nontrivial support classes and produce a valid corrected comparison on a
genuinely new non-product admissible chain? Require literal chain maps,
cochain coboundaries, overlap defects, normal Thom periods, and cap-order
defects; no equality of ranks or face labels can substitute for them.
Falsifiers include a lost period, a primitive with undeclared support leakage,
or a chain whose boundary violates the claimed face admissibility. The old
four-simplex cap-order counterexample has precisely such a boundary defect;
it is not an admissible positive example. On the 27 product generators the
caps already commute, so a manufactured nonzero higher correction is not
a discovery. Coefficients, orientation, comparison direction, absolute vs
relative complex, and support are independent guards. No PL-to-Chow return,
general integral moving theorem, or benchmark discharge is claimed here.

## Inspected inputs and executed scope

Read the four principal proof records and their implementations. Inspected
the Theory299 native ruler formulas/rank-energy section, Theory306
deformation tests, and the Theory317 independent geometry review. The
Theory306 native/ordered review was also read while locating the deformation
review; it supplied no candidate in this packet. SETUP supplied environment
context. New probes used the audit4 interpreter through glibc-local-run with
bytecode disabled. There was no external search and no formal verification.

```text
b33054b19d7e863e12eaa4e561cae61511c256c8f0be58d44593d0d6d725e0bb AGENTS.md
7f5ae581d1556e0179eb2be1446944f5a00672ac388c1b78727e7e5bc97f03cd SETUP.md
e5ad13b293b2965f339bb78024db4251adc3822693ab0d9104daebb1f3604904 theory299-metric.md
1bc16a3aa200a26d15454c8bcc85f67e330b43cab8c9329502a2fa177aad425c theory306-deformation.md
c16c9feaaea7239689793a7f474f71d3077d33391e5f2e5ed53a4cc09242c469 theory306-metric.md
1bb548718328cf8af3c969dbabd6999629c77ebe04df13db58511604f4087eed theory306-review-native-ordered.md
6bf6218fa3522b75fb98f53f991293b6bf30c3d382a1744df4e8a7a5a3a0cc70 theory317-metric.md
9698c8a3990a5fb930518dda46e0d69ad23179daa52152525c395d6b3208c82f theory317-geometry.md
afa85261451ba5962129475e8e35bc49faedc88291164f5be62e9d94d541800c theory317-review-charts-geometry.md
c623f1e364249fd99e3bf74c67867f371ba6d444d4aa48eab0b35773c85ebfc2 apoly/theory306_deformation.py
0b101a0f7e1bfac7893fb82f1aeb233949a947369456bd3f43a9b7bc6c9f414b apoly/test_theory306_deformation.py
b2eea2e1d635bbe02036bd7c1973be87f4ce75bd297bef06949ca2b909b573e1 apoly/theory306_metric.py
3842a899e12eef1dbdbfe1e346d92a25f3f1d69d0186694b838b82d0d6df372f apoly/theory317_metric.py
cfe06ca9c170d199e05530865b9a8008d392cc6d7bc818e44722daffeef57a63 apoly/theory317_geometry.py
```
