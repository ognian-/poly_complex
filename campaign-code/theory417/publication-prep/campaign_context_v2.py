"""Preserve the admitted opening support and aggregate every active component.

The v1 opening/capture semantics remain unchanged. This read-only extension
adds an exact component catalogue so a successor does not mistake the retained
Euler430/440 historical union for the current432/441 aggregate.
"""
from campaign_context_v1 import *
from campaign_context_v1 import load_capture as _frozen_load_capture
from campaign_context_v1 import load_baseline as _frozen_load_baseline
from native_admission_v4 import native_counts_from_config


def load_capture(root=ROOT):
 root=Path(root);capture=_frozen_load_capture(root)
 cfg=read_pinned(root,capture['current_search'])
 counts=native_counts_from_config(cfg,lambda path:json.loads((root/path).read_bytes()),lambda path:exact_pin(root,path))
 require((counts['native_rules'],counts['native_interfaces'])==(capture['native_rules'],capture['native_interfaces']),'Original Source counts changed')
 return dict(capture,**{k:v for k,v in counts.items()if k not in ('native_rules','native_interfaces')},native_component_count_semantics='Exact Source counts plus each separately admitted component once; retained per-component historical aggregate metadata is not the whole current union.')


def load_baseline(root=ROOT):
 baseline=_frozen_load_baseline(root);capture=load_capture(root)
 return dict(baseline,native_extensions=capture['native_extensions'],current_entrypoint_rule_union=capture['current_entrypoint_rule_union'],current_entrypoint_interface_union=capture['current_entrypoint_interface_union'])
