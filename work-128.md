# Work 128 — proof-producing alternative binary-basis bake-off

Work 128 compares five deliberately different binary-operation bases against
the strict-real Work-127 compiler.  It does not select a universal winner.
Instead it freezes a Pareto family whose members expose different useful
structure: a small exact full-panel compiler, an affine fragment, a universal
group-word/heap fragment, typed logarithmic coordinates, and a sharp
projective-domain control.

The immutable campaign root is the full Work-123 commit
`94f3f619047176746d0155f31ec6dce429e13dbd`; the direct predecessor is the
Work-127 commit `8c0d473ae51bbc03a74db2a7f41cb755be714535`.
Historical Audit 4, Work 85/97, and Audit 8 bytes and statuses remain
unchanged.

## 1. Literal scope and grading

Every target operation is genuinely binary and both arguments are
semantically essential.  Constants are declared and charged; no unary
operation is disguised by an ignored child.  The five model/equality scopes
are separate:

| basis | literal model and equality scope |
|---|---|
| `direct5` | ordinary reals; strong maximal-domain equality for the complete Work-127 seven-operation panel |
| `difference` | ordinary reals; exact integer-affine equality for `id/neg/add` |
| `division` | abstract groups and nonzero real units; reduced free-group-word equality, with abelian exponents only as a separate shadow |
| `log-coordinate` | separate additive-real and positive-log sorts; affine or decoded positive rational-function equality |
| `mobius` | guarded affine-real fractional-linear maps; projective matrix equality and sequential operational domains retained separately |

The compiler and coordinate arrows have literal rank `representation:1`.
The bounded normal forms concern rewrite-level terms (`rewrite:0`).  A
topological conjugacy is recorded as topological evidence, not assigned a
geometric cell rank: `geometric_rank`, active-face count, phantom count,
rank-skip cost, and carrier-geometric cost are all literally absent.

## 2. Five-binary-operation full compiler

The direct basis has the sole constant `1` and five operations

```text
D(a,b)  = a-b
M(a,b)  = a*b
V(a,b)  = a/b             (b != 0)
XE(a,b) = a+exp(b)
XL(a,b) = a+log(b)        (b > 0).
```

Writing `Z=D(1,1)`, the exact compiler is

```text
id(x)    = x
exp(x)   = XE(Z,x)
log(x)   = XL(Z,x)
neg(x)   = D(Z,x)
add(x,y) = D(x,D(Z,y))
mul(x,y) = M(x,y)
inv(x)   = V(1,x).
```

Lean proves one recursive theorem giving both maximal-domain equivalence and
evaluator commutation for every Work-127 source term.  In particular, the
`V` and `XL` guards are not erased by symbolic simplification.  This basis
uses five binary formula kinds, but its selected trees have only
`0,2,2,2,3,1,1` gates for `id/exp/log/neg/add/mul/inv`, respectively.  It is
the small-tree control against EML's one-kind but much larger trees, not an
optimality theorem and not a promising carrier geometry by itself.

## 3. Difference, division, heap, and logarithmic coordinates

The one-operation difference basis `D(a,b)=a-b`, with charged constant `1`,
has exact integer-affine normal forms.  The selected formulas for
`id/neg/add` require `0/2/3` gates.  Their homogeneous rows are

```text
id   ( 1, 0, 0)
neg  (-1, 0, 0)
add  ( 1, 1, 0).
```

These rows give exact affine graph/evaluator squares with diagram costs
`(copy,add,scalar,unit)` equal to `(0,0,0,0)`, `(0,0,1,0)`, and
`(0,1,0,0)`.  The cited interacting-Hopf and affine-diagram literature is
context only; no completeness theorem is imported and no arithmetic carrier
cell is constructed.

For group right division

```text
Q(a,b)=a*b^-1,
```

with charged basepoint `1`, the unit fragment has

```text
id(x)    = x
mul(x,y) = Q(x,Q(1,y))
inv(x)   = Q(1,x).
```

Normalization is by complete reduced free-group words, not by commutative
exponent vectors.  The derived ternary heap

```text
H(x,y,z)=Q(Q(x,y),Q(1,z))=x*y^-1*z
```

satisfies both Mal'cev identities and para-associativity.  `H` remains a
derived ternary macro; it is not misreported as a binary primitive, and the
chosen basepoint remains charged.

