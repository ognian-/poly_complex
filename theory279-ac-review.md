# Theory279 AC — fresh skeptical receiver-local review

Advisory verdict: **the submitted streaming construction, exact costs and
bounded comparison are supported; no mathematical or execution defect was
found.** Root admission remains separate, with `automatic_promotions=0`.
The comparison improves a named factor compiler, not native path optimality,
generic search quality, or the set of solved benchmark instances.

The review first read `AGENTS.md` and reconstructed `theory279-ac-proof.md`
before reading the compiler, design and results. The reviewer implemented a
fresh native interpreter and a global adjacent-cancellation string reducer
in `apoly/theory279_ac_review.py`; neither replay kernel imports the author
kernel or the inherited Theory270 independent kernel. This is fresh code
and skeptical reconstruction, not an independent mathematical lineage.
The written reconstruction below and the finite replay have distinct
authority. Neither is claimed to be Lean verification of the compiler.

Author baseline: `bc224f56132d652ea8eb3d18b9de4e9fd31a8e06`.
Review-time HEAD observed: `46ac89a924c036527565446546b2fb251f6aef18`.
All 22 dependency hashes in the frozen AC design matched. The design hash is
`7c44037e6735a48274d10e747d7cdce22df18912b70467b43a0f666bccbfdf13`.
The completed receipt is byte-identical to attempt 001. The review JSON pins
the proof, design, completed experiment, supplement and reviewer script.

## Independent reconstruction

Write the helper as `c b^p a^epsilon b^q c^-1` after maximal literal
cyclic stripping. The one-`a` cyclic core has compatible `b` signs, so
`p q >= 0` and its length is `D+1`, where `d=p+q`, `D=|d|`.
In generator order `(a,b)` the determinant is
`epsilon exp_b(w)-d exp_a(w)=epsilon E`; signs from the original row
and generator ordering do not affect `|E|=1`.

Conjugating the helper by the inverses of the letters of `c`, in forward
order, removes one actual boundary pair per atom. Then conjugation by each
terminal signed letter of `b^q` rotates it to the front, giving
`H=b^d a^epsilon`. All `|c|+|q|` moves are paid. The stripping total lengths
fall by two per move; normalization preserves the core length.

For an original unprocessed prefix `u`, use the exact identity
`active=red(b^k u)`, not a claim that `u` is a visible subword. With
`u=v b^s`, conjugation by `b^s` gives `red(b^(k+s) v)`.
With `u=v a^epsilon`, multiplication by `H^-1` removes the terminal `a`
and appends `b^-d`; `D` signed conjugations move that power to the front.
With `u=v a^-epsilon`, conjugating the helper by `a^epsilon` gives
`a^epsilon b^d`; multiplication now removes the terminal opposite `a` and
appends `b^d`. Rotate that power and restore the helper with `a^-epsilon`.
These blocks have `D+1` and `D+3` atoms respectively when `D>0`.
At `d=0`, multiplication alone removes either sign, costing one atom.

These identities survive any cancellation between the carried pure power
and the prefix. For the length bound, a prefix containing any `a` retains
its last `a` after cancellation with a leading pure `b` power. Every
substitution therefore removes one terminal `a` and appends at most `D`
letters. A rotation of an actually terminal `b` cannot increase length;
when the active word is already pure `b`, conjugation is a charged no-op.
Helper turns preserve its length. Thus the claimed induction establishes
both endpoint and peak control, including hidden cancellations.

After the leftmost original `a` has been processed, the remaining prefix
is pure `b`, and the endpoint exponent is exactly `E`. Its absolute value
is one. If `d != 0`, the helper-clearing block comprises one rotation by
`a^epsilon` and `D` multiplications by the other row with sign
`-sign(d) E`. Negative singletons require actual inversions.

For the remaining ordered state `(y,x)`, independent native replay of
`[2,5,2,9,1]` gives successive total lengths `2,3,3,4,2,2` and literal
endpoint `(x,y)`. Hence the standalone certificate is `(5,4,16)`, with
additional work `14` when composed after the already counted singleton
state. No row interchange, cyclic reduction or stabilization is free.

## Costs and separation

The exact atom count follows by adding exposure, normalization, scanned
letters, the extra `D` rotations per `a`, two helper moves per opposite
occurrence, helper clearing, sign inversions and the five-atom alignment.
The `D=0` branch correctly omits all rotations and helper turns. In the
notation of the submitted proof this gives exactly its two formulas for
`A`, with no elimination of charged no-ops.

Before alignment the independently reconstructed peak bound is
`max(N0,D+1+n+m max(D-1,0))`; including `4s` handles paid row alignment.
This is at least as sharp as the code's convenient bound. Since work
counts the initial state, `(A+1) B_bound` is a valid universal upper bound.
This establishes native-atom complexity, not Python runtime complexity.

