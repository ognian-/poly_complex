# Theory283 native commutator lane — execution record

Baseline: `1fd7628b9eb45ddcae11f29fe488acfa0f285779`.
The initial design and its mathematical addendum preceded all runs.
`automatic_promotions=0`; all checks below have finite computational
authority, not native or formally verified authority.

## Commands and retained environment failures

1. `python -m unittest test_theory283_solid.py -v` failed before importing
   the tests: system Python 3.14 lacks SymPy. No mathematical check ran.
2. The inherited glibc wrapper with the audit Python and `-m unittest`
   failed to resolve the relative test module. No mathematical check ran.
3. The same pinned interpreter with the absolute script path ran all five
   tests successfully in 0.717 seconds.
4. The frozen companion command ran successfully and printed the complete
   receipt retained in `theory283-solid.json`. Its self digest is
   `a97ef6fdfcffa06e3becb53e096ebe70fdb0ea34db6c062495696b0f0e947182`.

Successful exact commands:

```sh
PYTHONDONTWRITEBYTECODE=1 /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/test_theory283_solid.py -v
PYTHONDONTWRITEBYTECODE=1 /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/theory283_solid.py --run-frozen
```

Environment: Python 3.11.15, SymPy 1.14.0. The successful receipt pins the
author code, test code, written proof, both pre-run designs, inherited
Theory282 dependencies, and the unchanged read-only source digest.

The frozen computations checked twelve full-rank polynomial multiplication
matrices in six degree boxes; each box rejected the output-truncation and
algebraic-diagonal hostiles. They checked eight polynomial and three
rational divided differences, twenty-five commuting-scalar identities,
and 3,456 associativity triples across two intentionally incompatible
ordinary algebra controls. The controls have the same canonical
commutator but different squares and unit behavior. The second also
rejects closure of the commutator bimodule under multiplication.

No native-category execution, infinite scalar sampling, old experiment
replay, live search, mirror write, atlas mutation, grammar mutation, or
commit was performed by this lane. Root remains responsible for independent
reconstruction and admission.

## Necessary-input reconstruction clarification

The phrase "no old experiment replay" means that no inherited experiment
script was rerun. The x-y rank recipe itself overlaps Theory282 and was
deliberately reconstructed because its injectivity is a necessary input
to the new canonical native commutator theorem. This is not claimed as a
new independent family or a trust-only replay. The second polynomial,
canonical lift laws, and incompatible product/unit controls are new to
this packet. All remain one mathematical family.
