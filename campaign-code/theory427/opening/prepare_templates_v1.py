#!/usr/bin/env python3
"""Write incomplete admission templates; never writes an actual admission."""
import argparse
import json
from transport_v1 import Store, pin, write, OWN, SELF, SOURCE_SCOPE, merge_addenda, CURRENT_CONTRACT_FIELDS


def main(version):
    s = Store()
    old = s.checked(SOURCE_SCOPE)
    registry = pin('campaign-code/theory427/root/mandatory-addenda-registry-v1.json')
    effective = merge_addenda(s, old, registry)
    predecessors = [
        'campaign-code/theory426/root/closure-admission-v1.json',
        'campaign-code/theory426/root/closure-installation-admission-v1.json',
        'campaign-code/theory426/root/logical-closure-installation-v1.json',
        'theory426-closure-v1.json', 'theory426-validation-v1.json',
        'campaign-code/theory426/root/publication-admission-v1.json',
        'campaign-code/theory426/root/publication-installation-admission-v1.json',
        'campaign-code/theory426/root/continuity-admission-v1.json',
        'campaign-code/theory426/root/effort-final-v1.json',
        'campaign-code/theory426/review-publication-continuity/review-v1.json',
        'campaign-code/theory426/review-publication-continuity/postseal-public-review-v1.json',
        'campaign-code/theory426/runtime/public-configuration-review-v1.json',
    ]
    a = dict(schema='Theory427OpeningAdmission-v1', root_adjudicated=False, adjudicated_by=None,
        automatic_promotions=0, implementation=pin(SELF), baseline_commit=None,
        baseline_observation=pin('campaign-code/theory427/root/baseline-observation-v1.json'),
        successor=SOURCE_SCOPE, clean_closure=pin('campaign-code/theory426/actual-clean-closure-v1.json'),
        blind_admission=pin('campaign-code/theory427/root/blind-adjudication-v1.json'),
        prospective_contract=pin('campaign-code/theory427/root/prospective-contract-v1.json'),
        helper_review=None, predecessor_pointer=pin('research-frontier-current.json'),
        predecessor_authority_inputs=[pin(p) for p in predecessors],
        predecessor_clean_push_verified=False, all_complete_successor_obligations_admitted=False,
        mandatory_addenda_registry=registry, mandatory_addenda_complete=False,
        complete_counts=effective['counts'], completed_scoped_operands=42,
        completed_campaigns=[424, 425, 426], goal_complete=False)
    i = dict(schema='Theory427OpeningInstallationAdmission-v1', root_adjudicated=False,
        adjudicated_by=None, automatic_promotions=0, stage=None, implementation=pin(SELF),
        opening_admission=None)
    s.finish()
    return dict(opening=write(OWN + f'admission-template-v{version}.json', a),
        installation=write(OWN + f'installation-admission-template-v{version}.json', i),
        current_contract_fields=CURRENT_CONTRACT_FIELDS)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--version', type=int, default=1)
    print(json.dumps(main(p.parse_args().version), indent=2))
