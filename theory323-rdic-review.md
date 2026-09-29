# Theory323 RDIC independent receiver-local review

Reviewer `/root/t323_blind_geometry`, after its separate Hodge construction.
Baseline `5fb4ad11d03a58980123717a485b7cb2e1de5e44`. This role did not author
the RDIC proof or companion. No atlas/grammar mutation or authority promotion
is made. `automatic_promotions = 0`.

Verdict: no blocking mathematical or runtime defect found in the pinned
scope. The all-spectrum bounds have written actual-domain proofs; the finite
receipt verifies arithmetic and guards rather than proving infinite analysis.

## Pins and scope

* `theory323-rdic.md`: `6570aa23847536cf54f71bcfabef95d5160df90e85db58c724e521965c949b13`
* `apoly/theory323_rdic.py`: `0dfd6d7f918ccbe60b662efd7977b08bcc9973e46a55a9ba860ca0d3cb1ec66d`
* `tests/test_theory323_rdic.py`: `e48fdd727d22da269d780dc51e6381e477d0ae4a7c3325192635d6452d69dc12`
* `theory323-rdic.json`: `5cd936a519faf7c2ed8968d170794d9c309fb2d8e5ec79ee78cc89d84193ca90`

Read the complete Theory323 proof, module and tests, plus the necessary
Theory322 domain, scalar-square, zero-class and singular calibration proofs.
No new source theorem is imported by this review. This is not an audit of
arbitrary singular extensions, infinite coefficient modules or the full
unrestricted RDIC complex.

## Mathematical checks

1. **Actual domain and scaling.** The unitary rescaling sends the singular
   condition `u'(ell)+u(ell)/ell=0` to `v'(1)+v(1)=0`, while preserving the
   factor-domain meaning at zero. The ordinary square remains Dirichlet.
   The scaled potential is exactly `a=kappa*ell^4`, and its multiplication
   operator is bounded on the common domain. This justifies comparing the
   same selfadjoint receiver, not only differential expressions.

2. **Min--max and Hellmann--Feynman.** For positive potential change, the
   perturbation form is strictly between zero and delta on each nonzero
   vector. Compactness of the finite-dimensional unit spheres in the
   relevant first-n eigenspaces supplies the two strict inequalities. The
   argument does not falsely assert a uniform positive margin in n. The
   endpoint conversion gives exactly `r=(ell0/ell1)^2` and
   `d=(kappa1*ell1^4-kappa0*ell0^4)/ell1^2`. Differentiating the fixed-domain
   eigenvalue identity cancels normalized eigenvector derivatives; the
   length derivative is `-2*lambda/ell+4*kappa*ell*mu'(a)`. The paper correctly
   declines a universal sign from these two competing terms.

3. **Temple certificate.** Both polynomial trial vectors are in the stated
   operator domains, including `L w_s in H1_0`, not merely their form
   domains. Independent direct double-sum integration in the tests agrees
   with all rational mean/variance coefficients. With lambda2>36 and M<36,
   the spectral expectation of `(T-lambda1)(T-36)` is nonnegative; expanding
   gives `lambda1>=M-V/(36-M)`. For the irrational branch enclosure, the
   lower calculation at `a_lo` is legitimate by monotonicity and the upper
   Rayleigh value at `a_hi` is legitimate independently. No monotonicity of
   the rational Temple expression is assumed. Only the lower mean needs
   its Temple gate; “both gates” means the two scalar channels. The coarse
   lower9 and the smaller-of-two gap endpoints are valid. Integer-square-
   root inequalities verify the enclosure without floating-point roots.

4. **Heat multiplicity and signed error.** Each scalar square supplies two
   signed Dirac eigenvalues, and the selected nonharmonic pair contains
   two such lists plus one scalar zero class. Hence the envelope multiplier
   is `4*m` and the retained zero term is m. The harmonic receiver has one
   positive list and one scalar zero, yielding `2*m` plus m. Here
   `m=rank(p)*N`, not the normalized coefficient trace. The negative-d
   comparison correctly retains the upper factor `exp(-h*d)>1`.
   Termwise differentiation is dominated by the Gaussian envelope on
   compact positive heat-time intervals; no truncation of heat sums is
   used as a proof.

5. **Transmission comparison.** The change `u_+(bt)=rho*v_+(t)` makes the
   common form domain continuous at zero while leaving the physical metric
   represented by the displayed mass weights. Termwise energy and mass
   comparisons give exactly min-energy/max-mass and max-energy/min-mass
   ratios. Min--max includes the zero eigenvalue at index zero. Independent
   length derivatives are strictly negative because a positive eigenmode
   cannot vanish on an entire side under the transmission/ODE uniqueness
   conditions. The logarithmic-rho derivative is
   `2*(q_plus/q-M_plus/M)`, so its absolute value is at most2 but its sign is
   not fixed. The rho=1 interval calibration and theta arguments in both
   heat envelopes have the correct direction.

## Runtime and hostile checks

Ran `python -m unittest discover -s tests -p 'test_theory323_rdic.py' -v`:
all14 tests passed. Independently reconstructed `certificate()` in memory
and compared its parsed JSON to `theory323-rdic.json`: exact equality for
all5 cases, including source pins.

The exercised hostiles reject changes to the coefficient receiver, metric,
measure, handedness, sign, arrows/projection, domain, branch, lengths,
amplitudes, logarithmic/overclaim fields and missing fields. Canonical
rational parsing rejects booleans, noncanonical fractions and overbudget
numbers. Precision and Temple gates remain explicit bounded-service
restrictions; they are not falsely interpreted as failures of the written
general theorems. Output input copies do not mutate caller data.

No additional code change was needed. Remaining authority limits are
unchanged: written infinite-dimensional analysis is not Lean verification;
there is no certified numerical heat value, no full RDIC spectrum, no
lattice-action producer and no solid/perfectoid comparison.
