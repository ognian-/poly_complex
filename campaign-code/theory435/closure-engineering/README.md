# Theory435 closure staging

`stage_closure_v1.py` consumes an actual root-approved evidence plan. It stages
the complete canonical ledger suffix and successor, then runs the reviewed
Theory435 v2 closure gate. It has no installation command and writes only below
this directory. Root remains responsible for mathematical adjudication,
installation and authoritative pointer publication.

Copy `root-plan-template-v1.json` to a root-owned plan. Replace every `REQUIRED:`
string, fill the evidence lists with existing exact `path`/`bytes`/`sha256` pins,
set `approved` to true and `template_only` to false. The four attempts require
their actual result, next action, evidence, atlas disposition and pins for search,
source mechanisms, publication and root adjudication. Published dispositions
also require actual record IDs. The new question requires existing origin pins
and explicit watched input names. The effort object uses the hardened v2 gate
contract, including its rationale, exclusions and evidence.

```sh
python3 -B campaign-code/theory435/closure-engineering/stage_closure_v1.py \
  --plan campaign-code/theory435/root/closure-plan-v1.json
```

The builder accepts only the installed manifest 22 opening at event 6041 and
stages these six events:

1. Register `paper-detour-octic-orbit-lattice-marking` as pending.
2. Record the root plan's consolidated producer/guard changes.
3. Attempt K3 as partial.
4. Close the exact octic nonvanishing question, handing off the new orbit question.
5. Attempt curved-octic effective reconstruction as partial.
6. Attempt the orbit question as partial.

The four final attempts explicitly declare no additional changes beyond the
consolidated event. Every deferred commitment retains all original fields except
canonical `revisit_after` metadata. The complete successor conserves 278 pending
questions: three active unfinished questions and 275 deferred questions. Its
watch handoff includes every affected deferred question. The completed exact
octic question remains in ledger history with its residual link.

Output defaults to `staged-v1/`: six-event suffix, staged ledger segment/manifest,
manifest pin, executed detour scope, complete successor conservation/execution
scopes, closure-gate receipt and a pinned staging manifest. Files are immutable
within an output directory: an exact rerun is accepted, differing content requires
a new `--output-dir` child. A failed gate can leave unadmitted staging files but
cannot write a successful staging manifest or change the installed ledger.

The successor is a complete handoff, not an executable successor opening under
the Theory435-only gate. A new reviewed continuation gate is required before the
successor campaign runs. No whole-frontier execution, broad-parent closure,
user paper acceptance or detour exit is asserted.
