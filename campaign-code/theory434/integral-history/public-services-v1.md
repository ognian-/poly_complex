# Theory434 integral checker invocations

These are separately callable checked instances, not native atlas actions.
Run from repository root. Arithmetic uses Python3. The lattice checker uses
Sage Python through the installed glibc wrapper.

```sh
python3 -B campaign-code/theory434/integral-history/public_checker_v1.py campaign-code/theory434/integral-history/request-gamma-changed-v1.json --output /tmp/t434-gamma-check.json
/home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/sage-10.9/bin/python3 /home/ogi-agent/github/poly_complex/campaign-code/theory434/integral-history/public_checker_v1.py campaign-code/theory434/integral-history/request-smith-changed-v1.json --output /tmp/t434-smith-check.json
```

The first request selects actual Gamma exp-step index7; indices0..9 remain
actual operands, and primitive operand/budget guards can reject large instances.
The second changes the conditional98 polynomial power to4, beyond the published
receipt powers1,2,3,5. Signs must be exact integers±1 and powers exact integers1..8;
`true` is rejected. Arithmetic indices must be exact integers.

Reproduce every mathematical instance by running its corresponding `*_v1.py`
script (Sage Python for matrix algebra). Work2 complete-sector certification is
`work2_global_successor_v3.py`; earlier caps are retained bounded attempts.
`prepare_packet_v1.py`, `source_manifest_v1.py`, `finish_packet_v1.py` assemble
advisory links and earn no mathematical execution credit. No atlas mutation,
model training, full interpreter, native Source registration or formal proof
is performed by these services.
