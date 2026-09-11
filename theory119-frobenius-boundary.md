# The Frobenius request changes receiver

Status: native no-go, finite positive shadow, and retained spectral frontier.
Date: 2026-09-11.

## 1. Tate diagonal source gate

Nikolaus--Scholze define, for a prime `p`, the natural spectral map

\[
\Delta_p:X\longrightarrow(X^{\otimes p})^{tC_p}.          \tag{119.21a}
\]

Their exactness proposition explains its additivity: in the expansion of
`(X0+X1)^tensor p`, every mixed word is induced from the trivial subgroup and
is killed by Tate; only the two pure words survive. Their Theorem `thmnogo`
also proves that the analogous natural transformation in `D(Z)` induces zero
on homology and admits no lax symmetric monoidal refinement.

This Tate diagonal source gate distinguishes a genuine positive spectral
operation from a classical-algebra request with the same notation.

## 2. Scaling no-go for a raw tensor diagonal

Suppose `Delta_V:V -> V^tensor p` were a natural linear operation on rational
vector spaces. On `V=Q`, write `Delta(1)=c`. Naturality under multiplication
by `lambda`, together with linearity, would give

\[
\lambda c=\lambda^p c.
\]

For `p=2,lambda=2`, the defect is `2c`; hence `c=0`. Naturality along every
map `Q -> V`, `1 |-> v`, then makes `Delta_V(v)=0`. Therefore

\[
\boxed{\text{the only natural linear raw tensor diagonal is zero}.}       \tag{119.21}
\]

The calculation is exhaustive for the declared prime/scalar controls and
already applies to any universal coefficient construction containing the
rational one-dimensional subproblem.

## 3. Basis-port cocycle

A chosen basis can define `Delta_B(e_i)=e_i^tensor p`, but under the rescaling
`B |-> lambda B` its fixed-coordinate weight is

\[
\Delta_{\lambda B}=\lambda^{p-1}\Delta_B.                \tag{119.22}
\]

This Basis-port cocycle is nontrivial. In dimension two, the shear
`e2 |-> e1+e2` gives the quadratic mixed defect `2 e1 e2`. The family is
equivariant only while the basis remains an input port; it fails descent after
that port is forgotten. This is exactly the presentation failure the project
must not hide.

## 4. Derived algebraic no-go and Spectral receiver

The stronger source theorem says every natural map

\[
C\longrightarrow(C^{\otimes_{\mathbb Z}p})^{tC_p}
\quad\text{in }D(\mathbb Z)                              \tag{119.23}
\]

is homologically zero. Thus passing from modules to ordinary chain complexes
does not repair the request.

In spectra, by contrast,

\[
X\longrightarrow(X^{\otimes p})^{tC_p}                  \tag{119.24}
\]

is canonical and lax symmetric monoidal. The Spectral receiver has an actual
mechanism—the induced mixed summands vanish after Tate—which raw algebra and
ordinary derived tensor lack. “Spectral relift” is therefore a load-bearing
type change, not richer terminology for the same map.

## 5. Characteristic-two shadow

Over `F_2`, the polynomial law

\[
F_V:V\longrightarrow\operatorname{Sym}^2(V),\qquad v\mapsto v^2          \tag{119.25}
\]

is additive, natural, and Frobenius-semilinear. Exhaustive enumeration checks
all vector spaces of dimensions one through three and every linear
endomorphism: 2, 16, and 512 maps respectively.

This Characteristic-two shadow is useful but has the wrong target. It has no
Tate quotient, circle action, cyclic-bar faces, or coefficiented Frobenius
coherence. It is neither a raw tensor diagonal nor a cyclotomic structure.

For the hostile partitions, the diagonal-image annihilator depths are
`(1,3)` versus `(2,2)`, and the full symmetric-square depths are
`(1,1,3)` versus `(2,2,2)`. Thus the symmetric-square filtration diagnostic
separates them. Separation does not upgrade its authority.

## 6. Coefficiented cyclotomic interface

The old open edge is now split into four additional structures:

1. a spectral enhancement of the ported coefficient carrier;
2. a `C_p` action on its `p`-fold coefficient words;
3. a Tate/Frobenius map compatible with cyclic-bar faces and degeneracies;
4. independent-port descent and the resulting coherence square.

None is constructed merely by Theorem 119.A or by the symmetric-power toy.
The coefficiented cyclotomic interface therefore remains open, but its
receiver and obligations are no longer ambiguous.

The Comparison span is

```text
algebraic word --homologically zero Tate request--> algebraic Tate target
      |                                                |
 spectral relift (missing)                    Eilenberg--MacLane comparison
      v                                                v
spectral word --------canonical Tate diagonal--------> spectral Tate target.
```

There is no nonzero algebraic filler for the top route.

## Theorem 119.C -- Frobenius receiver theorem

The universal natural diagonal needed for a bare algebraic coefficient word
does not exist nontrivially at the raw-module level and is homologically zero
at the `D(Z)` Tate level. The correct universal Tate diagonal lives in
spectra. Characteristic-`p` symmetric powers provide a useful semilinear
shadow which can retain filtration depths, but not yet a coefficiented
cyclotomic lift.

Consequently Theory 118's open Frobenius request was posed in the wrong
receiver if interpreted algebraically. It is not refuted after spectral
relift; it is refined into four explicit construction obligations.

> **Freeze evidence, not ontology.**
