"""Route seven root-authorized roles through exact, confined versioned pins.

Positive later integer versions require a new root-adjudicated map and review;
choosing a filename never admits its contents. Historical maps stay historical.
"""
from hashlib import sha256
from pathlib import Path
import json
import re

ROOT = next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
CAMPAIGN = 424
MAP = f'campaign-code/theory{CAMPAIGN}/root/input-versions-v1.json'
ROLE_STEMS = {
    'selected_records': 'selected-records-input',
    'residual_decisions': 'root-residual-decisions',
    'residual_handoff': 'residual-handoff',
    'reviewed_mathematics': 'reviewed-mathematics-freeze',
    'local_debt_lifecycle': 'local-debt-lifecycle',
    'record_assembly': 'record-assembly-input',
    'successor_portfolio': 'successor-test-portfolio',
}
MINIMUM_VERSIONS = {role: 1 for role in ROLE_STEMS}


def conventional_paths():
    """Missing-input guidance only; execution always requires the map."""
    return {role: f'campaign-code/theory{CAMPAIGN}/root/{stem}-v{MINIMUM_VERSIONS[role]}.json'
            for role, stem in ROLE_STEMS.items()}


def validate_role_map(data, root=ROOT, campaign=CAMPAIGN, minimum_versions=None):
    root = Path(root).resolve()
    minimum_versions = MINIMUM_VERSIONS if minimum_versions is None else minimum_versions
    if not (data.get('schema') == f'Theory{campaign}RootInputVersions-v1'
            and data.get('root_adjudicated') is True
            and type(data.get('automatic_promotions')) is int
            and data['automatic_promotions'] == 0):
        raise ValueError('Version map lacks exact root authority')
    if set(data.get('inputs', {})) != set(ROLE_STEMS):
        raise ValueError('Version map has missing or unexpected input roles')
    prefix = f'campaign-code/theory{campaign}/root/'
    directory = root / prefix
    if directory.is_symlink() or directory.resolve() != directory:
        raise ValueError('Versioned root directory must be literal and confined')
    for role, stem in ROLE_STEMS.items():
        ref = data['inputs'][role]
        if not isinstance(ref, dict) or set(ref) != {'path', 'bytes', 'sha256'}:
            raise ValueError('Malformed exact input pin: ' + role)
        path = ref['path']
        match = re.fullmatch(re.escape(prefix + stem) + r'-v([1-9][0-9]*)\.json', path)
        if match is None or int(match[1]) < minimum_versions[role]:
            raise ValueError('Wrong input role, root or version: ' + role)
        if (type(ref['bytes']) is not int or not 0 < ref['bytes'] < 100_000_000
                or not isinstance(ref['sha256'], str)
                or re.fullmatch(r'[0-9a-f]{64}', ref['sha256']) is None):
            raise ValueError('Invalid input digest or byte count: ' + role)
        file = root / path
        if file.is_symlink() or file.resolve().parent != directory:
            raise ValueError('Versioned input escapes campaign root: ' + role)
        raw = file.read_bytes()
        if len(raw) != ref['bytes'] or sha256(raw).hexdigest() != ref['sha256']:
            raise ValueError('Versioned root input changed: ' + role)
        item = json.loads(raw)
        if type(item.get('automatic_promotions')) is not int or item['automatic_promotions'] != 0:
            raise ValueError('Versioned input permits automatic promotion: ' + role)
        if role in {'selected_records', 'residual_decisions', 'reviewed_mathematics',
                    'record_assembly', 'successor_portfolio'} and item.get('root_adjudicated') is not True:
            raise ValueError('Versioned input lacks root adjudication: ' + role)
        if role == 'local_debt_lifecycle' and item.get('adjudicated_by') != 'root':
            raise ValueError('Lifecycle lacks root adjudication')
    return data


def validate_input_versions(root=ROOT):
    root = Path(root).resolve()
    path = root / MAP
    if path.is_symlink() or path.resolve() != path:
        raise ValueError('Version map must be literal and confined to campaign root')
    return validate_role_map(json.loads(path.read_bytes()), root)


def input_path(role, root=ROOT):
    if role not in ROLE_STEMS:
        raise ValueError('Unknown versioned input role: ' + str(role))
    return validate_input_versions(root)['inputs'][role]['path']
