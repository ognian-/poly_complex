# Theory342 — durable lossless probe-source storage

The completed48-test/four-kernel/21-CLI validation has119 source pins. One
source, `theory342-native-probes.json`, is approximately190 MiB because the
rich recorder repeats full supplied plans, declarations and native map data.
Its original bytes, mathematical contents, source hash and validation record
are unchanged. It is not inserted as an oversized Git blob.

Instead, `theory342-probe-source-archive.json` maps that exact canonical path
and SHA-256 to the committed deterministic gzip
`validation-captures/theory342/native-probes.json.gz`. Decompression is checked
byte-for-byte against the original. The canonical JSON remains a local
ignored recovery cache, not an uncommitted mathematical input: all its bytes
are present losslessly in the committed archive. This is storage adaptation,
not a new theorem, new origin family or rewritten validation.

On a fresh checkout, restore it before replaying the campaign evidence:

```bash
python apoly/theory342_archive.py restore
```

Current atlas search does not require this recovery cache; its entrypoint,
native service pins and examples are separately committed. The archival
check `python apoly/theory342_archive.py committed` compares all119 validation
source pins with HEAD:118 direct Git blobs and one exactly decompressed Git
archive. It also verifies the archive manifest, archive and validation receipt
against committed bytes. Closure follows this publication check. No old
history or evidence is rewritten, and no information is dropped.
