# Work 453 — The categorical closure is a nested fold tower

Status: complete. Date: 2026-08-30.

## 1. The new common structure

The completed categorical comparison now has the form

```text
CC^-_II(End(K)) --Psi--> completed curved bars
                              <--> twisted forms
                              <--> Jacobian top forms.
```

The first arrow is the Work-449 Morita/connection/factorial-HKR
quasi-isomorphism. The next two comparisons are explicit special deformation
retracts. If their data are written

```text
(q,j,H_q): C <--> A,
(r,s,h_H): A <--> H,
```

then their composite is

```text
P = r q,
I = j s,
H = H_q + j h_H q.
```

Direct calculation gives

```text
P I = id,
D H + H D = id-I P,
P H = H I = H^2 = 0.
```

Thus the completed bar-to-Jacobian comparison is itself a special
deformation retract. More strongly,

```text
ker(r q) = ker(q) direct-sum j(ker(r)).
```

The two kinds of discarded information are not conflated: bar-slot and
curvature/Connes histories live in the first contracted layer; exact-form and
HPL-gauge histories live in the second.

The categorical source `Psi` is deliberately not called a third split fold.
Its inverse exists in the derived category, but explicit corrected `End(K)`
bar words and a chain inverse have not been materialized.

## 2. Split lifts compose strictly

For one special retract, an automorphism `T` of the target has the
kernel-fixed lift

```text
Split_(q)(T) = j T q + (1-j q).
```

If `U` is any chain lift with `q U=T q`, then

```text
S=H_q(U-Split_(q)(T))
```

is a homotopy from `U` to the split lift. For the nested tower one obtains the
strict identity

```text
Split_(r q)(T) = Split_(q)(Split_(r)(T)).
```

Consequently, if `T^m=id`, the fully split action has literal order dividing
`m` on the whole completed carrier. This is stronger than merely knowing its
derived order.

An exact two-stage rational fixture reproduces the A2 control:

```text
geometric whole-carrier action     order 6
outer-kernel split only            order 6
both kernels split                 order 3.
```

The direct comparison homotopy equals the sum of the outer and lifted inner
homotopies. This is a literal composition-coherence equation, not an inferred
higher cell.

## 3. Object per coherence degree

The bounded carrier now contains witnessed data in four consecutive degrees:

| degree | supplied objects |
|---|---|
| 0 | completed bars, twisted forms, and Jacobian forms |
| 1 | the composite fold and section |
| 2 | the nested contraction, symmetry comparison, and coupled `fu+uf` filler |
| 3 | direct-versus-sequential homotopy-pasting coherence |

This is the strongest local object-per-dimension realization in the completed
line. Its correct interpretation remains

```text
dimension = witnessed coherence degree,
decoration = semantic, chain, analytic, or proof meaning.
```

It does not assign one universal mathematical operation to each dimension.

## 4. ETP admission is explicit and external

Two `rewrite:2` cells and one `rewrite:3` cell are declared under an external
dg-fold signature. Their boundaries are respectively:

1. `id` versus the composite projector `IP`;
2. a geometric symmetry lift versus its nested split lift; and
3. the direct comparison homotopy versus the pasted outer/inner homotopies.

Every boundary, orientation, homotopy, and constructor is named. No frozen
Work-126 magma-term constructor is changed. The Work-438 mixed cell is also
retained in its coupled form: six of the eight individual `fu` or `uf`
equations still fail, so it is not split into fictional independent fillers.

## 5. The guarded EML port finds exactly the infinitesimal part

Write the single elementary operator as `EML_op` to avoid confusing it with
Eilenberg–Mac Lane objects. On the safe-real chart `t>0`, derived macros give

```text
x(t)=exp(log(t)/3) x,
y(t)=exp(log(t)/4) y.
```

Their first jets at `t=1` are `(1,1/3)` and `(1,1/4)`. Sixteen occurrence-fold
tests recover

```text
E(x^a y^b)=(a/3+b/4)x^a y^b,
E(x^3+y^4)=x^3+y^4.
```

On the E6 Jacobian top modes, these local weights recover the raw product
monodromy exponents

```text
(7,10,1,11,2,5) mod 12.
```

They do not by themselves produce a loop around `t=0`, because the safe-real
chart has no complex `LogLift` or deck class. They also do not produce the
one-fold Thom–Sebastiani suspension sign. Adding that separately shifts the
exponents by six to

```text
(1,4,7,5,8,11),
```

the corrected Work-452 Coxeter spectrum. EML therefore gains a precise Euler
and infinitesimal Gauss–Manin port, while topology supplies branch transport
and suspension parity.

## 6. Consequences across the lineages

The HDAG fold principle is now realized twice inside the analytic/categorical
carrier: a semantic release is accompanied by a section and an explicitly
contracted history fiber. The histories are not erased; coordinate order,
colored perturbation words, exact forms, and geometric kernel actions remain
available as resolution data.

Factorization enters at the categorical source. `End(K)`,
`K^vee tensor_B^L K`, and the higher products `m_3,m_4` supply the compact
generator and diagonal meaning that unary cohomology alone missed. The
Morita source, completed poly/bar resolution, fold tower, and Jacobian sector
therefore meet in one diagram without being declared identical carriers.

The non-isolated control keeps the boundary sharp: completed HKR can survive
when the Jacobian target is infinite and the MF category is nonproper. A
finite polarized categorical fold is therefore an isolation/properness
consequence, not part of the bare completed-HKR theorem.

## 7. Frozen evidence

The exact fixture checks 34 matrix equations with zero failures. It retains
seven rejected overclaims and three reopening ports: native magma-ETP
admission, complex EML branch data, and an explicit inverse to `Psi`.

```text
report  Coh_poly/work453-completed-fold-higher-adapters/v1
digest  7a4734be0de391aef09d4c0b580af27c3a77c727e25e79c176f098702a6ca7d8
```

> **Freeze evidence, not ontology.**

