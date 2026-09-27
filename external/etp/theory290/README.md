# Pinned Equational Theories Project source snapshot

Upstream: https://github.com/teorth/equational_theories
See LICENSE (upstream license retained verbatim) and manifest.json for every
source URL, content hash and the equation-file revision. The deployed outcome
tables and graph exports are independently content-pinned; their deployment
revision is not inferred from the equation revision.

Original compressed outcome files and deterministically compressed exported
entry files are preserved. The two `*_index.bin.gz` files contain exactly one
status-code byte per matrix entry in row-major order. Decode with the
manifest codebook and the fixed Equation1..Equation4694 order. Indexes are
reconstructible from source, not independent mathematical authority.

The general graph is complete in this snapshot. The finite graph has two
unknowns, retained exactly. Query implementation: apoly/theory290_etp.py.
Neither local Lean replay of the whole project nor native semantic transport
is claimed. See theory290-etp.md for the authority boundary.
