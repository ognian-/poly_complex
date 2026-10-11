# Theory379 geometry review services

The v2 files are strict public entry points to the sealed v1 arithmetic
implementations. They verify each implementation's SHA-256 at load time and
require literal JSON arrays for every array field. They preserve the existing
`NodalGluingInput-v1` and `ToricMomentInput-v1` schemas and mathematical outputs.
The original v1 files and their failed-shape receipts remain unchanged.

```sh
python campaign-code/theory379/review-geometry/nodal_gluing_checker_v2.py --input campaign-code/theory379/review-geometry/reverse-tree-self-node-input-v1.json
python campaign-code/theory379/review-geometry/toric_moment_checker_v2.py --input campaign-code/theory379/review-geometry/mixed-sign-three-sphere-input-v1.json
python campaign-code/theory379/review-geometry/nodal_gluing_checker_v2.py --input campaign-code/theory379/review-geometry/schema-string-gluing-input-v1.json
python campaign-code/theory379/review-geometry/toric_moment_checker_v2.py --input campaign-code/theory379/review-geometry/schema-object-areas-input-v1.json
```

The first two commands return `checked`, exit code 0. The latter two reject
invalid field shapes with `guard-rejected`, exit code 2. Mathematical hostile
cases also reject nonfree levels, sign errors, zero gluing and malformed trees.
Neither service promotes atlas claims or constructs native response ports.

The nodal v2 dependency is
`campaign-code/theory379/geometry/nodal_gluing_checker_v1.py`, SHA-256
`6d6fdf319baefb22c644eb933cc5856f75aaf58b434238013a4d6173840200d3`.
The moment v2 dependency is
`campaign-code/theory379/geometry/toric_moment_checker_v1.py`, SHA-256
`eb6917dac4dc686831663a477f373f14be7b80aefcd5dccfe5b2deec5a738bb9`.
These dependencies must remain available at their pinned relative paths.

Review reconstruction commands:

```sh
python campaign-code/theory379/review-geometry/independent_checks_v1.py
bash campaign-code/theory361/run-python.sh campaign-code/theory379/review-geometry/exact_algebra_v1.py
python campaign-code/theory379/review-geometry/check_public_v2.py
```

The exact-algebra script needs the existing repository Sage runtime. The
public services and other review checks use Python's standard library only.
See `review-proofs-v1.md` for the six-candidate review, the required nodal
Abel-map qualification, the GG/invariant distinction and the additional
CM11 integral-endomorphism argument. This is advisory evidence for root
adjudication, not an authoritative publication.
