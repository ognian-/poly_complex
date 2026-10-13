# Current engineering revision: exact frozen blind packet

Use `candidate-plan-v2.json` and `install_candidates_v2.py`. The prior sealed
engineering candidates remain unchanged. This revision routes preflight to the
actual frozen `campaign-code/theory397/blind/advisory-packet-v1.json`; its existing
namespace declaration and root adjudication already pin that exact path. No
packet is copied, aliased, renamed, or rewritten.

The five additive revisions are `preflight_v6.py`,
`publish_scoped_math_v11.py`, `assemble_records_v13.py`,
`finalize_continuity_v8.py`, and `run_publication_v16.py`. The accepted
`assemble_authorized_inputs_v2.py`, `finish_campaign_v7.py`, and shared exact
completion helper remain byte-identical. All mathematical and partition
semantics described in the earlier README remain unchanged.

Eight additional controls pass, including the actual 27 blind evidence pins,
rejection of the guessed filename or substituted alias, modified digests,
missing dependencies, inferred namespaces, and the 14-role successor engine.
Every file pinned by the previous seal remains unchanged.

After independent publication review passes, root installs code with:

```sh
python3 -B campaign-code/theory397/closure-extension/install_candidates_v2.py --apply --root-authorized
```

The input serializer command is unchanged. Use the revised publication runner:

```sh
python3 -B campaign-code/theory397/publication-prep/run_publication_v16.py all
```

The root closure command remains `publication-engineering/finish_campaign_v7.py`.
For the later actual clean successor capture, use:

```sh
python3 -B campaign-code/theory397/closure-extension/transition_exact_closure_v2.py plan --campaign 398
python3 -B campaign-code/theory397/closure-extension/transition_exact_closure_v2.py capture --campaign 398
```

Plan and preview do not install authority. The second command still requires
actual clean closure, committed documentary evidence, and the verified push.
This lane has performed none of those actions.
