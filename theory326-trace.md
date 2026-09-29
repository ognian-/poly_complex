# Theory326 — a quantitative coupled degree/radius logarithmic gate

Baseline `784353b46c6bdc5e56673657d648206b800d9fcd`. This is a local
all-degree proof in the actual finite cyclic-cover receiver of Theory325,
with stdlib rational companions. No general group approximation theorem or
equivariant map follows. `automatic_promotions=0`.

## 1. Exact error, not a spectral-observer inference

At the point fibre z=1 let `A_(n,r)=r U_n-I`, `L=A* A`, n>=1, r>0,
and use the normalized matrix trace `Tr/n`. The cover's balanced metric is
the actual positive geometric metric. Its determinant is

    det L=(r^n-1)².

For r!=1 there is no kernel. Set `q=min(r,1/r)^n`, so 0<q<1. The normalized
ordinary log determinant and the normalized diffuse Haar log determinant obey

    ell_(n,r)=(2/n)log|r^n-1|,
    ell_Haar(r)=2log max(1,r),
    ell_(n,r)-ell_Haar(r)=(2/n)log(1-q).

For r>1, factor `r^n` out of `r^n-1`; for r<1 no factor is needed. This
proves the formula in both branches and fixes the sign: the finite difference
is nonpositive. The absolute error is exactly

    E_(n,r)=-(2/n)log(1-q).

Unlike a weak-convergence or trace-rank argument, this formula directly
identifies the missing logarithmic tail. The finite point trace is never
identified with the Haar-integrated trace.

## 2. Polynomial separation gives an explicit rate

For fixed c in (0,1] and p>=1, impose the checkable coupled degree/radius gate

    1-min(r,1/r)^n >= c/n^p.                              (G)

Then immediately

    E_(n,r) <= 2*(p log n + log(1/c))/n.                  (R)

Thus any nonexceptional sequence satisfying this same gate has quantitative
finite-to-diffuse log convergence. If additionally r_n->r_star, continuity of
the already proved diffuse formula gives the corresponding limiting log
determinant. No uniform positive spectral gap is required.

An elementary radial sufficient condition makes this nonvacuous. If
`|r-1|>=c0/n^(p+1)`, 0<c0<=1, then (G) holds with c=c0/2. For r>1,
Bernoulli gives `r^n >= 1+n(r-1)`, hence
`1-r^-n >= n(r-1)/(1+n(r-1)) >= c0/(n^p+c0)`.
For r<1, write d=1-r; Bernoulli gives
`r^-n=(1+d/(1-d))^n >= 1+nd`, whence the identical lower bound for
`1-r^n`. Both are at least `c0/(2 n^p)`.
In particular `r_n=1+n^(-p-1)` is a rational actual-cover family for all n,
satisfies (G) with c=1/2 (and the port's more conservative c=1/3), and
approaches the closing-gap radius. This is genuine moving-operator control.

Gate failure is not a divergence theorem. More generally, for any r_n->1,
r_n!=1, convergence to zero is equivalent to

    -log(1-min(r_n,1/r_n)^n)/n -> 0,

or equivalently `|log|r_n^n-1||/n ->0`. The equivalence follows from the
exact formula and `log^+|r_n^n-1| <= n log^+(r_n)=o(n)`. Polynomial separation
is sufficient and executable, not necessary; subexponential separation can
converge at slower rates.

## 3. Exceptional kernel convention is a separate branch

At r=1 the finite kernel dimension is one, of normalized trace 1/n. The
ordinary determinant is zero and its logarithm is -infinity. If, and only if,
the declared convention is the reduced pseudodeterminant, the nonzero factors
give

    det' L=n², ell'_(n,1)=2log(n)/n ->0.

For n=1 the nonzero product is empty and equals one. The diffuse Haar kernel
trace is zero even at r=1. Thus the finite reduced error is now nonnegative,
unlike the nonexceptional error. A sequence hitting r=1 at infinitely many
stages may combine this exact exceptional rate with (R) on its other stages.
It must not silently replace an ordinary determinant by a reduced one.

## 4. Hostile and action controls survive

The Theory325 diagonal sequence

    r_n=(1+2^(-n²))^(1/n)

is still a sharp hostile: r_n->1, all finite matrices are invertible, and

    ell_(n,r_n)=-2n log 2 -> -infinity.

Its empirical measures weakly approach the diffuse r=1 measure and all finite
zero atoms are zero. The logarithmic gate fails superexponentially. The service
records this algebraic radius symbolically, with exact rational `r_n^n-1` and
determinant; it does not round it to r=1 or misdeclare it rational. The weak
convergence proof is the inherited Riemann-sum argument plus uniform radial
perturbation, not a sample fit.

The blind deck obstruction also survives: with `zeta^n=1` and
`D=diag(1,zeta,...,zeta^(n-1))`,

    D(rU-I)-(rU-I)D=r(zeta-1)UD.

Thus the natural unitary deck action does not make this differential equivariant
when the same action is placed on both degrees. Equal trace distributions or
logarithmic convergence do not supply that chain map. No lattice rigidity,
building globalization, condensed tensor comparison or perfectoid descent is
asserted.

## 5. Exact executable scope

`trace_analysis()` accepts n=1..128, rational r in [1/2,2], z=1, canonical
point-trace/reduced-pseudodeterminant labels, rational c in (0,1], integer
p=1..16 and precision 8..32. The all-n proof above is not bounded by those
implementation limits. Noncanonical coefficients and changed trace or kernel
conventions reject. A failed polynomial gate is returned explicitly alongside
the exact error enclosure; it is not relabeled as a certified polynomial rate.

The logarithm checker is independent of floating point: write x=2^k y,
1<=y<2, and use `log y=2 sum z^(2j+1)/(2j+1)`, `z=(y-1)/(y+1)`.
After m terms, the omitted positive tail is at most
`2*z^(2m+1)/((2m+1)*(1-z²))`. The same formula at z=1/3 bounds log2;
signed interval arithmetic handles k<0, followed by outward dyadic rounding.
The resulting finite certificates complement, and do not prove by sampling,
the analytic all-n statement.
