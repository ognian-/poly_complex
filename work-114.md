# Work 114 — literal/Morse comparison and residual component moduli

Status: complete; three-lane independent review and normal/fresh-cache replay
passed.

Work 114 compares the two object-component quotients deliberately kept
separate by Works 112 and 113.  The result is a surjective map of sets

```text
pi0(v3.1 literal)  ->  pi0(M_poly generated)  ~=  im(Phi),
```

whose kernel pair is exactly equality of `Phi`.  It is not injective.  More
strongly, every realized target component has an injected copy of `Nat` in
its literal preimage.  Thus the Morse localization gives the correct global
arithmetic classification while forgetting substantial literal geometric
moduli in every fibre, not only over zero.

Artifacts:

- `apoly/component_moduli.py` — exact representative map, realized-component
  preimages, canonical normal-bag stabilization, every-fibre and zero-fibre
  certificates, source commitments, and fail-closed aggregate report;
- `env-lean/EnvLean/ComponentModuliComparison.lean` — the explicit
  cross-stage bridge, genuine quotient lifts, the comparison triangle,
  surjectivity, exact kernel, sigma decomposition, injectivity criteria, and
  uniform residual-fibre embeddings;
- `experiments/exp129_component_moduli.py` — focused quotient, constructor,
  mutation, formal, and source-hash gate; and
- the Audit-6 theory, ledger, coverage, and review surfaces.

## 1. Exact comparison theorem

Let `L` be the `Relation.EqvGen` quotient of the exact selected `v3.1`
literal relation on certified Work-80/82 objects.  Let `M` be Work 113's
`Relation.EqvGen` quotient of the generated, choice-carrying integral
tree--cotree SDR relation.  Work 113 constructed an equivalence

```text
E : M ~= im(Phi).
```

The executable endpoint type of Work 112 and Work 113's `SemanticSphere` are
not definitionally the same Lean type.  Work 114 therefore introduces the
honest adapter

```text
LiteralSemanticPresentation
  step
  sphere
  representative
  sphere_representative
  step_preserves_phi.
```

The representative field is the precise component-surjectivity premise: the
selected Python presentation supplies it by rebuilding every exact semantic
sphere as a canonical certified object.  It is not inferred from Work 112's
coarser `List FaceSummary` shadow.

Since every admitted literal step preserves semantic `Phi`, quotient
elimination defines

```text
Phi_bar : L -> im(Phi).
```

The comparison is

```text
c = E.symm o Phi_bar : L -> M.
```

Lean proves that the triangle commutes and, on each literal representative
`B`, that `c([B])` is exactly the Work-113 component class of the semantic
original underlying `B`.  It then proves

```text
c is surjective,
c(l)=c(l')  iff  Phi_bar(l)=Phi_bar(l').
```

Surjectivity is on components.  It does not say that every algebraic normal
is itself a regular vertex-product sphere.  A normal belongs to the target
only with its Work-113 range/SDR realization witness; the semantic source of
that witness has the canonical literal representative used above.

A classical set-theoretic section of `c` follows from surjectivity and is
recorded as noncomputable.  No naturality or canonicity is attached to it.

## 2. Exact residual-moduli decomposition

For a realized polynomial `p`, define

```text
R_p = { l : L // Phi_bar(l)=p }.
```

Ordinary fibre decomposition gives the literal equivalence

```text
L ~= Sigma (p : im(Phi)), R_p.
```

For every Morse component `m`, Work 114 also constructs

```text
{l : L // c(l)=m} ~= R_(E(m)).
```

Thus these are not informal fibres of a common evaluator.  They are the
actual fibres of a proved map between the actual component quotient sets.
The comparison is injective exactly when equal semantic `Phi` forces literal
`EqvGen` connectivity, equivalently exactly when every `R_p` is a
subsingleton.  Work 112 already refutes those conditions.

## 3. The missed strengthening: every fibre is large

Work 112 exhibited only the zero-polynomial cancellation family.  Work 114
observes that the same idea stabilizes any realized polynomial.

Let `p` be a Work-113 realized coefficient table and let `a_p` be its finite
canonical Work-86 normal word, converted to the canonical raw occurrence
bag.  For every `n : Nat`, set

```text
S(p,n) = G(a_p ++ [+x_1^n,-x_1^n]).
```

The appended pair cancels in collection, hence

```text
coefficient(S(p,n)) = p,
Phi(S(p,n)) = p.
```

On a canonical `G` object the Work-112 active long-face spectrum is the
multiset of occurrence degrees shifted by four.  Therefore

```text
H(S(p,n))
  = sort(map (degree+4) a_p ++ [n+4,n+4]).
```

