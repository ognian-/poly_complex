# Theory 162 — Receiver-Valued Descent

Status: **closed finite/source-scoped campaign, Works 8901–9140**.

Theory 162 asks a common question across factorization, Work2 topology,
analytic branching, coefficient completion, and rule resolution:

> When a scalar or rank comparison loses the structure we care about, what is
> the smallest richer receiver in which the comparison becomes a map?

The answer is not one universal object.  It is a typed descent packet:

\[
(C,R,q,s,G,K,w),
\]

where \(C\) is the carrier, \(R\) the receiver, \(q\) a quotient or
stratification, \(s\) its specialization/descent law, \(G\) the retained
symmetry, \(K\) the residual kernel, and \(w\) a reconstruction witness.
Changing a receiver without these fields is not a valid adapter.

> **Freeze evidence, not ontology.**

## Theorem A — rich squarefree Möbius coherence

Let \(S\) be an ordered set of \(r\) distinct prime occurrences,
\(2\le r\le6\).  In the order complex of nonempty proper subsets, define

\[
z_S=\sum_{\sigma\in\mathfrak S_r}\operatorname{sgn}(\sigma)
[\{\sigma_1\}<\{\sigma_1,\sigma_2\}<\cdots<
\{\sigma_1,\ldots,\sigma_{r-1}\}].
\]

Then:

1. \(z_S\) is a primitive integral cycle with \(r!\) maximal flags;
2. relabelling \(S\) acts on \(z_S\) by the determinant character;
3. coning every flag to the total divisor has augmented boundary
   \((-1)^{r-1}z_S\), lifting the Möbius recurrence to chains;
4. the divisor–cyclic-subgroup order isomorphism carries \(z_S\)
   coefficientwise to the cyclic flag cycle; and
5. the recurrence, divisor, exterior, and cyclic receivers form a coherent
   six-face comparison diagram after adjoining the determinant orientation.

Forgetting the ordering descends this construction to a determinant local
system, not a distinguished signed generator.  Repeated primes are outside
the theorem: exponent vectors, divided powers, and Fitting lengths remain
necessary residuals.

## Theorem B — the shifted fifth Work2 receiver

The complete-symmetric recurrence for \(\operatorname{Gr}(2,5)\) gives

\[
h_4=c_1^4-3c_1^2c_2+c_2^2,
\qquad
h_5=c_1^5-4c_1^3c_2+3c_1c_2^2.
\]

Their ordinary Jacobian vanishes at the origin.  In the cotangent complex

\[
[I/I^2\longrightarrow\Omega_P\otimes A],
\]

the two relations therefore live in shifted relation degree.  The reversed
Work2 complexes have rational homology

\[
q=5:(0,1,6,0,1),\qquad
q=7:(0,7,14,21,1,0,1).
\]

Consequently the direct degree-five channel is zero in both fixtures, while
the shifted \(h_5\) channel is one-dimensional.  There is a canonical
universal evaluation family

\[
W_q\longrightarrow L_{\operatorname{Gr}(2,5)}\otimes
\operatorname{RHom}(W_q,L_{\operatorname{Gr}(2,5)})^\vee.
\]

This determines the mapping line but not a preferred nonzero integral
section.  The Smith residual \(\mathbf Z/5\) records the missing integral
normalization.  Thus “there is no canonical map” is replaced by the sharper
statement: there is a canonical family of all maps, with no canonical member.

## Theorem C — a common finite exit schema

The category with objects \(c,o\), arrows

\[
e:c\to o,\qquad g:o\to o,
\qquad g^2=1,\quad ge=e,
\]

classifies the three tested two-stratum diagrams:

| system | closed fibre | open fibre | open monodromy |
|---|---:|---:|---|
| factor collision | 0 | 1 | sign |
| Work2 rank drop | 1 | 0 | vacuous |
| EML branch | 1 | 2 | invariant + sign |

All three are stratumwise constant and exit-equivariant, and none is globally
locally constant.  The common object is the typed diagram
\((V_c,V_o,e,g)\), not its dimension vector.  This is a finite classifier;
no infinity-exodromy equivalence or global constructible-sheaf theorem is
claimed.

