"""Append-only clarifications from the fresh read-only delivery preflight."""
import json
from collections import Counter
from theory257_adjudication import ROOT,file_sha,install,json_data
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def read(p):return json.loads((ROOT/p).read_text())

def build():
    native=read('theory343-native-probes.json')
    statuses=Counter(x['probe']['status'] for x in native['hostiles'])
    assert statuses=={'no-certificate':4,'budget-stop':4}
    policy=dict(schema='Theory343PolicyClarification-v1',superseded_label=pin('theory343-policy.json'),
        hostile_or_budget_controls=8,guard_rejected_executions=4,zero_checker_budget_stops=4,
        raw_episodes=21,origin_group_count=4,training_enabled=False,RL_enabled=False,
        effective_sample_size=None,learned_holdout_or_gain_claims=False,automatic_promotions=0,
        explanation='The original aggregate field deterministic_hostile_rejections includes budget stops;the two outcomes are different and now explicitly separated.')
    install('theory343-policy-clarification.json',json_data(policy))
    halo=read('theory343-conditioned-halo.json');lie=next(c for c in halo['clients'] if c['client_id']=='discrete-lie')
    new=dict(schema='Theory343ConditionedTriggerClarification-v1',original=pin('theory343-conditioned-halo.json'),
        original_inherited_trigger=lie['typed_trigger_outcome'],
        current_trigger='New finite congruence-graph signed equivariant chain injection;no global lattice/building/apartment/ambient-extension trigger supplied.',
        route_change_class='unchanged at standing hard-gate receiver',hard_gate_status='unchanged-open',
        all_fifteen_hard_gates_remain_open=True,proof=pin('theory343-cross.md'),automatic_promotions=0)
    install('theory343-conditioned-trigger-clarification.json',json_data(new))
    source=read('theory343-corpus-reader.json')['sources'][2]['metadata_json']
    assert file_sha(ROOT/source['path'])==source['sha256']
    metadata=read(source['path']);assert metadata['id']=='2609.24248v1' and metadata['version']==1
    install('theory343-source-audit-supplement.json',json_data(dict(schema='Theory343SourceAuditSupplement-v1',
        original=pin('theory343-source-audit.json'),additional_direct_pin=source,
        root_genuinely_read=True,total_direct_file_pins=10,whole_paper_endorsements=0,
        explanation='The original9-file audit transitively pinned this version metadata through the reader;it is now also checked directly.',automatic_promotions=0)))
    install('theory343-delivery-audit.json',json_data(dict(schema='Theory343DeliveryAudit-v1',
        preflight='fresh read-only delivery subagent;no old mathematical replay or automatic promotion',
        clarifications=[pin('theory343-policy-clarification.json'),pin('theory343-conditioned-trigger-clarification.json'),pin('theory343-source-audit-supplement.json')],
        mathematical_results_changed=False,substantive_blocker_found=False,
        initial_serializer_stop='metadata key arxiv_id absent;corrected to literal id/version;no source or old artifact overwritten',
        fully_corrected_native_cross_guard=pin('theory343-cross-review.json'),automatic_promotions=0)))
    print('PASS append-only delivery clarifications',statuses,flush=True)

if __name__=='__main__':build()
