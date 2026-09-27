# Theory290 — orientation replaces support completion

Retain exactly Theory289's fixed F2 receiver, unknown constant scalar unitary,
unknown phase and positive scale c. The input word has length at most R.
Unlike the old augmentation sum, the following reconstruction needs only
the CANDIDATE ball B(R), of size 2*3^R-1, not B(R+1).

Write B=A'_e-20I. Unitary invariance gives

    c²=tr B,    -det(B)/c² = f_e² in {16,1,0}.

These three exact values distinguish respectively the identity, one-letter
and length-at-least-two words. This is not a numerical rounding test.
If the value is16, the answer is e. If it is0, B/c² is the native rank-one
projection P and the unique cross-block peak in B(R) is 4c at w, exactly as
in the inherited proof; missing four external neighbors no longer matters.

For value1, query the four one-letter coefficients and set
C_v=A'_v-d_v I. Only w and w^-1 are nonzero, each with squared Frobenius norm
16c². Norms alone cannot orient this pair. For either candidate set
P_v=C_v* C_v/(16c²). For v=w this is P and tr(P_v B)=c²; for v=w^-1 it
is 1-P and the trace is zero. Thus precisely one candidate passes. Phase
still cannot be recovered under the inherited unitary gauge.

This proves exact reconstruction of every word, including length0 and1,
with unknown scale and frame using the candidate ball only. In the identity
case one address suffices mathematically; the short case needs at most five.
The current literal API still requires the entire B(R) dictionary before
branching: `acquired_addresses` is its size, while `inspected_addresses`
(and the legacy `used_addresses`) counts entries inspected by the branch.
A lazy coefficient oracle realizing the one/five-query branches is not
implemented. For R>=2 the
worst-case count drops from 2*3^(R+1)-1 to 2*3^R-1. It is an address-count
improvement, not a statement about upstream response evaluation cost or noise.

## Why sparse point queries do not make the problem polynomial in R

Even fix c=1, phase1 and the identity frame. Consider N=2*3^R-6 possible
centers of lengths2..R. An addressed coefficient differs from the common
diagonal background only if v=g w or v^-1=g w for one of the five g in
{e,x,x^-1,y,y^-1}. A query can therefore touch at most ten centers. Along
an all-background transcript, k queries leave at least N-10k centers
indistinguishable. An algorithm correct on every center needs at least
ceil((N-1)/10) queries in the deterministic worst case. The adaptive
adversary is consistent while two centers remain.

This lower bound applies to exact SINGLE coefficient queries in fixed
coordinates, not aggregate moments, randomized average-case recovery,
arbitrary matrix elements, or other representations. A proposed aggregate
observer is therefore a new typed acquisition problem, not a contradiction.

## Checks and authority

The companion reconstructs all words of length<=2 and two length3 words,
under two rational scales and two phase/frame choices. Zero scale and missing
candidate addresses reject; equal norms at w and w^-1 are retained as a
hostile control. The theorem is the written argument, not the finite census.
Family membership is an input hypothesis, not validated by `recover`.
For example the fake B(2) table with A_e=20I+[[0,4],[4,1]] and every other
coefficient zero decodes as identity even though it is outside the native
family. The receipt retains this hostile case, and every result declares
`receiver_precondition_checked=False`. It is a conditional decoder, not a
universal input-family recognizer.
No new perturbation bound is claimed for the determinant branch classifier.
`automatic_promotions=0`.
