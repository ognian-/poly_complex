# Theory302 native packet — a closed completed free-word subalgebra

Advisory receiver-local written proof at campaign baseline
`94f9a7e84d457e9683410ca150048c79d39b0bdc`.
`automatic_promotions=0`. The native algebra, field and filtration are the
actual ones of Theory300 §§3–5, not a symbolic matrix replacement. This lane
constructs an ordinary ideal-adic completion. It does not assume a filtered
coefficient-field section or identify that completion with a solid object.

## 1. The precise inherited input

Let A be the actual unital F-algebra, I its augmentation ideal, A/I=H,
B=Psi(b), and e=[theta,B]. To avoid confusing the element B with a subalgebra,
write

    x_i=e B^i (i>=0),  W=F<x_0,x_1,...> subset A,
    J=(x_0,x_1,...) subset W.

Theory300 proves that these ACTUAL generators form a free associative
F-subalgebra and that, for every n>=1,

    W intersect I^n = J^n.                            (1)

The equality follows from its all-degree native independent-shift
receivers: a finite relation whose least nonzero word degree is d cannot
belong to I^(d+1). In particular (1) concerns the whole ideal I^n in A,
not just a chosen receiver's kernel. The exact inclusion x_i in I gives
the other direction. We use that proved input because it is necessary
for this new construction; we do not replay unrelated historical checks.

Let W_d be the F-vector space with basis all finite ordered words of
length d in the countable alphabet {x_i}. It is a DIRECT SUM of its word
lines: every individual element of W_d has finite support. W_0=F.
Freeness identifies J^n with direct_sum_(d>=n) W_d. Consequently

    W/J^n = direct_sum_(0<=d<n) W_d.                 (2)

No finite-dimensionality of these quotient spaces is asserted.

## 2. The completed algebra and why support matters

Define the ordinary inverse limits

    W_hat = lim_n W/J^n,     A_hat = lim_n A/I^n.

All finite quotients have their discrete algebra topology. From (2), a
compatible sequence is exactly a tuple (w_0,w_1,...) with w_d in W_d:

    W_hat = product_(d>=0) W_d.                      (3)

The inverse map takes partial sums sum_(d<n) w_d modulo J^n. Multiplication
is the ordered convolution

    (vw)_d = sum_(p+q=d) v_p w_q.                    (4)

There are only d+1 summands and each is a product of finite sums of words,
so every homogeneous coefficient remains finite. Associativity follows
by the finite three-index sum p+q+r=d, and the unit is (1,0,...).

This is NOT the unrestricted product of one copy of F for every word.
The series sum_(i>=0) x_i has infinite support in degree one and does not
belong to (3). Its finite partial sums are not even Cauchy modulo J^2:
successive differences are nonzero degree-one words. In contrast,

    sum_(d>=1) x_d^d

does belong to (3), despite requiring infinitely many different generators
over all degrees. Its tails begin in increasing degree. Thus neither
unrestricted degree-one support nor one fixed finite alphabet describes
the actual completion correctly.

Put F^n W_hat=product_(d>=n) W_d, with lower coefficients zero. These are
the kernels of the quotient maps in (2), are closed two-sided ideals,
and satisfy F^p W_hat * F^q W_hat subset F^(p+q) W_hat. This is the complete
separated filtration used here. We do not identify these closed ideals
with algebraic powers of the completed augmentation ideal; for infinitely
many generators that identification would require its own argument.

## 3. Native injectivity, strictness and closed image

Equation (1) supplies injective F-algebra maps at every finite level,

    i_n:W/J^n -> A/I^n,

and literal inclusion into A makes their transition squares commute.
Taking compatible tuples gives an F-algebra homomorphism

    i_hat:W_hat -> A_hat.                             (5)

It is injective: if i_hat(w)=0, each i_n(w mod J^n)=0 and injectivity of
i_n forces every quotient coordinate to vanish. Equivalently, if w is
nonzero and d is its first nonzero homogeneous degree, its image in
A/I^(d+1) is nonzero by (1). This is a native separation certificate at
one finite quotient, not an infinite sum evaluated in a matrix receiver.

Write pi_n:A_hat -> A/I^n. One has the EXACT image description

    image(i_hat) = intersection_n pi_n^(-1)(image(i_n)).    (6)

The forward inclusion is immediate. For the reverse inclusion, let a be
in the right side. For each n its coordinate has a unique preimage w_n
under i_n. Injectivity of i_n and the commuting transition square force
w_(n+1) to restrict to w_n. Thus the w_n form an element of W_hat mapping
to a. This is where levelwise injectivity supplies the compatibility,
rather than an unjustified interchange of image and inverse limit.

Each image(i_n) is a subset of a discrete quotient, hence closed; (6)
proves that the native image is closed in A_hat. Moreover

    i_hat^(-1)(ker pi_n) = F^n W_hat.                 (7)

So (5) is a topological algebra isomorphism onto its image, with the
specified filtrations; its inverse on that image is continuous.

The image is exactly the closure in A_hat of the image of the ACTUAL
subalgebra W subset A. Indeed each element of W_hat is the limit of its
finite partial sums, while (6) gives a closed set containing W.
The canonical map W -> A_hat is injective because

    W intersect (intersection_n I^n)=intersection_n J^n=0.

