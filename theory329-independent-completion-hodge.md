# Theory329 — independent completion and Hodge guard review

Fresh cross-assigned advisory review after the combined blind freeze.
`automatic_promotions=0`. Root alone adjudicates authority or publication.
Reviewing the new mathematics and its actual required baseline input is not
a wholesale historical replay. No atlas/grammar/source-mirror edits occur.

## Completion: written reconstruction and one corrected grading label

Read the complete `theory329-completion.md`, implementation,
`tests/test_theory329_completion.py`, completion evidence and corpus intake.
Reconstructed the principal claims manually, not from result flags:

- The actual point-supported A-module sheaves on the **same** marked
  complex-topological elliptic site bind the coefficient map `i_*U->i_*R`.
  The finite trace group-algebra square does not identify replication with
  trace; one-direction cover degree is ell^n, not multiplication degree ell^(2n).
- In cohomological degrees-1,0 the comparison cone is `[i_*U->i_*R]`.
  Coordinate inclusion is injective and its cokernel is i_*Q, so its sole
  cohomology is i_*Q in degree0. The inherited compatible `(x^j)` class is
  nonzero. Finite-order cone acyclicity does not imply this cone is zero.
- Truncated coordinate principal parts have finite total copy support,
  so `D_N(f)=(f-p_N(f))/x^N` remains in R. Changing f by U changes D_N by U.
  This gives the A-linear inverse of x^N on Q, although the representative
  principal-part operation on R is only k-linear. Thus Q has the claimed
  unique A[1/x]=k((x)) action, and localization leaves its nonzero defect.
- In actual R[1/x], only finitely many coordinates have negative principal
  parts. Removing them gives `R+U_x=R_x`, and coordinate intersection is
  `R intersect U_x=U`. The signs in `d(r,v)=r-v` make the kernel diagonal U.
  The difference map is surjective, giving the ordinary and derived pullback.
  The coefficient puncture is **not** restriction to E minus its support point.
- In the three-term Koszul comparison cone, `d^-1(u)=(u,-xu)` and
  `d^0(r,u)=xr+u` compose to zero. Projection onto `[Q--x-->Q]` has kernel
  the identity cone; its displayed homotopies satisfy `dh+hd=id` in all
  degrees. The quotient contraction uses the actual invertible x on Q.
  This masks the original defect and does not establish U=R.

The initial public fixture label `U[-1]` was ambiguous/wrong if read as a
standard cohomological shift: an object U[-1] lies in degree+1, whereas
the displayed cone has U in degree-1 (standard shift U[1]). The owner
corrected the unfrozen fixture to the literal
`U-in-degree-minus-one,R-in-degree-zero`, refreshed its evidence and
reported all nine focused tests passing. The formulas themselves were
already correct; no frozen historical evidence was rewritten.

Reviewed corrected-byte SHA256 pins:

| Artifact | SHA256 |
|---|---|
| completion proof | `f8cf053c86ac757d1df8f45e86fbf37878509e0be936026e9e6b22ff8c44bc7d` |
| completion code | `23fafec78e57b0d502ab60f4129c5f914580cd191f23d1b85ad52ea427c8c8f0` |
| completion evidence | `cf5be4196a538a1f53c79d28bb2230ae447af52b092f108e8fe4f4d3574afdb0` |
| completion source packet | `1a9f692f94a977b2d395d31eb95dadf2c3626f8368e74895a49914b9ebf7b463` |

The source packet preserves bounded constructible étale hypotheses and the
ordinary/solid distinction. This review did not independently reread those
two mirrored papers; it certifies that their stated hypotheses are not used
to promote the countable nonconstructible native receiver. The written
countable proof and bounded symbolic-tail companion remain different
authority levels. No source-wide Artin theorem, solid product exchange,
perfectoid descent or reconstruction of the original polynomial M is claimed.

Bounded verdict: the new ordinary/native cone, punctured square and masking
arguments survive this review, with the grading-label correction retained.

## Hodge/Picard–Fuchs: native derivative and actual cut sign

Read the complete `theory329-hodge.md`, its public implementation and the
independent generic Sage recipe. The recipe was inspected, not run by this
reviewer; its eventual execution is an additional exact companion, not a
substitute for the derivation. Also read the actual baseline cut lift and
boundary recipe in `theory328-hodge.md`, necessary inputs to the new pole
argument, not the entire old campaign.

Reconstructed the displayed L2 reduction directly:
`partial_a eta=eta/[2(x-a)]`, and differentiating `f/w` gives
`[f'-fF'/2F]eta`. The fixed-x differentiation, finite polar divisors and
actual closed-cycle marking are correctly retained. With
`u=1/(4r), v=(2a-1)/r`, the symmetric-square coefficients reconstruct as

