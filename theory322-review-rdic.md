# Theory322 — independent singular-domain and unequal-transmission review

Reviewer `/root/t321_blind_rdic`, reassigned after its Theory322 conditioned
Hodge/corpus work. The agent instance authored Theory321's earlier harmonic
receiver, so this review is independent of the **Theory322** construction,
not independent authorship of every inherited input. Baseline
`389daa08aa5c30bf68e25a483e85b8fb6d722684`; automatic promotions=0.
No reviewed file was edited.

## Verdict and pins

Accept the two stated receiver-local spectral theorems and their authority
boundaries. No mathematical correction was found. The nonharmonic result is
the complete spectrum of a retained vertically coupled reducing pair on the
right-cut power-one domain, not the full two-sided singular complex. The
unequal-length result is a separate harmonic family in the fixed metric.

| Inspected path | SHA256 |
| --- | --- |
| `theory322-rdic.md` | `42e6247676eef4ae7acbad1df01873aa24bcc99d7dd1fcf68fe8a78de96add9e` |
| `apoly/theory322_rdic.py` | `ad408abdea4c352dfda5db88b85c2ad1f892fe7df780ccfb1699ad79e4a64380` |
| `tests/test_theory322_rdic.py` | `76c05e2034f5343ba1b2570a1399daec159b42c2c21b8d3e673c214cdecb528e` |
| `theory322-rdic.json` | `c21ad848d62090a242869ed51cdd0894d6b7bcf1104d8c2aabdd7ae5a2b706e0` |

## 1. Domains and the actual nonharmonic reduction

The two spectral projectors of `J*J` lie in Q0 and intertwine J with the
corresponding im-J projectors. Thus the weight-one connection and vertical
maps preserve the selected pair; S kills its degree-one vertical component.
The nonzero J singular value is retained as `beta*x`, rather than discarded
in favour of a scalar derivative that would not reduce the coupled complex.

For `L=partial_x+1/x`, the L2 solution
`u=x^-1 integral_0^x t f(t)dt` excludes the homogeneous `1/x` term.
The weighted Hardy estimate gives `u/x in L2` and hence u in H1 with u(0)=0.
Conversely the ordinary endpoint Hardy bound gives L2 Lu for every such u.
The formal adjoint `M1=-partial_x+1/x` with outer value zero has solution
`v=x integral_x^ell g(t)/t dt`. The dual Hardy operator is L2-bounded,
so v/x and v' lie in L2; v belongs to H1_0. In particular no singular dual
residue condition is silently imposed at zero.

Testing the total differential against arbitrary L2 components yields exactly
the displayed D0* and D1* domains. Bounded beta*x cannot hide a derivative
failure. The full chosen Dirac operator is a bounded symmetric perturbation
of two selfadjoint closed-operator blocks on the same product domain. The
large imaginary resolvent argument proves both nonreal ranges onto. Hardy
bounds identify its graph norm with that product's H1 norm, giving compact
resolvent. This establishes genuine unbounded-operator domains.

## 2. Scalar squares, cohomology and completeness

Composition gives the singular square with domain
`u in Dom L, Lu in H1_0`, regular endpoint condition
`u'(ell)+u(ell)/ell=0`, and expression
`-u''+2u/x^2+kappa*x^2u`. The other square is the ordinary Dirichlet
oscillator. The middle off-diagonal entry is `2 beta`: it follows from
`L(beta*x*a)-beta*x*a'=2 beta*a`. Ignoring it would be a different operator.

L is onto with bounded inverse; D0 therefore has closed range. D1 is onto by
the explicit integral right inverse. In ker D1, the sole quotient coordinate
is a(0), since a(0)=0 gives the exact D0 preimage by the same integral formula.
Thus the selected complex has cohomology dimensions (0,1,0). The orthogonal
representative `(1,0)-D0*T_s^-1(beta*x)` has nonzero trace and satisfies both
harmonic equations. No extra zero eigenvectors occur in outer degrees.

