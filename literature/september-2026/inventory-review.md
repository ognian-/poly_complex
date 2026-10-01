# September 2026 existing-asset inventory review

## Scope and authority

This is a read-only logistics and evidence-integrity audit, not a mathematical
source review or an assertion that the whole September arXiv month was acquired.
The denominator is the acquired material already present in top-level
`../poly-assist/sources/arxiv/2609.*` directories. Older base IDs revised during
September, absent acquisitions, and future arrivals are outside this freeze.
The mirror was not downloaded into, extracted into, edited, or reorganized.
`automatic_promotions = 0`.

The repository baseline observed before this audit was
`1900cc344e195dcd282a0b81b9fbc70afd45e148`. The first inventory was frozen at
`2026-10-01T13:17:41.520964+00:00`. Governing AGENTS, corpus-observatory, and
Poly Assist corpus-direction files are pinned in the manifest; atlas/grammar
pins belong to the root campaign's separate scope record.

## Exact denominator and path reconciliation

| Quantity | Frozen count |
| --- | ---: |
| Acquired September base IDs | 3,140 |
| Physical directories represented | 3,221 |
| Multi-path base IDs | 80 |
| Canonical same-version alias paths | 65 |
| Retained historical/unordered identity rows | 15 |
| Additional alias attached to a historical row | 1 |
| Originally unversioned physical directories | 384 |
| Canonical identities still genuinely version-unresolved | 317 |
| Physical paths absent from SQLite `physical_dirs` | 568 |

The reconciliation is exact:
`3140 canonical + 65 aliases + 15 historical/unordered + 1 historical alias = 3221`.
All 3,221 distinct represented paths equal the observed filesystem path set;
there were no metadata-only directories silently included in this denominator.

The database is not the reading denominator. Its September slice has 6,633
paper rows, 6,776 version rows, and only 2,653 physical-directory rows. Version
acquisition states are 3,552 metadata-only, 3,208 mirrored, nine PDF-only, four
parse-failed, and three source-unavailable. Its physical paths mix absolute and
relative spelling. Its metadata and coarse acquisition flags are useful hints,
not evidence that the corresponding mathematical source was read or is usable.

## Immutable first scan and append-only corrections

The original files remain unchanged:

- [inventory.jsonl](inventory.jsonl): SHA-256
  `8ec2517b4d9f018e20f8eb122cb72350b5a2826978f1a5c4d750f2bd6cb763c0`.
- [historical-versions.jsonl](historical-versions.jsonl): SHA-256
  `cd21daba2ed63d88ecda017e3c84939953c70af5425220f9d2bac0628f7ac918`.
- [inventory-manifest.json](inventory-manifest.json): preserves the first scan's
  state and its generator SHA
  `feace93356fb9379032e2c7b836363058bde6cdfcb8cc60be3982745de752fc3`.

Five bound corrections are appended in
[inventory-corrections.jsonl](inventory-corrections.jsonl), SHA-256
`19db4a0d847f099c03e58fe647f2c493f95b8067b6431730f3baff1aca87cdc6`.
They correct source usability, not paper identity or mathematical authority.
The corrected reader and effective-view implementation has SHA-256
`1e0b865a4e2aa86f4d1042ba2abb194f664fb16973e76fc8527178ce8a13151d`.
The generation/current-code distinction is intentional and must not be hidden
by rewriting the frozen manifest's generator pin.

| Source state | First scan | Effective view |
| --- | ---: | ---: |
| TeX mechanically readable, no detected archive truncation | 3,129* | 3,126 |
| TeX text readable only from a truncated source archive | included above* | 4 |
| PDF text readable | 10 | 10 |
| False unreadable classification from a stray NUL | 1 | 0 |
| Total acquired bases | 3,140 | 3,140 |

The first scan's `tex_readable` flag did not distinguish complete versus
partial archives. The effective view makes that boundary explicit. Neither
flag is a proof audit or a guarantee that every source dependency is available.

### Exact exceptional sources

- `2609.04969v2`: `source/heatcontrol6.tex` is 137,513 bytes of otherwise
  textual LaTeX, with one NUL near EOF, not an unreadable binary. Its exact raw
  SHA and decoded-text SHA are both
  `3c64064c17026593ec5c952440c2c4bb197267074ab1ef54a408fe162a353bbc`;
  it has 2,922 lines, zero UTF-8 replacement characters, and retains the NUL.
  Correction C001 supplies the previously omitted source reference and the
  explicit `embedded_nul_in_text` guard. Nothing in the mirror was repaired.
- `2609.21282v1`: an intact early `elsarticle-template.tex` member has 1,283
  lines, but the archive ends prematurely.
- `2609.21311v1`: only the early `certificate_pseudocode.tex` member, 19 lines,
  is currently available through this damaged archive. This is plainly not a
  substitute for its missing paper structure.
- `2609.22576v1`: the available early `Appendix_modified.tex` member has 787
  lines; the rest of the archive cannot be assumed available.
- `2609.22800v1`: four readable members have 814, 400, 22, and 30 lines:
  `application_hill3bp_260823.tex`, `application_pend.tex`, `conclusion.tex`, and
  `discussion.tex`. The omitted members remain an explicit source debt.

