# Theory342 — lossless compact carrier ingress addendum

This is a new implementation addendum, not a rewrite of the committed native
mathematics, its certificate, or its evidence. It addresses the concrete
`ObjectRegistry` raw-input serialization failure encountered by the Theory342
autonomous probes after commit `45f443caddab09d444b6737cf2337b6fbee3e1fe`.
The existing registry admits `len(json.dumps(value)) <= 1,000,000`; its budget
is unchanged. Default JSON escaping makes that serialized character count
also its UTF-8 byte count. This failure is an ingress size guard, not an
obstruction to the native geometric construction.

The untouched native dependencies are:

- `apoly/theory342_overlap.py`, SHA-256
  `1ec7cfb087ba62f625feac453b3bf6269d4d95a041ef4d55dbef72eac9895bd9`;
- `tests/test_theory342_overlap.py`, SHA-256
  `859ccad54e2e892def88c3a2e6e82fe738bb235c76520b68e9be891b287a5dc0`;
- `theory342-overlap.md`, SHA-256
  `5c8b82abca9ba6abf964bc3c6db15ac6df4331e6551b89bf8f9e6ae85568c2a3`;
- `theory342-native-geometry-review.json`, SHA-256
  `7b25e7394ad996b4f5cf5c921eaacd700ccfa4aaad4cb88a43360b52547373bb`.

No old file, manifest, certificate, registry bound, search rule, source record
binding, or mathematical authority is changed by this adapter. Root separately
reviews and versions the runtime connection to it. `automatic_promotions=0`.

## 1. Recipe and exact reconstruction

`apoly/theory342_compact.py` preserves the original input schema
`NativeThreeDimensionalCoverInput`, mode, axes, ordered stage occurrences,
cochain degrees and every cochain coefficient, gauge, expansion budget,
orientation, cover and comparison rules, authority, and every other outer
field. It replaces ONLY `carrier_models` by a tagged dictionary with:

- recipe schema and static generator identifier;
- native schema, baseline and foundation constants;
- the entered axes and ordered stage triples;
- model-occurrence count;
- an ORDERED list containing each occurrence index, actual axes, all four
  native cell counts, and the canonical full-model SHA-256;
- the canonical SHA-256 of the entire ordered full-model occurrence list.

Repeated equal identity models retain separate occurrence entries. A list is
never deduplicated, set-quotiented or reordered. Hashes use the existing native
canonical JSON digest. They are audit data, not evidence of mathematical
admission or authority.

The decoder first runs the old recursive literal guard, excluding bool,
float, tuple and non-string-key aliases BEFORE structural equality. It calls
the statically imported old `fixture` with the original mode, axes, stages,
gauge and budget. That unchanged constructor enforces its old bounded geometry
guards and regenerates all actual full carrier models, including signed
incidences, lifted coordinates, fundamental chains and native ordering.
The adapter constructs the expected recipe from those regenerated full data
and compares the ENTIRE entered recipe exactly. This comparison checks every
key and tag, every occurrence index, count, order and axes triple, all cell
counts, every per-model digest and the ordered-list digest. Missing or extra
recipe fields, stale digests and reordered occurrences reject.

For a full packet, the adapter instead compares the entered full occurrence
list to the regenerated canonical full data exactly. Encoding applies this
same full-data check BEFORE replacing the models. Thus a changed incidence
with a newly forged matching hash cannot be laundered into a valid recipe.
Decoding does not trust supplied foreign models behind a digest: it uses the
complete actual canonical models it has just regenerated. Even a hypothetical
foreign hash collision does not select foreign geometry.

No recipe field is interpreted as a path, module import, network request,
executable expression, search query or source-record binding. The generator
string is an exact checked constant, not uploaded code. There is no filesystem
or network discovery, and no alternate geometry producer.

## 2. Lossless equalities and the old admission boundary

Write C(p) for the full canonical model list produced by the old fixture from
the geometry fields of p, and R(p) for its complete recipe. Encoding E(p)
requires `p.carrier_models = C(p)` and substitutes R(p). Decoding D(q) requires
the full list C(q), or the recipe R(q), and substitutes C(q). All other fields
are copied without normalization or deletion. Both outputs are caller-owned.
Consequently, on packets with canonical carriers,

    D(E(p)) = p,

and on packets with the checked canonical recipe,

    E(D(q)) = q.

