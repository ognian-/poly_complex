# Theory442 review packages

Two revised papers are ready for a further specialist reading:

- [K3 review archive](k3-review-v1.zip): marked integral Kummer identification, precise comparison with Hoshi–Miyake and Cardona–Quer, and the specified arithmetic nonisomorphism. Start at `k3/README.md`.
- [Octic review archive, with moving companion](octic-review-with-moving-v1.zip): rank36 ambient saturation, rank37 integral realization, arithmetic action and executable period-to-cycle checks. Start at `octic/README.md`. The separate `moving` note preserves the defined family construction and its prerequisites; it is not a third independently established novelty claim.

Both archives include the actual code and data used by their documented checks. Their bytes are verified against the author-frozen directories in [manifest-v1.json](manifest-v1.json). The fresh independent review runs the same files from temporary directories with repository imports excluded. No submission has been made.

The exact arithmetic adapters require only Python. This environment tested them with Python3.14; the geometric certificate verifiers ran in SageMath10.9 with its Python3.12.13. An installed Sage Python interpreter is an external prerequisite, not part of the archive. The local wrapper named `sage` does not accept `-python`; the isolated interpreter was invoked through its glibc loader. Standard Sage installations can use their usual Sage Python command.

The written analytic, topological and geometric arguments remain essential. Finite code checks do not constitute formal proofs of those arguments. Established formulas and methods are attributed; priority for the remaining specified constructions needs external mathematical and literature review.
