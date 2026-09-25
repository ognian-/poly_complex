# Theory266 — independent acquisition/native-certificate review

Advisory review of the written theorem, input freeze, acquisition producer,
experiment driver, Theory265 unchanged-row compiler, Theory264 literal
receiver, and `apoly/test_theory266_ac.py`. No atlas/grammar promotion or
sibling mutation. The construction was visible; this is not a blind pass.

## Mathematical reconstruction

The unique-occurrence theorem is correct at its stated rank-two scope.
For \(r=u g^\epsilon v\), relation solving gives
\(h=u^{-1}v^{-1}\) for epsilon=+1 and \(h=vu\) for epsilon=-1.
For \(q=p g^\delta s\), cancellation in the ambient free group gives
\(q^{-1}q'=s^{-1}g^{-\delta}h^\delta s\).

The four sign cases independently reduce as follows; the outer
\(s^{-1}(-)s\) is suppressed:

| epsilon | delta | Correcting core | Native helper conjugation |
| --- | --- | --- | --- |
| +1 | +1 | \(g^{-1}u^{-1}v^{-1}\) | \(v r^{-1}v^{-1}\) |
| +1 | -1 | \(gvu\) | \(u^{-1}ru\) |
| -1 | -1 | \(gu^{-1}v^{-1}\) | \(v r^{-1}v^{-1}\) |
| -1 | +1 | \(g^{-1}vu\) | \(u^{-1}ru\) |

Thus both conjugator/sign formulas in the manuscript are valid before
passing to the presented quotient. The helper is restored after each
native factor, so the factors reference one unchanged relator and their
ordered product telescopes. Each rewrite removes at least one g and
inserts none; reductions may remove more, never create one.

In coordinates (x,g), write helper exponents (k,epsilon) and target
exponents (a,b). The final x-exponent is
\(e=a-\epsilon kb\). The determinant \(kb-\epsilon a=-\epsilon e\)
has absolute value one, so the final target is a signed singleton, not
merely an arbitrary pure power. Row and generator swaps only change signs.

The final compiler clears every occurrence of the singleton's generator
from all other rows, inverts a negative singleton, and only then invokes
the receiver's addressed deletion/renumbering operation. It replays a
literal target `()`. This is a stable native certificate with rank path
2→1→0, not an arbitrary Tietze deletion or an ordinary rank-two endpoint.

## Cost reconstruction and scope

Since \(|h|\le m-1\), each completed rewritten row has length at most
\(B=l+N\max(m-2,0)\). A suffix preceding a rewrite has length at most
B−1 and the helper prefix/suffix at most m−1, giving
\(|c|\le B+m-2\). Hence each restored-helper factor needs at most
\(2B+2m-3\) atoms. During it the helper can have length
\(m+2|c|\), while the current or completed target has length at most B.
The manuscript's total-length bound \(3(B+m)+1\) is conservative.

Singleton clearing takes at most m−1 corrections, each at most 2m−1 atoms,
plus at most two inversions and two deletions. This supports the stated
coarse A and \((A+1)P\) work bounds, including the initial state. The
initial/derived word cap in the v2 acquisition producer is checked before
rewriting, and a growing rejected proposal is retained rather than dropped.

The named preprocessing counters are not all instructions or CPU time.
The 4096-probe comparison is an equal **native-attempt** budget, with
additional acquisition scanning/reductions/equality checks disclosed.
The baseline's 257-move enumeration includes invalid moves and is not a
tuned symbolic solver. Results 11/16 versus 12/16, union 13/16, and shorter
baseline paths on overlaps support complementary coverage only.

The length-4/5 raw-word selection does not use native paths or a
unique-occurrence membership test. The four spelled calibrators are not
independent held-out families. Successful variations remain one mechanism
family for effective-sample-size claims. Bounded misses are not
nontriviality certificates.

The separate determinant-one hostile has exponent rows (2,-3),(-3,5),
determinant 1. Its supplied permutation images satisfy both relators and
send x to a nonidentity permutation, which already proves nontriviality.
Order-60 closure is additional exact computation, not needed to infer
nontriviality and not a group-name assumption.

## Validation and pins

`PYTHONDONTWRITEBYTECODE=1 python apoly/test_theory266_ac.py -v`
passed all seven tests in 1.972 seconds, including 2576 acquired sign/address
cases and 69 sampled native replays. The exhaustive experiment was not
rerun merely as a trust ritual; the direct tests exercise necessary new
theorem/implementation boundaries. The retained native/independent audit
receipts remain computational authority, not a new formal proof.

Reviewed SHA256 pins:

- `theory266-ac.md`:
  `832312e48d99db1888bbffda5bfb913b091c08e8c850b7b34d119aae562e2c28`.
- `theory266-ac-freeze.json`:
  `6ba9feb479ad91fe53b0bdd68507400c070a1c640261e81440f5ee2b00630b69`.
- `theory266-ac-v2.json`:
  `bbec0c8f084cd6d094c14e034928acea99d30ad10a245845518675fe5b58f6c3`.
- `apoly/theory266_ac_acquisition.py`:
  `975b4ae74e516f19af9186543fe75fecfd36ed575f3b90f475e83fbeaae426be`.
- `apoly/theory266_ac_experiment.py`:
  `76437ea1c760b3b30ef23720a2f0148cfdf68a158d14e7042951c86132576956`.
- `apoly/test_theory266_ac.py`:
  `db78711af86a3ff504f45191ed5fe8714b58985d2b41e267f748188d6d3fd49d`.

No proof or implementation defect was found within this bounded review.
No general AC, witness-discovery, ordinary-rank-two, asymptotic speedup,
or learned-policy advantage follows. The changed acquisition grammar
successor in the construction packet remains the appropriate open task.