The four archive corrections add `source_archive_truncated`,
`structural_reading_incomplete_source`, and `full_paper_structure_not_available`;
their effective status is `tex_partial_readable`. Reader receipts may inspect
the pinned fragments but must not claim complete paper-level structural depth.
The reader now locates a pinned early TAR member without scanning to the broken
EOF; all seven retained members were independently decoded and hash-checked.

Six older archive-only extraction anomalies are otherwise accessible as virtual
TAR members: `2609.11316v1`, `2609.13599v1`, `2609.14435v1`, `2609.14895v1`,
`2609.14904v1`, and `2609.14927v1`. The first paper's
`source/main.tex.gz-extracted` is itself a TAR archive, despite its filename.
Its repeated member is retained as two physical evidence routes, not counted
as two independent mathematical sources.

The ten PDF-only paper identities are `2609.13780v2`, `2609.15346v1`,
`2609.16865v1`, `2609.19245v1`, `2609.20468v1`, `2609.23001v1`,
`2609.23138v1`, `2609.23820v1`, `2609.24505v1`, and unversioned `2609.26202`.
Conversion used isolated `pypdf 6.19.0`, preserving form-feed page boundaries,
conversion metadata, text SHA, and page/line ranges. This is text access, not
visual verification of displayed equations or diagrams.

Forty-nine effective rows have explicitly recorded UTF-8 replacement characters.
Their raw bytes remain pinned. Declared legacy encodings or isolated corrupted
characters require a typed decoding correction or a reading exception; strict
receipt validation must not call a replacement-bearing decoding fully accurate.

## Canonicalization and retained provenance

Select the highest explicit acquired local version, not the latest remote
version or a metadata-only catalog revision. Among paths for that identity,
select the richest usable source deterministically and retain the others.
Exactly 66 unversioned physical paths were resolved by equality of their raw
source-archive SHA with a single explicitly versioned local identity. Similar
titles, latest-version URLs, retrieval time, and guessed `v1` are not enough.

There remain 318 unresolved physical identities: 317 canonical rows, plus the
distinct unversioned `2609.27508` route retained beside its explicit local
version. That route is labeled `unresolved_not_asserted_older`; its version order
is unknown. The other 14 historical rows are explicitly older local versions.
Six rows preserve conflicting/multiple-version metadata-MD hints. No current
classification rewrites older evidence.

Each inventory row has version resolution, title/categories and metadata
origin, source directory, exact source-file refs, asset pins, source status,
aliases, historical-version refs, and exceptional states. Regular files use
SHA of exact raw bytes. Virtual archive files additionally pin the raw archive
and exact member bytes. Every reading ref has a decoded-text SHA, byte count,
line count, reader encoding, and source role. Metadata, Pass 1 derivatives,
packages, bibliography, ancillary material, and generated companions never
become independent mathematical readings merely by being inventoried.

The first canonical inventory contains 5,527 source-file refs: 5,178 primary
TeX, 18 primary PDF, 152 support TeX, 134 figure TeX, 40 author-generated
companions, and five ancillary TeX. C001 adds one primary TeX reference.
These counts include dependencies and physical evidence alternatives; they
are not counts of independent papers, proofs, or training families.

## Effective-inventory instructions and validation

Downstream batch assignment, intake validation, and queries should call:

```python
from september_inventory import load_effective_inventory, read_source_text
rows = load_effective_inventory()
text = read_source_text(rows[0]["source_files"][0])
```

The loader applies adjacent correction JSONL only when its `inventory_sha256`
matches the original frozen bytes, checks correction IDs and paper/base
bindings, limits patches to source-usability fields, and exposes applied
correction IDs and original source-state fields. Pin original inventory,
correction-file digest, and effective-view digest in reader batches. Use
`text.splitlines()` for line anchors; include `archive_member` when present.
Full structural-reading completion is blocked for partial/truncated source
rows even when every available fragment has a valid receipt.

Validation completed: all 3,221 physical paths reconcile; 9,229 distinct raw
asset pins match; 5,638 non-PDF source refs across canonical, aliases, and
history decode with their pinned hashes and line counts; no failures occurred.
Eighteen PDF refs were converted during freezing and their raw PDFs were
rechecked; unchanged conversions were not replayed as a trust ritual. Original
JSONL digests, catalog pin, source-direction pin, and governing protocol pins
still match. Thirteen hostile unit tests pass, including alias/version guards,
raw/decoded hash distinctions, read-only behavior, truncated-member access,
stray-NUL retention, PDF page lines, and correction digest binding.

The pinned database SHA is
`ce63ebf5853d7c841e39a76f355a149f032a1f5da46577fcf06dc9c453e01d83`.
Its WAL was empty. Reads use SQLite `mode=ro&immutable=1`; a nonempty WAL is
explicitly excluded rather than silently ignored, and database digest/stat
changes reject the snapshot. Three recorded sync states remain `in_progress`
(metadata historical, source daily, source backfill); this does not prove a
writer is active, but it forbids treating the live catalog as a timeless freeze.
Any new path, changed source byte, newly acquired member, resolved version, or
decoder change reopens the relevant inventory slice through another append-only
receipt, not a retrospective rewrite.
