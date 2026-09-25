# Theory273 validation-harness follow-up review

Advisory source-only review of the failed first validation, the corrected harness,
and the closure inventory adjustment. No mathematical proof, search index,
native execution, unit suite, or Lean compilation was rerun for this review.
The earlier `theory273-integration-review.md/json` remain unchanged and describe
their original preflight versions.

## Findings

- No blocker found in the bounded correction. Theory261 explicitly declares
  `rational-homology : RationalChain -> RationalHomology` and generates
  `primitive:rational-chain-contraction` from the Theory260 primitive with the
  same input/output sorts. These are two valid discoverable interface names,
  not two newly proved mathematical results. Theory269 discovery binds supplied
  raw sorts without execution and reports zero checker calls.
- The corrected validation checks the exact two-name set, exactly two requests,
  the literal input list `['relations']` for both, and zero checker calls. It
  replaces an inapplicable single-interface assertion without weakening the
  native execution or source-advisory boundary.
- Each successful, JSON-decodable CLI command now has its full subprocess
  record installed before semantic assertions. Thus the former assertion-failure
  mode retains its triggering command output. This is not a universal crash
  journal: nonzero subprocess exits and JSON-decoding failures precede this save.
- The preserved first-attempt script has SHA-256
  `6a057f2efff78050092029c6ecb4c2ce9cf0948883f16c38fca50f97673b6522`,
  exactly the validation-source pin in the prior integration review. The failure
  receipt explicitly discloses the loss of full first-attempt command bodies;
  its reported 43 campaign tests, 11 operator tests, auxiliary/Lean checks, and
  six completed CLI checks are not independently replayed or upgraded here.
- Accounting is consistent: `499728 + 10 + 2*(953 + 8206) = 518056` AC calls.
  The two unit-suite repeats are execution overhead, not additional independent
  experimental samples; original comparison denominators remain unchanged.
  The corrected final compilation is described as the fourth Lean compilation,
  conditional on its completion. Three probe checker calls, two separate direct
  finite-analysis contractions, and the final positive native call remain
  separately identified.
- The final validation links the failed-attempt receipt, and closure now includes
  `theory273*.txt`, retaining the original harness snapshot in its digest inventory.

No conclusion about completion of the second full validation is made here; it
was running during this follow-up. The final validation receipt, not this review,
must establish that outcome. Exact source pins and scope limits are in
`theory273-validation-harness-review.json`. Automatic promotions remain zero.
