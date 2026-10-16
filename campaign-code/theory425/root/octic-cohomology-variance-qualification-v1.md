# Homology/cohomology variance in the localized octic proof

This explicitly qualifies the notation in `octic-localized-monodromy-v1.md`.
The plumbing argument is on integral **homology** H_1 of the affine curve.
The cover-transfer and divisor-Gysin argument is on **cohomology** H^5 and
H^4. These are not identified by an unmarked equality of lattices.

All the Milnor-factor groups are finite free and concentrated in the relevant
degree. Universal coefficients identifies the corresponding cohomology with
the integral dual. A local-system monodromy T on homology acts on cohomology
by inverse transpose. For the eightfold parameter monodromy T=I+N with N^2=0,
this gives N_cohom=-N^transpose. A matrix and its transpose have the same
nonzero Smith factors, so the proved primitivity after inverting2 transfers
to the affine cohomology image, with the same rank3. Its order8 homogeneous
image character is the inverse of minus1, hence still minus1.

Now use the integral **cohomological** Sebastiani–Thom/Kunneth comparison and
its zero Tor terms. The family join supplies compatibility with parameter
transport before dualization, and hence after it. The remaining proof uses
these cohomology modules consistently: exact finite-group invariants,
degree8 transfer to H^5(P5 minus X_s,R), and Gysin to primitive H^4(X_s,R).
It proves the asserted primitive rank900 image on cohomology. Duality also
gives the equivalent Smith statement on integral middle homology if desired.
No marked geometric cochain comparison is produced merely by dualizing.
