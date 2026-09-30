"""Final publication references; the mathematical inventory is unchanged."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
def final_spec():
 s=deepcopy(json.loads((ROOT/'theory331-publication-spec-v1.json').read_text()))
 for c in s['components']:
  if c[0]=='search':c[3]='theory331-native-probes-v2.json'
  if c[0]=='policy':c[3]='theory331-policy-v2.json'
 s.update(schema='Theory331PublicationSpec-v2',historical_specification={'path':'theory331-publication-spec-v1.json','sha256':file_sha(ROOT/'theory331-publication-spec-v1.json')},
  revision='current-byte execution receipt and grouped policy export; mathematical scope unchanged')
 return s
def build():install('theory331-publication-spec-v2.json',json_data(final_spec()))
if __name__=='__main__':build()
