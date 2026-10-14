#!/usr/bin/env python3
"""Read-only actual installed bytes check, separate from boundary fixtures."""
from review_final_continuity_v1 import ROOT,D,read,pin,write
from hashlib import sha256
import json
def main():
 publication=read('theory404-scoped-math-publication-v1.json');old=read('theory403-scoped-math-publication-v1.json');selected=read(D+'root/selected-records-input-v2.json')
 assert publication['automatic_promotions']==0 and publication['scoped_mathematical_records']==89
 assert publication['cumulative_reviewed_records']==2130 and publication['cumulative_scoped']==1885 and publication['cumulative_pending']==245
 assert publication['new_checked_services']==4 and publication['total_checked_services']==220
 assert publication['new_native_interfaces']==publication['new_native_rules']==0
 records=read(publication['records']);assert records['records']==selected['records']
 registry=read(publication['checked_service_registry']);prior=read(old['checked_service_registry'])
 assert registry['services'][:216]==prior['services']and len(registry['services'])==220
 expected={'t404-k3-full40-signed-projective-ideal-constructor','t404-actual-af-resolvent','t404-shared-signed-rational-machine','t404-original-pham-period'}
 assert {r['id']for r in registry['services'][216:]}==expected
 config=read('theory404-search-current-v1.json');assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory404-search-current-v1.json').read_bytes()
 assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory404-search-manual-v1.md').read_bytes()
 assert config['checked_source_services']['manifest']==publication['checked_service_registry']and config['checked_source_services']['services']==220
 assert config['current_written_atlas']==publication['atlas']and config['reviewed_frontier']['manifest']==publication['search_library']
 for k in ('atlas','grammar','coordinates','records','search_library','root_admission','root_input_versions'):read(publication[k])
 scope=read('planning/after-theory404/scope-v1.json');assert scope
 assert (ROOT/D/'execution-scope-v1.json').read_bytes()==(ROOT/D/'root/execution-scope-v1.json').read_bytes()
 alias_qualification=read(D+'root/opening-compatibility-alias-v1.json');assert alias_qualification
 baseline=read('theory404-baseline.json');lp=baseline['ledger_prefix'];ledger=(ROOT/lp['path']).read_bytes()
 assert sha256(ledger[:lp['bytes']]).hexdigest()==lp['sha256']
 appended=[json.loads(line)for line in ledger[lp['bytes']:].splitlines()]
 assert appended and [x['sequence']for x in appended]==list(range(lp['events']+1,lp['events']+1+len(appended)))
 assert all(type(x['automatic_promotions'])is int and x['automatic_promotions']==0 and x.get('full_parent_closed')is not True for x in appended)
 out=dict(schema='Theory404IndependentPublicInstallationReview-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,publication=pin('theory404-scoped-math-publication-v1.json'),selected=pin(D+'root/selected-records-input-v2.json'),config=pin('theory404-search-current-v1.json'),manual=pin('theory404-search-manual-v1.md'),successor=pin('planning/after-theory404/scope-v1.json'),exact_selected_rows_installed=89,reviewed_library=2130,scoped_records=1885,historical_questions=245,inherited_service_prefix_exact=216,new_services=4,total_services=220,new_native_rules=0,new_native_interfaces=0,current_aliases_equal_frozen_campaign_bytes=True,
  opening_compatibility_alias=pin(D+'root/opening-compatibility-alias-v1.json'),opening_alias_exact_bytes=True,
  original_ledger_prefix=lp,original_ledger_bytes_unchanged=True,appended_ledger_events=len(appended),last_ledger_sequence=appended[-1]['sequence'],
  previous_reviews=[pin(D+'review-publication/'+p)for p in ('evidence-review-v1.json','adopted-runtime-review-v1.json','installation-review-v1.json','current-selection-review-v1.json','local-binding-review-v1.json','new-discovery-review-v1.json')],
  limitation='Actual installed immutable records, service prefix and active aliases checked. Runtime command outputs, final clean-tree commit, push and live remote equality are separate required receipts.')
 write(D+'review-publication/public-installation-review-v1.json',out);print(json.dumps(dict(status='PASS-ADVISORY',actual_records=89,actual_services=220,active_aliases_exact=True)))
if __name__=='__main__':main()
