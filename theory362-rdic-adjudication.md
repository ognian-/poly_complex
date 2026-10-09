# Theory362 actual smooth RDIC and commuting expectations

Root admits the bounded receiver-local arguments below, after independent
reconstruction. Their receiver is the actual Theory361 crossed product over
`K=T^3 times C3`, with its nonconstant full metric and normalized measure μ,
the action `G=C3^4`, and `M=M81(L-infinity(F))`. The geometric generator is
its actual compact elliptic operator. The original joint clock is
`Psi(L_geo+q L_deck)`, with q positive. The trace, metric, branch labels and
fixed algebra `N=C[G]` are retained. Automatic promotions are zero.

## A faithful smooth family and its sharp restricted bound

The full derivation is in
`campaign-code/theory362/rdic-smooth/root-chiral-proof.md`. Root checks the
producer as follows. The character `chi(g)=omega^(-g1)` is nontrivial on
the first angular translation and trivial on the branch permutation. The
geometric spectral projection of `u0=exp(2 pi i theta1)` onto its first
nonzero visible eigenvalue ell is nonzero and smooth, and retains chi
because the full metric and measure are G invariant. There is no kernel
component with this character. Normalize this projection by its sup norm,
obtaining f with mean zero and norm one. This is an exact existential
spectral construction on μ; the ordinary Fourier mode is not assumed to
be an eigenfunction for a nonconstant metric.

For an actual group element s put `W=f lambda_s` and
`V=[[0,W],[W*,0]]`. Since `|f|^2` is G invariant, both diagonal entries of
`V^2` are `|f|^2`. For `0<a<1`, `rho_a=I+aV` is normalized and faithful,
with `E_infinity rho_a=I`. Its positive spectrum lies in `[1-a,1+a]`.
All coefficients and log coefficients are globally smooth, including
zeros of f. Smoothness and the at-most-linear growth of the Bernstein
function place these densities and logarithms in the required clock
domain. This construction introduces no Borel matrix-unit seam.

The deck rate is three, hence the exact joint rate is
`r=Psi(ell+3q)`, not `Psi(ell)+Psi(3q)`. Its evolution is
`rho_a(t)=I+a exp(-rt) V`. With the actual μ integral, define

    h(x)=((1+x)log(1+x)+(1-x)log(1-x))/2,
    k(x)=x atanh(x).

Then `D(a)=integral h(a|f|) dμ` and
`I(a)=r integral k(a|f|) dμ`. Their uniformly convergent even series have
coefficients `1/[(2n)(2n-1)]` and `1/(2n-1)`. Thus `I>=2rD`, and the
ratio tends to `2r` as a tends to zero. The constant is sharp for this
single-mode chiral family. Any finite ancilla of size at least two may
contain the active two-by-two block and identity on its complement;
both quantities acquire the same normalization factor.

The same actual carrier has a noncommuting detector:
`U=lambda_e1`, `U W U*=omega^-1 W`, and
`norm([I2 tensor U,rho_a])_2^2=3a^2 integral |f|^2 dμ>0`.
The finite exact shadow checks the character algebra and coefficients;
it does not produce numerical coefficients of the full-metric f.

## Fisher geometry and decay on this family

Direct differentiation gives the actual pullback metric

    D''(a)=integral |f|^2/(1-a^2|f|^2) dμ
          =trace[V^2 rho_a^-1].

This is the commuting tangent restriction of the logarithmic/Fisher
metric. It uses `|f|^2`, which is smooth even at a zero of f; it needs no
global smooth eigenvector diagonalization. It lies between
`integral |f|^2 dμ` and that quantity divided by `1-a^2`.

Along the actual evolution, put `x=a exp(-rt)|f|`. Differentiation gives

    -I'(t)=r^2 integral [x atanh(x)+x^2/(1-x^2)] dμ >=2r I(t).

Indeed `x^2/(1-x^2)-x atanh(x)` has coefficients
`1-1/(2n-1)>=0`. The ratio again tends to `2r` at zero. These are
family-specific Fisher and entropy results. Native parameterized
eigenfunction production, several noncommuting modes, diffuse/infinite
ancillas and the global optimal complete constant remain open.

## A smooth same-carrier hostile and a global upper bound

The branch density `b=(3/2,3/4,3/4)` is constant in angular variables.
Each branch has mass one third under the actual μ. Thus b is faithful,
normalized and globally smooth on the disconnected K, with `E_infinity b=1`.
It has `L_geo b=0`, `L_deck b=3(b-1)` and original-clock rate
`r0=Psi(3q)`. Exact calculation gives

    D(b)=log(9/8)/2,     I(b)=r0 log(2)/6.

The integer inequality `9^6>2*8^6` proves `I(b)<2r0 D(b)<2r D(b)`.
Consequently any valid all-density, and hence any complete, relative
entropy-production constant for this actual receiver is at most
`r0 log(2)/(3 log(9/8))`, strictly less than `2r0`. This is an upper
bound and does not identify the optimum.

The same density also rejects a universal Fisher rate `2r0`:
`-I'(0)=r0^2(log(2)/6+1/9)<2r0 I(0)` since `log(2)>2/3`.
This hostile uses the original smooth domain, not a finite model cast or
a Haar replacement. It prevents extrapolating either sharp chiral bound.

## An exact commuting-expectation bridge

The fresh quantum factorization source is read with its own guards. The
following adapter is proved locally instead of importing a primitive
hypercontractivity constant. Let `E_geo` be the large-time geometric
expectation: each crossed-product coefficient is averaged in its angular
variables within its branch. Let `E_deck` average the finitely many
conjugations by `lambda_g`. The G-invariant full measure makes E_geo
equivariant, so these trace-preserving normal conditional expectations
commute. Their product is exactly E_infinity onto C[G]. Neither is a
Borel matrix-unit identification.

For every bounded faithful density at every finite ancilla, conditional
expectation chain rule and Umegaki data processing give

    D(rho || E_infinity rho)
      =D(rho || E_geo rho)+D(E_geo rho || E_geo E_deck rho)
      <=D(rho || E_geo rho)+D(rho || E_deck rho).

All logarithms exist because the density has a strictly positive lower
bound. The reference `E_infinity rho` is retained; it need not be scalar.
The constant one is sharp: the smooth branch hostile b satisfies
`E_geo b=b` and `E_deck b=E_infinity b=1`, so the second defect equals
the positive left-hand entropy and the first defect is zero. Ancillary
identity amplification preserves this equality.
Define the average **channel** `F=(E_geo+E_deck)/2`. Convexity in its first
argument and the two chain-rule identities yield

    D(F rho || E_infinity rho) <=(1/2) D(rho || E_infinity rho).

F is generally not an idempotent expectation. This is a discrete channel
contraction, with no claimed heat or original-clock MLSI constant. A
future continuous estimate must supply complete geometric/deck component
inequalities and then check the nonadditive clock transfer. Commutation
and a common invariant expectation are substantive guards; unrelated
expectations or a substituted primitive scalar reference do not pass.

## Authority and successor

The original chiral exact receipt and fresh independent reconstruction
support separate finite computational and written analytic statements.
The actual full-metric f exists by compact elliptic spectral theory; its
native numerical realization and rates are not computed. The normalized
diffuse receiver now has faithful smooth entropy/Fisher witnesses, an
explicit same-carrier upper bound, and exact complete finite-ancilla
expectation factorization. All broader registered questions retain their
original tests, and all standing benchmark guards remain unchanged.