No assumption that A -> A_hat is injective has appeared. The possibly
nonzero intersection of all I^n in the rest of A is not determined here.

## 4. Native formal inverses and a constructive unit criterion

For v in F^1 W_hat, the powers v^k lie in F^k W_hat. Hence

    G(v)=sum_(k>=0) v^k                              (8)

converges in the filtration of §2: below any degree cutoff only finitely
many powers contribute, each with finite homogeneous support. The finite
geometric identities hold in the noncommutative algebra,

    (1-v) sum_(0<=k<n) v^k = 1-v^n
                         = (sum_(0<=k<n) v^k)(1-v).

Passing to every finite quotient shows G(v) is a TWO-SIDED inverse of
1-v in W_hat and therefore in its native image in A_hat. This does not
assert that 1-v has an inverse in uncompleted A, nor that an infinite
series converges in an analytic or coefficient topology.

An element w in W_hat is a unit if and only if w_0 is nonzero in F.
Necessity follows by augmentation to F; sufficiency writes
w=w_0(1-v) with v=1-w_0^(-1)w in F^1 and uses (8). Constants in F are
central because W is the actual free F-algebra. This statement is not a
license to replace F by all of H or by the restricted field K.

For finite precision p, the native representative

    sum_(0<=k<p) v^k mod J^p

is exact for (1-v)^(-1) modulo I^p after using the truncation of v. The
truncation maps preserve sums, ordered products and these inverse jets.
More generally, the finite grammar of constants in Q subset F, generators
x_i, addition, ordered multiplication, negation and inverse-of-one-minus
an augmentation-zero expression has compatible jets at every precision.
Induction on this grammar proves its semantics in W_hat. Every finite
jet has an actual polynomial representative in W subset A; the full
expression may exist only in the completion.

## 5. Exact executable companion and hostile controls

`apoly.theory302_native.construct` consumes precisely

    {"precision": p, "expression": <finite typed grammar>}

and returns the retained word terms, rational coefficients and native
quotient scope. The implementation uses exact Python `Fraction`, not a
commutative polynomial ring. Its six grammar operations are `const`,
`generator`, `add`, `mul`, `neg`, and `inverse_one_minus`. The last checks
zero augmentation exactly and verifies both product orders in the finite
quotient. A generator with index i denotes the actual x_i=e B^i; a word
`[i_1,...,i_d]` denotes their ordered native product.

Service caps are 1<=p<=9 (degrees through eight), 0<=i<=16, at most96
expression occurrences, depth16, bounded rational inputs and finite term
and multiplication budgets. They are execution limits, not bounds on the
all-degree theorem. A budget rejection does not prove mathematical
nonexistence. Unknown keys and operation tags are rejected, as are floats,
booleans, infinite-sum syntax, commutative casts, undeclared K/H coefficients,
and analytic/solid-completion requests. The output does not assert omitted
higher coefficients vanish or that the finite grammar exhausts W_hat.

Ten exact tests establish:

- ordered words x_0 x_1 and x_1 x_0 remain distinct, first detected modulo J^3;
- both geometric inverse equations and precision compatibility through p=9;
- independent inverse-coefficient reconstruction by prefix recursion, not
  geometric powers, through word degree seven;
- associativity and quotient functoriality of finite products;
- a nested inverse of 1-x_0(1-x_1)^(-1);
- compatible finite jets in which new generators appear in new degrees;
- zero-augmentation, exact coefficient, finite-support and authority guards.

The sample inverse `(1-x_0-x_1*x_0)^(-1)` has88 retained words through degree
eight; that finite count is a companion, not the reason for (5). The main
authority is the native strict-filtration input and inverse-limit proof.
Neither the full theorem nor the source automorphism prerequisites are
claimed to be kernel-checked in Lean by this packet.

Audited command:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex:/home/ogi-agent/github/poly_complex/apoly /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python -m unittest tests.test_theory302_native -v

## 6. Exact boundaries and productive successor

Theory301 constructs a restricted tensor algebra over K in gr_I A. The
present theorem instead completes the ACTUAL free F-word algebra in A.
These statements strengthen different sides of the graded/filtered
comparison and must not be fused into a filtered K-algebra without a
native lift and commutation corrections. In particular [s,B]=B e warns
against silently lifting the commutative field K=F(theta)(s,b).

Ordinary completion, derived completion, continuous coefficient topology,
and solid/condensed realization remain distinct. A theorem requiring a
commutative Noetherian ring or finitely generated module cannot be applied
to this countably generated noncommutative word algebra by vocabulary
alone. The proof above uses none of those comparison theorems. Full
I-adic separation of A, full associated-graded spanning and PBW,
unrestricted middle-H coefficients, and the old integral cubical moving
comparison remain open or unchanged.

The next useful native step is to ask whether the degree-zero restricted
field K admits a filtered lift compatible with this completion. A failed
first commutator may force a nonzero higher-order correction or an exact
obstruction in Theory301's prefix-localized modules. That is a separate
receiver-local calculation, not supplied by the existence of (5). The
current positive result gives it a concrete completed subalgebra against
which proposed coefficient extensions can be tested.
