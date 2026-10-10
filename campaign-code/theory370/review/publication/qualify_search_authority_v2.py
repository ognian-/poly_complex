"""Correct only the overstrict v1 assumption about the limited Lean kernel.

Actual successful search observations are retained; no command is replayed.
"""
import json
from check_search_v1 import ROOT, OUT, canonical, pin, load, check, visit, freeze, CHECKS, ERRORS, PINS

previous_path='campaign-code/theory370/review/publication/search-integration-receipt-v1.json'
previous=load(previous_path)
check(previous['errors']==['all cumulative records retain nonnative and broad-parent boundaries'],
      'v1 only overstrict formal-flag assumption failed')
visit(previous)
cfg=load('theory370-search-current-v1.json')
manifest=load(cfg['reviewed_frontier']['manifest']['path'])
records=[r for lib in manifest['libraries'] for r in load(lib['records']['path'])['records']]
check(all(r['automatic_promotions']==0 and r['semantic_executable'] is False and r['native_ports']==0
          and r['native_input_inferred'] is False and r['receiver_scope_binding'] is False
          and r['full_parent_closed'] is False for r in records),
      'all124 retain zero promotion native inference and broad closure')
formal=[r for r in records if r['formal_verification_claimed']]
check(len(formal)==1 and formal[0]['id']=='t370-real-EML-limited-Lean-kernel'
      and formal[0]['authority_class']=='kernel-checked-limited-real-kernel'
      and formal[0]['guards']==['Only the stated kernel, not whole1198nodeDAG, clock,Gamma,Hodge or PDE.'],
      'single formal flag confined to explicit limited real kernel')
visit(formal)
check(all(r['status']=='PASS' for r in previous['actual_literal_manual_recipes']),
      'all7 actual literal recipes retained without replay')
check(previous['counts']['actual_new_queries']==62 and previous['counts']['actual_parent_queries']==63,
      'all62new and63parent successful actual probes retained')
report=dict(schema='Theory370IndependentCurrentSearchIntegration-v2',
    status='BOUNDED-PASS' if not ERRORS else 'FAIL',checks=CHECKS,errors=ERRORS,
    counts=previous['counts'],corrected_assumption='The v1 checker assumed every formal flag false. A true limited Lean kernel flag is permitted under its exact root admitted guard; no native cast follows.',
    previous_failed_receipt=pin(previous_path),historical_failure_preserved=True,
    actual_new_addresses=previous['actual_new_addresses'],actual_parent_addresses=previous['actual_parent_addresses'],
    actual_literal_manual_recipes=previous['actual_literal_manual_recipes'],
    current_config=previous['current_config'],current_manual=previous['current_manual'],
    cumulative_library=previous['cumulative_library'],formal_record_id=formal[0]['id'],
    commands_replayed=False,heavy_Source_replayed=False,Source_instances=0,native_checker_calls=0,
    automatic_promotions=0,atlas_mutations=0,
    authority='Independent current-search integration receipt; mathematical and formal authority remain exactly record-scoped.')
ref=freeze('search-integration-receipt-v2.json',report)
print(json.dumps(dict(status=report['status'],errors=ERRORS,receipt=ref),indent=2))
