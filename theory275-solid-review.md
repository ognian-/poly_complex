# Theory275 — independent skeptical review of the solid operator lane

Advisory receiver-local review at baseline
`ed4c5755048c9e8cfd70469de0dff74c7136ebdb`.
`automatic_promotions = 0`. Review followed the frozen blind halo and an
exact-source read; no source-mirror mutation or authoritative edit occurred.
The reviewed proof and prerequisite hashes are pinned in the companion JSON.

## Verdict and precise authority

The finite-column criterion, native monic-A recurrence splitting,
complete-unit inversion, and compact-cofiber 1−2L obstruction withstand
independent reconstruction with the stated receiver and coefficient guards.
They are local mathematical deductions from the inherited native category,
not source quotations or consequences of finite sampling. A small gap in
the ancillary claim that the complete-unit inverse is outside the
row-finite *quotient* representation was identified and an explicit repair
was sent to the author; it is incorporated in the final reviewed draft and
given below.

This review does not certify every native endomorphism, a geometric
perfectoid adapter, formal Lean verification, or a global standing-client
discharge. The main agent alone owns admission.

## 1. Necessary prerequisite audit

The actual source is Brav–Konovalov `2403.08472v3`, not Efimov. Its entire
`general_solid.tex` was read and the title/author file checked; see
`theory275-corpus.md`. It supplies compact solid products of the finite-type
base B and the bounded tensor-product foundations, not the new operator
claims. B=Z[t,(1+t)^(-1)] is finite type; A=Z[[t]] is not substituted as a
new finite-type base.

Theory273's localization adjunction L_R:S→N has colimit-preserving inclusion
j. Hence Map_N(G_J,-)=Map_S(P_J,j(-)) preserves filtered colimits, proving
G_J compact **in N** from source compactness of P_J. The same applies to
R=G_{*}. This does not prove that the product X=product_N R, or H=QG as an
object of N, is compact there.

The endomorphism identification is derived:

\[
\operatorname{RHom}_{N}(R,R)=\Gamma R=C[0],\qquad
\operatorname{RHom}_{E\text{-local}}(E,E)=\Gamma E=A[0].
\]

Thus the action of ordinary A or C is the coherent action of the actual
endomorphism algebra of the localized monoidal unit, not an action inferred
from an arbitrary H^0 module. Gamma_C=RHom_N(R,-) is exact; compactness of R
makes it preserve filtered colimits, and exactness then gives all colimits.
It is still not conservative on N.

The fully faithful F:D(C)→N has image Loc_N(R). Therefore **ker Q=Loc_N(R)**,
whereas **K=ker Gamma_C** is the target of Q. These categories are not equal.
For compact P the actual equality Qf=0 is equivalent to q_X f=0 by the
reflector adjunction. The counit triangle then lifts f through F Gamma_C X.
Writing Gamma_C X as a filtered colimit of perfect complexes and using
compactness of P produces the finite R-cell factorization. Conversely Q
kills that factor. This independently checks the exact Theory274 input.

After tensoring the section map with K_0=Frac(C), any perfect intermediary
has finite-dimensional cohomology. Thus an infinite-rank section image
obstructs Q-nullity. This implication, not section conservativity, drives
the negative results below.

## 2. Matrix kernel: independent reconstruction

For T with row-finite A entries, every output coordinate is a finite sum
of actual projections Y→E and scalar maps. The native product universal
property supplies Y→Y. A single common inverse t-power extends this map
to G. There is no arbitrary infinite summation and no arbitrary pole per
entry on G.

Finite nonzero column support S gives an actual factorization
G→R^S→G. Hence QT=0. For the converse, here is an alternate finite-rank
argument to the author's row-span proof. Suppose the column vectors of T
span a finite-dimensional K_0-subspace V of K_0^N. There are finitely many
coordinate evaluations separating V: start with any nonzero vector and
successively add a coordinate not vanishing on the remaining common kernel;
the dimension falls at every step. Each of those finitely many rows of T
has finite support. Let S be the union of those supports. Every column
outside S evaluates to zero on the separating rows, so is the zero vector.
Thus finite column-span rank forces finite column support.

Contrapositively, infinite nonzero column support gives arbitrarily large
finite independent column families, detected in finite coordinate minors.
The vectors T(e_j) are actual section images, so their independence is
also independence after the field localization of M=(A^N)[1/t]. The
Theory274 compact-source rank obstruction gives QT≠0. Together these
arguments prove the exact ideal criterion, without a bounded support scan.

For X=product_N R, arbitrary row-finite C entries are native because each
coordinate still uses finitely many scalar operations. The necessity proof
correctly precomposes with rho:G→X: it uses compact G, not a false
compactness claim about X. Infinite column support gives infinite rank for
T rho on the standard vectors, hence Q(T rho)≠0 and QT≠0.

The ideal is **finite columns**, not finite rows. For example the matrix
whose first column consists entirely of ones factors through R and is
Q-null despite infinitely many nonzero rows. Conversely the identity has
one nonzero entry per row but infinitely many nonzero columns and is not
Q-null. A rank-one matrix with infinitely supported rows would evade the
row-finite hypothesis; it cannot be inserted into this proof.

## 3. Recurrence and completion controls

