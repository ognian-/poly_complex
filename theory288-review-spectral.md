# Theory288 independent spectral review, with native conormal reconstruction

Reviewer: Hodge attacker, reassigned after freezing its proof. Baseline
`d1f3f9f7a3e9fc6a0ce5845c44e198d4af49c250`. Read-only review of author
artifacts; `automatic_promotions=0`. This review does not mutate atlas,
grammar, or author proof/companion files.

Conclusion: the stated unknown-CONSTANT-scalar-unitary, full-matrix,
known-positive-c, fixed-address, `2<=|w|<=R` mathematical recovery and its
noise constants reconstruct. No theorem-level counterexample found. One
exact rational-input defect was found in the companion's coefficient
producer; it does not affect the published integer-c receipt or the written
theorem. Solid formulas (16) and (18) also reconstruct in their native
receiver without deciding the conormal quotient.

## 1. Reconstruct the observation, anchor, and oriented word

Direct block multiplication gives

    Delta=[[L^2,c alpha Lw],[c bar(alpha) w^-1 L,L^2+c^2]].

All coefficients of Lw are real. If f_v is its coefficient, the coefficient
of `w^-1 L=(Lw)^*` is f_(v^-1), giving exactly the author's matrix. This
inversion matters; replacing it with f_v would be a false symmetric model.

The identity coefficient of L^2 is 16+4=20. For a reduced word of length at
least two, the identity coefficient of Lw is zero: none of `w` and its four
left neighbors is the identity. Hence

    A'_e=20I+c^2 V*diag(0,1)V.

The high eigenvalue determines the second-channel projector P, not an
unordered pair of channel lines. Projecting `(I-P)A'_vP` extracts the
original upper-right entry. Its norm is `c|f_v|`, with unique center height
4c and all other heights at most c. Noncommutativity does not introduce a
second center: `s w=t w` forces s=t, and no generator times w equals w.
Even when some neighbors lie outside B_R, the actual center belongs to B_R.
There is no loss from these missing neighbors. The ordering by high anchor
eigenvalue also prevents confusion between w and w^-1.

This intrinsically reconstructs the word without constructing V, choosing
eigenvector phases, or knowing alpha. It still uses fixed group addresses,
known c, and all four matrix entries; it is not a trace-only spectral result.

## 2. Independently check every noise constant

After subtracting 20I, write the Hermitian anchor estimate `c^2 P+E`, with
`||E||<=epsilon`. Hermitian symmetrization is contractive because the true
anchor is Hermitian. Weyl's elementary min-max inequalities give a high
eigenvalue lambda at least `c^2-epsilon` and a low eigenvalue at most
epsilon. Thus `epsilon<c^2/2` strictly separates the threshold `c^2/2`.

For its unit high eigenvector u,

    lambda (I-P)u=(I-P)Eu.

The sine-angle identity for two rank-one orthogonal projectors in C^2 gives

    ||Ptilde-P||=||(I-P)u||<=epsilon/(c^2-epsilon)=delta.

For each nonidentity v, set `N_v=A_v-d_vI`. Its matrix has zero diagonal,
so its norm is the maximum, not the sum, of the magnitudes of its two
off-diagonal entries: `||N_v||<=4c`. Scalar d_v is killed between either
complementary projector pair, so no bound involving potentially large d_v
is needed. A telescoping identity gives

    ||(I-Ptilde)N_v Ptilde-(I-P)N_vP||<=2||N_v||delta<=8c delta.

The estimated matrix adds at most epsilon because both estimated projectors
are contractions. The reverse triangle inequality for operator norms proves
the author's score bound `epsilon+8c delta`. If it is strictly less than
3c/2, the center is at least `4c-error` and any rival at most `c+error`,
giving a strict gap. At e, setting the score to zero is valid ONLY under
the long-word guard.

