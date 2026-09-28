# Theory308 integral/carry lane — independent metric-lane review

Review baseline `bb98b7ce939f06e44336e30786961497075bd31a`. The reviewer did
not author or edit the integral producer, integral proof, integral tests,
pure-carry API, or Lean source. The integral author confirmed the four
integral files were final before this review was closed. No corpus intake,
atlas/grammar mutation, global publication edit, or commit occurred.
`automatic_promotions=0`; main-agent adjudication remains authoritative.

Verdict: **no mathematical or executable blocker found within the stated
receiver scope**. The exact sharp-class count, 4096 native additive
splittings, and obstruction to an everywhere-sharp native additive
splitting all survive independent reconstruction. No fix is requested.

## 1. Exact reviewed versions

| File | SHA256 |
| --- | --- |
| `theory308-integral.md` | `72126fb37021a043df23bf3a50026ac74ca4b06561d885f7a652bdf15e8ed3bd` |
| `theory308-integral.json` | `75d3c34b58e821e6a3c8d035b1f75cbfe539122b344ba46472f3a4adade0f251` |
| `apoly/theory308_integral.py` | `3c84cb8f0c1e2320bc2faf716cd68999fc15638a02cdcb5b5a2d8e6d73f6edf9` |
| `apoly/test_theory308_integral.py` | `f442fc3f07507756ef4c3f58fa03f62f81547c7fc52717f0f043176dfa86635a` |
| `theory308-carry.md` | `36c55e6e710f6e27475ce1cb4a0c44d375683122e1712a5d2783542101264c41` |
| `apoly/theory308_carry.py` | `bd1044565d948a4cea646cf0f1114c3df9bedb5d8160d42e5f9a8fe11582151f` |
| `apoly/test_theory308_carry.py` | `54653d0cfa64c3f299c89a3ca5019d6769e5d0b9eace65f1d7cde9a05d1b59e7` |
| `env-lean/EnvLean/Theory308Core.lean` | `d384646c2fddda1611c2b7dd5ffc42eb040a8cf4a597eec9687826ac13b583ce` |

Necessary inherited proof inputs inspected:
`theory307-integral.md`, SHA256
`027af025815b21b1242ea69600cc191a8f5ca91ea4c1af1733314448a8917248`,
and `theory307-integral.json`, SHA256
`4ebc1e1d2e86a9f583b12d627feb2546964e668437b3c48d787bdbb501527888`.
The existing exact frame loader, actual native isometries, integral
coordinates, and binary serializers were inspected as dependencies.
The integral test suite also checks every source pin in its receipt.

## 2. Integral reconstruction and the full radical boundary

The presentation F=Lambda/2Lambda is valid. For integer w in Lambda,
Rw is integral and QRw=16Ew, so Rw/2 is in the actual dual lattice.
If Rw/2 is integral, E^t R=I first implies w=2a with a integral, then
Ra integral implies a in Lambda. Conversely 2Lambda is in the kernel.
This proves the claimed finite rank 48 subgroup and its precise kernel,
rather than identifying it from a binary dimension count alone.

The tail exact sequence has code dimension 44 and kernel dimension 4.
The full radical is dimension 111, its tail map has rank 48, and its
zero-tail kernel is dimension 63. Those are different spaces; the
receipt correctly retains the four carry directions inside the full
63-dimensional kernel and a 59-dimensional vector-space complement.
No native stability or orthogonal splitting is assigned to that complement.

The literal-section carry formula follows from the integer identity
p+q-(p xor q)=2(p AND q). In the actual coset receiver its defect is
R(p AND q)+N, whose four-bit address is H(p AND q). The four displayed
carry witnesses span all four directions. Thus the whole binary section
generates F although the zero-carry section itself is not additive.
The independent integral-lattice test builds Lambda from the code rows
and 2I, verifies determinant 16, and reconstructs the same full-coordinate
subgroup. The native action uses actual signed frame permutations;
discarding signs would discard the integer correction in its formula.

