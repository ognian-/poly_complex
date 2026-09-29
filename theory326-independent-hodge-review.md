# Theory326 — independent fixed-extension and relative-homotopy review

Reviewer `/root/tropical_native_fit`, independently of the author of the
Hodge/relative lane, on the root's explicit assignment. Verdict: **accepted
in the stated scope after one necessary normalization qualifier was added**.
This review does not publish or promote atlas/grammar records.
`automatic_promotions=0`.

## Reviewed versions and validation

| File | SHA256 |
|---|---|
| `theory326-hodge.md` | `854966150f4a34e1b4121a6ebc41023e8e0b5616fe9092bd4579dc46222c9008` |
| `theory326-relative.md` | `dc08052b27abbdcce906d23501398147ec280b356c88c8c162f32d9b2b6b9940` |
| `apoly/theory326_hodge.py` | `9fb28be139e12d9d2e5d8fe136d69dbd60774aaca31a3af26e536cdadec1b25b` |
| `apoly/test_theory326_hodge.py` | `099791481939800b5602f6735a44c1c73d59b0fb144c9805bbb97a61a60ced41` |
| `../poly-assist/sources/arxiv/1402.0074v2/source/main.tex` | `eeb7e95f6cdaa0230c909eab867eb89027e01a94a67bf7652cd6277412c8be4a` |

I read both proof documents completely, the code and tests, the relevant
Theory325 operator/relative-product definitions, and the actual Asakura
primary-source passage at lines595–675, especially km12. The mirror remained
read-only. I did not independently re-prove the new Wave41 Hodge papers'
global theorems; their guarded comparison in the author's packet is not
converted here into another source-verification count.

The final reviewed test command was

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly \
    /usr/bin/python3 /home/ogi-agent/github/poly_complex/apoly/test_theory326_hodge.py -v

It exited0 with **11 tests, OK**. I also independently evaluated the polar
calculation using the separate `Poly` sparse-polynomial implementation in
`theory326_wave41.py`, rather than the Hodge module's Laurent dictionaries.
That reconstruction gave precisely `{-2:-4,-1:2}`. A separate16-pair check
verified the qualifier counterexample below, its zero homotopy boundary,
and its F/DecW behavior. These are exact computational companions, not
formal proofs of the analytic extension theorem.

## 1. Why the holomorphic remainder is actually justified

The principal-part conclusion would be invalid if one used only logarithmic
monodromy: a single-valued meromorphic remainder could introduce additional
poles in LF. The actual source distinguishes this point. Before km12 it
first obtains functions u_i holomorphic on the punctured disk with possible
meromorphic singularities, and then explicitly supplies an F2 adjustment
giving u_i' holomorphic **at the center**. Equation km12 uses those u_i'.

The new scalar test pairs this representative with the actual holomorphic
two-form of the smooth resolved family. F2 is the holomorphic two-form line,
whose self-pairing is zero. Thus the adjustment disappears under this pairing,
and the remaining scalar h is holomorphic at the center. This is the exact
source hypothesis needed by the proof. Smoothness/monodromy alone was not
substituted for it. The normalization is expressly Asakura km12; no
unnormalized membrane value is identified with the real regulator.

The new initial-jet calculation also checks out. In the integral formulas,
`(1-u²)/(1+u)^(5/2)=(1-u)/(1+u)^(3/2)`, so d2=3d1/4. The coefficient of
epsilon in A+C is J0. Hence `(C-A)(C+A)` gives
`Z=kappa(epsilon+epsilon²)+O(epsilon³)`, with kappa=4J0*d1>0.
The written elementary lower/upper bounds are compatible with the positive
integrands. The companion retains kappa symbolically.

## 2. Polar forcing, branches and closed periods

