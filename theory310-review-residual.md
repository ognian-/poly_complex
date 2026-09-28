# Theory310 independent review — a nonframe minimum-six orbit

Role: skeptical mathematical and exact-reconstruction review by the Hodge
attacker, separate from the residual producer. Advisory to main adjudication;
`automatic_promotions=0`. No producer, packet, old evidence or atlas file was
changed by this review.

## Disposition

Accept the stated native result: one nonframe zero-tail radical coset has
minimum6, and the twelve-element native orbit has the same minimum by
isometry transport. The independent integral projection split has gluing
group `(Z/2)^4`, index16. Neither result constructs new algebraic cycles,
proves geometric saturation, or classifies the remaining radical minima.

The minimum proof uses all three necessary ingredients:

1. The actual vector `(-e26+e27+e33+e45)/2` has norm6 and the stated native
   radical address; its parity class is outside the rank48 frame image.
2. A checked unimodular change of the entire175-coordinate lattice converts
   the same coset to a parity-coset enumeration. The exact positive LDL
   identity and the completed enumeration exclude every norm at most4.
3. The complete radical extension has an integral even Gram matrix.
   Therefore every representative of this native coset has even integral
   norm. Excluding2 and4, together with positivity/nonzero parity, is enough
   to conclude6; without evenness the stated enumeration cutoff would not
   suffice.

The inherited enumerator was read in full. Its positive unit-upper LDL
certificate is rechecked before traversal; its radius is a conservative
integer enclosure followed by exact rational-square rejection. A node-limit
abort sets `complete=False` and cannot certify a negative answer. Thus the
separate50000-node unfinished search supplies no global exclusion, exactly
as the proof states. No claim is inferred from LLL optimality.

## Actual reconstruction run

In a separate direct-Sage process, loaded the frozen native receiver and
the saved change-of-basis matrix, checked `abs(det U)=1`, recomputed
`U^t Q U`, the transformed parity, and its positive rational LDL, then
reran the reviewed exact enumerator through norm4. It completed with
**4468 nodes**, no vectors and a certified negative answer. This reused
the openly reviewed inherited exact enumerator; it is not represented as
a second independently implemented shortest-vector algorithm.

Independently rebuilt an integer Hermite basis of
`2Z^175 + L_rad Z^111`, divided its Gram by4, and checked integrality and
even diagonal. Reconstructed every one of the twelve stored witnesses
from its native generator word and the seed; checked norm6, zero tail,
full123 address, vanishing first12 quotient coordinates, and rank49 after
adjoining its parity vector to the frame image. The twelve parity classes
are distinct. These are transports of one complete minimum proof, not
twelve purportedly independent enumerations.

Also reconstructed the127+48 block split, checked the Schur complement
`D-B^t K^-1 B=16I`, denominator2 and binary rank4 of `2K^-1 B`, then formed
the full integer intersection-basis matrix. Its determinant has absolute
value16 and its four nonunit Smith factors are all2.

The algebraic proof of that quotient is sound independently of the Smith
check: tail projection identifies the quotient by the two saturated
intersection lattices with `Z^48/ker(H mod2)`. The residual projection
class is `[K^-1 B w] mod Z^127`; dropping it would change integral
configurations. This is an instance of the same generic projection/gluing
mechanism as the metric lane, not an identification of the two receivers.

Diagnostic invocation corrections were operational only: this Sage wrapper
does not accept `-python`, changes the execution working directory, and
preparses naked integer literals into Sage integers. The successful run used
absolute ROOT paths and `exec` of Python source, preserving the enumerator's
literal-int guards. No proof assertion failed on the corrected run.

No material mathematical defect found. Remaining minima, the global zero-tail
minimum, NS saturation and geometric cycle effectivity must remain open.
