# Work log — colored braid groupoids and typed PROP semantics

Status: complete and independently convention-reviewed; all exact regressions
pass.

This stage executes audit-2 §§4.4, 6.8, and 6.9 at a theorem-sized finite cut.
It replaces the historical generatorwise strand deletion/merge maps by the
action groupoid of fixed-arity braids, identifies its isotropy exactly, lifts
the scalar signed-face invariant to colored-groupoid data, supplies a genuinely
typed diagram language, and computes one exact Alexander/Markov specialization.

The implementation is:

- `apoly/braid_groupoid.py`: colored action groupoids, stabilizers, pure
  linking, groupoid-algebra data, typed diagrams, cartesian polynomial
  semantics, and reduced-Burau Alexander specialization;
- `experiments/exp60_colored_prop.py`: 73 fail-fast exact regressions.

The result is not a presentation or classification of all braided Frobenius or
ribbon categories.  In particular, audit-2 §7.4's hexagon, modular-data, and
Frobenius--Schur program remains open.  This stage merely represents a twist
node and states exactly which quotient forgets it.

## 1. The colored braid action groupoid

For a finite multiplicity vector

```text
alpha = ((c_1,a_1),...,(c_r,a_r)),   n = sum_i a_i,
```

let `O_alpha` be all ordered words with that content.  An implemented arrow is

```text
(source, beta, target),
beta in B_n,  target = pi(beta).source,
```

where every Artin index and both endpoint words are checked.  Equality and
hashing use

```text
(source, target, Garside_left_normal_form(beta)).
```

Thus Yang--Baxter and R-II representatives are equal as morphism objects, not
merely as diagnostic strings.  Composition concatenates two fixed-`B_n` words
only when the intermediate colored object agrees.  Inversion reverses the word
and every crossing sign.

No routine here deletes, merges, or relabels a strand across arity.  The only
arity-combining braid operation is the standard injective block tensor

```text
B_n x B_m -> B_{n+m}.
```

### 1.1 Transitivity

For two words with the same content, scan the target from left to right and
bubble the leftmost still-unmatched copy of the required color into place.
The unmatched suffix strictly shortens.  This constructs a braid from every
source to every target and proves that `O_alpha // B_n` is transitive.

The mixed fixture `alpha=(2,1,1)` has

```text
|O_alpha| = 4!/2! = 12,
```

and exp60 checks all `12^2 = 144` constructed source-target arrows.

### 1.2 Stabilizer and exact sequence

Choose the block-ordered base word and put

```text
H_alpha = product_c S_{alpha_c} <= S_n,
B_alpha = pi^{-1}(H_alpha) <= B_n.
```

Then the restriction of `pi:B_n -> S_n` gives

```text
1 -> P_n -> B_alpha -> product_c S_{alpha_c} -> 1.
```

The proof is direct:

1. the restricted kernel is `ker(pi)=P_n`;
2. every element of the Young subgroup has an adjacent-transposition braid
   lift;
3. that lift preserves the base color word and hence lies in `B_alpha`.

The code exhaustively compares “fixes the color word” with Young-subgroup
membership and constructs a lift for every finite permutation.  Across every
ordered positive multiplicity vector of arity at most six this is

```text
63 multiplicity vectors,
25,181 permutation/lift checks,
all pass.
```

For the mixed `(2,1,1)` fixture, the quotient has order `2`, the orbit has
order `12`, and `2*12=24`.  The special cases are exact:

- monochromatic `alpha=(n)`: `B_alpha=B_n`;
- all labels distinct `alpha=(1,...,1)`: `B_alpha=P_n`;
- otherwise: the colored braid stabilizer over its Young subgroup.

## 2. A groupoid refinement of the scalar face invariant

A decorated signed face contributes

```text
epsilon_F [beta_F] X^{alpha_F}.
```

`GroupoidAlgebraElement` combines Garside-equal arrows coefficientwise.
Internal `*` is genuine groupoid composition: noncomposable pairs give zero.
The coefficientwise scalar-forgetting map is

```text
sum_F epsilon_F [beta_F] X^{alpha_F}
    |-> sum_F epsilon_F X^{alpha_F} = Phi.
```

This map is linear but is deliberately not called multiplicative for internal
path composition: composing two arrows preserves their content rather than
doubling it.  It is multiplicative for the separate external block tensor,
which concatenates color words, block-sums braids, and adds exponent vectors.
Exp60 checks both facts explicitly.

### 2.1 Equal-Phi separator

