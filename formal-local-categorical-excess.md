# Formal-local categorical excess and relative lattice index

Status: source-guarded theorem with native finite calculations. Date:
2026-09-10.

## 1. Classical formal gluing

Let (X_B=\operatorname{Spec}B_R), let (Z_B\subset X_B) be the closed
fibre (t=0), and let (U_B=X_B\setminus Z_B=\operatorname{Spec}B_F).
Hennion--Porta--Vezzosi formal gluing applies to this Noetherian finite-type
scheme. Since (B_R) is finite free over (R), its completion and punctured
completion are represented by (B_{\widehat R}) and (B_{\widehat F}).
Their theorem supplies the symmetric-monoidal stable-category pullback

\[
 \boxed{\operatorname{Perf}(B_R)\simeq
 \operatorname{Perf}(B_F)
 \times_{\operatorname{Perf}(B_{\widehat F})}
 \operatorname{Perf}(B_{\widehat R}).}               \tag{115.8}
\]

This is **Classical formal gluing** for perfect complexes, not a theorem for
the classical singularity quotient.

## 2. Derived formal gluing

The affine derived scheme
(X_3=\operatorname{Spec}K_{3,R}) is locally almost of finite type and its
Koszul cdga is finite free in degrees (0,-1,-2,-3). The derived version of
the same source theorem gives

\[
 \boxed{\operatorname{Perf}(K_{3,R})\simeq
 \operatorname{Perf}(K_{3,F})
 \times_{\operatorname{Perf}(K_{3,\widehat F})}
 \operatorname{Perf}(K_{3,\widehat R}).}             \tag{115.9}
\]

This is **Derived formal gluing**. The theorem also covers the corresponding
almost-perfect categories in its stated setting, but no formal-gluing theorem
for their Verdier quotients is inferred.

The augmentation (K_3\to B) commutes with all four scalar extensions.
Extension of scalars therefore gives an **augmentation morphism** from
(115.9) to (115.8), compatible with both pullback presentations. A morphism
between two pullback diagrams is not yet a localization sequence.

## 3. Conservative extension is not localization

Consider

\[
 q^*=-\otimes_{K_3}^{\mathbf L}B:
 \operatorname{Perf}(K_3)\longrightarrow\operatorname{Perf}(B).
\tag{115.10}
\]

Extension of scalars always preserves perfect objects. The Koszul cdga is
connective in spectral convention, has finite Postnikov amplitude, and has
(\pi_0K_3=B). Its finite Postnikov layers are discrete (B)-modules. If a
perfect (P) satisfies (P\otimes_{K_3}B=0), tensoring the finite Postnikov
tower of (K_3) with (P) kills every layer and hence (P=0). Thus (115.10)
is a **Conservative extension** with zero kernel. Its image contains (B), so
it thickly generates (operatorname{Perf}(B)); essential surjectivity of the
raw functor is not needed or claimed.

It is not full. On the source and target units, the induced endomorphism map
is the non-quasi-isomorphic augmentation (K_3\to B). Generically,

\[
 K_{3,F}\simeq B_F\otimes\Lambda(\zeta),
\]

so the mapping fibre contains the nonzero negative exterior line
(B_F\zeta). A Verdier localization with zero kernel would become an
equivalence after idempotent completion, contradicting this failure of full
faithfulness. Hence the augmentation is **not a Verdier localization**.

The first categorical excess is therefore a mapping defect, not a kernel
category.

## 4. Infinite Tor amplitude blocks the naive singular quotient

Let (E=B_F\otimes\Lambda(\zeta)). The normalized bar construction for the
augmentation module (B_F=E/(\zeta)) has one generator in every bar degree.
The augmentation ideal is one-dimensional and square-zero, so every bar
differential vanishes:

\[
 \operatorname{Tor}^{E}_n(B_F,B_F)\cong B_F
 \qquad(n\ge0).                                     \tag{115.11}
\]

This **Infinite Tor amplitude** has two directional consequences.

- Restriction sends the perfect (B_F)-unit to the nonperfect (E)-module
  (B_F), so it does not preserve the perfect denominator.
- Extension sends the bounded coherent (E)-module (B_F) to the unbounded
  object (B_F\otimes_E^{\mathbf L}B_F), so it does not preserve the bounded
  coherent numerator.

