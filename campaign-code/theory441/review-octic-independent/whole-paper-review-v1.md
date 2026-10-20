# Independent review of the consolidated octic manuscript

Verdict: **mathematical pass within the stated receivers, with two required
editorial/reference repairs before publication**. This is advisory review,
not root admission, external referee acceptance, novelty certification or
formal verification. `automatic_promotions=0`.

The full manuscript `campaign-code/theory441/octic/manuscript-v1.md` was read,
including all eleven theorem assertions and their supporting sections. The
exact reviewed bytes are copied to `manuscript-input-v1.md`. The inherited
Theory438 full-period review, Theory439 moving review, and Theory440 plane
review are proof inputs. Their expensive Groebner and full 36-character
computations were not replayed as a trust ritual. The new partition
calculation was independently reconstructed from the signed plane equations,
without importing either author producer.

## Required repairs

1. Equation (16), line 345 of the reviewed manuscript, contains an accidental
   Markdown link inside the coefficient-extraction numerator. The expression
   `[x_0^6\cdots x_5^6](../../theory438/paper/P_\delta P_\epsilon)` must be
   ordinary coefficient extraction
   `[x_0^6\cdots x_5^6](P_\delta P_\epsilon)`, with no filesystem path.
   The surrounding derivation and computational evidence use the correct
   product, so this is a transcription defect.
2. Section 10 invokes Galois descent of the ideal inclusion by Stacks
   Lemma35.6.1. Add the direct reference to tag `0CDR` in the bibliography
   and section. The current bibliography's tag `038B` covers stable closed
   subsets; the stronger ideal-with-inclusion step already has the right
   pinned proof dependency, and should cite it directly.

The linked `manifest-v1.json` was not yet present when this review ran.
That is a pending publication artifact, not a mathematical defect.

## Claim-by-claim audit

| Assertion | Assessment |
|---|---|
| 1: reduced degree-128 S and the Chow linkage relation | The global saturation, radical decomposition and boundary multiplicity-four arguments have the correct receiver. The normalizing degree check includes both boundary surfaces. The inherited exact ideal certificates remain dependencies. No irreducibility is silently inferred from degree. |
| 2: normalized residue, primitive square, nonplane character support | The complete-intersection determinant convention, two negative Fermat signs and primitive coefficient agree. The independent self-intersection check is applied to the regular residual surfaces, not to singular S. Equation(16) needs the transcription repair above. Complementary-pair character exclusion proves the asserted nonplane span statement. |
| 3: sixteen signed classes and Gram `1024 I_8` | The phase factor includes the volume-form determinant. The stated character relations reduce the orbit to the eight basis classes and their negatives; orthogonality proves distinctness. Discriminant `2^80` is consistent. |
| 4: residual rank36, discriminant `2^276`, relative saturation | The actual cycle Hermite basis and converse integral reconstruction distinguish the cycle lattice from a coefficient-vector lattice. The exterior-character kernel is the correct rational-span test. This still requires the inherited exact matrices; equal rank or determinant alone would not prove saturation. |
| 5: ambient primitivity of the rank8 sector | The actual integral Pham cycles, pole-three normalization, signed-coordinate factors and unit dual pairing are stated. The cancellation argument in (35) gives the Kronecker pairing and hence an integral retraction. Primitive does not mean unimodular. |
| 6: four-element arithmetic action and rational Q-cycle descent | The table follows actual scheme conjugation, including the sign change of sqrt2, rather than coefficient-Galois action on a rational Betti space. Its two permutation summands explain fixed rank2 and trace index4. The half-transfer provides rational cycles only; no integral Chow-surjectivity conclusion is made. |
| 7: primitive rank36 and rank37 sectors | The full-character unit duals, plus a degree-one plane orthogonal to the residual characters, establish the two separate coefficient tests. This proves algebraic realization inside the named rank37 sector and does not identify all Hodge classes. The source topological generation statement and reviewed full-period matrix are explicit dependencies. |
| 8: eight arithmetic conjugations and norm index256 | The field is the nonabelian degree-eight splitting field of `t^4-2`, not a cyclotomic field. The specified images of c are compatible with its square. The inherited equation-conjugation matrices and fixed-basis Smith calculation support fixed rank6 and factors `1,1,2,2,8,8`. Norm image and all integral Chow descent remain distinct. |
| 9: original moving marking, integral `8Z^2`, sharp central denominators | The signed coordinate permutation precedes the projector. Full-class central witnesses cancel all unwanted characters. Relative to the integral basis, the moving pair has determinant two. An N-denominator cycle forces `Np/8,Nq/8` integral, and the displayed central witnesses attain that lower bound. The result is central-fibre only. |
| 10: actual moving recipes, coefficient bound128 and quadratic fields | The marked smooth branch, native origin rigidification and denominator exclusions are retained. An actual support-ideal stabilizer of order128 collects the 2048 uncollected specifications to at most16. Arithmetic character kernels `{1,7}` and `{1,3}` give respectively `F(sqrt2)` and `F(sqrt(-2))`. Equality of cycles preserves descent and coefficients; mere class invariance would not suffice. The paper claims an upper bound, not a sharp moving denominator. |
| 11: new arithmetic plane-partition comparison | Independently reconstructed and passed. The two fixed ranks are35,43; orbit-image quotients are zero and `Z/2 ⊕ Z/8`; the class of `h^2` has order8 in the latter, leaving index2 after adjoining it. The claim is confined to the displayed plane-orbit subgroups. |

