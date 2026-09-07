# Cross-ratio symmetry and the faithful \(A_3\) Coxeter lift

Status: active notebook. Date: 2026-09-07.

## 1. The anharmonic quotient is exactly \(S_4/V_4\)

Represent the ordered projective points \((\infty,0,1,\lambda)\) by

\[
 v_1=(1,0),\quad v_2=(0,1),\quad
 v_3=(1,1),\quad v_4=(\lambda,1),
\]

and use

\[
 [v_1,v_2;v_3,v_4]
 =\frac{\det(v_1,v_3)\det(v_2,v_4)}
 {\det(v_1,v_4)\det(v_2,v_3)}=\lambda.
\tag{A3C.1}
\]

### Proposition 1 (exact label quotient)

Permuting the four labels produces exactly the six rational functions

\[
 \lambda,\quad \lambda^{-1},\quad 1-\lambda,\quad
 (1-\lambda)^{-1},\quad
 \frac{\lambda}{\lambda-1},\quad
 \frac{\lambda-1}{\lambda}.
\tag{A3C.2}
\]

Each occurs for four label permutations. The kernel of the action on all
six values is the normal Klein four subgroup

\[
 V_4=\{1,(12)(34),(13)(24),(14)(23)\}.
\tag{A3C.3}
\]

Hence the effective anharmonic action is

\[
 S_4/V_4\cong S_3.
\tag{A3C.4}
\]

Proof. Substitution into (A3C.1) gives (A3C.2). Exact rational evaluation
at four generic values separates the six formulas and assigns all 24
permutations into six fibres of size four. Composing label permutations
gives six distinct permutations of those fibres; precisely the four
elements in (A3C.3) act trivially. Because this is a homomorphism with
image of order six, (A3C.4) follows. The finite enumeration certifies an
identity among rational functions, not a numerical approximation.
\(\square\)

The cross ratio is therefore an effective symmetry observer but not a
faithful label observer. The missing \(V_4\) information must be retained
as a residual or lifted to a richer carrier.

## 2. The \(A_3\) root lattice restores all four labels

Let

\[
 \Lambda_{A_3}=\{(x_1,x_2,x_3,x_4)\in\mathbb Z^4:
 x_1+x_2+x_3+x_4=0\},
\tag{A3C.5}
\]

with simple-root basis
\(\alpha_1=e_1-e_2,\alpha_2=e_2-e_3,\alpha_3=e_3-e_4\).

### Proposition 2 (faithful integral lift)

Coordinate permutation gives a faithful integral representation

\[
 \rho_{\mathrm{root}}:S_4\hookrightarrow
 \operatorname{GL}(\Lambda_{A_3})\cong\operatorname{GL}_3(\mathbb Z).
\tag{A3C.6}
\]

It permutes transitively the twelve signed roots
\(\{e_i-e_j:i\ne j\}\). Every representing matrix has determinant equal
to the sign of its label permutation. In particular, the three nonidentity
elements of the cross-ratio kernel \(V_4\) act nontrivially on
\(\Lambda_{A_3}\).

Proof. If a coordinate permutation fixes \(\Lambda_{A_3}\) pointwise, it
fixes every difference \(e_i-e_j\), hence every label and is the identity.
The simple-root coordinate formula gives 24 distinct unimodular integral
matrices, and direct action sends any signed root to any other. Restricting
the four-dimensional permutation representation to the invariant diagonal
line and its rank-three quotient shows that the determinant on
\(\Lambda_{A_3}\) is the permutation sign. \(\square\)

Thus there is a typed comparison

\[
 \rho_{\mathrm{root}}(S_4)
 \longrightarrow S_4/V_4
 \cong S_3,
\tag{A3C.7}
\]

whose fibre residual is exactly \(V_4\). The root lattice is a faithful
label lift of the anharmonic action; it is not an identification of roots
with cross-ratio values.

## 3. Coxeter relations are exact higher cells

Let \(s_i=(i,i+1)\), for \(i=1,2,3\), act through (A3C.6).

### Proposition 3 (finite Coxeter coherence)

The integral matrices close the complete type-\(A_3\) Coxeter presentation:

\[
 s_i^2=1,\qquad s_1s_3=s_3s_1,\qquad
 s_is_{i+1}s_i=s_{i+1}s_is_{i+1}.
\tag{A3C.8}
\]

Equivalently, \((s_1s_2)^3=(s_2s_3)^3=1\). These equalities define typed
two-cells between word paths:

\[
 (i,i)\Rightarrow(),\quad
 (1,3)\Rightarrow(3,1),\quad
 (i,i+1,i)\Rightarrow(i+1,i,i+1).
\tag{A3C.9}
\]

All boundaries act identically on every signed root, and the resulting
one-skeleton reaches all 24 Weyl chambers. These are literal matrix
equalities, so independent Coxeter reductions fill commuting diamonds and
braid hexagons without choosing a normal-form algorithm.

The cells certify the decategorified root action. They do not yet identify
braid histories or provide functors and natural transformations on a
derived category.

## 4. Boundary pairings form a quotient tower

Let \(\mathcal P\) be the three partitions of four labels into two
unordered pairs. Fix \(P_0=12|34\), whose stabilizer in \(S_4\) is the
order-eight dihedral subgroup \(D_8\). Since
\(V_4\triangleleft D_8\subset S_4\), there is a quotient tower

