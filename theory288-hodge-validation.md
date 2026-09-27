# Theory288 Hodge companion validation

Audited runtime: `/home/ogi-agent/.local/bin/glibc-local-run`
`/home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python`.

Initial unittest discovery with relative `apoly` failed because the glibc
wrapper does not retain the working directory expected by that invocation.
A second module-name invocation also failed to import for the same reason;
the relative companion path was reported as `//apoly/theory288_hodge.py`.
These are preserved invocation failures, not mathematical failures.

Corrected recipe uses ABSOLUTE script paths:

```
/home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/test_theory288_hodge.py -v
/home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/theory288_hodge.py
```

Both completed with exit status 0. All four unittest groups passed. The
second command emitted the exact companion frozen in `theory288-hodge.json`.
These tests check finite group/character, equation/weight/Euler identities,
and conditional real-linear algebra; they do not execute nearby functors or
prove the geometric/analytic comparison in the separate written note.