For fixed `a_p`, multiset cancellation reduces equality at indices `m,n` to
equality of the two appended pairs.  Work 112's injectivity of the
cancellation spectrum then gives `m=n`.  Since `H` survives every literal
zigzag, distinct indices determine distinct literal components, while their
Morse component is the same.  Consequently

```text
for every p : im(Phi),  Nat embeds in R_p,
for every m : M,        Nat embeds in c^{-1}(m).
```

This is an at-least-countable lower bound in every fibre.  It does not prove
that a fibre is countable, exactly countable, exhausted by canonical `G`
objects, or classified by `H`.

The formal proof separates geometry from consequence.  Lean defines
`UniformResidualStabilization`, whose data are a literal separator preserved
by every step and a `Nat`-indexed same-`Phi` source in every realized fibre.
It proves the embeddings and noninjectivity from that record.  It also proves
the concrete fixed-base multiset-cancellation lemma and packages the exact
opposite-pair spectrum formula.  Python constructs the canonical normal bag,
the finite requested `G` object, its exact Work-86 key, its Work-113 image,
and its spectrum formula for the selected presentation.

This is the existing `FormalZeroPortSectionImplementation` boundary stated
honestly: executable Python objects are not claimed to be definitionally
Lean terms.  The finite panel audits the total constructors; it is not the
proof of the universal quantifier.

## 4. Zero specialization

At `p=0`, the canonical normal bag is empty, so `S(0,n)` is literally

```text
G([+x_1^n,-x_1^n]).
```

The general construction therefore specializes exactly to Work 112's
component injection.  Work 114 pins the Work-112 invariant, cancellation
family, and quotient-injection digests and the Work-113 zero normal.  It does
not introduce a second, merely isomorphic zero family.

## 5. What the comparison forgets

The exact kernel theorem changes the interpretation of the localization.
`M_poly` is not a failed copy of the literal category.  It is the arithmetic
component quotient obtained by collapsing every residual `Phi`-moduli fibre.
The collapse is global and deliberately nonfaithful:

```text
literal geometry = arithmetic component coordinate + residual fibre moduli.
```

The sigma formula makes that slogan an equivalence of sets.  It does not
construct a product splitting, canonical fibre coordinate, or reconstruction
of literal paths from arithmetic data.

## 6. Retained boundaries

Work 114 proves no functor, morphism-level localization map, reflection,
adjunction, or path lift.  In particular:

- a certified SDR contraction or expansion is not a literal `v3.1` path;
- equal `Phi` gives equality in the target quotient, never literal
  connectivity;
- the comparison is not faithful, conservative, or component-injective;
- its classical component section and tree--cotree choices are not canonical
  or automorphism-natural;
- residual fibres are not enumerated or completely coordinated by `H`;
- no Work-82 external PL adapter or arbitrary interior-carrier normalization
  is discharged;
- no hom-set classification, coherence, convergence, path bound, or finite
  derivation type follows; and
- the theorem is scoped to the exact selected `v3.1` relation and Work-113
  generated relation, not to future extensions.

## 7. Replay boundary

Experiment 129 checks the quotient-set wording, all 21 selected `v3.1`
representative slots, three distinct realized arithmetic fibres, the exact
opposite-pair formula, the inherited zero family, adversarial type and digest
mutations, the focused Lean module, and immutable predecessor pins.  Its
normal and fresh external Python/XDG/bytecode/temporary-cache executions both
complete with `102 PASS, 0 FAIL` and the same certificate digests.

The adversarial review found that value-keyed `lru_cache` instances could
identify a Boolean mutation with the integer it replaced (`False == 0` and
`True == 1`) after a valid call had warmed the cache.  Work 114 now retains
only no-argument canonical caches, exact-rebuilds literal objects from their
certified fibres, and permanently tests warmed, stale, and re-sealed aliases
in `F21`--`F28`.

Stable commitments:

```text
Python       9096a8634890bad4b9ae64edc1c28dc10f509ff2684eaf7a200aad1fdee25e4d
Lean         bdfce6d8cd239ef478bc9b8d5a71191e0a3d7cc752bc764c40e30d3198211dba
Experiment   fb21eaec5fbbb225029e758ba56f3fb1b0264a3508a3baaf75774c09855fdb06
seam         85a6f38590c67f8b7a2331399b0be4105d95fbb6c4eeacedf7e1dc8b64bde298
every-fibre  753eb9b7b62d654151dfe146b575611ceb8c2d80c8733db4795f681f8c7277d4
zero-fibre   1135c012e166caccda02700e59b78e1a1c2e9bcb209dea34c88af3af3a35fec2
report       bf066534596c693e0b4a1aa3bd6d1d462fd2cc614a79d137630555569743b38c
```
