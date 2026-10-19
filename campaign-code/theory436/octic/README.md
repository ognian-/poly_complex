# Theory436 octic advisory packet

Read `orbit-and-marking-proof-v1.md` and `source-and-origin-v1.md`.
The frozen mathematical receipts are:

- `orbit-lattice-output-v1.json`: full phase modules, Gram/Smith data and
  exact integer relative-saturation witnesses.
- `marked-permutation-output-v1.json`: all24 entries proving the separate
  rational projected permuted-S class is4A; complementary terms retained.
- `linkage-scroll-certificate-v1.json`: all16 saturated generators,
  polynomial multiplier witnesses and two-direction ideal equality lifts,
  plus the degree4 scroll and reduced two-sheet pullback.

The separately callable strict checker accepts supplied phase lists:

```sh
/home/ogi-agent/.local/bin/glibc-local-run \
 /home/ogi-agent/.local/sage-10.9/bin/python \
 /home/ogi-agent/github/poly_complex/campaign-code/theory436/octic/phase_orbit_checker_v1.py \
 --input /home/ogi-agent/github/poly_complex/campaign-code/theory436/octic/positive-request-v1.json
```

Without `--output`, it emits JSON to stdout. An explicit output path is
created exclusively, including rejection output. Exit status0 means PASS;
2 means REJECT. `changed-request-v1.json` changes to three actual Z_c phase
cycles and asks for full classes; its Gram is diagonal320, off-diagonal32.
Wrong-Omega, wrong-receiver, Boolean-phase and extra-promotion fixtures are
recorded rejections. `service-contract-v1.json` pins both runtime files and
all six fixture pairs.

The mathematical producer scripts use fixed exclusive output filenames;
they refuse to replace these frozen receipts. The explore files are earlier
scratch computations, not separate admitted evidence. The first scroll run
failed due to a Singular variable-name collision; the preserved v2 log
records the successful run after uniquely naming the target coordinates.

`manifest-v1.json` and `candidate-records-v1.json` are advisory inputs for
root adjudication. No atlas, grammar, current pointer, or git commit is
changed here. Ambient primitive Betti saturation remains open.
