# K3 family packet

Read `paper-theorem-v1.md`, then `derivation-v1.md` and `cm-correction-v1.md`.
These are advisory written proofs. `candidate-records-v1.json` is for root
adjudication; it is not an authoritative atlas delta.

The local Sage CLI changes the working directory, does not forward arbitrary
script options, and supplies its own `__file__` under script execution. The
tested public invocation uses its actual Python interpreter through the installed
glibc wrapper, with absolute paths:

```sh
/home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/sage-10.9/bin/python /home/ogi-agent/github/poly_complex/campaign-code/theory435/k3/family_checker_v1.py --input /home/ogi-agent/github/poly_complex/campaign-code/theory435/k3/requests/a2.json --output /home/ogi-agent/github/poly_complex/campaign-code/theory435/k3/receipts/a2.json
/home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/sage-10.9/bin/python /home/ogi-agent/github/poly_complex/campaign-code/theory435/k3/cm_isogeny_v1.py
```

The first checker takes an explicit JSON request. It is separately callable and
not registered as a native composition port. Its output proves exact equation
identities and rejects invalid scope; it does not prove the geometric Chow
identity. `a2`, `a3`, and `cm_a_third` are valid changed-input runs; `a3` and
`a=1/3` are isogeny-jump fibres. `degenerate_*`, `hostile_boundary` and
`hostile_transcendental` are rejected requests. The universal graph residual also
rejects retaining the old fixed coefficient3 in place of `a^2-1`. The executed
Kumar–Kuwata coordinate transformation rejects an incorrect Y normalization.

The second checker verifies the rational degree-three isogeny at `a=3` and the
arithmetic of its algebraic Chow correction. All these receipts belong to one
mathematical family. No training, native atlas mutation or automatic promotion
occurred. Sources were downloaded only to this campaign directory; the shared
`poly-assist` corpus mirror remained read-only.
