# Theory292 — noise margins and frame-aware support recovery

The parent native long-word family has directional amplitude
||(1-P) A_v P||F=c|f_v| in {0,c,4c}, where P is its reference rank-one
projection and c>0. Now supply c, P and a certified uniform amplitude error
delta<c/2. These are inputs; the decoder does not infer or certify them.

For observed coefficients, a threshold c/2 separates zero from support.
Shortlex inspection of B(R-1) excluding the identity first finds the unique
shortened neighbor of w, when 2<=|w|<=R. Among its three possible longer
centers, threshold5c/2 separates amplitude4c from the other levels. Squared
norm comparisons implement these thresholds without numerical square roots.
Thus recovery needs at most |B(R-1)|-1+3=2*3^(R-1)+1 acquired addresses.
The supplied projection removes the parent's identity query; it is additional
information, not a free improvement under identical inputs.

## Where the error certificate comes from

If ||E_v||F<=epsilon and the projection is exact, compression is contractive,
so the amplitude error is at most epsilon. For varying unitary frames with
||V_v-V||op<=eta and ||A_v||F<=M, expand
V_v* A_v V_v-V* A_v V into two differences to obtain a bound2 eta M.
After adding observation noise, delta=epsilon+2 eta M suffices. Known exact
frame transports may instead align each coefficient before decoding.
No unbounded-variable-frame invariance is asserted: a two-address swap
hostile hides the relevant directional blocks and defeats recovery.

Forty-eight long words through length3 recover under exact adversarial
nonzero noise. Acquisition is charged before calling the callback, including
malformed responses; a zero-budget stop calls nothing. Upstream arithmetic
cost remains separate from address count. A receiver outside the supplied
family can still imitate finite contacts, so passing the decoder is not a
family-membership theorem. Unknown phase and global rigidity remain open.
