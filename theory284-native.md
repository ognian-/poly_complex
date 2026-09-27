# Theory284 — supplied exact framed-depth interface

The reviewed theorem family in `theory284-spectral.md` has one bounded
supplied service, `framed-first-response-exact`. Its input sort is
`FramedDepthInput`, output `FramedDepthCertificate`.

Literal input fields are exactly `m,c,phase,coefficient`, with m=0..64,
c=1..4, phase=+1 or-1, coefficient `Z`. Booleans, missing/extra fields,
floating-point integers and out-of-range values are rejected. The fixed
receiver is the actual F2 regular trace of the ordered matrix family with
U=phase*x^m, not an arbitrary unitary supplied by prose.

The output is the first nonzero off-diagonal matrix-moment index, its exact
integer value, and the zero prefix. Example m7,c2,phase-1 gives order4 and
value8. The formula's all-m proof is independent of this finite input cap;
the service claims only its declared bounds. It does not compute the full
analytic spectrum, infer an unspecified frame, or bind atlas source cards.

`apoly/test_theory284_native.py` checks literal guards, parent inheritance
and actual free-word reconstruction on a bounded grid. The maintained
CLI recipe uses `search-examples/t284-frame-{request,inputs,goal}.json`.
Current endpoint counts become87 rules,93 interfaces,54 catalogue objects;
the parent pole and free-matrix services remain. Retrieval defaults do not
change. Main integration and independent review precede publication.

`automatic_promotions=0`; successful construction is this exact diagnostic,
not a general spectral-equivalence or mathematical-discovery certificate.
