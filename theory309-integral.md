# Theory309 — native nonlinear sharp selection exists

Advisory packet for receiver-local main-agent adjudication. Baseline
`fd7af636cec781b0cde058b4a7b7681dde48c351`; the JSON pins the actual
Theory304–308 lattice, frame, full-radical, and native-action dependencies.
This lane read no corpus, altered no atlas or grammar, and made no commit.
`automatic_promotions = 0`.

There **exists an S4-equivariant set-theoretic section** from the actual
44-dimensional tail code to the actual 48-dimensional frame subgroup which
chooses a class of exact minimum `4 wt(p)` at every tail. No such section is
additive, by the preserved Theory308 obstruction. The new section is an
executable finite-orbit rule, not a table of all `2^44` tails. It preserves
the signed affine carry action and produces full175/full123 coordinates.

## 1. Receiver and the exact fixed-fiber criterion

Retain the Theory308 positive rank175 integral Gram `Q`, exact frame `R`,
parity check `H : F2^48 -> F2^4`, code `C=ker H`, and full finite subgroup

    F = Lambda / 2 Lambda,  Lambda={w in Z^48 : H(w mod2)=0}.

The address `(p,k)` represents `Rp/2 + RAk + N`, with literal binary lifts.
For each native isometry `S_g`, let `P_g` be its actual signed permutation
on the frame. We reconstruct, rather than infer from an abstract group,

    S_g R = R P_g,  S_g^t Q S_g = Q,
    H (P_g mod2) = V_g H.

Let `Delta_g` have, in column j, `H_column(dest_g(j))` when the sign of
`P_g e_j` is negative, and zero otherwise. The exact native action is

    g(p,k)=((P_g mod2)p, V_g k + Delta_g p).                (1)

Indeed `Delta_g p = H((P_g p - (P_g mod2)p)/2 mod2)`; the minus signs in
the integral quotient become plus signs over F2, not zero. All24 native
elements are frozen by generator words, their signed permutations,
syndrome maps, and sign-carry matrices. The tests reconstruct their full
175-dimensional integral isometries and full123 actions from the three
pinned native generators. Multiplication is verified, not guessed from
the name S4.

For a tail p write

    W(p)=span_F2{H_column(j): p_j=1}.

Theory308's equality characterization says that the sharp classes above p
are exactly `k in W(p)`. The sharp set is native-stable: either use the
isometry and norm characterization, or note that `V_g W(p)=W(gp)` and
`Delta_g p in W(gp)`.

**Fixed-fiber criterion.** For an equivariant surjection of finite G-sets,
an equivariant section exists exactly when, above every orbit representative
p, the stabilizer `G_p` fixes a point of the fiber. Necessity follows by
applying equivariance to every `h in G_p`. For sufficiency choose a fixed
point `x_p` and set `s(gp)=g x_p`. If `gp=g'p`, then `g'^{-1}g in G_p`, so
the definition is independent of the choice of g. Apply this to the sharp
subsets of the actual fibers of `F -> C`.

Here the criterion is precisely solvability, for each p, of

    k in W(p),  (V_h-I)k = Delta_h p  for every h in G_p. (2)

This is an affine fixed-point question in characteristic2. It cannot be
replaced by the existence of a fixed point of the linear maps `V_h` alone,
and no division by24 or averaging is used.

## 2. Exhaustive reduction to546 finite linear certificates

Enumerate every subgroup K of the24-element native group and every
subspace W of F2^4. There are30 and67 respectively. Completeness is checked
by a closure argument: each list contains the zero/trivial object and is
closed under adjoining each possible group element or syndrome vector.
Induction on a generating list then proves that none is omitted.

Only K-stable W can equal `W(p)` for a K-invariant tail. The packet retains
all1,464 rejected pairs, each with a subgroup element and a vector of W
whose image lies outside W. These are mathematical guards, not unrecorded
search pruning. The other546 pairs are processed as follows.

Set `J(W)={j : H_column(j) in W}` and define the entire linear space

    L(K,W)={p in C : p is K-invariant, support(p) subset J(W)}.

The producer forms its basis from K-orbits in J(W) and imposes `Hp=0`.
Let L be the48-by-d basis matrix and B the4-by-r basis matrix of W. For a
fixed generating set `h_1,...,h_t` of K, form

    A = stack_i (V_hi-I) B,    D = stack_i Delta_hi L.    (3)

The receipt contains a concrete r-by-d binary solution Y for

    A Y = D.                                            (4)

Consequently, for every `p=L a`, the carry `k=B Y a` lies in W and solves
the fixed-point equations for the subgroup generators. The affine action
law implies fixedness under every element of K. The independent verifier
checks it directly under all subgroup elements as well.

All546 pairs pass, with literal solutions Y. This is not a bounded tail
search and not an inference from lack of a counterexample. For an arbitrary
p in C, take the actual `K=G_p` and actual `W=W(p)`. This is one of the546
stable pairs; p lies in `L(K,W)`. Equation(4) provides a carry in `W(p)`
fixed by `G_p`. The fixed-fiber criterion therefore proves the global
existence assertion for all `2^44` code tails.

