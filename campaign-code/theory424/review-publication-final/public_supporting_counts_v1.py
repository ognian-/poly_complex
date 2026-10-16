"""Observe actual417 supporting engine and validate admitted union metadata.

The inherited Source engine is not reconstructed. Its427/439 counts are pinned
inherited metadata; the four root-admitted extension rule/interface sets are
verified against their actual implementations and admission evidence.
"""
from pathlib import Path
from hashlib import sha256
import json,sys
R=Path(__file__).resolve().parents[3];sys.path[:0]=[str(R/'apoly'),str(R/'campaign-code/theory417/runtime')]
import current_atlas_search_417 as router
from reviewed_frontier_qualified import checked_read
cfg=json.loads((R/'theory424-search-current-v1.json').read_bytes())
prior=json.loads((R/'theory423-search-current-v1.json').read_bytes())
modules=[router.previous.previous.previous,router.previous.previous,router.previous,router]
keys=['native_composition_extension','native_recorder_principal_extension','native_recorder_continuation_extension','native_principal_product_extension']
assert all(cfg[k]==prior[k]for k in keys)
admissions=[m.extension(cfg)for m in modules]
assert all(admissions)
inherited=cfg['inherited_frozen_Source_configuration'];checked_read(R,inherited)
spec=cfg[keys[0]];base=(spec['inherited_native_rules'],spec['inherited_native_interfaces']);assert base==(427,439)
rule_sets=[d['rules']for d in admissions];interface_sets=[d['interfaces']for d in admissions]
assert len({x for rows in rule_sets for x in rows})==sum(map(len,rule_sets))
assert len({x for rows in interface_sets for x in rows})==sum(map(len,interface_sets))
union=(base[0]+sum(map(len,rule_sets)),base[1]+sum(map(len,interface_sets)));assert union==(436,443)
given=json.loads((R/'campaign-code/theory417/runtime/native/public-ready-given-v2.json').read_bytes())
e=router.component(admissions[-1]).engine(given);router.verify_engine(e,admissions[-1])
assert (len(e._rules),len(e._interfaces))==(24,33)
print(json.dumps(dict(schema='Theory424ObservedSupportingNativeCounts-v1',status='PASS',component='PrincipalProduct417',rules=len(e._rules),interfaces=len(e._interfaces),contract=e._rules_digest,checker_calls=0,automatic_promotions=0,inherited_Source_rules=base[0],inherited_Source_interfaces=base[1],current_entrypoint_rule_union=union[0],current_entrypoint_interface_union=union[1],inherited_Source_engine_reconstructed=False,inherited_Source_count_provenance='Exact unchanged configuration and native admission metadata; historical Source info not rerun.',inherited_frozen_Source_configuration=inherited,admissions=[cfg[k]['admission']for k in keys]),sort_keys=True))