## New partition proof: independent route

For each of the two partitions I rebuilt all 512 planes by their literal
slope exponents in `Z/16`. Equal-sign pairs require odd exponents, and
opposite-sign pairs require even exponents. Multiplication of exponents by
the eight units reconstructs the arithmetic action. Since at least one
exponent is odd, each plane has trivial stabilizer and its orbit has eight
distinct prime linear ideals.

Coordinates were reconstructed recursively from the Chow equality that
the sum over one slope is `h^2`. This is independent of the author's
closed coordinate formula. Every orbit row agreed with `C F` in the
provided fixed basis. The integer coordinate duals prove that F spans a
primitive lattice in `Z^344`. Independently computed traces average to
its rank, so it is the entire integral fixed lattice; this avoids assuming
that an unsaturated norm image is already fixed.

Fresh integer row reduction of the independently reconstructed orbit
coordinates gives Smith factors `1^[35]` and `1^[41],2,8`. The supplied
orbit lifts and the reverse row-lattice inclusion were also checked.
Appending the independently recovered `h^2` coordinate gives
`1^[42],2`; its order in the orbit quotient is eight.

No new Groebner computation is needed to justify abstract orbit descent:
the intersection of the eight distinct prime plane ideals is radical,
Galois stable and has those eight components with multiplicity one.
Effective descent of that ideal and its inclusion gives a Q-defined
reduced union. The seed ideal calculation is useful additional evidence,
and its polynomial output was not rerun here.

The source guard is genuine: Degtyarev–Shimada, published Corollary1.6,
applies to a smooth sum of three degree-eight binary forms and already
gives rank `(8-1)^3+1=344` and primitivity. Both signed partitions meet
its hypotheses after reordering coordinate pairs. The new contribution
under review is the arithmetic orbit-image comparison on these exact
partitions, not that source-known rank or primitivity.

## Moving coefficient and field audit

A fresh congruence enumeration reconstructs the 512-element projector
group and the 128-element subgroup. Its weighted-coordinate exponents
give exactly the two transformations printed in Section8.3. The actual
homogeneous graph and saturation transformations are inherited from the
independent Theory439 proof; they are required because a cohomological
stabilizer alone would not permit cycle collection.

Multiplying each coefficient by128 gives denominator128 from16384.
For general `(p,q)` the stated denominator is the least common multiple
of the two displayed coefficient denominators, and is only an upper
bound on all possible moving representatives. The two quadratic
characters in (51) match their fixed fields. Stable prime-support orbit
descent in characteristic zero preserves the collected coefficients.
Neither the actual seed surface nor an integral cycle is thereby proved
to descend individually.

## Priority and remaining obligations

The manuscript separates Aoki's character algebraicity, the classical
plane lattice and the standard period mechanisms from the concrete
linkage, integral and arithmetic calculations. The modern reconstruction
and fake-linear comparisons are stated as limits of a general inference;
the fake examples are not asserted on the octic. The bounded search
does not certify priority.

The main remaining research limits are honestly retained: full mixed
Aoki-plus-plane saturation, all integral Chow descent, optimal moving
denominators, alternate moving supports, singular specialization and
explicit divisor equations for the separate degree64 inverse. The
companion guide correctly treats the resolved inverse's marked
exceptional-coefficient vanishing as established later work, rather
than reopening it merely because the earlier review had left it open.
