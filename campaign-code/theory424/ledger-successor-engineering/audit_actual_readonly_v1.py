"""Read-only actual logical view; one small receipt, no evidence copying."""
from hashlib import sha256
from pathlib import Path
import argparse
import json
import campaign_ledger_adapter_v1 as adapter


def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(adapter.REPOSITORY)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--manifest-pin', help='Optional exact installed manifest pin JSON')
    parser.add_argument('--output', default='actual-readonly-validation-v1.json')
    args = parser.parse_args()
    out = adapter.HERE / args.output
    adapter.need(out.parent.resolve() == adapter.HERE and not out.exists(), 'New receipt must stay in engineering packet')
    root = adapter.REPOSITORY
    manifest = json.loads(Path(args.manifest_pin).read_bytes()) if args.manifest_pin else None
    installed = (root / adapter.transport.ALIAS).exists()
    handle = adapter.CampaignLedger(root, manifest) if installed or manifest else adapter.CampaignLedger.preview_legacy(root)
    prefix = handle.ledger_prefix()
    digest, size, count = sha256(), 0, 0
    for raw in handle.snapshot.iter_records():
        digest.update(raw);size += len(raw);count += 1
    adapter.need((size,count,digest.hexdigest()) == (prefix['bytes'],prefix['events'],prefix['sha256']), 'Actual streaming view differs')
    scope_path = root/'campaign-code/theory424/root/execution-scope-v1.json'
    scope = json.loads(scope_path.read_bytes())
    handle.verify_prefix(scope['opening_prefix'], scope['opening_event_count'])
    legacy = handle.snapshot.manifest['segments'][0]
    physical = sha256();physical_bytes=0;physical_events=0
    with (root/adapter.transport.LEGACY).open('rb') as stream:
        for raw in stream:
            physical.update(raw);physical_bytes += len(raw);physical_events += 1
    adapter.need((physical_bytes,physical_events,physical.hexdigest()) ==
                 (legacy['bytes'],legacy['events'],legacy['sha256']), 'Frozen physical legacy differs')
    inventory = json.loads((root/'campaign-code/theory424/root/opening/inventory-v1.json').read_bytes())
    packet = json.loads((root/'campaign-code/theory424/review-continuity/advisory-packet-v2.json').read_bytes())
    oldref = inventory['complete_inputs']['source_followups'];newref=packet['source_followups']
    old = json.loads((root/oldref['path']).read_bytes());new=json.loads((root/newref['path']).read_bytes())
    adapter.need(old['source_actions'] == new['source_actions'] and
                 old['additional_source_followups'] == new['additional_source_followups'][:len(old['additional_source_followups'])],
                 'Actual original source prefix differs')
    handle.finish()
    receipt = dict(schema='Theory425CampaignLedgerActualReadOnlyValidation-v1',status='PASS-ADVISORY',
        mode='installed-logical-manifest' if installed or manifest else 'uninstalled-legacy-logical-preview',
        selected_manifest=handle.snapshot.manifest_ref,manifest_installed=installed,
        logical_prefix=prefix,physical_legacy=legacy,actual_scope=pin(scope_path),
        exact_actual424_opening_prefix_verified=True,streamed_events=count,
        literal_legacy_bytes_unchanged=True,global_writes=0,logical_concatenation_materialized=False,
        sources=dict(old=oldref,new=newref,original_literal_count=len(old['source_actions']),
                     original_supplemental_count=len(old['additional_source_followups']),
                     current_supplemental_count=len(new['additional_source_followups']),
                     exact_original_source_prefix_preserved=True,source_growth_admission_inferred=False),
        all_mathematical_and_source_implementation_credit=0,automatic_promotions=0)
    out.write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(status=receipt['status'],mode=receipt['mode'],events=count,bytes=size,receipt=pin(out))))


if __name__ == '__main__':
    main()