Thus neither naive direction induces a functor between the classical
bounded-coherent modulo perfect singularity quotients. This is the
**Two-direction quotient obstruction**. Pippi's category of the derived zero
locus remains a different, valid object; it is not repaired by forcing the
classical augmentation through an inadmissible quotient.

## 5. Mapping defect versus marked homology

The generic unit mapping fibre of (K_3\to B) sees the exterior ideal
((\zeta)). But raw derived base change of the Koszul carrier to the marked
section makes all three degree-minus-one generators closed and has rank
three. It forgets (t^2). In contrast, forming (H_1(K_3)) first and then
restricting gives

\[
 R/(t^2)\{s_1\}\oplus R\{s_2\}.
\]

Therefore base change before homology and homology before underived
restriction are deliberately different observers. The mapping defect detects
that augmentation is non-full, but the marked lattice or formed coherent
homology is needed to retain valuation two.

## 6. A source-native relative Tate realization

Now let (X=\operatorname{Spec}R), (Z=V(t)), and
(U=\operatorname{Spec}F). Set

\[
 \mathcal D=\operatorname{Coh}(X),\qquad
 \mathcal C=\operatorname{Coh}_Z(X).
\]

The second category is a Serre subcategory and hence is right s-filtering.
Braunling--Groechenig--Wolfson construct from the coherent generic line
(\mathcal O_U\zeta) a **Relative Tate realization**
(\mathbf T_Z(\mathcal O_U\zeta)). Its coherent extensions

\[
 t^2R\zeta\hookrightarrow R\zeta
 \hookrightarrow\mathbf T_Z(\mathcal O_U\zeta)
\tag{115.12}
\]

are relative lattices, and the first arrow is a one-simplex in the
**relative Sato** complex. Its quotient lies in (mathcal C).

The source's **Relative index theorem** sends (115.12) to

\[
 R\zeta/(t^2R\zeta)\cong R/(t^2),                    \tag{115.13}
\]

and identifies the resulting K-theoretic index with the boundary in the
associated G-theory localization sequence. By devissage at the closed point,

\[
 [R/(t^2)]=2[\mathbb Q]\in K_0(\mathcal C).          \tag{115.14}
\]

This is a genuine category-level observer of the normalization cost. Unlike
the generic/reduced-special fibre pair, it retains the exponent.

## 7. Index--Koszul comparison

The relative index object and marked Koszul torsion now lie in the same exact
category:

\[
 R/(t^2)\{\bar\zeta\},\qquad R/(t^2)\{[s_1]\}
 \in\operatorname{Coh}_Z(X).
\]

They have the same object isomorphism class and the same K-class
(2[\mathbb Q]). A chosen marked isomorphism sends
(ar\zeta\mapsto[s_1]). In the unmarked category this map is not canonical:
automorphisms of the cyclic module change the generator. More importantly,
the two objects came from different attachments. Their intrinsic project
comparison is the **marking-sensitive higher cell** carrying

\[
 b_{12}=t^2s_1+(x-ty)s_2,
 \qquad s_2=t^2\zeta.                                \tag{115.15}
\]

Thus the index theorem promotes the lattice quotient to a category-level
object, while the Koszul boundary explains how its coefficient reaches a
different homology direction. Neither step identifies the two construction
histories.

## Theorem 115.B

The Theory 114 derived-excess wall has a source-supported categorical
decomposition:

1. `Perf` of the classical and derived carriers obeys formal-local gluing;
2. augmentation gives a natural morphism of those fracture diagrams;
3. augmentation on `Perf` is conservative but non-full and is not a Verdier
   localization;
4. infinite generic Tor blocks both naive directions on the classical
   singularity quotient;
5. the relative index of the normalized/integral lattice flag is the
   length-two closed-point object; and
6. that object and Koszul torsion meet through a marked higher incidence, not
   an untyped identity.

Categorical excess is therefore distributed between a formal-gluing
morphism, a failure-of-full-faithfulness object, and a relative index. The
first exact category-level realization of valuation two is the relative Tate
index; the augmentation kernel itself is zero.

> **Freeze evidence, not ontology.**