Take the colored source word `(x,x,y)`.  Compare the identity decoration with
the pure braid `sigma_0^2`.  Both one-face presentations forget to

```text
x^2 y.
```

Their Garside groupoid keys differ.  Tracking initial strand identities gives
the pure linking vectors

```text
identity   -> (0,0,0),
sigma_0^2  -> (1,0,0).
```

The signed pair-crossing count descends through the Artin relations:
R-II contributes opposite signs to the same strand pair, far commutation only
reorders independent contributions, and Yang--Baxter contributes the same
three strand-pair crossings on both sides.  For a pure braid every count is
even; half is the oriented linking number of the corresponding components of
the closure.

This separator is an invariant of the based/labeled pure braid and of its
oriented component-labeled closure.  No claim that an ordered coordinate
vector is invariant after forgetting component labels is made.

Writhe is also implemented.  It is an invariant of a braid element, braid
conjugacy, and the associated framed closure.  Exp60 records the required
negative control: positive and negative Markov stabilization change it by
`+1` and `-1`, so writhe is not promoted to an unframed oriented-link
invariant.

## 3. Typed braided-PROP/PROB fragment

Objects are natural-number wire arities.  The generators are:

| node | type |
|---|---:|
| `mu_plus` | `2 -> 1` |
| `mu_times` | `2 -> 1` |
| `delta` | `1 -> 2` |
| `epsilon` | `1 -> 0` |
| `S` | `1 -> 1` |
| `c` and `c^-1` | `2 -> 2` |
| `theta` | `1 -> 1` |

Tensor adds source and target arities.  Path-order composition requires equal
intermediate arities.  Association and strict units are normalized.  The
public constructor itself rejects unknown kinds, nonintegral arities,
malformed generator data, wrong tensor sums, broken composition chains, and
unnormalized unit/identity children; type safety does not depend on callers
using a smart constructor.

Fixed-arity braid-only diagrams are quotiented by Sage's faithful Garside
normal form.  General diagrams remain typed syntax: the implementation does
not claim a complete word problem for the free braided PROP.

### 3.1 The arity-safe distributivity path

The historical `sigma_1 -> sigma_0` word map is replaced by the complete typed
diagram

```text
(x,y,z)
  -- Delta tensor id tensor id --> (x,x,y,z)    3 -> 4
  -- id tensor c tensor id     --> (x,y,x,z)    4 -> 4
  -- mu_times tensor mu_times  --> (xy,xz)      4 -> 2
  -- mu_plus                   --> xy+xz        2 -> 1.
```

The other side is

```text
id tensor mu_plus ; mu_times : 3 -> 1.
```

Every node stays present and every composition is typed.  No braid word is
projected from four strands to two or one.

### 3.2 Cartesian polynomial semantics

The declared evaluator lands in the polynomial-map Lawvere theory

```text
Hom(n,m) = Z[x_0,...,x_{n-1}]^m
```

with composition by substitution.  Its generator images are

```text
mu_plus(x,y)  = x+y,       mu_times(x,y) = xy,
delta(x)      = (x,x),     epsilon(x)    = (),
S(x)          = -x,        c(x,y)        = (y,x),
theta(x)      = x.
```

The implemented signature has no nullary constants `0 -> 1`.  Consequently,
the quotient by this evaluator's kernel is the generated nonunital polynomial
image, not the whole Lawvere theory of unital commutative rings.  In
particular, no surjectivity or presentation theorem for every polynomial map
is asserted.

Twelve displayed equations are mechanically type-checked and verified in
this quotient: R-II, Yang--Baxter, the two commutative semigroup laws,
coassociativity, both counits, cocommutativity, multiplicative compatibility
with the diagonal, and distributivity.  The braid relations are additionally
imposed at fixed arity by Garside equality.

The following are only represented, not imposed or classified:

- special Frobenius laws;
- a complete Hopf/bialgebra presentation beyond the displayed polynomial maps;
- ribbon balancing and twist naturality;
- a general diagram word problem;
- categorical universality.

Thus the code is a typed signature with a fixed-arity braid quotient and a
precise polynomial interpretation/kernel quotient, not a claim that every
braided category is cartesian or that all categorical coherence has been
solved.

## 4. Exact Alexander specialization

For `beta in B_n`, `n>=2`, Sage supplies the reduced Burau matrix and the code
computes exactly

```text
Delta_hat(beta)(t)
  = ((1-t)/(1-t^n)) det(I - Burau_reduced(beta)).
```

