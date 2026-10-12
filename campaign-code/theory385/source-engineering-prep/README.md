# Theory385 source-root engineering adapter

This preparation does not open Theory385. After the actual clean and pushed
Theory384 closure, root first runs the existing Theory385 engineering driver.
Then review and run this adapter:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory385/source-engineering-prep/selfcheck_v1.py
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory385/source-engineering-prep/install_source_roots_v1.py
PYTHONDONTWRITEBYTECODE=1 python3 campaign-code/theory385/source-engineering-prep/install_source_roots_v1.py --apply
```

The default command only plans. `--apply` creates the immutable sibling
`campaign-code/theory385/publication-prep-v2/` and an installation receipt here.
It never edits the original publisher, capture, role routing, source corpus,
atlas, ledger, aliases or Git. Its only changed publisher byte sequence is the
same read containment line independently reviewed in Theory384: permit reads
under `ROOT.parent / 'openai' / 'math'`. Writes remain confined to the repository.

Use `publication-prep-v2/run_publication_v1.py` for subsequent Theory385
publication. All other files, including the original migration receipt and
README, are copied byte for byte; their original paths document their origin.
The sibling directory has the same depth, preserving repository-root resolution,
campaign numbers, capture and the seven-role version map. The narrow adapter
does not execute the publisher or authorize any mathematical input.

The existing Theory385 migration produces a publisher that deep-copies the
Theory384 configuration. Its `corpus_card_retrieval` metadata, implementation
pin and Theory384 independent review pin therefore survive unchanged. No second
metadata extension is required. The regression check executes only that actual
configuration-building block with fixtures and rejects a direct metadata
rewrite or missing inherited entry. Native defaults remain unchanged; exact
arXiv matching applies to the mechanism-card arm, while paper leads remain
lexical. Source retrieval does not prove or promote claims.

The selfcheck uses temporary virtual filesystem roots, including real symlinks,
and future publisher text generated only in memory. It checks read access,
forbidden source writes, siblings, traversal, symlink escapes, metadata
retention, changed dependencies and immutable destination conflicts. It makes
no concurrent-filesystem or atomic multi-file installation claim. An interrupted
installation can repeat only when all existing destination bytes agree.
Engineering effort receives no mathematical or protected paper-execution credit.