The pairing argument places every class of F in the full radical,
not merely the isotropic quadratic locus. The 12 quotient coordinates
are checked to vanish, but the written all-w pairing argument, rather
than a check of 44 basis examples, supplies the general conclusion.

## 3. Sharp attainment: proof and a third exact counting calculation

The inherited positive-definite projector identity applies to every full
lattice correction, not just corrections lying in the frame. Equality
in the tail bound forces both zero orthogonal residual and tail entries
exactly plus or minus one-half on the parity support. Hence every equality
representative has the form Rw/2 for a signed binary word w. Necessarily
p=w mod 2 lies in C and w=p-2t with t supported on support(p).

This gives exactly the advertised criterion: the class lies in F and its
carry k lies in image(H restricted to support(p)). Every such k is attained
by some sign choice; different k give different full cosets. Therefore
the fiber count is exactly 2^rank(H_support), not the number of sign
patterns. At zero tail only the zero class attains zero. Other radical
classes at that tail, or at any code tail, need not lie in F. Equality
has already been exhausted, and even integral radical norms give the
stated strict plus-two lower bound. No exact minimum for those other
classes has been inferred.

The producer's 67-subspace poset inversion is sound: for every U, count
codewords supported on coordinates with syndromes in U, then subtract
the already-computed counts for proper subspaces. Their support spans
partition those codewords. Multiplying the exact-span count by 2^dim U
counts sharp full cosets once each. The supplied independent test carries
the full support span through a 48-coordinate automaton and reproduces
the complete rank/weight table without using poset inversion.

I additionally reconstructed a third, coarser count directly from the
actual H. Its 48 columns comprise 12 distinct nonzero syndromes, each
with multiplicity four. For each group there are:

- 1 empty selection: no syndrome or span change;
- 7 nonempty even selections: no syndrome change, but add its syndrome
  to the support span;
- 8 odd selections: XOR that syndrome and add it to the support span.

A 12-step exact integer dynamic program on (total syndrome, support span)
then gives the following counts after restricting total syndrome to zero:

| Support-syndrome rank | Number of codewords |
| --- | ---: |
| 0 | 1 |
| 1 | 84 |
| 2 | 16,914 |
| 3 | 25,139,055 |
| 4 | 17,592,160,888,362 |

The counts sum to 2^44. Weighting row r by 2^r gives exactly
281,474,775,394,057 sharp classes. Subtracting from 2^48 gives exactly
201,316,599 nonattaining classes in F. The same sharp count is complete
among full radical classes because equality forces membership in F;
the complement count is only inside F, not inside the entire radical.
The packet maintains that distinction.

The weight-two specialization correctly yields 72 supports, two sharp
classes per support, and 144 minimum-eight classes there. It explicitly
does not classify possible minimum-eight classes at tail weight zero or
one, all short radical cosets, ambient saturation, or NS generation.

## 4. Native splitting and the rank-173/174 contradiction

In the additive full-rank basis B=[W,J_lift], a splitting is a graph
(c,Xc). Native matrices have block form [[U,0],[D,V]], so invariance is
exactly D+VX=XU. This is the correct characteristic-two equation and
requires no averaging. The 528 equations in 176 variables have rank 164
and are consistent. Therefore their affine solution space has dimension
12, yielding exactly 4096 native equivariant additive sections. The
frozen X and its three integral correction matrices are checked against
the actual native isometries, not just an abstract S4 action.

A necessary sharpness constraint on basis tail c_j is
X[:,j] in image(H_support(c_j)). It is appropriate to impose this on
the fixed 44 code-basis tails: W_j is exactly the literal lift Rc_j,
so the j-th additive graph column has precisely that carry. On a general
codeword, additive-basis coordinates and literal zero-carry coordinates
are not identical; the proof does not confuse them or claim these basis
constraints alone are sufficient for sharpness everywhere. Necessary
basis conditions already being inconsistent is enough for the result.