The exact work formula also reconstructs. The stripping sum is
`sum_(j=0)^|c| (N0-2j)`, normalization contributes
`|q|(D+1+n)`, and every streamed block contributes the reduced lengths of
its stated intermediate free words, plus the fixed helper length. For an
opposite occurrence the helper turn and restoration add the two extra
states specified in the proof. Final clearing contributes
`(D+2)+(D+1)+...+2=(D+1)(D+4)/2`; inversions add `2v`, and row alignment
adds `14s`. There is no missing or double-counted composition endpoint.

For `w_m=red([x,y]^m y)`, the reverse scan has `4m-1` paid atoms. Its
active-length blocks are those displayed in the submitted proof, including
the repeated rotation lengths, giving exactly
`(A,B,W)=(4m-1,4m,8m^2+4m)`.
The leftmost/restored-helper factor policy first encounters a suffix of
length `4r-2` and then one of length `4r-4` at stage `r`. Each restored
factor costs twice its conjugator length plus one, hence the two costs are
`8r-3` and `8r-7`. The remaining free word is `w_(r-1)` (or `y` at the
last stage). Summation gives `8m^2-2m`, strictly larger for every `m>=1`.
This proof compares the two named policies only. The familiar presentation
family and inherited raw unique-occurrence/factor mathematics are not new.

## Finite evidence and prospective-panel audit

The fresh interpreter replayed every saved certificate: 48 paths from the
12-case/four-arm panel and 16 paths from the eight-case/two-arm supplement.
Every endpoint, atom count, peak, work and complete state digest matched.
The work formula and sharper peak bound were independently evaluated for
the streaming paths. All finite family formulas matched.

A separate non-native inspection independently rebuilt the eight signed
actions and all 130 excluded historical source orbits from the declared
Theory265–273 freezes and Theory274 design. All 12 chosen source hashes,
orbit keys, distinctness, historical exclusions and declared structural
strata checked. It did not exhaustively re-enumerate all eligible candidates
to recompute the least-hash ranking or candidate counts. Static inspection
confirms that the selection implementation performs the declared ranking
without native calls. Hash consistency is not independent wall-clock
attestation of the original prospective freeze chronology.

The retained panel totals independently reconstruct as follows:

| Arm | Solved | Author calls | Returned atoms | Returned work |
| --- | ---: | ---: | ---: | ---: |
| Plain | 12/12 | 3262 | 98 | 566 |
| C2 single | 12/12 | 2800 | 98 | 566 |
| Restored factor | 12/12 | 712 | 356 | 2984 |
| Cyclic stream | 12/12 | 486 | 243 | 1519 |

Streaming strictly improves atoms and work over restored factor in all
12 cases; peak improves in ten and ties in two. Against C2 it has worse
atoms and work in eleven cases and ties in one, with no peak improvement.
Thus the restrained comparison narrative is correct. Fewer native calls
are not a new success frontier, equal CPU, or evidence of better paths.

Before new native execution, the reviewer selected 256 deterministic
arithmetic-filtered inputs using seed `279041`. Generation allows signed
core powers through absolute value four, conjugating words through length
four and active words through length sixteen. Every selected input was
run, with no solver-outcome filtering. All reached the literal target;
the independent recognizer, exact work formula, sharper peak bound and
complete state digest agreed. The panel contains 79 cases with hidden
carry-prefix cancellation, 134 paid exposures, 103 paid normalizations,
107 paid row alignments, both signs of nonzero `d`, `d=0`, both helper
addresses, negative helpers, opposite occurrences and 31 zero-scan cases.
These are one construction family, not 256 independent lineages.

The review added exactly 18,270 native operations: 2,491 saved-path replay
steps, five swap replay steps, 10,516 author calls for the fresh panel
(construction plus final replay), and 5,258 fresh independent replay steps.
No old search, old exhaustive test campaign or timing benchmark was rerun.
The extra provenance inspection made zero native calls. All retained new
paths, source digest, branch coverage and call accounting are in
`theory279-ac-review.json`.

## Authority and remaining debt

Recommend root admission of the receiver-local all-word construction and
its stated quantitative theorem, while preserving finite execution evidence
as computational and the written reconstruction as a separate review.
Admission must not imply compiler formal verification, minimum native paths,
generic primitive recognition, generic search superiority or the AC
conjecture. No claim was made that the retrospective stress panel is a
temporal or whole-lineage holdout.

Nonrecognition, malformed-input rejection and budget stops remain guarded
producer outcomes, never infeasibility theorems. The inherited cap/guard
tests were inspected but not rerun as a trust ritual. Receiver-local
guards and all fourteen ordinary move semantics are retained.

This review changed only its own script and advisory records. Atlas,
grammar, global search configuration and other benchmark clients are
unchanged. Root owns benchmark-halo, corpus and trajectory-policy
integration. The strongest successor is still a guard-preserving portfolio
that predicts whether this compiler's explicit costs are useful; a fresh
generic panel is needed before a broader deployment claim.

Reproduction without evidence mutation:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 apoly/theory279_ac_review.py
```
