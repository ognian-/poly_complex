# Theory285 search — bounded independent reconstruction

Reviewer: the Hodge/cycles agent, not the compression author. Main alone
admits. `automatic_promotions=0`. No author artifact, source mirror, live
search default or receiver was edited during this review.

## Mathematical/source distinction

I checked the versioned primary HTML definition, Theorem4 and Section3.7.4.
Theorem4 bounds uniform ball containment; Section3.7.4 additionally infers
shallow individual-macro nesting from density. Those are different claims.
The powers example attacks the latter inference, while f(s)=s satisfies
Theorem4's linear bound. No probabilistic genericity assumption is supplied
that excludes this deterministic family. This disposition matches the
paper's actual statements, not a reconstructed straw claim.
[Primary source, version1](https://arxiv.org/html/2603.20396v1).

Independently, any proper factorization of a^(2^j) uses only shorter pure-a
words. Their lengths are at most2^(j−1), so the unique two-factor optimum
is the pair of half-length macros, recursively to depthj. Alternating
words contain no eligible nonprimitive factor, so their augmented length
is their primitive length. The proof of f(s)=s is therefore exact for
all s, not evidence inferred from the finite power-chain examples. The
shared DAG has2(j+1) nodes and4j ordered edges, despite2^(j+1) expanded
primitive occurrences at the two roots. Density, depth, uniform expansion
and storage are correctly separated.

The all-degree detection argument is also valid with its stated scope.
Every nonzero word-pair coefficient survives some pair of finite cutoffs;
one cutoff cannot detect e0^N e1. Separation gives uniqueness, while
existence of a compatible limit additionally needs completeness. I checked
the pinned Markarian source at1250–1310: its universal Kummer quotients
explicitly realize reversed words on1 and detect word pairs as both
cutoffs increase. This corroborates a SOURCE-SCOPED representation recipe,
not a supplied representation for the present solid or Hodge receiver.
The analytic KZ theorem and its predecessor references were not audited.

## Exact typed reconstruction and cost accounting

All16 tests passed (11 generic and5 typed). In addition, a separate AST
builder using the registered rule signatures reconstructed all93 literal
templates and matched all91 distinct frozen ASTs. This check did not call
the author's typed_ast/normalize/expand functions. A separate substitution
decoder matched each of the10 compressed CM requests to its literal native
template with the exact supplied raw-object/payload bindings.

Ordered children are never sorted; first-occurrence port numbering preserves
repeated occurrences of the same port. The explicit same-sort swap hostile
fails its unchanged binding fingerprint. Changed payload, changed engine
and erased debt likewise fail the tested macro expansion guards. The
dictionary is a frozen trusted serialization schema, NOT an authenticated
standalone parser for arbitrary attacker-supplied macro definitions; the
fingerprint is not a proof or authorization mechanism. Semantic receiver
guards still require execution after expansion.

Independently recomputed structural costs agree:

| observable | frozen result |
|---|---:|
| historical distinct-AST occurrence cost |365 before and after |
| exposed candidates / admitted dictionary entries |15 /0 |
| supplied one-family reuse, raw occurrence cost |70 |
| encoded uses + definitions/ports/guard schemas |40+12=52 |

These are the DEFINED STRUCTURAL COST UNITS, not measured JSON byte counts,
CPU time or native checker calls. The three-rule one-port template costs7;
its paid macro definition costs7+1+1+3=12, and each of ten uses costs4.
The separate exact-sharing measurements (180 nodes/120 edges/91 roots in
calibration;40 nodes/30 edges/10 roots in reuse) are not substituted into
that occurrence-cost subtraction. In particular52 versus70 is not an
18-unit improvement over the existing shared-DAG backend.

The81 root-contract buckets are a syntactic proxy, not81 independently
generated mathematical families. Earlier field names/design wording using
"families" must be read under this final explicit correction. The10 CM
requests are one parameter family and have zero native checker calls;
no guard debt is discharged. The complete inherited interface corpus is
historical calibration, with no temporal or whole-lineage holdout.

## Runtime pin: an informative rejected rerun, then exact reproduction

The first system-Python test launch lacked SymPy; with the existing package
path, all16 tests passed. Running the typed receipt under system CPython3.14
then correctly rejected the engine digest. ALL source pins still matched,
with87 rules and93 interfaces. The inherited _callable_id includes Python
bytecode, so runtime is part of the engine identity; this was not a source
or semantic engine mutation.

Using the author's original glibc wrapper and conda CPython3.11.15 rebuilt
the ENTIRE parsed typed-result receipt identically, without weakening its
guard or rewriting its context. The wrapper changes the working directory,
so diagnostic receipt paths must be absolute. Reproduction command:

    PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly \
      /home/ogi-agent/.local/bin/glibc-local-run \
      /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python \
      /home/ogi-agent/github/poly_complex/apoly/theory285_compression_typed.py

The review JSON retains the failed environment/runtime/path attempts and
successful reconstruction. The author's append-only runtime note supplies
the exact executable pin. No portability across Python bytecode versions
is claimed; a runtime migration would need a new context/receipt.

## Discovery interpretation and verdict

The first prose dictionary's two function-word macros are correctly retained
as a FAILED semantic proxy. Its ranking uses card payload savings after
globally paid dictionary selection, not receiver-level mathematical
usefulness. No typed bindings exist for those reading cards, so a post-hoc
typed reranking would be fabricated. The three equal-budget reading arms
have the same useful source partial and zero native producers/hard-gate
discharges. Reserved historical Markarian intake is not autonomous retrieval.

Recommend admitting the all-index separator proof, the source-scoped
all-degree detection recipe, the negative reading-panel result and the
precisely scoped reversible serialization measurements. Do not promote
them to a discovery-ranking win, a large-corpus compression result, a
shared-DAG/checker speedup, a learned policy evaluation, or a native bridge.