Allowing W larger than a particular support span does not invalidate this
argument: the concluding application uses **exactly** the support span.
The stronger universal statements on the spaces `L(K,W)` are convenient
finite certificates; they are not substituted for the sharpness condition.

The Sage-free independent verifier does not reuse the producer's orbit
construction. It writes48-variable equations for `Hp=0`, each coordinate
outside J(W), and each equality `p_j=p_hj`. Exact binary elimination checks
that the frozen L columns exhaust this nullspace. It checks the frozen
syndrome basis spans W, then tests the literal carries given by Y using(1)
for every subgroup element and every L column. Thus no rank flag or
producer solver result is accepted on trust.

## 3. An explicit native sharp section

The canonical rule is finite and deterministic:

1. Interpret a tail as the integer `sum_j p_j 2^j`. Choose the least integer
   q in its native24-element orbit.
2. Among the at most16 carry words in `W(q)`, choose the least integer k0
   fixed by the full stabilizer of q. The theorem guarantees one exists.
3. Choose any native g with `gq=p` and return the literal carry
   `k=V_g k0 + Delta_g q`.

The stabilizer criterion proves independence of the transport g. Since q
and k0 depend only on the orbit, the resulting **full coset class** is
S4-equivariant. The implementation uses the least indexed transport merely
to make its execution trace deterministic.

To construct an actual sharp representative, solve
`H_support(p) t=k`, extend t by zero, and put

    w=p-2t,  v=Rw,  x=v/2.

Then w is signed binary with the required support, v is integral, and

    x^t Q x = 4 wt(p).

The address of v modulo2 is solved in the full175-by123 native embedding;
all12 quotient coordinates vanish. The API returns both the175-coordinate
integer v and the full123-bit address. Its choice of signs or vector
representative is **not** asserted equivariant: applying a native isometry
may change the chosen representative by an integral lattice vector. The
packet freezes18 such exact175-coordinate integral corrections on six
sample classes and the three generators.

The executable service is `apoly/theory309_selection.py`, callable without
Sage as `select_native_sharp(tail)`. It checks source digests, literal types,
code membership, native integrality, and full-radical membership. For
example the tail `[1,1]+[0]*46` gives carry `(0,0,0,0)` and exact minimum8.
The all-one tail is fixed by S4 and selects carry `(0,0,1,0)`, exact
minimum192, with native full123 address
`0x7ffffffffffc00000000009236cf000`.

## 4. The nonlinear/additive distinction is visible in actual carries

Let c0 and c1 be the first two pinned code-basis words. Their supports are
`{0,38,39,47}` and `{1,38,39,47}`. The rule chooses carries

    s(c0): (0,0,1,1),  s(c1): (0,1,0,1).

Using the actual Theory308 carry law, their sum at tail `{0,1}` has carry
`(1,1,1,0)`. But `s(c0+c1)` at that same tail has carry `(0,0,0,0)`.
These are different actual full classes. Thus this canonical section is
explicitly nonadditive. More strongly, Theory308's independent604-equation
contradiction rules out *every* native-equivariant additive all-sharp
section. Nothing here resolves unrestricted nonequivariant additive sharp
selection, and nothing reinterprets Theory308's obstruction retrospectively.

## 5. Verification, scope, and residuals

Six Sage-free tests pass on the system Python and the audited Python. They
include all546 certificates, all1,464 exclusions, group/subspace
completeness, input hostiles, full-address comparison, and all1,097 code
tails of weight0,2,3 (72 at weight2 and1,024 at weight3). For every latter
tail they check all possible canonical transports and equivariance under
all three generators. Three additional direct-Sage tests pass: actual
isometries/full123 actions for all24 elements, exact native representative
norms and integral corrections, and fresh dense-codeword transport tests.

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/test_theory309_selection.py -v
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly /home/ogi-agent/.local/bin/sage -c "import unittest; import test_theory309_integral as t; r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(t)); assert r.wasSuccessful()"
```

Authority is receiver-local mathematical proof with independently
reconstructed finite certificates, not Lean formal proof or atlas
promotion. Fresh-agent review remains a separate main-campaign gate.

No minimum of a previously nonattaining class is determined here. The
201,316,599 nonattaining frame classes retain their strict-gap bounds and
no minimum oracle is inferred. The full63 zero-tail directions, including
the59 beyond the carry subgroup, are unchanged and remain open metric
directions. Their bounded shortest-fiber investigation was intentionally
deferred in this lane to complete and independently verify the global
nonlinear section theorem. Ambient saturation, NS generation, new algebraic
cycles, native-stable integral orthogonal splitting, and full radical
minimum classification are all non-claims. The halo, corpus, policy, and
global-publication obligations are the main campaign's separate lanes.

The strongest successor is to analyze the59-dimensional zero-tail quotient
with exact norm information, using this native sharp section to separate
sharp-tail choice from non-sharp residual geometry. A useful secondary
question is whether this finite-orbit rule admits a concise native
combinatorial formula; the present proof and executable service do not
depend on discovering one.
