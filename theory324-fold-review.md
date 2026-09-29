# Theory324 — independent review of the native relative fold

Advisory receiver-local review at baseline
`2788d9a7daa350fe35cee007c260806c3a6a4238`; `automatic_promotions=0`.
Reviewer: the fresh Theory324 discrete-Lie/condensed sentinel and spectral
lane agent, after the blind freeze. Root requested this review after the
spectral artifacts were frozen. No atlas, grammar, source mirror, or fold
implementation was changed by the reviewer.

Reviewed pins:

| Artifact | SHA256 |
| --- | --- |
| `theory324-fold.md` | `e2c339bd55eac786d95ce2ffa13ef81a447644546a878f4cf7632bf8d3703bf5` |
| `apoly/theory324_fold.py` | `bc6cb2822f5cf234b6cb8a331ef9a08f2e693178b55fd4c32cded0369747d7a2` |
| `tests/test_theory324_fold.py` | `82f7ea24fa7ce0348aeabbe577981aaced6fd251c09d57b0c9695b27ed780db2` |

## Verdict

No blocking error found in the native relative cone, its bifiltered strong
deformation retraction, or the stated gauge homotopies. The mathematical
claim is correctly limited to the actual pair `(P1_Q,{0,infinity})` and
algebraic/Cech splitting gauges. It neither algebraizes the old real-costar
receiver nor supplies an arbitrary geometric/nonlinear gauge equivalence.
The weight-filtered obstruction to deleting the diagonal pair is genuine.

## Independent reconstruction

1. **Cone and filtrations.** The relative cone is
   `K^n direct-sum L^(n-1)` with differential `(d_K, restriction-d_L)`
   under the displayed Cech totalization. In particular the two endpoint
   restrictions land in degree1 with positive signs, while the overlap
   function differential is `-dg`. The chart ranges, including `fi[0]`
   and `ai[k]` only for `k<=-2`, make every differential and homotopy term
   legal. With pure-complex W-level zero on K and L, the shifted cone has
   boundary W-level `-1`, not zero. Its F remains unshifted form degree.
   Thus degree1 boundary cohomology has weight `-1+1=0`, while the
   degree2 residue has weight `0+2=2`. There is no negative-weight
   relative H1 class hidden by the notation.

2. **All-exponent contraction.** Independently substituting (5)-(7) in
   the fold proof gives, for `g[k]`, cancellation of the two terms
   `-k*a0[k-1]` and `+k*a0[k-1]` when k is positive, and cancellation
   of `+k*ai[k-1]` and `-k*ai[k-1]` when k is negative. At k=0 the
   remaining term is exactly `g[0]-(1-q)c0+q ci`. The chart functions,
   forms and the exceptional residue `b[-1]` give the other displayed
   cases. This verifies the written all-integer argument independently
   of the bounded test window. F cannot decrease under these maps, and
   increasing W cannot increase. The boundary generators have W=-1 and
   their homotopies vanish.

3. **Gauge is explicit and correctly typed.** The degree-minus-one map
   `T_(p,q)(g[0])=(p-q)e` gives `P_q-P_p=dT+TD`; its values on
   `f0[0]`, `fi[0]`, and `g[0]` are respectively `(q-p)e`, `(p-q)e`,
   and `(p-q)(c0+ci)`. It preserves both filtrations and is additive in
   successive gauge changes. This is an actual homotopy between the
   specified splitting maps. The construction supplies no homotopy for
   arbitrary real-carrier transformations, nor multiplicative/DGA data.

4. **The retained diagonal pair is necessary.** On `GrW_0` the image of
   `d(e)=c0+ci` disappears, so e gives nonzero H0. The two-generator
   cohomology skeleton has no such H0. They cannot be joined by a
   quasi-isomorphism on W-graded complexes, even though the diagonal
   pair is contractible without W. Equivalently, its contraction would
   send W=-1 to W=0. This precisely locates the nonzero weight d1 and
   avoids falsely calling a merely unfiltered contraction bifiltered.

5. **Native rational comparison and signs.** The two-vertex, one-edge,
   one-face sphere model yields the displayed rational cellular cone.
   For the path `0 -> infinity`, its dual-cone representative has point
   component `v0-vi`, so c0 has period +1 and ci has period -1.
   The sign of the residue period can also be reconstructed: choose a
   partition function rho_i rising from zero near 0 to one near infinity.
   For `b=dz/z`, take local forms `a0=-rho_i*b`, `ai=(1-rho_i)*b`,
   whose Cech difference is b. The global smooth representative of b
   is `d rho_i wedge dz/z`, integrating to `+2*pi*i` with complex
   orientation. Thus the comparison `v_B -> (2*pi*i)^-1 v_dR` has the
   correct direction and sign; replacing its period by a rational 1
   would change the specified rational structures.

6. **Kernel comparison does not erase weight data.** The kernel of
   restriction is `[O(-2) -> Omega1]`, equivalently the twisted log
   complex. Its ordinary F-compatible quasi-isomorphism with the cone
   does not justify setting its weight filtration to the naive induced
   W. The text explicitly retains that failure. Untwisted log forms
   compute the different open receiver, so their H1 weight cannot be
   imported here.

## Checks, bounds and residuals

All eight fold tests passed. In addition, the reviewer independently built
the constant-sector differential

    D=[[-1,1],[1,0],[0,1]] : (f0,fi) -> (g,c0,ci)

and verified `PD=dP`, `HD=1-IP`, `DH=1-IP`, `PI=1`, and `PH=0`
using separate small-matrix code at five rational gauges. These finite
checks support the implementation; the all-exponent proof above remains
the authority for the infinite Laurent complex. The implementation rejects
the old-real algebraization label, lost diagonal pair, wrong F/W conventions,
suppressed period, extra fields and malformed literal gauges.

This review did not independently re-audit the orthogonal Kodaira/source
packet embedded in `local_fibre_checks`; its passing tests do not promote
those classifications. Nor is the local MHC proof a formal verification,
a functorial producer from arbitrary real data, a multiplicative comparison,
or a categorical-Kahler benchmark discharge. The old Ftilde obstruction and
all named native-realization debt remain in force. Final mathematical and
atlas admission remains the main agent's responsibility.
