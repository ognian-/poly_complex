# Theory267 — trajectory-origin annotation correction

After full mathematical/native integration validation, root inspected the
exported episode origin counts and found an administrative serializer error:
adding `family_id` to a row before testing membership in the original row list
made that membership test false. All26 v1 episodes were labelled feedback.

The source executions and written analysis correctly distinguish24 frozen
primary requests and two feedback runs. The v2 exporter uses immutable source
IDs and the corrected `theory267-policy-v2.json` has exactly that24/2 split.
Every trajectory field other than `origin_class` is unchanged. Source/search
digests, actions, results, costs, authority and the closed training-readiness
gate are unchanged. No execution or mathematical proof is rerun or invented.

The original export remains frozen. The atlas sidecar
`atlas-deltas/theory267/policy-current.json` names v2 as the current trajectory
export and marks v1's origin labels superseded. Final closure pins this small
post-validation correction separately from the already passed mathematical
and live-search validation. It adds no mathematical atlas record or sample.
