# Theory291 — an actual infinite rational-cochain ETP interpretation

This packet supplies the previously missing receiver interpretation for a
small pinned general-magma neighborhood. It does not interpret the full ETP
graph geometrically. `automatic_promotions=0`; source outcomes, receiver
proofs, and formal authority remain separate.

## A closed operation, not a law label

Let `K=[0,1,2] union [1,2,3]` and let
`A=direct_sum_p C^p(K;Q)`, a rational vector space of dimension 11. Its
underlying set is infinite. On total, possibly inhomogeneous cochains define
the ordered Alexander–Whitney product

\[
 (a\smile b)[v_0,\ldots,v_n]
 =\sum_{p=0}^{n}a[v_0,\ldots,v_p]b[v_p,\ldots,v_n].
\]

Every front and back face belongs to K, so the formula is a closed operation
on this exact carrier. For homogeneous inputs only the summand of the matching
degree survives. Forgetting the grading permits ETP's one-sorted magma laws;
it does not erase the grading in the cochain construction.

Both bracketings of a triple evaluate on an n-simplex as

\[
 \sum_{0\le i\le j\le n}
 a[v_0,\ldots,v_i]\,b[v_i,\ldots,v_j]\,c[v_j,\ldots,v_n].
\]

This gives a direct proof of strict associativity, E4512, on every rational
input and in fact on any finite ordered complex. There is no homotopy term
in that equality. The chosen native executable supports the dimension-one
and dimension-two carriers declared in the coherence module.

Independently, the checker assigns a separate indeterminate to every
coordinate of each law variable, evaluates the pinned parsed ETP terms, and
normalizes the resulting commutative rational coordinate polynomials. E4512
uses 33 independent variables and has 11 identically zero residual coordinate
polynomials. This is an exact identity test on Q^11, not a sample or a finite
magma table. Negative polynomials are retained, not silently interpreted as
unknown.

## The pinned neighborhood and actual transport

From the frozen `external/etp/theory290` tables, the four general implications
`4512 -> 4380,4396,4435,4473` are true. Their conclusions are the three-variable
associative identity with respectively `(x,x,x)`, `(x,x,y)`, `(x,y,x)`, and
`(x,y,y)` substituted, so the local proof is also explicit. The service retains
`implicit_proof_true` for the4380 edge and `explicit_proof_true` with copied
declaration addresses for4396,4435,4473. It invents no missing upstream
Lean declaration. The new outer packet binds that source query to the actual
cochain carrier, operation, exact premise certificate, and independently
verified conclusion polynomial. The nested historical query's null native
binding remains unchanged; the new receiver certificate is a separate layer.

The selected law checks are E1, E2, E3, E4, E5, E43, E4380, E4396, E4435,
E4473, E4512. E1 and the five associativity-family laws hold. The others have
nonzero residual polynomials. In particular,

\[
 e_0\smile u_{01}=u_{01},\qquad u_{01}\smile e_0=0,
\]

so E43 commutativity fails. Idempotence fails already at `2e0`. An implication
with an unsatisfied premise is rejected even if a source relation is true.

## Distinguish the two products and model classes

This strict product is **not** the Whitney product `I(Wa wedge Wb)`. The
Whitney associator on `(e0,e0,u01)` is `u01/4`; its m3 homotopy does not make
it an E4512 magma. Conversely, the Alexander–Whitney product is not made
commutative by the Whitney transfer's shuffle identities. These are different
operations on related carriers, with different exact law portfolios.

Finite-dimensional over Q is not finite as a set. `interpreted_implication`
rejects finite-scope transport, including the frozen separator `63 ->1692`,
before inspecting a claimed premise. It also rejects floats, wrong coordinate
ranks, absent positive general implications, and unsatisfied receiver premises.

Source manifest SHA256:
`c3203a1ac5115b04b3e5fa8a55912a23992a3fe8dd62f812e2eaf4cf7ab4f48a`.
No download, upstream rebuild, corpus mutation, or atlas promotion occurred.
Run `python apoly/theory291_etp.py`; the common exact test file is
`tests/test_theory291_coherence.py`. No new Hodge, categorical Kähler,
building, or condensed-perfectoid hard obligation is discharged by this
strict simplicial receiver.
