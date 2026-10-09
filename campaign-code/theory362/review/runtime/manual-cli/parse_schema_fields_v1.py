"""Parse the frozen raw CLI receipt; never invoke a repository service."""
import gzip
from hashlib import sha256
import json
from pathlib import Path


OWN = Path(__file__).resolve().parent
RAW = OWN / 'raw-receipt-v1.json.gz'
OUT = OWN / 'schema-specific-conclusions-v1.json'
CONSOLIDATED = OWN / 'parsed-conclusions-v2.json'
ADVISORY = OWN / 'advisory-v2.md'
assert not any(path.exists() for path in [OUT, CONSOLIDATED, ADVISORY])
raw = json.loads(gzip.decompress(RAW.read_bytes()))
packets = {row['label']: json.loads(row['stdout']) for row in raw['commands']}
interfaces = packets['current-interfaces']['result']
mechanisms = packets['current-mechanisms']['result']
metadata = {
    label: packets[label]['result']['metadata']
    for label in ['current-conic-query', 'current-chiral-query']}
checks = [
    dict(name='supplied graph interface appears under actual matched_interfaces schema',
         status='PASS' if 'actual-root-curve-graph-cycle' in interfaces.get('matched_interfaces', []) else 'FAIL'),
    dict(name='interfaces is planning only with zero checker calls',
         status='PASS' if interfaces.get('checker_calls') == 0 else 'FAIL'),
    dict(name='mechanisms reports literal documented round with zero promotions',
         status='PASS' if mechanisms.get('round_id') == 'T362.documented-recipe'
         and type(mechanisms.get('automatic_promotions')) is int
         and mechanisms['automatic_promotions'] == 0 else 'FAIL'),
    dict(name='inherited proposal-service reviewed contract count remains56',
         status='PASS' if any(row.get('service') == 'contract-proposal'
                             and row.get('visibility', {}).get('reviewed_contracts') == 56
                             for row in mechanisms.get('services', [])) else 'FAIL'),
    dict(name='both literal current metadata queries return bounded advisory portfolios',
         status='PASS' if all(0 < len(row.get('portfolio', [])) <= 4
                              and all(card.get('automatic_promotions') == 0
                                      and card.get('executable') is False
                                      for card in row['portfolio']) for row in metadata.values()) else 'FAIL'),
]
result = dict(
    schema='Theory362DocumentedCliSchemaFields-v1',
    authority='advisory parsing of already frozen raw outputs; no additional service execution',
    automatic_promotions=0,
    raw_receipt=dict(path=str(RAW), sha256=sha256(RAW.read_bytes()).hexdigest()),
    interpretation_note='The initial compact parser included generic matches_count/matched_before_cap fields for interfaces. '
    'Those fields are absent from this command schema. Use matched_interfaces and sort_matching_combinations_before_cap below.',
    interfaces=dict(output_sort=interfaces.get('output_sort'),
                    matched_interfaces=interfaces.get('matched_interfaces'),
                    sort_matching_combinations_before_cap=interfaces.get('sort_matching_combinations_before_cap'),
                    checker_calls=interfaces.get('checker_calls'),
                    request_count=len(interfaces.get('requests', []))),
    mechanisms=dict(round_id=mechanisms.get('round_id'), candidate_count=mechanisms.get('candidate_count'),
                    candidate_families=mechanisms.get('candidate_families'),
                    portfolio_count=len(mechanisms.get('portfolio', [])),
                    portfolio_ids=[row.get('id') for row in mechanisms.get('portfolio', [])],
                    role_boundary=mechanisms.get('role_boundary'), services=mechanisms.get('services')),
    query_metadata={label: dict(before_cap=row.get('before_cap'), portfolio_count=len(row.get('portfolio', [])),
                                portfolio_ids=[card.get('id') for card in row.get('portfolio', [])],
                                authority=row.get('authority')) for label, row in metadata.items()},
    checks=checks, status='PASS' if all(row['status'] == 'PASS' for row in checks) else 'FAIL')
with OUT.open('x') as stream:
    stream.write(json.dumps(result, indent=2, sort_keys=True) + '\n')
consolidated = json.loads((OWN / 'parsed-conclusions-v1.json').read_text())
consolidated['schema'] = 'Theory362DocumentedCliSupplementConclusions-v2'
consolidated['prior_parsed_receipt_preserved'] = 'parsed-conclusions-v1.json'
consolidated['schema_interpretation_correction'] = result['interpretation_note']
consolidated['schema_parser'] = dict(path=str(Path(__file__)), sha256=sha256(Path(__file__).read_bytes()).hexdigest())
consolidated['checks'].extend(checks)
for row in consolidated['conclusions']:
    if row['label'] == 'current-interfaces':
        row.pop('matched_before_cap', None)
        row.pop('matches_count', None)
        row.update(result['interfaces'])
    elif row['label'] == 'current-mechanisms':
        row.update(result['mechanisms'])
    elif row['label'] in result['query_metadata']:
        row.update(metadata=result['query_metadata'][row['label']])
consolidated['status'] = 'PASS' if all(row['status'] == 'PASS' for row in consolidated['checks']) else 'FAIL'
with CONSOLIDATED.open('x') as stream:
    stream.write(json.dumps(consolidated, indent=2, sort_keys=True) + '\n')
graph = next(row for row in consolidated['conclusions'] if row['label'] == 'current-native-graph')
ADVISORY.write_text(
    '# Theory362 documented CLI supplement\n\n'
    f"Status: **{consolidated['status']}**, {len(consolidated['checks'])} bounded software checks. "
    'Seven exact literal manual commands ran: five current362 and two historical361 commands. '
    'Their exact argv, stdout, stderr, exit codes and timings are frozen in the compressed raw receipt.\n\n'
    f"The inherited supplied graph returned actual `{graph.get('actual_execution_status')}` with "
    f"`checker_calls={graph.get('checker_calls')}`, and its exact output equals the inherited root expected receipt. "
    'The accepted-status list was not used to infer construction. This sole positive run is the root-authorized changed-backend dispatch regression; '
    'it establishes no new mathematics or promotion.\n\n'
    f"The supplied interface command reports `{result['interfaces']['matched_interfaces']}` and zero checker calls. "
    f"The mechanism round reports {result['mechanisms']['candidate_count']} candidate(s) under the inherited56-contract service, "
    'with zero promotions. Both literal query metadata portfolios remain advisory. Historical commands retain their matching frozen configurations.\n\n'
    'The generic interface-count interpretation in the initial compact parser was corrected by parsing the actual matched_interfaces schema; '
    'the first parsed receipt is preserved and no CLI command was repeated. All observed config/manual/input/state pins are unchanged.\n\n'
    '[Raw receipt](raw-receipt-v1.json.gz) · [Consolidated conclusions](parsed-conclusions-v2.json) · '
    '[Execution harness](documented_cli_review_v1.py) · [Schema parser](parse_schema_fields_v1.py)\n')
print(json.dumps(dict(event='SCHEMA_PARSE_COMPLETE', status=result['status'],
                      checks=len(checks), consolidated_status=consolidated['status'],
                      consolidated_checks=len(consolidated['checks']), interfaces=result['interfaces'],
                      mechanisms={key: result['mechanisms'][key] for key in ['round_id', 'candidate_count', 'portfolio_count']},
                      failed_checks=[row['name'] for row in checks if row['status'] != 'PASS'])))
raise SystemExit(0 if consolidated['status'] == 'PASS' else 1)
