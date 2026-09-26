# Theory277 retained pre-execution native-goal defect

After the first search freeze and during the unchanged retrieval experiment,
static inspection found that the independent goal in
`theory277-search-probe-inputs.json` permits only `constructed`. The native
`InterfaceSpec` default is `constructed, obstructed`, and
`theory261_live_search.py:run` requires literal equality between that complete
translated goal and the independently supplied goal. The original goal
would therefore be refused before a checker, even for valid Q inputs.

This is an interface-contract defect, not a mathematical obstruction or
observed native outcome. No native call was made. The original code, inputs,
freeze and search comparison are retained unchanged. A supplemental probe
freeze changes only the allowed-status declaration to the reviewed literal
contract and uses a lifecycle/event writer that retains exceptions. Actual
successful cases must still return `constructed`; accepting the interface's
`obstructed` status does not relabel obstruction as success.

The new frozen inputs, expected ranks, detector, coefficient hostile,
zero-budget hostile, exposure gate and per-arm quotas are identical. Source
selection, query wording and policy are not changed. This correction was
reported to main before native execution, and is not outcome-driven retuning.
`automatic_promotions=0`.
