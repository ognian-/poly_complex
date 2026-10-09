"""Combine completed actual source/CLI checks without rerunning any recipe."""
from hashlib import sha256
import gzip
import json
from pathlib import Path
import shlex

ROOT = Path(__file__).resolve().parents[4]
BASE = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_text())


def pin(path):
    return dict(path=str(path.relative_to(ROOT)), sha256=sha256(path.read_bytes()).hexdigest())


main_path = BASE / 'activated-receipt-v1.json'
supplement_path = BASE / 'manual-cli/parsed-conclusions-v2.json'
raw_path = BASE / 'manual-cli/raw-receipt-v1.json.gz'
main = read(main_path)
supplement = read(supplement_path)
raw = json.loads(gzip.decompress(raw_path.read_bytes()))
assert main['status'] == supplement['status'] == 'PASS'
assert len(raw['commands']) == 7
assert all(r['exit_code'] == 0 and not r['timed_out'] for r in raw['commands'])
assert supplement['current_command_count'] == 5 and supplement['historical_command_count'] == 2
assert supplement['native_constructor_commands'] == 1
cfg_path = ROOT / 'theory362-search-current-v1.json'
default_path = ROOT / 'search-current.json'
assert cfg_path.read_bytes() == default_path.read_bytes()
config = read(cfg_path)
manual_path = ROOT / 'theory362-search-manual-v1.md'
recipes = [line for line in manual_path.read_text().splitlines()
           if line.startswith('./campaign-code/theory361/run-python.sh ')]
current = [line for line in recipes if ' apoly/theory362_search.py ' in line]
historical = [line for line in recipes if ' apoly/theory361_search.py ' in line]
assert len(current) == 9 and len(historical) == 2
raw_by_literal = {r['literal_shell_command']: r for r in raw['commands']}
prior = [
    (' info', 'cli-info-v1.json', ['info']),
    (" query '0806.1507v2'", 'cli-external-query-v1.json', ['query', '0806.1507v2', '--limit', '4']),
    (' grammar --output-sort RelativeATAndAverageChannel', 'cli-new-grammar-v1.json',
     ['grammar', '--output-sort', 'RelativeATAndAverageChannel', '--limit', '4']),
    (' coordinates --id coord-t362-conic-full-normalized-smith', 'cli-new-coordinate-v1.json',
     ['coordinates', '--id', 'coord-t362-conic-full-normalized-smith', '--limit', '2']),
]
coverage = []
for literal in current + historical:
    is_historical = literal in historical
    if literal in raw_by_literal:
        observed = raw_by_literal[literal]
        coverage.append(dict(documented_argv=shlex.split(literal),
                             executed_argv=observed['argv'], historical=is_historical,
                             literal_argv_used=True, exit_code=observed['exit_code'], status='PASS',
                             raw_transcript=pin(raw_path), raw_label=observed['label']))
    else:
        assert not is_historical
        matches = [row for row in prior if row[0] in literal]
        assert len(matches) == 1
        _, name, args = matches[0]
        output_path = BASE / name
        observed = read(output_path)
        assert observed['backend'] == config['backend'] and observed['data'] == config['data']
        assert observed['configuration']['sha256'] == sha256(cfg_path.read_bytes()).hexdigest()
        assert observed['automatic_promotions'] == 0 and observed['atlas_mutated'] is False
        coverage.append(dict(documented_argv=shlex.split(literal),
                             executed_argv=[str(ROOT / 'campaign-code/theory361/run-python.sh'),
                                            str(ROOT / 'apoly/theory362_search.py'), '--config', str(cfg_path), *args],
                             historical=False, literal_argv_used=False,
                             explicit_config_variant_with_identical_default_bytes=True,
                             exit_code=0, status='PASS', parsed_stdout=pin(output_path),
                             raw_stderr_capture_available=False,
                             receipt_authority='prior parsed CLI output; exact backend/data/config hash checked; no invented raw transcript'))
assert len(coverage) == 11 and all(r['status'] == 'PASS' for r in coverage)
assert sum(r['historical'] for r in coverage) == 2
graph = next(r for r in supplement['conclusions'] if r['label'] == 'current-native-graph')
assert graph['actual_execution_status'] == 'constructed' and graph['checker_calls'] == 1
assert graph['exact_root_expected_output_equal'] is True
source_pin_path = BASE / 'actual-source-pin-map-v1.json'
source_pins = read(source_pin_path)
assert len(source_pins['eager']) == 39 and len(source_pins['configured']) == 32
assert source_pins['all_eager_pins_present_in_backend'] is True
for path, expected in source_pins['eager'].items():
    assert sha256((ROOT / path).read_bytes()).hexdigest() == expected
receipt = dict(schema='Theory362IndependentActualRuntimeClosure-v1', status='PASS',
               authority='independent software guard/current-data review; root mathematical admission remains separate',
               actual_runtime=pin(main_path), manual_supplement=pin(supplement_path),
               manual_raw_supplement=pin(raw_path), actual_source_pin_map=pin(source_pin_path),
               staged_review=pin(BASE / 'staged-receipt-v1.json'),
               configuration_recovery=pin(BASE / 'configuration-recovery-receipt-v1.json'),
               preserved_harness_failure=pin(BASE / 'review-harness-failure-v1.json'),
               activation=pin(ROOT / 'theory362-search-activation-v1.json'),
               current_configuration=pin(default_path), frozen_configuration=pin(cfg_path), manual=pin(manual_path),
               actual_eager_pin_count=39, actual_configured_source_pin_count=32,
               all_eager_pins_match_verified_backend=True,
               actual_current_data_same_backend_publication_configuration=True,
               new_metadata_nodes_visible=80, new_coordinates_visible=3,
               reviewed_external_cards_visible=4, original_question_contexts=63,
               native_rules=420, native_interfaces=432, new_native_rules=0, new_native_interfaces=0,
               source_queries_native_checker_calls=0, source_queries_automatic_promotions=0,
               missing_input_and_source_sort_hostiles='PASS',
               manual_recipe_union=dict(current_recipes=9, historical_recipes=2,
                    exact_literal_calls_with_raw_transcripts=7,
                    previously_run_explicit_config_variants_with_equal_default_bytes=4,
                    coverage=coverage),
               authorized_changed_backend_regression=dict(profile='inherited graph', status='constructed',
                    checker_calls=1, exact_inherited_expected_receipt_equal=True, new_mathematical_result=False),
               automatic_promotions=0, authoritative_data_mutated=False, source_mirror_mutated=False,
               bounds=['Four prior CLI variants retain parsed stdout receipts; stderr bytes were not captured and are not reconstructed.',
                       'Historical commands retain their frozen authority; they do not replace current362.',
                       'The sole positive graph is an authorized changed-backend dispatch regression, with no new mathematical admission.',
                       'Native markings, affine fillings and standing benchmark constructions remain governed by root receiver-local proofs.'])
out = BASE / 'actual-receipt-v1.json'
assert not out.exists()
out.write_text(json.dumps(receipt, indent=2, sort_keys=True) + '\n')
print(json.dumps(dict(status='PASS', receipt=str(out.relative_to(ROOT)), current_manual=9,
                      historical_manual=2, eager_pins=39, source_checker_calls=0, graph_regression_checker_calls=1)))
