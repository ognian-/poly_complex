# Theory332 — uniform-role independent pole challenge

Read-only peer challenge of `theory332-pole.md`,
`apoly/theory332_pole.py` and `tests/test_theory332_pole.py`, after completing
the native uniform lane. No pole files, mirror, atlas or grammar were edited.
The scope was actual analytic normal germs, coefficient derivatives,
curvature and current contact signs, not a global regulator audit.

Conclusion: the supplied local nonexact smoothing passes this challenge.
It does not evade Theory331's scalar-exact obstruction: the counterterm
changes precisely the displayed polar curvature. Root retains adjudication.

I independently reconstructed the key rational substitutions from the
actual product form. With q=sigma², the identities
`Y-a=q(1-a²)/(a q+1)` and
`f(Y)=-(q+a)(1-q)/(2q(a+1)(a q+1))` give the declared normal factor V
after multiplying by `R X/y`. The two tangential terms combine into the
declared U, with even/odd pole bounds4/5. The quotient root R is uniquely
continued from R(q,0)=1 on the inherited nonvanishing branch; it cannot
be replaced by an independent numerical square-root sign.

The coefficient expansion for R follows by twice differentiating
`log R=(log F(X)-log F(X+nu))/2`. In particular the q² coefficient is
`x2(ell(c)-ell(t))+x1²(ell'(c)-ell'(t)+(ell(c)-ell(t))²)/2`.
The actual nu derivative includes `R0'=-ell(t)R0`. Omitting that term
would break N[-3], N[-1] and curvature compatibility. I found no missing
normal derivative in the supplied formulas.

The cancellation is exact: Q removes tangential -4,-2 poles and adds
normal `-A[-4]'/3 sigma^-3-A[-2]' sigma^-1`; eta therefore must have
N[-5]=B[-5], N[-3]=B[-3]+A[-4]'/3,
N[-1]=B[-1]+A[-2]'. Differentiating eta gives
`-5B[-5]sigma^-6+(-3B[-3]-A[-4]')sigma^-4`
`+(-B[-1]-A[-2]')sigma^-2`, exactly the negative part of d beta with
the declared `d sigma wedge d nu` order. Its leading coefficient is
nonzero on the entire guarded normal germ. The Taylor remainder quotients
in the supplied proof are jointly analytic; this is a genuine removable-
divisor argument, not polynomial extrapolation or a finite-jet theorem.

For the current diagnostic, angular cancellation in a circular puncture
is legitimate: a Taylor monomial sigma^j barsigma^l has angular weight
j-l-k against sigma^-k, which cannot be0 when j+l<=k-2. The remainder
has an integrable radial power after multiplying by area. Distributional
derivatives consequently implement the chosen PV extension. Under
`dbar(1/sigma)=pi delta0 dbar sigma`, tangential k=4,2 contacts have
coefficients -1/6,-1, while normal k=5,3,1 have1/24,1/2,1. For Q,
the scalar k=3,1 contacts are -A[-4]/6 and -A[-2]. Thus
`PV(beta)-d(PV(Q))-PV(eta)=[beta_reg]-dbar PV(Q)` has the stated sign.
It must not be conflated with subtracting PV(d_hol Q), which is smooth
after eta subtraction. No Poincare/logarithmic-residue interpretation of
the normal Laurent coefficient is justified or claimed.

Executed the supplied14 tests: all pass in0.116s, including independent
two-variable formal product reconstruction, all three curvature modes,
current monomial actions and strict guards. These finite checks support,
but do not establish, the analytic/current proof. An optional extra
symbolic simplification was unavailable because SymPy is not installed;
no dependency was installed and no symbolic result is claimed.

Retained guards/debt: actual local chart and matched inherited branch;
non-effective, nonuniform sigma radius; explicit normal disc; changed
curvature/right-hand side; coordinate/PV convention; cutoff transition
term; no global gluing, endpoints/Eold matching, moving-boundary forcing,
KLM proper real-cut/face admissibility or F2/Tate/period gauge. The all-test-
form current boundary is locally supplied only in the declared convention.
This review recommends no broad-gate discharge and no automatic promotion.