I reconstructed the product-rule commutator rather than inferring it from
the service's output flags:

    [L,log epsilon]Z
      =p3(3Z''/epsilon−3Z'/epsilon²+2Z/epsilon³)
       +p2(2Z'/epsilon−Z/epsilon²)+p1 Z/epsilon.

Using the checked jets, p3 contributes
`kappa(−4/epsilon²+20/epsilon)` and p2 contributes
`−18kappa/epsilon`; p1 has no pole. Since Lh is holomorphic, the resulting
principal part is exactly the claimed
`m*kappa(−4/epsilon²+2/epsilon)/(2*pi*i)`.

A logarithm-branch change adds a multiple of the actual closed period Z,
annihilated by L. A general closed-period change is also killed: on this
self-product Kummer family the holomorphic two-form pulls back to the
product form, the cross periods span the symmetric-square solutions, and
factor/exceptional algebraic periods vanish. This is a family-specific
argument, not a claim that every normal-function period ambiguity in every
family satisfies this third-order operator.

The distinctions in the statement are essential and correctly retained:

- Principal part is known; the actual holomorphic remainder of the forcing
  and compatible regular extension data are not.
- A bounded sector limit of F does not remove its logarithmic derivative,
  and is not the real (1,1)-projected regulator.
- No effective neighborhood, numeric regulator radius or evaluation at a=3
  follows from the forcing poles.
- Bulk square roots depend on the actual coefficient group; the produced
  `exp(cZ/2)` character is different from the exactifying phase of winding−1.

No mathematical correction was needed in these parts.

## 3. Relative homotopy signs and filtration

Keeping ell as the third tensor input is important: the homotopy has degree−1
on the three-factor complex, and

    Hd(a,b,ell)=H(da,b,ell)+(-1)^|a|H(a,db,ell).

For the four c_i,c_j slots, the defect equations force the row and column
sums of the coefficient matrix to be `(-1,1)`. Solving gives

    M=[[t,-1-t],[-1-t,2+t]],

exactly as written. In particular the negative tensor sign on `(c0,e,ell)`
turns the first row sum−1 into the required defect+v. At endpoint exchange,
v is fixed but ell changes sign; the condition selects t=−1 within the
normalized family.

The W obstruction is stronger than the sampled check. At `(e,c0,ell)`,
dH is zero because every degree-one output is closed. Its only differential
input has weight−1 and would have to map to `W_-1 B²=0`. Therefore no
W-preserving H can produce the nonzero defect−v, even without F preservation.
Higher corrections cannot bypass this first equation with fixed unary/binary
data.

Dec(W) is an explicit change of filtered receiver, not a relabeling. Here
d lowers the old complex weight by one; the displayed Dec levels therefore
follow directly from its definition, including on the tensor product.
The nonzero H inputs and output both have Dec level2, while their old W
levels differ by one. F preservation and the single tau^-1 factor in the
finite Betti/de Rham comparison are correct. This does not establish the
missing multiplicative singular-Betti or all-arity module-algebra comparison.

## 4. Correction found and preserved reopening witness

The first draft said the family was complete among all F-preserving
homogeneous first homotopies. Its construction had already imposed
`H(a,b,1)=0`, but the completeness quantifier omitted this normalization.
That omission matters. On the unit-log sector define degree−2 K by
`K(c0,c0,1)=e` and zero elsewhere. Then `J=dK−Kd` is a nonzero degree−1
map with `dJ+Jd=0`. Its only values are

    J(c0,c0,1)=c0+ci,
    J(e,c0,1)=−e,
    J(c0,e,1)=e.

It preserves F and DecW. Adding J to the displayed H changes the unit sector
without changing the defect equation, contradicting an unqualified
completeness assertion. I checked all16 unit-sector generator equations
exactly. This witness does not weaken the inherited-W obstruction on the
ell sector.

The author corrected the proof heading, completeness statement, endpoint-
uniqueness wording, validation description and code docstring to
**unit-log-normalized F-preserving first homotopies**, explicitly
`H(a,b,1)=0`. No mathematical formula changed. The final output also exposes
`unit_log_normalization='H(a,b,1)=0'` and qualifies the endpoint-uniqueness key
as `unique_endpoint_equivariant_parameter_in_unit_log_normalized_family`.
The reviewed hashes above include this output-label correction, and the
11 tests passed again against that final version. The fuller unnormalized classification
remains a possible reopening, not something silently claimed solved.

## Conclusion

The corrected packet supplies a genuine forced polar equation for one fixed
extension normalization and a genuine first relative/log correction with a
sharp inherited-weight obstruction. It preserves the unresolved regular
normal-function data, native geometric comparison and higher coherent/Betti
debts. No standing Hodge/Kahler benchmark, old-octic map or general algebraic
cycle producer is discharged by this review.
