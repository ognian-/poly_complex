# The (n=14) ordinary/stable Postnikov separator

Status: low two-type computed. Date: 2026-09-10.

Let

\[
 X=S^6\vee S^7_a\vee S^7_b,
 \qquad Y=(\Omega^6X)_0.
\]

Theory 112 computed

\[
 \pi_1Y=\mathbb Z^2\oplus\mathbb Z/2,
 \qquad \pi_2Y=(\mathbb Z/2)^3.                            \tag{PK.1}
\]

The loop-space action on higher homotopy is trivial.  Before geometric
restrictions, the ordinary invariant lies in

\[
 H^3(K(\mathbb Z^2\oplus\mathbb Z/2,1);(\mathbb Z/2)^3)
 \cong(\mathbb Z/2)^{12}.                                \tag{PK.2}
\]

Writing (x_1,x_2,t) in degree one, one coefficient copy has basis

\[
 t^3,\quad t^2x_1,\quad t^2x_2,\quad tx_1x_2.             \tag{PK.3}
\]

## Factor restriction

The wedge-to-product map induces an isomorphism through (pi_2) after six
loops: the first cross Whitehead terms occur above the required range.
Therefore the ordinary two-type of (Y) is the product of the two-types of
(Omega^6S^6), (Omega^6S^7_a), and (Omega^6S^7_b).  This eliminates
all mixed terms in (PK.3).  Each (S^7) factor has fundamental group
(mathbb Z), and (H^3(\mathbb Z;\mathbb Z/2)=0).

The stabilization

\[
 \Omega^6S^6\longrightarrow Q_0S^0
\]

is an equivalence on two-types by Freudenthal.  The stable sphere two-type
has nonzero stable Postnikov operation (Sq^2), equivalently the quadratic
coherence (eta\mapsto\eta^2).  But after taking the underlying ordinary
space, its possible class evaluates (Sq^2) on a degree-one class and is
zero by the instability relation.  Hence

\[
 \boxed{k_{\rm ordinary}(Y)=0,\qquad
        k_{\rm stable}(Y)|_{S^6}:\eta\mapsto\eta^2\ne0.}   \tag{PK.4}
\]

Thus the previously open “next (k)-invariant” has two answers depending on
receiver.  The ordinary Postnikov two-type splits; the infinite-loop/Picard
coherence does not.  A strict skeletal model can reproduce the former and
still lose the latter.

For fourteen labelled choices the same stable coherence is induced
coordinatewise.  Passing to cyclic coinvariants retains one nonzero
(eta\mapsto\eta^2) operation; positive group homology remains zero because
the label module is induced.

> **Freeze evidence, not ontology.**
