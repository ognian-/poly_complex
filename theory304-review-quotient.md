# Theory304 quotient refinement — independent adversarial review

Role: skeptical receiver-local and exact-source review, after the blind packet
was frozen. Advisory only; main-agent adjudication remains the promotion
boundary. No atlas, grammar or source-mirror edits were made.

## Mathematical verdict

The stated finite rational theorem is correct. A cycle maps to ker(Q), so it
lies in the sum of the core and lifted quotient kernel. In support mode the
larger coordinate space contains the same vectors. Since AB=0, all supplied
incoming boundaries lie in either retained space. Injectivity of E and F,
AE=FA', and EB'=B prove the named-degree homology isomorphism, including both
representatives and boundaries. Kernel mode may discard non-core target
rows because the chosen quotient-kernel lifts have zero quotient boundary.
Support mode may not: individual supported coordinate vectors need not be
quotient cycles. The implementation correctly keeps every target row there.

For A=[[1,1,0,0],[0,0,1,-1]], B=(-1,1,0,0)^T, core={0}, lower-core={0},
support mode has actual Betti number1. Incorrectly retaining only the core
target row would report2. This is an explicit hostile control for the key
mode distinction. Dropping B would likewise confuse cycles with homology.

No metric or integral claim follows: e.g. the kernel embedding (-1,1)^T
for A=[1,1] has E^T E=2, not1. The text and output correctly refrain from
asserting preservation of a chosen metric, spectrum, integral torsion,
all-degree chain equivalence or production search performance.

## Exact checks and source provenance

The original10 tests pass under the audited interpreter. Additional independent
checks passed630 zero-matrix cases over dimensions lower0..2, middle0..3,
upper0..2, all coordinate cores and lower cores, both modes. This includes
empty domains and codomains, full cores and empty quotient kernels. A second
deterministic family, seed304, used36 rational chain pairs with B constructed
inside ker(A), each checked in both modes:72 additional successful cases.

Read-only source: `../poly-assist/sources/arxiv/2609.30872/source/main.tex`,
SHA256 `7de3d7e10e16110b8b47b7b32785001e9840265f309bb2dad081bd2df669a777`.
Lines790–829 describe the Out(F9) quotient-kernel-support method and the
subsequent exact rank certification by integral kernel lifts; lines735–775
separate modular rank lower bounds from verified exact ranks. The source
directly supports the support-space mechanism. The kernel-basis version and
incoming-boundary adaptation are the repository's independently proved finite
linear-algebra specialization, not a reproduction of the billion-row source
computation. No source numerical rank was independently replayed or promoted.

## Findings requiring main-agent resolution

At reviewed code digest
`df023024530c9a691797ebddd8ef3100123487be54e4590d26661e6e77c9bd78`:

1. `refine` does not validate that matrix entries are exact rationals.
   A matrix containing sqrt(2) is accepted and returns the rational-domain
   preservation label. A floating input instead reached an AssertionError
   during reconstruction. The bounded `construct` entry guard rejects floats,
   but public `refine` should also reject coefficients outside Q explicitly.
2. `construct` accepts Python Sympy rational objects but rejects a JSON
   rational-string entry such as "1/2". Thus its current JSON-facing literal
   domain covers integers, not arbitrary exact rational matrix coefficients.
   Add a bounded non-evaluating rational parser, or explicitly declare the
   narrower interface. This is an input-contract issue, not a false proof of
   the finite rational theorem.

The main agent was notified before this packet was frozen. The verdict is
**mathematics accepted, API guard/encoding amendments requested**; this receipt
does not claim those later amendments have already been applied or tested.