The typed log-coordinate basis distinguishes additive coordinates from
positive multiplicative coordinates even though both neutral coordinates
evaluate numerically to zero.  It has two formula kinds but three typed
binary symbols: additive difference, multiplicative-coordinate difference,
and

```text
J(a,b)=log(exp(a)+exp(b)).
```

It exactly represents the ordinary additive `id/neg/add` lane and, after the
declared positive coordinate change, positive `add/mul/inv`.  `exp` and
`log` wires have zero target gates but charge one representation bridge.
Positive addition and multiplication each charge three bridges (two input
encodings and one output decoding); positive reciprocal charges two.
The lane never includes zero as a positive multiplicative element and is not
called a semiring with additive zero.

## 4. The discovered representation bridge

The strongest positive result is an exact triangle joining division,
difference, and the Work-124 XOR operation.

On positive reals, logarithm is a genuine homeomorphism and

```text
log(x/y)=log(x)-log(y).
```

On all nonzero reals, define

```text
chi(x) = (negativeBit(x), log(abs(x)))
chi^-1(bit,r) = (-1)^bit * exp(r).
```

Lean proves that these maps are inverse homeomorphisms for the ordinary
subspace/product topologies and that division becomes

```text
(bit_x XOR bit_y, magnitude_x - magnitude_y).
```

Thus the sign coordinate is literally the two-element XOR law used by the
Work-124 tower, while the magnitude coordinate is the affine difference
law.  This is a typed algebraic/topological representation morphism and a
real source of cross-lineage structure.  It is not a boundary map, a
cellular realization, a `Phi` theorem, or a Work-97 reconnection.

The same positive-log homeomorphism transports positive addition to `J`:

```text
exp(J(a,b))=exp(a)+exp(b).
```

This supplies a second honest coordinate square without pretending that
`log` linearizes ordinary addition.

## 5. Bounded proof-producing search

Every full binary tree in each literal grammar is enumerated through the
listed gate bound.  The Catalan/alphabet recount is independent of the term
enumerator.  The Möbius lane instead enumerates all words in `N/R/T` through
length six.

| lane | exact counts by size | total |
|---|---|---:|
| direct5, 3 leaves/5 operations, gates `<=3` | `3,45,1350,50625` | 52,023 |
| difference, 3 leaves/1 operation, gates `<=5` | `3,9,54,405,3402,30618` | 34,491 |
| division, 3 leaves/1 operation, gates `<=5` | `3,9,54,405,3402,30618` | 34,491 |
| heap, 4 leaves/1 operation, gates `<=4` | `4,16,128,1280,14336` | 15,764 |
| positive log coordinates, 3 leaves/2 operations, gates `<=4` | `3,18,216,3240,54432` | 57,909 |
| Möbius words, length `<=6` | `1,3,9,27,81,243,729` | 1,093 |

The exact first-hit sizes reproduce the compiler costs: direct5
`0/2/2/2/3/1/1`; difference `0/2/3`; group division `0/2/1`; heap `3`;
positive log coordinates `1/2/1`; and Möbius `0/1/1/1` for
`id/neg/inv/translate-one`.  Exhaustiveness concerns raw syntax only at
these bounds.  Analytic misses remain open unless the selected normalizer
can prove them; no bounded census is a completeness theorem.

## 6. Möbius strong-domain control

The Möbius candidate reifies `N`, reciprocal `R`, translation `T`, identity,
and binary matrix composition.  It is valuable as a domain-honesty control:

```text
matrix(R after R) = matrix(identity),
Dom(R after R) = {x | x != 0},
Dom(identity) = all reals.
```

Lean proves the matrix and evaluator statements while retaining the
intermediate denominator guard.  Passing to the projective line would make
reciprocal total and preserve `R^2=id`, but it changes both carrier and
equality.  That versioned successor remains open and is not promoted here.

## 7. Primary-source and release commitments

The literature commitments are static provenance, not runtime dependencies:

