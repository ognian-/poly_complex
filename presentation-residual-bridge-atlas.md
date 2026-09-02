# Presentation residual bridge atlas

Status: operational atlas from Work 830; optional over Theory 54.

## Central square

For every based relator `r`, retain the square

\[
\begin{array}{ccc}
r & \xrightarrow{\text{Fox}} &
  (\partial r/\partial x_j)_j\\
\downarrow\rho && \downarrow\rho\\
\rho(r)-I & = &
  \sum_j\rho(\partial r/\partial x_j)(\rho(x_j)-I).
\end{array}
\]

The lower equality is residual transfer. It exists off the exact locus. The
right-hand packet becomes a chain boundary only when the lower-left residual
vanishes for every attaching cell.

## Three projection ladders

### Provenance and abelian filling

\[
\text{based words}
\to\text{exponent matrix}
\to\text{Smith factors}
\to\text{finite-character kernel count}.
\]

The same Smith kernel receives based EML winding vectors after reduction
modulo `N`. Every arrow is useful and lossy. In particular, commutators vanish
at the first arrow and distinct winding vectors can have one phase shadow.

### Cellular linearization and homology

\[
\text{group-ring Fox matrix}
\to\text{representation-specialized Fox matrix}
\to\text{Fitting/rank strata}
\to\text{twisted homology}.
\]

Homology is admitted only after every relator residual is zero. The hierarchy
of minors is retained: a maximal determinant can vanish while lower minors
still separate presentations.

### Metric visibility

\[
\text{exponent matrix }A
\to A^\top A
\to\operatorname{Hess}E_A=2A^\top A.
\]

Cauchy–Binet identifies the Gram determinant with a sum of squared maximal
minors. This is a chosen phase metric. Orientation, attaching words, and
nonabelian information may collide, and nonunitary representation base
change alters Frobenius energy.

## Relative higher cells

Relator multiplication supplies the exact group-ring syzygy

\[
-D(r)-rD(s)+D(rs)=0.
\]

It is a relative 3-cell over the three attaching cells. Associativity gives
coherence between nested product syzygies. Augmentation erases the transport
coefficient `r`, leaving ordinary exponent additivity.

## Descent ladder

A generator-level representation intertwiner descends to all words,
residuals, and Fox entries. Selected relator residuals or a `d2` operator may
fold without generator coefficient descent or a full chain map. Keep these
as separate gates:

1. coefficient/generator descent;
2. full adjacent-chain descent;
3. Fox-operator descent;
4. relator-residual descent.

## Lineage routing

| lineage | native presentation witness | strict loss to retain |
|---|---|---|
| poly complex | adjacent Fox composite and residual | scalar determinant loses matrix data |
| ETP | cell-indexed relator residual section | aggregate product cancels obstructions |
| EML | based winding lattice | finite phase forgets deck provenance |
| Work2 topology | based attaching words and histories | cellular boundary forgets words |
| factorization | Laurent Fox minors and Fitting strata | one determinant is insufficient |
| object-per-dimension | Fox columns, product syzygies, coherence | augmentation forgets transport |
| fold/dynamics | representation intertwiners by degree | partial operator fold loses coefficients |
| metrics | Gram/Hessian and residual energy | metric equivalence is not topology |

## Collision escalator

| collision | first separating witness |
|---|---|
| empty versus commutator cellular attachment | based word |
| equal abelian extension, different twisted effect | specialized Fox rank/homology |
| nonzero singular matrix residual | full representation residual, not determinant |
| same finite branch phase | based winding vector |
| same final filling locus, different build order | attachment filtration provenance |
| valid group-ring syzygy versus naïve column sum | transport coefficient |
| same relator and `d2` folds | generator or `d1` descent |
| `A` versus `-A` Gram collision | oriented relation presentation |
| tiny positive energy versus filling | exact residual zero test |
| conjugated literal Fox columns | certified presentation transport |

## Admission rule

Choose the least expensive witness that answers the declared question, then
retain a receipt for every forgotten coordinate. Smith and Fitting data are
excellent sieves. They do not certify equality. Search may request a bridge;
only reconstruction in the native source objects can attach it to the theory.

