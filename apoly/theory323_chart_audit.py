"""Explicit snapshot audit, not a claim that advisory charts call native guards."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
PATHS=('apoly/theory323_search.py','apoly/theory323_source_index.py',
 'apoly/theory323_cache.py','apoly/atlas_search_driver_v3.py',
 'apoly/atlas_search_driver_v2.py','apoly/atlas_search_driver.py',
 'apoly/federated_atlas.py','apoly/persistent_federated_atlas.py')
def build():
 chart=json.loads((ROOT/'theory323-cli-chart-v1.json').read_text())
 assert chart['exit_code']==0 and chart['response']['backend']=='theory323_live_search_current'
 pins={p:file_sha(ROOT/p) for p in PATHS}
 install('theory323-chart-code-audit.json',json_data({'schema':'Theory323ChartCodeAudit-v1',
  'code_pins':pins,'chart_receipt':{'path':'theory323-cli-chart-v1.json','sha256':file_sha(ROOT/'theory323-cli-chart-v1.json')},
  'audit_script':{'path':'apoly/theory323_chart_audit.py','sha256':file_sha(ROOT/'apoly/theory323_chart_audit.py')},
  'scope':'post-run code snapshot checked at publication; not a tamper-proof runtime closure',
  'CLI_chart_invokes_native_service_verifier':False,'future_v3_edits_rejected_by_native_closure':False,
  'authority':'advisory chart, not native mathematical execution','automatic_promotions':0}))
 assert all(file_sha(ROOT/p)==d for p,d in pins.items())
 print('PASS explicit chart code audit; native and advisory boundaries separate')
if __name__=='__main__':build()