For the response budget, the Fourier coefficient map on M_2(NF_2) is
`X |-> (id tensor tau)((1 tensor v^-1)X)`. Left multiplication by the group
unitary is isometric and the matrix-valued conditional trace is contractive.
Thus a GLOBAL operator response-bias bound passes to this matrix coefficient
with constant one, not two. Four scalar errors of magnitude eta have
Frobenius norm at most 2eta and hence operator norm at most 2eta. Dividing
the jth raw resolvent measurement by `t/2^j` and summing absolute interpolation
weights gives `2 gamma_k eta/t`. Consequently

    epsilon=b_k t^k M^(k+1)+2 gamma_k eta/t, M=(8+c)^2

is a correct sufficient bound. The identity contribution must be
`delta_(v,e) I`; applying the old off-diagonal-only minus-resolvent rule at
the anchor would be invalid. The note explicitly fixes this. The cost
`4k |B_R|` counts four complex scalar entries, not four real numbers, with
the anchor already among the queried addresses. No independent-noise or
statistical assumption is needed.

## 3. Gauge and short-word hostiles

For any unit alpha, compare `(alpha,V=I)` with
`(1,V=diag(bar(alpha),1))`. Their full coefficient matrices agree, including
the anchor, because the diagonal conjugation multiplies the upper-right
entry by alpha and the lower-left by bar(alpha). This is a genuine
indistinguishability of the declared data, not a missing algorithm. There
can be no phase recovery without fixing an additional gauge.

For EVERY short word, f_e is 4 when w=e and -1 when |w|=1. Before conjugating,
the proposed exact normalized anchor has the form

    P0=[[0,alpha f_e/c],[bar(alpha) f_e/c,1]],
    P0^2-P0=(f_e^2/c^2)I !=0.

Thus every short word is rejected by the exact projector test, not only the
three short examples in the author receipt. In a noisy experiment one cannot
infer the long-word hypothesis merely because a perturbed anchor looks
approximately projective: it must remain an external receiver guard. This
matches the written theorem. Variable/group-valued frames can alter addresses
or fail to commute with Fourier extraction and are correctly excluded.

## 4. Companion boundary and independent finite probes

The producer and recovery function are separate: `recover(coeffs,c)` receives
no w or alpha. Scores are trace(Q*Q), equal to squared operator norm because
the cross block has rank at most one. Comparing squared scores is legitimate.
The 96 author rows sample integer c=1,2, phases 1,i, and two rational unitary
frames. These support their identities but are not an exhaustive theorem.

A fresh exact probe used c=2/3 as a SymPy Rational, phase `(3+4i)/5`, and
the genuinely complex unitary `[[3/5,4i/5],[4i/5,3/5]]`. It exposed:

    TypeError: unsupported operand type(s) for *: 'Rational' and 'bool'

at the producer term `c*c*(v==())`. The mathematical scalar c is allowed to
be rational, but this implementation used a Python boolean in arithmetic
that SymPy Rational rejects. Converting the indicator to `int(v==())` is a
normal implementation correction. The original c=1,2 receipt is unaffected.
This was reported to the author; the reviewer does not edit author files.

The reviewer then generated Delta independently by finite convolution of
the group-algebra B coefficients and its adjoint, rather than using the
author's coefficient formula. It tested length-two and length-three words
in the larger ball B_3, including cancellation, integer c=2 and rational
c=2/3, and all FIVE reduced words of length at most one. The independent
probe outcome is appended below after completion. No author `build()` call
was run, because it overwrites the author receipt.

## 5. Solid (16): reconstruct the complete product relation

Use only the stated native normal form and Psi composition rules. For
`kappa(x,u)=x Psi(u)-Psi(xu)`, split `uy=d+e`, d in L and e in T. Then

    Psi(u) kappa(y,v)
      =Psi(uy)Psi(v)-Psi(uyv)=dPsi(v)-Psi(dv)=kappa(d,v).

If `ux=b+a` and `ay=r+w`, this gives

    kappa(x,u)kappa(y,v)=x kappa(d,v)-b kappa(y,v)-kappa(r,v).