These are exact literal-data equalities, not equality of aggregate ranks,
sheet counts or geometric digests. Neither encoder nor decoder is an admission
checker for all remaining scalar fields. Unknown scalar fields and changed
cochain data remain present for the old checker; they are not silently
discarded by a whitelist.

The compact receiver is exactly

    receive_compact(q) = old_native_analyze(D(q)).

The unchanged old analyzer still checks the complete old outer key set,
schema, native carrier equality, immutable conventions, coefficient, degree
and cochain bounds, geometry, authority and zero-promotion guards. Therefore,
for an admitted full packet p,

    receive_compact(E(p)) = old_native_analyze(p)

as complete result dictionaries, including the original full input in the
analysis result. Full packets remain accepted and delegated after their exact
canonical-carrier check. No native sign, cochain jet, primary residual,
secondary proof fibre or tertiary column is dropped from the computation or
its result. Compression adds no mathematical guard discharge.

Importantly, producing a compact fixture or encoding it does NOT call the
native mathematical analyzer. It only reconstructs geometry and its recipe;
the actual comparison checker remains at the normal receiver execution
boundary, with no hidden checker-budget work by the input producer.

## 3. Interface, verification and limits

Exports are `fixture(mode,*args,**kwargs)`, `encode(full_packet)`,
`decode(packet)`, `receive_packet(packet)`, `execute(packet)` and
`certificate()`. Fixture forwards its positional and keyword arguments to
the original fixture and encodes its canonical carriers. The receiver accepts
either the checked compact form or the original full form. Analyze and execute
alias the receiver. Certificate delegates directly to the UNCHANGED native
certificate, without changing its schema or contents. The three modes and
the input/output sort names are unchanged.

The compact tests use the actual unchanged ObjectRegistry, verify all three
mode inputs below its limit, exact roundtrips, complete full-versus-compact
result equality, arbitrary admitted cochains and nondefault degrees, repeated
identity occurrences, caller-owned detachment, unchanged certificate
delegation, and attacks on digests, counts, order, axes, tags, nested extra
fields, booleans/floats/tuples, removed occurrences, forged matching hashes
over changed geometry, unknown outer fields and old coefficient/cochain guards.

The first full adapter run passed all ten tests in 54.762 seconds with the
absolute Sage10.9 Python/glibc launcher. An independent read-only ingress
review verified the actual boundary: serialized sizes 999,998, 999,999 and
1,000,000 are admitted, while 1,000,001 rejects. Original default fixture sizes
were 1,381,857 (`graded-transfer`), 1,377,852 (`tertiary-comparison`) and
1,377,283 (`fold-fibres`); full carrier data alone were 1,371,177. Hence merely
switching to canonical JSON separators would not fix the original ingress.

Measured compact default inputs, using the actual registry serializer:

| Mode | Original full bytes | Compact bytes |
|---|---:|---:|
| graded-transfer | 1,381,857 | 11,848 |
| tertiary-comparison | 1,377,852 | 7,843 |
| fold-fibres | 1,377,283 | 7,274 |

A fresh independent read-only codec review rejected 36 of 36 hostile
variants, including injected generator text, changed native pins, self-
consistent forged hashes over altered full data, repeated-identity occurrence
reordering and old scalar/cochain guards. It separately checked caller-owned
detachment and spied on forwarding: the whole expanded packet, including
unknown hostile outer fields, reaches the old analyzer without filtering.
Replacing the analyzer temporarily by a throwing sentinel confirmed that
fixture generation and codec roundtrips do not invoke that mathematical
checker. These were process-local tests, not persistent changes to old code.

An additional maximal-pilot stress used axes (4,4,4), the degree-eight
three-axis tower plus an identity fourth stage, p=q=2 and extreme legal
cochain values 64/-64. It retained all five occurrences, including repeated
equal final meshes; full serialization was 5,110,199 bytes, compact 36,216.
The exact roundtrip and unchanged-registry admission both passed. This
stress remains within the old bounds and is not a bound enlargement.

This addendum changes a representation of an already fixed, reproducible
finite input family. It does not widen the mesh, stage, coefficient, cochain,
gauge, route or registry bounds; supply missing algebraic-cycle producers;
turn source proximity into a record binding; or promote the native
mathematical authority. Any versioned runtime using it must pin both the
unchanged native dependency and this separately reviewed adapter.
