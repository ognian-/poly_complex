"""Final current-pin records; preserve preliminary policy exports append-only."""
import theory331_records as draft
from theory257_adjudication import ROOT,install,json_data
def build():
 original_read=draft.read;original_install=draft.install
 names={'theory331-native-probes-v1.json':'theory331-native-probes-v2.json',
        'theory331-policy.json':'theory331-policy-v2.json',
        'theory331-trajectories.jsonl':'theory331-trajectories-v2.jsonl',
        'theory331-mechanism-contracts.json':'theory331-mechanism-contracts-v2.json',
        'theory331-publication-spec-v1.json':'theory331-publication-spec-v2.json'}
 original_pin=draft.pin
 def final_install(path,data):
  if path in names and path.endswith('.json'):
   import json
   obj=json.loads(data)
   if path in ('theory331-policy.json','theory331-mechanism-contracts.json'):
    obj['historical_preliminary_receipt']=original_pin(path)
   data=json_data(obj)
  return install(names.get(path,path),data)
 draft.read=lambda p:original_read(names.get(p,p))
 draft.pin=lambda p:original_pin(names.get(p,p))
 draft.install=final_install
 try:draft.build()
 finally:draft.read=original_read;draft.pin=original_pin;draft.install=original_install
if __name__=='__main__':build()