## Theorem D — degree-zero adic completion

For \(p=2,3,5,7\), the surjective tower

\[
A_k=(\mathbf Z/p^k)[C_p]
\]

has

\[
HH_0(A_k)=HC_0(A_k)=A_k
\]

because every stage is commutative.  Defining continuous degree-zero theory
by inverse limit gives

\[
HH^{\mathrm{cont}}_0=HC^{\mathrm{cont}}_0=\mathbf Z_p[C_p].
\]

The compatible augmentation element is nonzero in the limit, while its
modular fibre satisfies \((g-1)^p=0\).  The Work2 \(\mathbf Z/5\) residue
survives exactly in the \(p=5\) fibre.  Inverse limit followed by rational
base change does not agree with stagewise rationalization.  Positive cyclic
degrees, bornological/derived completion, and solid or condensed comparison
are open.

## Theorem E — a bounded Lawvere–Anick client

The full subcategory of Boolean powers \(\mathbf F_2^n\), \(n=0,1,2\),
with all set maps has 301 basis morphisms.  Its \(\mathbf F_2\)-linearization
is a three-object ringoid with local units.  For arities zero through three,
subset Möbius inversion gives unique algebraic normal form for all

\[
2+4+16+256=278
\]

Boolean operations.  The rewrite rules

\[
x_i^2\to x_i,\qquad
\text{sort variables},\qquad m+m\to0
\]

terminate under the lexicographic repetition/inversion/duplication measure,
and all bounded overlap types have the same ANF normal form.  The terminal
zero-coordinate object contracts positive bar chains.  This is a finite
Anick-shaped resolution client, not the unrestricted polynomial Lawvere
homology theorem.

## Separating probes

Four deliberately cheap probes prevent attractive false identifications.

- The natural Palm arrow seminorm has kernel dimension three, one constant
  per connected component, so it is not a Lip-norm on the full unit algebra.
- A valid equicharacteristic delta structure exists, but a trivial gr-zero
  receiver cannot distinguish modules of Fitting lengths one through five.
- On \([0,1/4]\), \(\exp(x)-\log(1+x)\in[3/4,4/3]\); this single enclosure
  does not propagate through the full analytic response chain.
- The incidence graph of the symplectic \(C_2\) building has
  \(b_1=q^4\) for \(q=2,3,5\).  A chosen apartment supplies an orientation
  line, but the divisor carrier does not choose one canonically.

## Reflective consequence

The common V3 search was run against the immutable Theory 161 root plus a
23-record Theory 162 overlay.  It used five inherited schemas as typed
premises, not authority.  Three masked holdouts were fully recovered, the
hard authority/quantifier control was rejected, and eleven candidates arose
across two meta-layers.  A candidate conclusion could fire a registered rule
only after its identifier was returned by a later V3 round.  The loop reached
a local fixed point in three rounds with zero automatic promotions.

The append-only Theory 162 delta contains 564 grammar productions and 1,025
atlas records.  The current root exposes 183,684 virtual records with zero
semantic payload copies.  Exact, alternative, negative, candidate, and open
routes all remain searchable.

## Boundaries and benchmark consequences

Theory 162 does not prove the classic Hodge conjecture, categorical Kähler
Conjecture 5.8, higher-rank lattice rigidity, global Langlands reciprocity, or
prime asymptotics.  It sharpens their next missing maps:

- Hodge needs an arbitrary-class algebraic-cycle pass beyond the finite
  Grassmannian presentation;
- categorical Kähler needs a global dagger-compatible section of the
  universal conormal family;
- discrete-Lie needs a canonical/equivariant apartment mechanism and affine
  building transfer;
- Langlands needs parameter and automorphic categories plus a reciprocity
  functor; and
- prime asymptotics needs analytic continuation, zero control, and
  cancellation beyond the rich finite Möbius receiver.

The campaign’s durable advance is therefore methodological and mathematical:
several former yes/no comparison questions become explicit mapping-family,
descent, or obstruction problems in correctly typed receivers.

> **Freeze evidence, not ontology.**