The result is coerced back to the integral Laurent polynomial ring.  Equality
of oriented-closure invariants is normalized only by the legitimate Laurent
units `+/-t^k`: shift the least exponent to zero and make its coefficient
positive.  Zero remains a distinct zero key.

The exact anchors are:

| braid | result up to `+/-t^k` |
|---|---|
| `B_2: sigma_1` | `1` |
| `B_2: sigma_1^3` | `t^2-t+1` |
| `B_3: sigma_1 sigma_2` | `1` |
| `B_3: sigma_2 sigma_1` | `1` |

The one-strand removable case is the unknot value `1`.  The identity braid on
two or more strands has split closure and is honestly retained as Alexander
zero.  Negative stabilization of the one-strand unknot gives `t^-1`, which is
unit-equivalent to `1` rather than literally overwritten by a table.

Exp60 checks:

- Yang--Baxter, R-II, and far commutation;
- fixed-arity conjugation;
- positive Markov stabilization on five braid samples;
- negative Markov stabilization on the same five samples;
- exact normalization by `+/-t^k` and rejection of a nonunit factor.

No expected-value substitution is used: every value comes from the reduced
Burau determinant.

## 5. Preserved negative controls

The decisive audit-2 §4.4 counterexample remains executable.  In `B_3`,

```text
sigma_0 sigma_1 sigma_0 = sigma_1 sigma_0 sigma_1.
```

The old merge-at-zero generator rule sends the sides to

```text
sigma_0 != sigma_0^2 in B_2.
```

Their fixed-`B_2` Garside keys differ.  This is not repaired or hidden; it is
the regression proving why typed arity-changing nodes are necessary.

Other negative controls reject:

- invalid braid indices and false targets;
- noncomposable groupoid products;
- mismatched diagram composition and ill-typed equations;
- malformed raw diagram nodes, scalar coercions, and unnormalized strict units;
- `sigma_i^2=1` in the genuine braid quotient;
- writhe under unframed Markov stabilization;
- zero-strand closure input and invalid stabilization signs.

## 6. Verification and independent review

Environment A:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
export PYTHONDONTWRITEBYTECODE=1
python -m py_compile apoly/braid_groupoid.py experiments/exp60_colored_prop.py
python experiments/exp60_colored_prop.py
git diff --check -- apoly/braid_groupoid.py experiments/exp60_colored_prop.py work-45.md
```

Final result:

```text
Experiment 60 complete: 73/73 checks PASS.
```

The panel split is `18` groupoid/stabilizer checks, `13` refinement/linking
checks, `25` typed-diagram checks, `16` Alexander/Markov checks, and one final
scope witness.

An independent read-only convention review adversarially checked:

- the right-action convention, transports, stabilizer preimage, exact sequence,
  and permutation lifts (extended independently through arity seven);
- semantic equality/hash under Garside normal form;
- pure-linking descent and its based/component-labeled scope;
- internal composition versus external tensor and scalar forgetting;
- every displayed diagram type and the raw-constructor normalization guards;
- the reduced-Burau formula, the listed anchors, split zero, random conjugates,
  and both Markov signs through `B_5`;
- the historical arity-deletion failure.

The review found three substantive implementation gaps during development:
raw-word dataclass equality, an insufficiently guarded public diagram
constructor, and ambiguous multiplication language for scalar forgetting.
All were corrected and received direct regressions.  A final helper-level
scalar-coercion gap was also corrected.  The reviewer certified the resulting
theorem boundary with no remaining blocker.

## 7. Theorem boundary

Established here:

1. the transitive colored action groupoid and the exact stabilizer sequence;
2. faithful fixed-arity braid equality and strand-preserving block tensor;
3. an additive colored-groupoid lift that forgets exactly to `Phi`, with
   multiplicativity under external tensor;
4. an equal-`Phi` pair separated by pure-braid linking;
5. a type-safe strict-monoidal diagram signature and its exact cartesian
   polynomial quotient;
6. the stated reduced-Burau Alexander closure specialization up to
   `+/-t^k`, with the tested Markov moves.

Not established here:

- classification of arbitrary colored braid or link invariants;
- a complete braided-PROP/PROB equality procedure for diagrams containing
  multiplication, copying, deletion, or twist;
- special Frobenius, ribbon, modular, or Frobenius--Schur classification;
- invariance of writhe for unframed oriented links;
- categorical universality or a new general link-recognition theorem.

Those boundaries are the intended correction: fixed-arity braid information
is now rigorous, arity change is typed, and every scalar or link
specialization names exactly the quotient in which it is invariant.
