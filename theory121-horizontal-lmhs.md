# Theory 121 horizontal response, residual metric, and limiting boundary

Status: native tangent theorem with source-bounded Hodge adapters.
Date: 2026-09-11. Works 3273--3282.

## 1. The second fundamental form is the residual solder form

On the projective root chart `M_d subset P(A_d)`, give the trivial bundle
`A_d tensor O` its label connection `d`. Let `L=O(-1)` and `Q_d=A_d/L`.
For a local generator `c=a-mean(a)1`, the second fundamental form is

\[
 \theta:L\longrightarrow Q_d\otimes\Omega^1_{M_d},\qquad
 \theta(c)(\dot a)=[\dot a-\overline{\dot a}\mathbf1].      \tag{121.8}
\]

Its kernel before quotienting root velocities is
`span(1,a)`: translation and scaling. Hence it induces

\[
 T_{[a]}M_d
 =k^d/\operatorname{span}(\mathbf1,a)
 \xrightarrow{\sim}\operatorname{Hom}(L_a,Q_{d,a}).        \tag{121.9}
\]

This is the standard tangent identification for projective space, now
identified with the Theory 120 incidence residual.

**Theorem 121.E (residual solder theorem).** The incidence quotient is not
merely adjacent to root variation: after the tautological-line twist it is
the tangent bundle of root moduli,

\[
 Q_d\cong L\otimes T M_d.                                  \tag{121.10}
\]

The centered-root line has no nonzero horizontal direction on `M_d` for the
label connection. Its failure of horizontality is maximally ranked and is
exactly the incidence residual.

## 2. Connection type matters

The label connection is not silently identified with a Gauss--Manin
connection on hypersurface cohomology. If a comparison trivialization writes

\[
 \nabla^{GM}=d+\Gamma,
\]

then the actual defect of the centered line is

\[
 \theta_{GM}=\theta+q\Gamma|_L.                             \tag{121.11}
\]

Horizontality requires the second term to cancel the solder isomorphism. A
source theorem constructing `Gamma` is therefore the missing adapter; fiber
rank or monodromy alone cannot supply it.

## 3. The metric is intrinsic to the residual

Over `C`, equip `A_d subset C^d` with the standard Hermitian form. If `v` is a
root velocity, remove its translation and scaling components:

\[
 v_A=v-\bar v\mathbf1,
 \qquad v_Q=v_A-\frac{\langle v_A,c\rangle}{\langle c,c\rangle}c.
\]

The Fubini--Study metric is

\[
 \|[v]\|^2_{FS}=\frac{\langle v_Q,v_Q\rangle}{\langle c,c\rangle}. \tag{121.12}
\]

Under (121.9), this is the quotient/incidence-residual norm. The Chern
curvature of `L=O(-1)` is negative Fubini--Study curvature (up to the standard
`i/2pi` convention), and Gauss--Codazzi writes it as minus the squared second
fundamental form. Thus the metric cost of changing the centered factor is
measured directly on the incidence quotient.

This is a Hermitian orthogonal splitting, not an algebraic or flat splitting
of (121.2).

## 4. Tensor filtration response

For `m+1` binary factors, tensor the tautological sequences. The filtration by
the number of quotient factors has associated graded

\[
 \bigoplus_{|S|=r}
 \bigotimes_{s\notin S}L_s\otimes\bigotimes_{s\in S}Q_s.   \tag{121.13}
\]

The label connection obeys Leibniz: its first off-diagonal response is the sum
of the solder forms in the `L` slots and raises `r` by one. For `m=2,d=7`,
the ranks remain

```text
r=0,1,2,3:  1, 15, 75, 125.
```

The response is structured by subsets rather than a single dense matrix. It
is the object-per-relative-dimension form of the tensor filtration.

## 5. Braid reflection equals the simple collision kernel

A transposition `(ij)` acts orthogonally on `A_d`. With
`alpha_ij=e_i-e_j`, it is the reflection

\[
 T_{ij}(x)=x-(x_i-x_j)\alpha_{ij}.                          \tag{121.14}
\]

Therefore `im(1-T_ij)=k alpha_ij`. The weighted fold for the simple collision
`a_i=a_j` has the same kernel. Tensoring one colliding binary factor with `m`
unchanged augmentation factors gives rank `(d-1)^m`; at `m=2,d=7` this is
`36`.

This is an exact Coxeter/fold/specialization relation on the finite
root-labelled packet.

## 6. Finite monodromy is not nilpotent monodromy

The transposition has eigenvalues `+1` and `-1`. After the quadratic base
change that orders the two roots, its square is the identity, so its unipotent
part is the identity and

\[
 N=\log T_u=0.                                               \tag{121.15}
\]

The collision fold kernel is the `-1` eigenspace, but it is not `im N`.
Consequently it is a specialization-identification kernel, not by itself a
vanishing-cycle or LMHS weight piece. A singular hypersurface may have extra
unipotent vanishing cohomology outside this finite algebraic subpacket.

Pearlstein and Hayama--Pearlstein supply admissible nilpotent-orbit and
reduced-limit receivers once an actual VHS/VMHS and its unipotent monodromy
are supplied. They do not identify (121.14) with (121.15).

## 7. Split IVHS annihilates the explicit plane/MF sector

For one squarefree binary form of degree `d`, its Jacobian ring is an Artinian
complete intersection of two generators of degree `d-1`, with socle degree
`2(d-2)`. A boundary--bulk generator `q_r` has degree `d-2`. A split-family
deformation `dot F_s` has degree `d` in that same binary factor, so

\[
 \deg(q_r\dot F_s)=2d-2>2d-4;
\]

the product vanishes in that factor's Jacobian ring. By Thom--Sebastiani, the
full tensor boundary--bulk class is annihilated by every deformation that
changes only one binary summand.

Under the source-backed Jacobian-ring description of IVHS, this explains why
the explicit plane/MF classes remain of Hodge type throughout the split
family. It does not say that universal hypersurface variation vanishes:
mixed degree-`d` monomials distributed among several binary factors can remain
below every factor's socle and act nontrivially.

**Theorem 121.F (split-horizontal/full-variation separator).** The split
deformation tangent lies in the IVHS annihilator of the explicit tensor-
augmentation Hodge packet, while the universal mixed tangent need not. The
full packet can be flat and Hodge as individual root-labelled classes even
though its coefficient-selected centered line has the nonzero solder response
of Theorem 121.E.

## 8. Boundary verdict

The campaign obtains a complete infinitesimal description on the smooth root
chart and a sharp boundary separator:

```text
label collision kernel = reflection anti-invariants = relative fold kernel,
but not, without a nearby-cycle comparison, an LMHS N-image.
```

The next cycle module determines what the finite flat classes actually are.
An LMHS calculation for the complementary transcendental/vanishing sector
remains open.

> **Freeze evidence, not ontology.**