I independently rebuilt each native N from the actual S and B by solving
BN=SB, then directly assembled all 528 graph-invariance equations.
I recomputed each support annihilator from the actual H and code-basis
word, without consuming the receipt's annihilator labels as input.
The resulting 76 sharpness rows agree exactly with those labels. The
combined matrix has shape 604 by 176, coefficient rank 173, and augmented
rank 174.

The frozen hexadecimal vector was decoded as 604 bits and checked directly:

    yM=0,  yb=1,  wt(y)=18.

Its supported equation indices are exactly

    18,144,147,238,243,346,350,426,514,515,520,526,
    540,546,554,561,590,593.

Thus 12 native equations and six actual necessary sharpness equations sum
to 0=1. This is a complete finite inconsistency certificate, not an
inference from rank flags, absence of a search result, or agreement among
agents. It excludes every S4-equivariant F2-linear everywhere-sharp
section. It does not exclude nonlinear native sections or nonequivariant
sharp linear sections; those correctly remain undecided.

## 5. Pure-carry API and Lean boundaries

`certificate` is the validated entry point for the pure-carry service.
It checks exact record keys, the named abstract receiver and F2
coefficient, literal integer bits (rejecting booleans), rectangular
dimensions, full row rank, and tail membership. Its executable bounds
are 1–8 rows and 1–64 columns; the mathematical carry theorem has no
such finite implementation limit. Low-level arithmetic helpers are not
independent validated services and should continue to be reached through
this boundary for external input.

On C=ker H, B(c,d)=H(c coordinatewise-times d) is symmetric bilinear and
B(c,c)=Hc=0. These facts prove the cocycle identity, commutativity, and
exponent-two property. The finite group has 2^n elements, hence elementary
abelian dimension n, even though the literal zero-carry section may fail
to be additive. The API's support-span flag is only binary membership;
it correctly declines to infer a lattice minimum without the actual
rational frame binding.

Beyond the five supplied tests, I exhaustively checked every full-row-rank
binary H of sizes 1<=n<=3 and 1<=r<=min(n,2): 59 matrices in total.
All certificate sums, identities, involutions and commutativity checks
passed, as did 25,672 associativity triples. This includes zero-dimensional
code cases, not only the displayed H=(1,1,1) example.

The five Lean theorems compile. They establish conditional generic
bilinear-carry associativity, symmetry-based commutativity, identity,
alternating exponent-two behavior, and the elementary nonzero-boundary
obstruction to an upper filler. They do not instantiate H, compute the
octic lattice, verify S4 native matrices, prove the sharp count, or prove
the CW realization. Those distinctions are stated honestly in the packet.
The printed axiom dependencies are [propext, Quot.sound] for the four
carry theorems and [propext] for the boundary obstruction, with no
`sorryAx` or extra problem-specific axiom.

## 6. Validation receipt and remaining obligations

Direct-host Sage run: all nine integral tests passed in 7.963 seconds.

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly /home/ogi-agent/.local/bin/sage -c "import unittest; import test_theory308_integral; r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(test_theory308_integral)); assert r.wasSuccessful()"
```

Pure-carry run: all five tests passed in 0.005 seconds.

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly:/home/ogi-agent/github/poly_complex /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python -m unittest -v apoly.test_theory308_carry
```

Lean compilation completed with exit code zero:

```sh
/home/ogi-agent/github/poly_complex/lean-env.sh lake env lean EnvLean/Theory308Core.lean
```

Additional independent checks passed: grouped 12-step sharp total,
direct native-matrix/support-annihilator reconstruction, explicit
contradiction evaluation, and the 59-family abstract carry audit.
No defect or patch request remains from this review.

Retain the unpaid obligations: nonattaining class minima, the remaining
59-dimensional zero-tail quotient, native behavior of chosen complements,
nonlinear or nonequivariant section questions, ambient saturation and
algebraic effectivity. The sharp enumeration is substantial progress on
its declared receiver, not a certificate resolving those different tasks.
