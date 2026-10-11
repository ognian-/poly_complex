"""Validate root's exact versioned input map without mathematical admission."""
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]
MAP = 'campaign-code/theory382/root/input-versions-v1.json'
EXPECTED = {
    'selected_records': 'selected-records-input-v2.json',
    'residual_decisions': 'root-residual-decisions-v2.json',
    'residual_handoff': 'residual-handoff-v2.json',
    'reviewed_mathematics': 'reviewed-mathematics-freeze-v2.json',
    'local_debt_lifecycle': 'local-debt-lifecycle-v2.json',
    'record_assembly': 'record-assembly-input-v3.json',
    'successor_portfolio': 'successor-test-portfolio-v2.json',
}


def validate_input_versions(root=ROOT):
    root = Path(root)
    data = json.loads((root/MAP).read_bytes())
    if not (data.get('schema') == 'Theory382RootInputVersions-v1'
            and data.get('root_adjudicated') is True
            and data.get('automatic_promotions') == 0):
        raise ValueError('Version map lacks exact root authority')
    if set(data['inputs']) != set(EXPECTED):
        raise ValueError('Version map has missing or unexpected input roles')
    for key, name in EXPECTED.items():
        ref = data['inputs'][key]
        path = 'campaign-code/theory382/root/'+name
        if ref['path'] != path:
            raise ValueError('Wrong reviewed input version: '+key)
        raw = (root/path).read_bytes()
        if not (len(raw) == ref['bytes'] and sha256(raw).hexdigest() == ref['sha256']):
            raise ValueError('Versioned root input changed: '+key)
    return data
