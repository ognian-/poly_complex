# Exact octic nonvanishing lane

Read `octic-linkage-proof-v1.md` and `aoki-shioda-map-comparison-v1.md`.
The main evidence is `octic-linkage-nonvanishing-output-v1.json`; the map addendum
is `aoki-shioda-map-comparison-output-v1.json`. All authority remains advisory
until root adjudication. No atlas files are mutated by this lane.

Use the working Sage Python runtime (the bare Sage launcher evaluates scripts
with a misleading `__file__` and changes the working directory):

```sh
/home/ogi-agent/.local/bin/glibc-local-run \
 /home/ogi-agent/.local/sage-10.9/bin/python \
 /home/ogi-agent/github/poly_complex/campaign-code/theory435/octic/check_complete_intersection_v1.py \
 /home/ogi-agent/github/poly_complex/campaign-code/theory435/octic/ci-original-request-v1.json
```

This read-only invocation writes JSON to stdout. An optional second path creates
an output file exclusively and refuses to overwrite it. `ci-changed-request-v1.json`
is the changed valid root i*c. Wrong-factorization, wrong-field and extra-promotion
requests exit2 with REJECT. Original and changed requests exit0 with PASS. The
frozen `ci-*-output-v1.json` and `ci-*-stdout-v1.txt` files record actual CLI calls.

`prove_octic_linkage_v1.py` is the campaign reproduction script; it creates its
campaign evidence and fixture files. Run it only in a fresh reproduction copy
when preserving the original frozen receipts. It verifies equality with the
pinned Theory433 saturated ideal, global residual support and multiplicities,
all eight actual nonplane coefficients, and S²=3072. The source checker returns
ordinary Griffiths residue coefficients in Villaflor's normalization, not a new
integral Betti marking.

`check_aoki_shioda_comparison_v1.py` verifies the actual genus9 source curves and
Shioda map. Its generic degree4 conclusion also uses the written reconstruction.
`explore_linkage_v1.py` and its text are discovery scratch, not the public interface.

Sources are byte-pinned in `sources/source-provenance-v1.json`. The read-only
poly-assist mirror was searched and not modified. The principal relevant papers
were downloaded only to this campaign-owned source folder. No Lean proof or
native atlas composition is claimed; the supplied-CI adapter is separately callable.
