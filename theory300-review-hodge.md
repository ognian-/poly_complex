# Theory300 independent Hodge review

Advisory adversarial review, frozen 2026-09-28 after the blind and corpus
packets. Baseline `92b9639a989c7bb8b37701ece169ad56fb0c5ca2`;
`automatic_promotions=0`. The main agent alone adjudicates publication.

## Verdict and scope

**Accept the receiver-local mathematical theorem, subject to its explicitly
pinned inherited proved inputs. No blocking gap was found.** Every rational
degree-four Hodge class on the specific smooth signed Fermat octic fourfold
`X_(0,0)` over C is algebraic: primitive rank5881, full rank5882. This review
does not establish historical priority. The case is classical; the contribution
reviewed is the native symmetry/exceptional-centre/CI producer assembly.

The mathematical proof is stronger than a census: it supplies an actual
geometric existence argument for every rational class. It is weaker than an
algorithm returning equations for a divisor basis of every exceptional centre.
That distinction is stated in the submitted proof and is not a defect.

Read completely: submitted proof, companion, tests; necessary inherited
Theory293 character/actual-CI arguments and review; Theory297 sections2–4
and the corresponding resolution review; Theory299's four elliptic producers
and inherited support comparison. The old geometry was inspected because it
is a necessary premise of this new proof, not replayed as a trust ritual.
No mirror, atlas, grammar, search entry point, or producer file was changed.

## Independent reconstruction and hostile controls

The census and route checks below were reconstructed with `itertools` sets,
integer residues and inverse-permutation indexing, without importing the
submitted classification or routing functions. Only the frozen JSON route
list was read as an object to verify. The submitted module was imported
afterward solely for receipt/code consistency. Computations are exact finite
corroboration; they do not prove the inherited topology or divisor theorem.

| Quantity | Independently reconstructed value |
| --- | ---: |
| Primitive Betti characters | 14707 |
| Complex primitive H22 | 9331 |
| Rational primitive Hodge rank | 5881 |
| Rational Hodge characters with an opposite pair | 5701 |
| Pair-free rational Hodge characters / rational orbits | 180 / 45 |
| Opposite-pair union projector rank | 13243 |
| Union plus exceptional-CI projector rank | 13423 |
| Remaining projector rank / complex H22 / rational Hodge rank | 1284 / 150 / 0 |

1. **Rationality, not just complex middle type.** For each tuple in
   `{1,...,7}^6` of sum zero mod8, test residual sum24 for every unit1,3,5,7.
   The conditions reduce independently to
   `n1-n7=n6-n2=n5-n3`. With no opposite pair, `n4<=1` and disjoint opposite
   multiplicities force exactly the two multisets `(1,1,5,5,6,6)` and
   `(2,2,3,3,7,7)`, each with90 permutations. This gives the submitted
   completeness argument independently of its census. The hostile
   `(1,1,4,6,6,6)` has unit k-values3,2,4,3: its complex H22 line is not a
   rational Hodge block.
2. **Signed automorphism and variance.** For all720 permutations independently
   check `epsilon_j*(-1)^(lambda_sigma(j)-lambda_j)=epsilon_sigma(j)`, where
   lambda denotes exponent0 or1 of eta and eta^8=-1. Thus `D^-1 P_sigma D`
   really preserves the signed equation. Directly transporting a monomial
   gives `beta_k=alpha_sigma^-1(k)`, not `alpha_sigma(k)`. The non-involutive
   hostile `sigma=(1,2,0,3,4,5)`, `alpha=(1,2,3,4,5,1)` gives correct
   `(3,1,2,4,5,1)`, versus incorrect `(2,3,1,4,5,1)`. A bare swap between
   positive and negative signed coordinates is not an automorphism. Actual
   cycle pullback automatically carries the determinant scalar; no guessed
   residue-column normalization is used.