Closed ranges split the middle Hilbert space into im D0, the one-dimensional
harmonic space and im D1*. Pairing the complete compact-resolvent scalar
eigenbases with their D0/D1* partners gives the entire Dirac spectrum of this
pair. Possible coincidences between the two positive square spectra add
multiplicities; the packet correctly does not presume they are disjoint.
The finite fibre multiplies ordinary complex multiplicities by rank(p)*n,
not the normalized projection trace rank(p)/n.

## 3. Entire secular functions and strict comparison

Direct coefficient substitution independently gives Frobenius denominators
`2j(2j+3)` and `2j(2j+1)` for the singular x² branch and regular x branch.
The stated factorial majorant is sufficient on compact lambda sets. The
second singular solution behaves like x^-1 and is not L2, so the retained
series is the entire admissible local solution, not an arbitrarily chosen
boundary branch.

At the regular endpoint, the singular boundary expression equals
`ell*Delta_s`; the Dirichlet value equals `ell*Delta_o`. The lambda-
differentiated Wronskian has derivative minus the solution squared. At an
eigenvalue it gives the two nonzero derivative identities in the proof;
these signs and factors of ell check. Selfadjoint positivity excludes any
nonreal or nonpositive zero. The finite truncated companions are rightly
marked as **not** eigenvalue certificates.

The kappa=0 factor identity has the asserted actual domain: if
`v in H2 intersect H1_0`, then

    (v/x)'=x^-2 integral_0^x t v''(t)dt

is L2 by the same weighted Hardy estimate. Thus M1v belongs to H1 and
vanishes at zero; conversely the factor domain implies v'' in L2. This
verifies the LL* Dirichlet calibration rather than only its formal expression.
The displayed sine/Darboux partners obey the endpoint domains.

For strict min--max comparison, use the perturbed first-n eigenspace for the
lower bound: multiplication by x² has a strictly positive minimum on its
unit sphere. Use the unperturbed first-n eigenspace for the upper bound:
the maximum is strictly below ell². This proves both strict inequalities
without a uniform positive pointwise bound near zero. The same argument
gives strict monotonicity in kappa, while the middle zero class is unchanged.

## 4. Unequal matching, secular signs and gap response

The adjoint relation `v_minus=rho*v_plus` follows from left-minus-right Green
orientation. In A*A the value and derivative transmission factors are rho
and its reciprocal; their determinant is one. The displayed cosine amplitude
system therefore has secular function
`sin(k ell_minus)cos(k ell_plus)+rho² cos(k ell_minus)sin(k ell_plus)`.
No division by a trigonometric factor is used, so simultaneous-zero modes
are not lost. The propagated left-normalized solution and k-Wronskian give
`u(ell_plus)*F'(k)=2rho integral|u|²` at positive roots. This proves simplicity
with the correct factor and orientation, while compact resolvent proves
completeness.

For a 1:2 length ratio the factorization, the three complete frequency
progressions and
`theta'=rho/((1+rho²)*sqrt(1+2rho²))` reconstruct exactly. The limits of the
sharp gap and the rho=1 value pi/(3ell) agree. The equal-length constant gap
cannot be reused here. Polynomialization keeps its real-frequency/unit-circle
guard; arbitrary complex roots of a companion are not independently admitted
as spectral outputs.

## 5. Checks and retained boundaries

Reran `PYTHONDONTWRITEBYTECODE=1 python tests/test_theory322_rdic.py`:
15 tests passed. Additional independent exact probes verified that at zero
potential `(2j+3)A_j=3B_j` through16 terms, hence the two secular calibrations
have the same positive zeros; and that swapping the two rational lengths and
replacing rho by1/rho scales the Laurent secular polynomial by1/rho² without
changing its zeros. No floating root-finding was used.

The power-one, maximal right-cut, finite-fibre, fixed-metric and Lebesgue-
measure guards are indispensable. Arbitrary powers, flat singular weights,
two-sided coupled extensions, solid coefficients, atomic traces and standing
benchmark conclusions remain outside the accepted results. This is written
analytic review plus exact algebra, not kernel verification of the spectrum.
