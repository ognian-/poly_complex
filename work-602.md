# Work 602 — The first CRT sign-synchronization failure

Status: complete. Date: 2026-09-01.

All 1,111 frozen objects were inspected under a separately declared rule.
A pair is eligible exactly when it is orientation-equivalent on every
maximal prime-power CRT component but is not related by one sign globally.
The ranking then:

1. minimizes \(N\);
2. maximizes the number of components with a uniquely forced sign;
3. maximizes the number of distinct forced signs.

No identity-based tie-break is used. Thirty objects are eligible, across
seven moduli:

~~~text
N     12  15  20  21  24  28  30
mass   2   4   4   6   4   6   4
~~~

The earliest modulus is \(N=12=4\cdot3\), with two honest complementary
winners:

\[
(a,b)=(1,5),\qquad (a,b)=(1,7).
\]

For \((1,5)\),

\[
5\equiv +1\pmod4,\qquad 5\equiv-1\pmod3,
\]

while for \((1,7)\) the signs are reversed:

\[
7\equiv -1\pmod4,\qquad 7\equiv+1\pmod3.
\]

Neither \(5\) nor \(7\) is congruent to \(\pm1\pmod {12}\). Thus every
prime-power observer admits an orientation, but the orientations cannot be
chosen as the single automorphism \(z\mapsto z^{\pm1}\) of the global
fundamental group.

The tournament does not hide the tie. The two winners are complementary
orientations of the same minimal gluing phenomenon, and Work 603 will test
whether that phenomenon admits a general theorem.

> **Freeze evidence, not ontology.**
