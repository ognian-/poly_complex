# Descent-support factorization

Let `(W,S)` be a finite Coxeter system.  The parabolic coefficient diagram on
a face `I` is the graded free module

\[
\mathcal C_W(I)=\bigoplus_{w\in W^I}\mathbb Z e_w,
\qquad |e_w|=2\ell(w).
\]

For `D subset S`, define the pointed support module

\[
E_D(I)=
\begin{cases}
\mathbb Z,&I\cap D=\varnothing,\\
0,&I\cap D\ne\varnothing,
\end{cases}
\]

with identity maps while a face remains in the support and the zero map when
it exits.  Define the graded multiplicity module

\[
M_{W,D}=\bigoplus_{\operatorname{Des}_R(w)=D}\mathbb Z[2\ell(w)].
\]

Then there is a natural based isomorphism

\[
\boxed{
\mathcal C_W\cong
\bigoplus_{D\subseteq S}M_{W,D}\otimes E_D.
}
\tag{DSF.1}
\]

Indeed, the basis on the right over `I` consists of precisely those `w` for
which `I` is disjoint from `Des_R(w)`.  The Coxeter minimal-representative
criterion says that these are exactly the elements of `W^I`.  On an
inclusion `I subset J`, both sides preserve `e_w` if `J` remains disjoint from
the descent set and send it to zero otherwise.

This factorization precedes every derived construction.  Applying the
normalized bar functor gives the exact label/support split; applying the
relative-cone and closure SDRs gives

\[
\mathcal B_{\mathcal K}(W)simeq
\bigoplus_{D\subseteq S}
M_{W,D}\otimes\Sigma\widetilde C_*(\operatorname{sd}\mathcal K_D).
\tag{DSF.2}
\]

Four information levels must remain distinct:

1. `M_(W,D)` with its individual `w` basis;
2. the multiset of Coxeter lengths in each fibre;
3. the Hilbert polynomial
   `A_(W,D)(q)=sum_(Des_R(w)=D) q^length(w)`;
4. the ungraded fibre cardinality.

Equation (DSF.1) reconstructs the additive coefficient diagram because the
first level is retained.  Passing to the lower levels forgets word labels,
actions, products, and equivariance.  The modules `E_D` are extension-by-zero
support diagrams; calling their family a sheaf or stack would require new
descent data and is not part of this theorem.

> **Freeze evidence, not ontology.**