For monic p(z)=z^d+sum_{i<d} a_i z^i with a_i in A, each step
x_{n+d}=y_n−sum_{i<d}a_i x_{n+i} uses a finite A-linear expression.
Consequently initial data and forcing construct a native inverse to
x↦(x_{<d},p(L)x) on Y. Clearing one initial/forcing pole bound and using
only coefficients in A retains that bound for every output coordinate.
Localization gives the native splitting on G, with fiber R^d and cofiber
R^d[1]. The degree-zero case p=1 correctly gives zero fiber. No passage
through ordinary sections is needed to prove this equivalence.

On X every coordinate may use a different finite pole bound, so the same
argument works with monic C coefficients. This is not true on G. The
provided hostile p=z−t^(-1) is decisive: it is a scalar multiple of
1−tL, invertible on G by native completeness, but has fiber R on X via
r↦(t^(-n)r). That map cannot factor through G since its section at r=1
has no common lower t-degree bound.

For u congruent to ±1 modulo t, finite geometric inverses exist on Y/t^n.
Theory266 supplies the compatible native reductions E/t^n and
E=Rlim E/t^n. Finite exact constructions commute with products in a stable
category, so Y=Rlim Y/t^n. Taking the inverse limit of these actual
equivalences proves u(L) invertible on Y, then on G. Merely writing an
infinite formal matrix would not have proved that result.

### Ancillary strictness repair

Infinite rows of (1−tL)^(-1) alone do not rule out a different row-finite
representative for its class on H. Suppose such a V existed. Then
Q((1−tL)V−1)=0, so the exact matrix criterion puts all nonzero columns of
(1−tL)V−1 in a finite S. For j outside S,

\[
Ve_j=(1-tL)^{-1}e_j,\qquad
(Ve_j)_n=\begin{cases}t^{j-n}&n\le j,\\0&n>j.\end{cases}
\]

For every fixed row n, infinitely many j≥n remain outside S. That row of V
therefore has infinitely many nonzero entries, a contradiction. The
complete-unit inverse indeed defines a class outside RF_bp(C)/FC, with
this argument supplied. This repair strengthens the justification, not
the announced receiver or theorem scope.

## 4. The nonmonic 1−2L cofiber

For y in A^N, the coefficientwise convergent sum sum_n 2^n y_n defines a
class in Z_2[[t]]/A. Binary expansion separately in every t-coefficient
proves surjectivity: grouping the nth digits gives an element y_n in A.
No continuity in an unmentioned topology is assumed.

The kernel of 1−2L on A^N is zero by divisibility of each integer
coefficient by arbitrarily large powers of 2. Telescoping puts its image
inside ker Psi. If the weighted sum equals b in A, then

\[
x_n=(b-\sum_{i<n}2^i y_i)/2^n
\]

belongs to A, since an integer divisible by 2^n in Z_2 is divisible by
2^n in Z. Direct subtraction gives x_n−2x_{n+1}=y_n with the correct sign.
This proves the short exact sequence, including the converse, rather than
merely exhibiting a cokernel map.

Ordinary localization at t is exact. Exactness of the specified derived
Gamma_C therefore computes the native cofiber Z by
Gamma_C Z=(Z_2[[t]][1/t]/C)[0]. This calculation does **not** identify Z
itself with a discrete quotient or a native 2-adic completion.

To check infinite C-rank, choose any finite number of 2-adic constants
alpha_i such that 1,alpha_1,...,alpha_d are Q-linearly independent. A
C-linear relation among their quotient classes can be multiplied by a
common t-power to make every coefficient integral. Comparing each
t-coefficient then gives a rational relation among 1 and the alpha_i,
forcing all coefficients to vanish. Thus the module contains C^d for
every d; flat field localization preserves those injections.

Z is compact in N as a cofiber of compact G's. If QZ=0, the finite-cell
criterion makes Gamma_C Z perfect, contradicting this infinite rank.
Therefore QZ≠0 and 1−2QL is not invertible. The compactness step is crucial:
failure of ordinary surjectivity by itself would not imply this conclusion.
The scalar-2 hostile is also valid: its section cokernel is an infinitely
generated module over C/2=F_2((t)), so its compact native cofiber cannot
be R-cellular.

A useful extra guard is the contrast between 1−2L and 1−2tL. The second
is congruent to 1 modulo t and is already invertible on G, despite its
nonunit leading coefficient. Nonmonicity alone is neither a vanishing
nor a nonvanishing criterion; coefficient-sensitive completion matters.

## 5. Independent execution and residuals

The new companion implementation and tests were read. Independent commands:

```text
python -m unittest discover -s apoly -p 'test_theory275_solid.py' -v
python apoly/theory275_solid.py
```

All 13 tests passed after the author's final guard-test addition. The
earlier 12-test suite also passed; re-execution followed that changed
dependency. The companion receipt reports 134 exact finite
identities, one mathematical family. It covers recurrence orientation,
initial-data and finite-column errors, finite t-precision geometric
inverses, and integer telescoping/divisibility. It rejects nonmonic and
monic-nonintegral inputs for the G-kernel construction. These tests do not
establish arbitrary infinite support, formal power-series solvability,
native category execution, infinite rank, or a Lean theorem.

The remaining mathematical debt is a classification beyond the supplied
operator class and coefficient-sensitive denominators, plus a named
geometric realization if these constructions are to address the standing
condensed-perfectoid client. No other standing benchmark output is
constructed. Existing all-object E-product exchange is unchanged; no
source hypothesis or old evidence was weakened to obtain these results.
