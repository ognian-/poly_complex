"""Add the root's cubic outside-V wording correction without changing history."""
from common_v1 import *

prior=read(OUT/'qualified-revision-plan-v2.json')
names={v:v.replace('-v2.','-v3.').replace('_v2.py','_v3.py') for v in prior['generated_filename_mapping'].values()}
names['parent-substantive-passes-v3.json']='parent-substantive-passes-v4.json'
for old in ['assemble_final_v2.py','validate_final_v2.py','seal_final_v2.py']:
 text=(OUT/old).read_text()
 for a,b in names.items():text=text.replace(a,b)
 if old=='assemble_final_v2.py':
  needle="parents=copy.deepcopy(read(OUT/'parent-substantive-passes-v1.json'))\n"
  assert needle in text
  text=text.replace(needle,needle+"for parent in parents['parents']:\n if parent['commitment_id']=='cubic329-planes-away-directrix':\n  assert 'full marked complement in V' in parent['receiver_local_argument']\n  parent['receiver_local_argument']=parent['receiver_local_argument'].replace('full marked complement in V','nonzero full marked component outside V')\n")
 target=OUT/names[old]
 assert not target.exists()or target.read_text()==text
 target.write_text(text)
save('qualified-revision-plan-v3.json',dict(
 schema='Theory395ContinuityQualifiedRevisionPlan-v3',
 previous_advisory=pin(OUT/'advisory-packet-v2.json'),previous_seal=pin(OUT/'seal-v2.json'),
 generated_filename_mapping=names,
 root_selected=pin('campaign-code/theory395/root/selected-records-input-v2.json'),
 inherited_left_guard_correction=pin(OUT/'qualified-revision-diff-v2.json'),
 current_parent_correction=dict(commitment_id='cubic329-planes-away-directrix',
 old_phrase='full marked complement in V',new_phrase='nonzero full marked component outside V',
 reason='The proved producer-class exclusion is the V span; a successful new family must have a nonzero marked component outside V. The old concluding phrase contradicted its own preceding mathematical argument.'),
 older_frozen_packets_preserved=True,old_current_parent_passes_preserved=True,
 mathematical_experiments_replayed=0,automatic_promotions=0,root_adoption_required=True))
print('Prepared final v3 packet and current parent passes v4, preserving v1/v2 history.')