3. **Opposite-pair producer for every class.** The inherited resolved
   degree64 map has no original product cohomology in the first-pair-zero
   sector. Its pullback therefore lies in exceptional blowup summands
   `H2(centre)(-1)` and `H0(centre)(-2)`. A rational(2,2) vector has rational
   (1,1) divisor components, realized by Lefschetz(1,1), and component-cycle
   terms. Pushforward divided by64 gives an actual rational cycle. The
   signed permutation first transports any target orbit class into this
   sector; the inverse automorphism transports its cycle back. This closes
   the existence argument without assuming Hodge for arbitrary products
   of curves.
4. **All15 overlaps, not a dimension sum.** Pointwise on all14707 character
   lines the commuting-projector identity
   `1-product(1-Q_k)=sum_k Q_k product_(l<k)(1-Q_l)` holds. In lexicographic
   pair order the disjoint piece ranks are
   `2107,1806,1548,1326,1136,894,750,630,530,630,510,410,414,314,238`,
   totaling13243. The false disjoint sum is31605. Each actual rational
   correspondence summand sends a rational Hodge vector into a proved
   pair receiver, so the union has the needed generation property.
   `Delta-h² tensor h²/8` is used only as primitive identity on H4, not as
   an all-degree or Chow-idempotent assertion.
5. **All45 exceptional orbit graphs.** Independently compute every JSON
   permutation's eta powers and image of the four distinct seed characters.
   The45 image supports are disjoint and exhaust the independently computed
   pair-free set. Actual pullback of the inherited rational cycles A,B,C,D
   remains independent by inverse pullback; it preserves Gram32I4. Distinct
   orbit blocks are orthogonal because only opposite characters pair and
   negation belongs to the same orbit. This proves the actual180-cycle
   basis with Gram32I180 without inferring algebraicity from rank alone.
6. **Rational projectors and short orbits.** Full orbit sizes are
   `1:1, 2:70, 4:1435`; only the45 exceptional orbits are free. The singleton
   `(4,4,4,4,4,4)` and size2 example `(2,2,2,6,6,6)` defeat a global phi(8)
   division. Sum distinct character idempotents: its graph coefficients are
   Galois invariant, hence rational. In a rational Betti basis a nonzero
   component forces all coefficient-Galois conjugates nonzero, so mixed
   Hodge-type orbits contribute no rational Hodge vectors. Conversely every
   all-middle orbit is a rational Hodge block of rank its distinct size.
   Rational coefficients on complex algebraic graphs are sufficient;
   arithmetic descent of individual graphs to Q is neither used nor proved.
7. **Inherited-family separation.** Independently reconstruct the four-curve
   holomorphic supports and their negatives, then classify the Fermat
   Hodge set by zero, Tate, old32, remainder: `2107,2070,32,1672`.
   The last1672 are now covered at this fibre. Generic permutation symmetry
   fails: swapping y1,y2 changes the family by
   `s*y0^4*(y2^4-y1^4)`. The family projectors10203 and4504 are unchanged.

The submitted nine tests passed under the audited runtime in1.159s. The
fresh independent census/route/overlap/short-orbit audit passed, and only
after that audit `json.loads(json.dumps(receipt()))` was checked equal to
the frozen JSON. Runtime was
`PYTHONDONTWRITEBYTECODE=1` with the absolute
`/home/ogi-agent/.local/bin/glibc-local-run` wrapper and
`/home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python`.

## Exact-source assessment and novelty limit

The earlier frozen `theory300-corpus.md/json` contains full source intake,
including the independent cubical-surprise role. Its historical attribution
is explicitly source-scoped: the mirrored 2609.27301 introduction attributes
degree<=20 to Shioda1979 and prime-power degrees to Aoki1987. The original
historical articles were not re-read successfully and are not substituted
for the local proof. The submitted theorem correctly disclaims priority.

Necessary primary passages inspected directly:

- `2609.27301/source/sections/s02.tex:262-281`: primitive character
  multiplicity and Hodge type; `449-515`: coefficient Galois action and
  rational Hodge criterion. The displayed phi(d)-per-orbit proof at499–503
  and `s03.tex:59-66` is defective for imprimitive characters. The distinct
  orbit proof above and in the submission repairs exactly this issue.
- `s03.tex:5-77`: actual-cycle support and diagonal graph orbit generation;
  `193-228`: permutation of algebraic characters. No source proximity is
  accepted as a cycle producer. The submitted proof instead uses native
  actual cycles and automorphisms.
- `1812.03964v5/source.tar`, members `intro.tex:3-37` and `s4.tex:1-44`:
  actual CI class/period and intersection formulas. Hypotheses include a
  smooth even-dimensional hypersurface, an ambient complete intersection
  with its defining ideal and `F=sum f_i g_i`. The native inherited proof
  checked these conditions. An arbitrary formal Jacobian polynomial alone
  would not meet them.
- `2007.13786/source/gauss.tex:163-185`: smoothness, Jacobian ring and
  graded Griffiths residue comparison. It does not assert rationality of
  arbitrary residue columns; the rational Betti diagonal action is needed.

The independent review accepts these authority boundaries: actual inherited
Betti/CI/resolution inputs, new written receiver-local proof, and separately
finite exact corroboration. It does not relabel finite enumeration as formal
verification. The source's rational-span proof defect is not inherited.

## Remaining debt and successor candidate

No integral cycle division, integral Hodge theorem, half-coset gluing,
minimal denominator, effective representative, integral saturation of the
180-cycle lattice, Chow injectivity/idempotence, arithmetic Q-descent,
absolute graph calibration, or generic-family extension follows. The
remaining1284 projector is genuinely nonzero, even though its rational
Hodge subspace at this fibre is zero. No no-path theorem is asserted.

**Future candidate only; not executed or accepted here:** recover the
classical all-even-dimensional degree8 result by native joins and the
multiplicity condition. After removing opposite pairs, the positive-sign
residual pattern has d copies of1,5,6 and at most one4; even total length
suggests six-character CI blocks when d is even, and a four-character
`(1,5,6,4)` divisor block plus six-blocks when d is odd. The negative pattern
is conjugate. Required work includes actual native join construction,
nonzero support, surface divisor realization, all parity/zero-dimensional
guards, and distinct-orbit rational generation—not counts alone.

Exact next-source contact: `2609.27301/source/sections/s03.tex:237-261`,
`propjoinalgchar`, whose forward implication writes the actual join cycle
and asserts product character support using Franco–Villaflor Theorem1.2.
That primary formula and its hypotheses still need independent verification
before adaptation. Do not import the deletion converse at264–276 as written:
it chooses a pure-character class Z and divides by `deg(Z intersection Z)`;
when alpha is not its negative that self-pairing is zero. Pairing with an
appropriate dual would require an additional argument. This warning does
not affect the current proof, which uses neither join nor deletion, and
the proposed forward-only successor does not need deletion.

## Pins

The companion JSON contains all exact SHA256 pins. Principal reviewed targets:

```
theory300-hodge.md eccd425287f2a3efedf26d6db25237f1c543b4966c086347b254fdae3d075a81
theory300-hodge.json 827821ae613df379c75536ce0540705b23b1d41bbb73cd79bb9ef2227d52063d
apoly/theory300_hodge.py d16b5cc5d28a8a445c832518b7bfac05c5ed4a3850a0874cb8745d588b083c71
tests/test_theory300_hodge.py c8b5fcdd330c028ca7a36e103589cf6303dd3f46533ab3a1b4d18766a607189e
```

The source archive and member hashes are verified directly; no extraction
was written to the mirror. Looijenga's integral Betti comparison remains
an explicitly inherited reviewed premise rather than a falsely claimed
fresh reading. Advisory verdict: ready for main-agent local adjudication.