```text
arXiv:1403.7048v4 PDF/source
  2f1e98a42eb6afc5fce0c9a56cab0876945e27afe80dc8e5d235a2c10b38defd
  bc04aff021afaea894645d03b6bff139ba79e1bb760d495e1603055deb25e6f4
arXiv:2105.10946v2 PDF/source
  1c80ecbb3c01f5bea541e5b6b999e69aa18ef8287cf1ac671afa9ac9fe27d8cf
  83ac08ea2a761fc6f13c18278901a342464cc36f6bcab10ed2d96c9b0bc78186
arXiv:2203.07268v1 PDF/source
  4714a1cc1c5c2b2dc0399a4c89bcb7fd316378dc8927e55fc49b89abe610b063
  4acb4b9903675d08dbe07a853ba5fa12f4a6c3ee8fa160ba5f1e7624a892e047
```

The frozen production/formal commitments are

```text
apoly/alternative_binary_bases.py
  397ce2e404604ee97c19033732959c025eb2707acd522e8335f1d7521439032a
env-lean/EnvLean/AlternativeBinaryBases.lean
  723a22d97f036a73219303f996fddcec4854469c04974ab7982924230b6186bf
experiments/exp143_alternative_binary_bases.py
  1720cb7c2383dfe43959928cfbd5fc29f282d5085c9dc1df1c05689eaa555aa8
```

The exact search digest is
`2c47c5c9c90f1ec0dd788b5cf82de5ea2ce9cd0f326590a425d221c363beecc8`.
The eleven report children are

```text
ac8d8f90f7e02c9bce64c741d0a710271ac04e0e5452f0bf6f674409d85a3d79
c6abb99588f702f9fe44dfd0870a0df29dd78022100149ab9ab65f74b183250f
1f8ed8ea7285451bcebaa8bf946e410a2d9172c2dd8588412af1332619e71c44
dc05558d99ff08863bb616d23b6432186720b26647ba928a53b3f2a9d643189e
2c47c5c9c90f1ec0dd788b5cf82de5ea2ce9cd0f326590a425d221c363beecc8
056466bd823bee7cf836f51b13d413f0df4a8ce5ff14bc82326c5a488f747fdc
ed6cdc390587feb75bf475b25652b31813e175fc9e8e2ecada97fcc54ff1b7fe
ff7792dcffeec14aeba2391a95e0bb39f6b465d1812d2ea0f7146a42da8f802d
938e4c3f53932507847b071bc5e5ba6e63b456eb72560bb7b0e1a3ccfc56d00d
5cdb8f979119eca783442bec83c1d772894e87ad50b81a0b001bf7f2327e3873
04e80d0a1f72a4c98f9676c60ae687e25bb6200ca55861d38730e4eacd0f1d9a
```

The aggregate report digest is
`86a6b3db1e2ba95dbe3dcb6f84ff62ce74209d15ca48d65824e6a387f2cf8aa6`.
The Lean surface rebuilds with warnings as errors and has 22 ordered axiom
queries.  The analytic/compiler/affine/Möbius queries use exactly
`{propext, Classical.choice, Quot.sound}`, the two group/heap queries use
exactly `{propext}`, and the six rank/absence queries use no axioms.  No
proof escape occurs.

Experiment 143 ordinary and genuinely fresh executions each report
`89 PASS, 0 FAIL (32 adversarial checks)`.  Independent
semantic/formal/release review passes after repairing the representation
rank, removing a fictitious geometric rank, charging every positive-log
coordinate bridge, adding an ablation control, and pinning the direct
Work-124 Python and Lean dependencies.

## 8. Decision boundary and retained openings

The bake-off has no scalar winner:

- direct5 wins selected full-panel tree size but spends five operation kinds;
- difference exposes the cleanest linear/affine diagrams;
- division supplies the strongest universal noncommutative normal form and
  the heap/group-per-dimension seed;
- log coordinates supply the richest honest morphisms and recover positive
  addition through `J`; and
- Möbius composition supplies a useful projective successor and the sharpest
  warning about erasing intermediate domains.

Work 129 should therefore follow the division/difference/sign-XOR network,
not freeze EML or direct5 as the ontology.  In particular it should test
whether the adjacent chain/simplicial and private-repair constructions meet
this network through exact algebraic maps.  Carrier realization, active
faces, `Phi`, and the Work-97 detector remain independent gates.

Work 128 claims no global alternative-basis completeness or minimality,
extension of unit division through zero, positive-log semiring with zero,
abelianization of noncommutative words, interacting-Hopf completeness,
projective equality of strong partial maps, chain or rank-skip repair,
carrier cell, geometric locality, `Phi` preservation, `M_total^(2)` move, or
historical audit-status change.
