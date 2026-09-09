# Finite derived sections and cosheaf chains

Status: established at Work 2186.

## 1. Cellular derived-section carrier

For a bounded complex of finite cellular sheaves, derived global sections are
represented here by the signed total cochain complex

`Tot^n = direct_sum_(p+q=n) C^p(K;F^q)`.

With cellular degree `p`, its differential is

`D = delta_cell + (-1)^p d_stalk`.

Cosheaf homology uses the variance-reversed cellular chain complex.  In the
finite field/vector-space laboratories its matrices are transposes of the
corresponding cochain matrices, but the carrier continues to distinguish
variance and orientation.

## 2. Exact interval double complex

Put the same two-term stalk complex `Q --a-> Q` on every cell of the interval
`L,R<e`, with constant incidence.  In total degrees `(0,1,2)` the dimensions
are `(2,3,1)` and

`D0=[[-1,1],[a,0],[0,a]]`, `D1=[[-a,-1,1]]`.

The signed cancellation gives `D1 D0=0` for every `a`.  For `a=1` the total
complex is acyclic.  For `a=0` its cohomology ranks are `(1,1,0)`, the two
copies predicted by the zero internal differential.  Row-first and
column-first Euler totals agree, but this does not assert spectral-sequence
collapse without inspecting the differentials.

## 3. Derived sections are an observer, not the sheaf

The constant rank-one incidence diagram `(1,1)` and the half-open diagram
`(1,0)` are not naturally isomorphic over `F3`: the zero pattern is invariant
under objectwise invertible change of basis.  Nevertheless both cellular
cochain complexes have cohomology `(1,0)`.  Equal derived global-section
groups therefore do not reconstruct the constructible coefficient diagram.

The output is a finite model of derived sections and chains.  It is not an
unbounded injective/projective resolution theorem, nor an exit-path
realization theorem for an arbitrary stratified space.

