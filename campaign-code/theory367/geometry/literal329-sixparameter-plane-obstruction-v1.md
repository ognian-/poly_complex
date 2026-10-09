# A six-parameter obstruction on the literal cubic329

Author advisory, exact computational authority, automatic promotions zero.
The pinned receiver is theory329-scroll-receiver.json, SHA256
52136f8d117b00f4398deafb2b879514986c0532301fab64cec8e523fe8aebaf.
The source and pertinent actual search receipt were pinned before
constructor-choice-v1.json.

In the Grassmannian chart projecting isomorphically to the first three
coordinates, consider the six-parameter triangular graph plane
\[
[x_0:x_1:x_2:x_3:x_4:x_5]
 =[u:v:w:au+bv+cw:dv+ew:fw].
\]
This strictly enlarges the inherited diagonal three-parameter probe.
It still imposes three off-triangular zero entries and is not the full
nine-parameter Grassmannian chart. Every such plane is away from the
directrix-containing family: projection to the first three coordinates
is injective, so the plane cannot contain the directrix line supported
in the last three coordinates.

Substitute this expression into the *actual* integral cubic, and retain
all ten coefficients of \(u^iv^jw^k\), \(i+j+k=3\), including the
identically zero \(u^3\) coefficient. The exact rational coefficient
ideal in \(\mathbb Q[a,b,c,d,e,f]\) is the unit ideal. The full coefficient
list and Gröbner basis \([1]\) are in triangular329-receipt-v1.json.

The independent certificate extraction in certify_triangular329_v2.py
produces explicit rational multipliers \(q_m\), one for every coefficient
\(c_m\), and verifies by full polynomial multiplication
\[
\sum_{i+j+k=3}q_{ijk}c_{ijk}=1
       \quad\hbox{in }\mathbb Q[a,b,c,d,e,f].
\]
The complete multipliers and an integer-denominator version are preserved
in triangular329-unit-certificate-v2.json. Thus no algebraically closed
characteristic-zero extension can supply parameters in this entire
six-parameter family: evaluating the identity at a proposed zero gives
\(0=1\). The argument includes extension-valued parameters and does not
depend on a bounded search for rational parameter values. It is an exact
negative construction result, with a literal receiver and exact bound.

Feedback reopened the full nine-parameter chart with pivot columns
012. That proposal was frozen in constructor-choice-plane-feedback-v2.json.
An exact Gröbner computation over \(\mathbb F_{101}\) exceeded the
declared 120-second shell budget. Its exit status and script/receiver
pins are in fullchart329-budget-stop-v3.json. This is bounded inconclusive
feedback. No arithmetic special-fibre emptiness or lifting conclusion
is drawn. The other nineteen Grassmannian charts were not searched here.

The six-parameter obstruction neither proves that all planes are absent
nor bounds all codimension-two surfaces or supplies a new algebraic
Hodge class. Actual receiver correspondences, certified target
coefficients, extension-valued full-chart geometry and other surface
families remain open. Reopen using a larger exact elimination budget,
a checked decomposition of the full coefficient ideal, or a new
surface family with literal target pairings.
