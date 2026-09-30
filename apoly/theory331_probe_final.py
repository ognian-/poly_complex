"""Current-byte rerun; preserve the preliminary receipt after EOF restoration."""
import json
import theory331_probe as draft
from theory257_adjudication import install,json_data,ROOT,file_sha
def build():
 original=draft.install
 def final_install(path,data):
  if path=='theory331-native-probes-v1.json':
   path='theory331-native-probes-v2.json';obj=json.loads(data)
   obj.update(schema='Theory331NativeProbes-v2',historical_preliminary_receipt={
    'path':'theory331-native-probes-v1.json','sha256':file_sha(ROOT/'theory331-native-probes-v1.json')},
    receipt_revision_reason='restore reviewed trailing blank line after patch tool normalized EOF; mathematical inputs/results unchanged',
    preliminary_service_snapshot={'path':'apoly/history/theory331_services-probe-v1.py','sha256':file_sha(ROOT/'apoly/history/theory331_services-probe-v1.py')})
   data=json_data(obj)
  return install(path,data)
 draft.install=final_install
 try:draft.build()
 finally:draft.install=original
if __name__=='__main__':build()