Now split `dv=p+q` and `yv=f+g`. Projection along the two discarded tensor
axes gives, term by term,

    P(x kappa(d,v))=bar(xd) tensor bar(v)-bar(x) tensor bar(q),
    P(b kappa(y,v))=bar(by) tensor bar(v)-bar(b) tensor bar(g),
    P(kappa(r,v))=bar(r) tensor bar(v).

Their signed sum is exactly (16). It is independent of all valid field
splits because it equals the projection of the unchanged native product;
the field splits have not defined a new multiplication. Since every I
element is a FINITE F-linear sum of kappas, the F-span of all such products
is exactly I^2, proving the claimed presentation V/W. This does not say
whether W=V, whether the distinguished c survives, or whether I-powers are
strict. No finite matrix or alternate scalar embedding is substituted.

## 6. Solid (18): reconstruct all four actions and their variance

For `xu=b+a`, multiplying on the left by ell in L leaves
`bar(ell x) tensor bar(u)-bar(ell) tensor bar(a)` after projection. The
second term is essential: L/F is not an L-module, so a naive scalar tensor
action would not even descend from representatives.

For `vx=d+e`, the same native computation used above gives
`Psi(v)kappa(x,u)=kappa(d,u)`, proving the second formula.

For `u ell=f+g`, right multiplication gives

    kappa(x,u)ell=xPsi(u ell)-Psi(xu ell)=kappa(x,g),

giving the third formula with RIGHT variance.

Finally, right multiplication by Psi(v) and `xu=b+a` gives

    kappa(x,u)Psi(v)=xPsi(uv)-bPsi(v)-Psi(av).

The last term is on the discarded Psi(T) axis, yielding exactly the fourth
formula. All four actions therefore exist before quotienting by W. Since
they are the transported actual A-actions and I^2 is a two-sided ideal,
they preserve W. On V/W, I acts trivially on either side, so both actions
factor through A/I=H. They need not coincide; the proof correctly retains
an H-bimodule, not an automatically central H-vector-space structure.

No conormal nonvanishing follows from these checked identities. This review
does not independently audit all solid Tor/Ext or source-native duality
claims; its scope is the requested normal form/product/actions (16)/(18).

## 7. Completed probes and author correction

All ten independent group-algebra-convolution cases recovered their actual
word with score squared `16c^2`. All five short words were rejected. These
included five words `(1,1),(1,2),(1,-2),(-2,-1),(1,2,-1)`, each at c=2 and
c=2/3, in B_3 with 53 queried addresses, phase `(3+4i)/5`, and the complex
unitary displayed above. Integer-c independently generated coefficient
tables also agreed entry by entry with the author producer.

After the reviewer reported the SymPy-bool defect, the author changed the
indicator to `int(v==())`. A new independent call to the CORRECTED producer
with c=2/3, phase `(3+4i)/5`, the same complex frame, w=(1,2), and R=3
completed and recovered exactly `(w,16c^2)`. The defect is resolved; its
discovery and the scope of the old receipt are preserved above.

Reviewed artifact digests:

* `theory288-spectral.md`: `8acdb23d59c0bf6e365f42d1a501d81eb3d5fe8802fa4085f59250887a10a3ed`
* corrected `apoly/theory288_spectral.py`: `53f100ad31b1a69f0011ace1a6951b45a5de23a148f6fdbb3d5daab1c8169cff`
* unchanged integer receipt `theory288-spectral.json`: `68c9e603af40b37cfbb590c8571e6e374deb1dfb9b9df0a0390c1dabd2bd324d`

All probes used the audited glibc wrapper and absolute audit4 Python binary.
No author receipt was regenerated. The subsequent stronger solid differential
quotient is independently reviewed in `theory288-review-solid-differentials.md`;
it supplies genuinely new input beyond (16)/(18) and updates the earlier
undetermined conormal conclusion.