\[
 W(A_3)=S_4
 \xrightarrow[\text{fibre }V_4]{4:1}
 S_4/V_4
 \xrightarrow[\text{fibre }C_2]{2:1}
 S_4/D_8\cong\mathcal P.
\tag{A3C.10}
\]

### Proposition 4 (boundary-pairing/Weyl cover)

The first space has 24 faithfully root-labeled chambers, the middle space
has the six oriented anharmonic charts, and the final space has the three
boundary pairings. The maps are \(S_4\)-equivariant, and the composite has
fibre \(D_8\).

Proof. The stabilizer of \(12|34\) may exchange labels within either pair
and may exchange the two pairs, giving \(2^2\cdot2=8\) elements. Its orbit
therefore has three elements. Every double transposition fixes all three
pairings, so \(V_4\subset D_8\), and the middle fibre has order two.
Enumeration of the six cross-ratio cosets shows two charts over each
pairing and makes the quotient diagram commute exactly. \(\square\)

This tower distinguishes three different resolutions of the same label
action. It does not make an unordered boundary divisor remember an
orientation or a root chamber; those are precisely its \(C_2\) and \(D_8\)
residuals.

## 5. Coxeter reduction loses braid history

Let \(B_4=\langle\sigma_1,\sigma_2,\sigma_3\rangle\) be the four-strand
braid group. Sending \(\sigma_i\mapsto s_i\) gives

\[
 1\longrightarrow P_4\longrightarrow B_4
 \longrightarrow S_4\longrightarrow1,
\tag{A3C.11}
\]

where \(P_4\) is the pure braid group.

### Proposition 5 (typed braid-history residual)

The braid and distant-commutation cells in (A3C.9) lift to relations in
\(B_4\), but the square cells do not. In particular,

\[
 ()\quad\text{and}\quad(\sigma_i,\sigma_i)
\tag{A3C.12}
\]

have the same Coxeter/root action while their exponent sums are \(0\) and
\(2\). Since exponent sum \(B_4\to\mathbb Z\) is invariant under the braid
relations, these histories are distinct.

Thus a lossless local record is at least

\[
 (\text{Coxeter chamber},\ \text{braid word modulo braid cells}),
\tag{A3C.13}
\]

with the pure-braid class as residual. Exponent sum is only one observer of
that residual; it is not a complete invariant of \(P_4\).

Exact enumeration of all positive words through length six finds 1,093
histories but only 24 root actions, while preserving the two braid
relations and distant commutation. This count demonstrates the compression;
the group presentation, not the cutoff, proves (A3C.11)--(A3C.13).

## 6. Signed roots have objects, but not a fixed-heart action

The six positive \(A_3\) roots are the dimension vectors of the interval
representations \([i,j]\) in \(\operatorname{rep}(1\to2\to3)\).
Represent a negative root \(-\alpha\) by the shift \(M_\alpha[1]\).

### Proposition 6 (strongest root-heart adapter and its boundary)

There is a canonical object-name adapter

\[
 \{\text{twelve signed roots}\}
 \longrightarrow
 \operatorname{Obj}D^b(\operatorname{rep}A_3)/\cong,
\quad
 \alpha\mapsto M_\alpha,\quad
 -\alpha\mapsto M_\alpha[1].
\tag{A3C.14}
\]

It intertwines the signed-root labels objectwise, but no fixed abelian heart
contains its whole Coxeter orbit: \(s_i(\alpha_i)=-\alpha_i\), which moves
\(S_i\) to \(S_i[1]\).

At a sink or source, the standard BGP reflection gives a derived
equivalence to the reflected quiver orientation and induces the
corresponding root reflection on \(K_0\). Therefore a categorical lift can
be carried along a typed history of changing hearts and orientations.
The root matrices alone do not supply that history or its natural
transformations.

This limitation is sharp already inside one derived category:

\[
 [M[2]]=[M]\quad\text{in }K_0,\qquad M[2]\not\cong M.
\tag{A3C.15}
\]

Hence the identity functor and the double shift induce the same \(K_0\)
matrix but are not isomorphic functors. A faithful root action can therefore
neither prove nor uniquely specify coherent derived reflection functors.

## 7. Coxeter-lane verdict

### Theorem 7 (dependent cross-ratio/Coxeter packet)

The exact symmetry carrier is the dependent record

\[
\mathcal C_{A_3}=
\bigl(
\text{braid history},\
w\in S_4,\
\rho_{\rm root}(w),\
wV_4,\
wD_8,\
\text{signed-root object},\
\text{heart/orientation history}
\bigr).
\tag{A3C.16}
\]

Its forgetful spine is

\[
 B_4\twoheadrightarrow S_4
 \twoheadrightarrow S_4/V_4
 \twoheadrightarrow S_4/D_8,
\tag{A3C.17}
\]

with successive residuals \(P_4,V_4,C_2\). The root representation is a
faithful integral section of label information, while the cross-ratio and
boundary-pairing observers are exact quotients. Coxeter relations close as
root-matrix higher cells; braid squares remain histories rather than being
filled.

The signed-root dictionary supplies interval objects and shifts. A
categorical reflection edge is native only together with an admissible
changing heart/orientation. No coherent fixed-heart derived \(S_4\)-action
is inferred from \(K_0\), because double shift is invisible there.

This closes the finite symmetry comparison while keeping every quotient
kernel and categorical choice. It strengthens cross-ratio bookkeeping; it
does not prove equivalence among cross-ratio charts, roots, braids, and
derived objects as untyped things.

> **Freeze evidence, not ontology.**
