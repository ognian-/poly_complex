# Work 480 — one frozen Work2 incidence emission

Status: complete. Date: 2026-08-31.

## Outcome

The sole authorized frozen Work2 construction completed once along one
in-memory Work2-48/49/50 parent chain.  It produced a canonical, named JSON
archive rather than an opaque interpreter object:

~~~text
source commit       a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e
archive bytes       9,196,940
archive SHA-256     743345e2e3ce822c4b15ca985b45039eb4ceaa42c2688a115155eaaf1143003b
semantic digest     c14b727dd567b1c3d7251481a3fecc25f66fae56c35b807caf9c1553c9870dbb
successful builds  1
recurring replay   false
~~~

The successful process took 9,933.638 seconds.  The emitter refuses to
overwrite either output, so the old builders are no longer part of the
campaign's ordinary validation path.

## Actual finite substrate

The archive contains the incidence that aggregate Work2 certificates could
not recover:

~~~text
generation profile      0:19, 1:225, 2:656
history vertices        900
disjoint-erasure edges   72
compatible-choice edges 436
all retained edges       508
connected components    392
cycle rank                 0
frontier rows            593
closed connectors        436
preserved side misses    157
~~~

Thus the undirected incidence is a forest: `E - V + components = 0`.  This
is now an observed property of the actual graph, not an inference from old
counts.  Its mathematical consequences are deliberately deferred to later
works so that emission evidence is not confused with theorem promotion.

## Read-only verification

`apoly/frozen_work2_incidence_emission.py` does not import any old Work2
module.  Starting only from the two files, it independently checks:

- exact archive and provenance byte hashes and sizes;
- canonical JSON and the archive's semantic seal;
- frozen commit, tree, certificate, and seven stream commitments;
- contiguous row indices, no dangling incidence, and strict generation;
- the exact compatible/residual frontier partition;
- all history, transport, connector, and residual audit joins;
- generation, family, edge, audit, component, and cycle-rank profiles.

The complete audit payload retains 900 history witnesses, 593 transports,
436 connectors, 59 Work2-49 slides, 44 Work2-49 schemas, seven alternate
slides, and 16 Work2-50 schemas.  Later work consumes this archive only.

~~~text
report  Coh_poly/work480-frozen-work2-incidence-emission/v1
digest  dbf04a25f41b43315575a936e87320e879f66845fe4f494bdac74df0c752217f
~~~

> **Freeze evidence, not ontology.**
