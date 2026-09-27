# Spectral hypotheses: certified construction versus black-box inference

The Theory292 decoder assumes a native long-word family, a fixed exact frame
and a global error bound. We now supply those hypotheses for an explicit
finite-noise producer. This is model certification, not discovery of the
generating word from arbitrary data.

Choose a reduced word w,positive rational c,exact unit phase alpha and exact
unitary2x2 V. Construct the parent's actual coefficient oracle A_v(w,c,alpha,V).
Let E_v be a finite exact matrix dictionary, zero off its listed support.
Check B=max_v trace(E_v* E_v)<c²/4. Then ||E_v||F<=sqrt(B) globally,
not merely at queried addresses. The fixed reference is V*diag(0,1)V.
Compression by projections is Frobenius-contractive, so the amplitude
error is bounded by sqrt(B). The rational

    delta=c/2-(c²/4-B)/c

lies in[0,c/2) and delta²>=B. It supplies an exact decoder margin without
introducing floating square roots. The word is known to this upstream
constructor but hidden from the decoder. Forty-eight native long words
through length3 are reconstructed in nontrivial exact frames/noise.
All upstream matrix checks are reported separately from address acquisition.
No unknown arbitrary family is certified by this exercise.

## Finite-observation obstruction, including adaptive search

No finite terminating transcript can certify unrestricted global callback
membership or a global perturbation bound on an infinite address set.
For a deterministic adaptive algorithm, run it on a legitimate callback.
Its finitely many queries Q and replies determine its entire transcript.
Choose v outside Q. Alter that coefficient by an arbitrarily large matrix,
leaving all others unchanged. Induction on the query number shows that the
altered callback produces the same queries, replies and output. Choosing
v outside the finite support of every bounded-radius native model makes
the altered callback nonnative; its perturbation violates any prescribed
finite bound. A fixed realization of random choices gives the same
pathwise indistinguishability, not a probabilistic impossibility theorem.

The executable exhibits such an off-transcript modification. Therefore
the remaining acquisition debt is structural: one needs a trusted explicit
producer, a finite exhaustive domain, or independently justified analytic
regularity/error bounds. More finite probes alone cannot remove it.
This separator protects both spectral search and proof-relevant circulation:
observed endpoint success is not a certificate for an unseen native history.
