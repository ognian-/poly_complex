# Complete-intersection envelope and formal defect receiver

Status: native and source-guarded theorem development. Date: 2026-09-10.

## 1. The complete-intersection envelope

Set

\[
 S=\mathbb Q[t,x,y],\quad f_1=x^2,\quad f_2=xy-ty^2,
 \quad B_2=S/(f_1,f_2),\quad B_3=B_2/(y^3).            \tag{116.19}
\]

The pair `(f_1,f_2)` is a regular sequence over the total base. Modulo `x^2`,
write an element uniquely as `a(t,y)+x b(t,y)`. Multiplication by `f_2`
has ordinary and `x` coefficients

```text
-t y^2 a,
y a - t y^2 b.
```

Their simultaneous vanishing first forces `a=0` and then `b=0`. Thus `f_2`
is a non-zero-divisor after `f_1`, and `K_2` resolves the
**complete-intersection envelope** `B_2`.

Regularity is not preserved by the special base change: at `t=0`, `(x^2,xy)`
has height one. This is recorded rather than used to invalidate regularity of
the total sequence.

## 2. Annihilator–image exact sequence

The elementary identity

\[
 (x+ty)(xy-ty^2)=x^2y-t^2y^3                     \tag{116.20}
\]

gives `t^2 y^3=0` in `B_2`. The element `t y^3` is nonzero. Indeed the map

\[
 B_2\longrightarrow \mathbb Q[t,y]/(t^2y^2),qquad x\longmapsto ty,
                                                               \tag{116.21}
\]

is well defined and sends `t y^3` to a monomial not divisible by `t^2y^2`.
It also shows `y^3` is nonzero. Since the base is a DVR after localization,

\[
 \operatorname{Ann}_{B_2}(y^3)\cap\mathbb Q[t]_{(t)}=(t^2).    \tag{116.22}
\]

The entire excess sits in the **annihilator–image exact sequence**

\[
 0\to\operatorname{Ann}_{B_2}(y^3)\to B_2
 \xrightarrow{y^3}B_2\to B_3\to0.                  \tag{116.23}
\]

Because `K_2` resolves `B_2`, the three-potential carrier is

\[
 K_3\simeq K(B_2;y^3).                               \tag{116.24}
\]

Its relative first homology is `Ann_B2(y^3)`. Under this reduction, the
Theory-114 syzygy `s_2` maps to `t^2`; after inverting `t`, the normalized
generator `zeta` maps to `1`. Thus the lattice
`t^2R subset R` is intrinsic to the annihilator of the relative attachment.

## 3. A formal supported defect receiver

Let `J=(y^3)` be the image in (116.23). It is a principal coherent `B_2`-ideal,
is killed by `t^2`, and vanishes after inverting `t`. Therefore

```text
local:               J
generic:             0
formal completion:   J tensor Q[[t]]
punctured completion:0.
```

This is the **formal supported defect receiver** missing from the earlier
generic-only comparison. HPV `Coh^-` formal gluing applies to the coherent
object on the complete-intersection envelope, and Gaitsgory's formal-support
kernel places it in `IndCoh(Spec B_2)_{V(t)}`. No identification of this
kernel with a classical singularity category is made.

The receiver has two complementary objects:

- `Ann_B2(y^3)` retains the generic exterior direction and its integral
  lattice; and
- `J=(y^3)` retains the wall-supported image killed to exact order two.

They meet as kernel and image of one multiplication cell.

## 4. Augmentation bar receiver and compactness boundary

Generically, (116.24) is

\[
 E=B_F\otimes\Lambda(\zeta)\longrightarrow B_F.       \tag{116.25}
\]

The augmentation bar receiver is the derived self-intersection

\[
 B_F\otimes_E^{\mathbb L}B_F.                          \tag{116.26}
\]

It has one copy of `B_F` in every Tor degree. Thus the defect survives as an
unbounded coherent bar history. It lies naturally in a presentable or
almost-perfect setting, but is neither perfect nor bounded coherent. In
particular, restriction of the perfect `B_F`-unit to `E` is not perfect.

Extension on `Perf` and the full module adjunction still exist. The objectwise
bar receiver does not by itself prove that a quotient of `Coh^-` by `Perf`
glues formally or gives the desired singular category.

## 5. Classicalization and presentation loss

The map `K_3 -> H^0(K_3)=B_3` kills all negative homology, including the
marked `s_1` and `s_2` classes. When a closed negative-degree multiplication
morphism is sent to zero, its cone becomes the cone of the zero morphism—a
split sum with a shift—not the zero object. A **zero morphism is not a zero
cone**.

Direct classicalization therefore loses the negative attachment. Retaining
the envelope `B_2`, the ideal `J`, the annihilator, or the bar self-intersection
records precisely what was lost. This is a presentation-loss theorem, not a
claim that classical `B_3` contains no trace of the parameter `t`.

## Theorem 116.C

The complete-intersection envelope turns the categorical excess into one
relative multiplication cell. Its annihilator contains the normalized
generic exterior line with integral index two; its image is a coherent
formal-support object killed by `t^2`; its cokernel is the intended classical
family; and its Koszul complex is the derived carrier. `Coh^-`, `IndCoh`
formal support, and the bar object therefore provide compatible receivers
before a singular quotient. Passing directly to `H^0` loses the negative
attachment, while formal gluing for the desired singular quotient remains
open.

> **Freeze evidence, not ontology.**