```text
-r²(2u'-4uv)=a-1/2,
-r²(4u+v'-2v²)=1-7a+7a²,
-3r²v=3r(1-2a),
c3=r².
```

The product exterior sign `d(-A2 eta1)=eta1 wedge dA2` is correct.
The invariance of eta_i and A_i under simultaneous sign change makes
Omega, Theta and B descend as meromorphic/rational forms. It does not make
the primitive globally smooth or admissible for a real-cut integral.

For the actual cut, compute independently before substituting the parameter:

```text
f1 dx2-f2 dx1
  =(1+a)(x-1)² dx/[2x(1-ax)(x-a)],
w1*w2=(x-1)z/x,  z²=-(x-a)(1-ax),
Theta=-(1+a)(x-1)dx/(2r z³).
```

Since the prescribed `z=-iK`, one has `z³=iK³`. The minus in Theta then
gives the positive i in the displayed punctured pullback. Multiplying its
leading s^-2 coefficient by B's extra s^-2 term gives exactly
`-3 i a/[2(a-1)(a+1)²] s^-4 ds`. The coefficient never vanishes on the
stated upper-half punctured sector. The even pole makes both ordinary
one-sided integration and symmetric Cauchy principal value diverge.

The baseline product lift shows that s=0 is a smooth branch point on the
second elliptic curve: `dx2/w2` extends there. The new meromorphic primitive,
which additionally divides by x2-a, is different and retains its pole.
The prescribed Eold arc joins the marked torsion endpoints, not this
interior point; it does not repair the displayed ordinary integral.
This is an obstruction to the **named naive producer**, not all corrected
Gauss–Manin primitives, finite-part currents or regulator normalization.
The proof does not equate differentiated moving-membrane data with the
boundary integral without its missing motion terms.

Two clarity refinements were sent to the owner: explicitly distinguish the
removable Abel expression from the new pole, and use a Künneth product-cycle
basis of elliptic1-cycles avoiding finite poles before transfer to arbitrary
closed Kummer periods. An arbitrary real2-cycle need not avoid a polar
divisor, but its relevant product homology is spanned by those cycles;
the other Künneth summands and exceptional algebraic cycles annihilate the
holomorphic two-form. Transfer coefficients are constant locally and do
not change L3. These refinements do not broaden the claimed scope.

## Hodge source and comparison guard review

Read-only source verification after the new blind freeze:

| Primary mirror and read span | TeX SHA256 |
|---|---|
| Asakura1402.0074v2 main.tex570–780 | `eeb7e95f6cdaa0230c909eab867eb89027e01a94a67bf7652cd6277412c8be4a` |
| KLM math/0409116v1 AJKLM.tex790–850,1040–1156 | `b1abf974da5472e55c0b83549280e93d03730b4e1c31c03e1e771ee74cc8634e` |

Asakura's km12 remainder becomes holomorphic after an actual F2 correction;
it does not evaluate this raw cut coefficient or identify the raw KLM gauge
with that lift. Its e-km4 symmetric-square relation is consistent with the
native closed-period operator, not a missing moving-boundary computation.
Its general/qualitative regulator assertion is not a named-sector numerical
certificate. KLM's n=1 example preserves the minus membrane term for the
stated logarithm branch and homological Tate convention; the alternate
branch changes that sign. Its current construction requires proper real-cut
intersection, and its moving-lemma passage is derived, not a strict
unconditional current recipe. The new proof preserves those boundaries.

The T/S identities also reconstruct from the declared Hom differential:
`d(H tensor R)=(id-J) tensor R`, and
`d(H tensor H tensor R)=(id-J) tensor H tensor R
                        -H tensor (id-J) tensor R`.
The suspended word signs match the implementation, and the finite-on-word
series does not truncate Laurent exponents. This supplies a homotopy and
next ternary coherence, not strict identity-prefix behavior, inherited-W
repair or a singular Tate map. The first singular integration homotopy
follows from `dh+hd=id-epsilon` and the chain-level product defect; its
constant epsilon term vanishes strictly. Its declared ambient radial
basepoint makes its face identity valid; independent per-face basepoints,
arbitrary naturality or compact-support preservation are not inferred.

Bounded verdict: the native PF reduction, meromorphic descent, actual
cut-pole separator and scoped T/S/singular product homotopies survive this
review. Their source-scoped/global/regularization debts and unchanged broad
gates remain explicit. No theorem promotion follows from this review.
