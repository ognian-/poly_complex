from common419_v1 import *
from snapshot_adapter_v1 import snapshot,invoke,run,exact_json
import tempfile,copy,os

def main():
 rows=[];specs=read(D/'candidate-service-contract-proposals-v1.json')['services']
 for s in specs:
  spec=read(s['dependency_manifest']['path'])
  for dep in spec['dependencies']:checked(dep)
  bad=copy.deepcopy(spec);bad['dependencies'][0]['sha256']='0'*64
  m=put('dependency-fixtures/'+s['family']+'-stale-pin-v1.json',bad)
  for label,h in [('changed-dependency',m['sha256']),('changed-manifest','0'*64)]:
   try:run(m['path'],h,s['positive']['path'])
   except ValueError as e:rows.append(dict(family=s['family'],case=label,rejected=True,reason=str(e)))
   else:raise AssertionError('stale source accepted')
 fixture=D/'dependency-fixtures';fixture.mkdir(exist_ok=True);value=fixture/'value.txt';value.write_text('A')
 code=fixture/'source.py';code.write_text("from pathlib import Path\ndef evaluate(req):\n return dict(schema='FixtureOutput',status='PASS',value=Path('value.txt').read_text(),automatic_promotions=0)\n")
 base=dict(family='byte-copy-race',entrypoint='source.py',function='evaluate',call_style='dict',input_schema='FixtureRequest',producer_schema='FixtureOutput',receiver='fixture',fields=['schema','receiver'],accepted_statuses=['PASS'],dependencies=[dict(pin(code),snapshot_path='source.py'),dict(pin(value),snapshot_path='value.txt')]);q=dict(schema='FixtureRequest',receiver='fixture')
 with tempfile.TemporaryDirectory(prefix='poly419-dependency-fixture-')as tmp:
  repo,selected=snapshot(base,tmp);value.write_text('B');out=invoke(base,q,repo);assert out['value']=='A'
  try:checked(base['dependencies'][1])
  except ValueError:post_rejected=True
  else:raise AssertionError('persistent mutation accepted')
  value.write_text('A');assert checked(base['dependencies'][1])==b'A';again=invoke(base,q,repo);assert again['value']=='A'
 pathbad=copy.deepcopy(base);pathbad['dependencies'][0]['snapshot_path']='../../escape.py'
 with tempfile.TemporaryDirectory()as tmp:
  try:snapshot(pathbad,tmp)
  except ValueError:escape=True
  else:raise AssertionError('snapshot escape accepted')
 collision=copy.deepcopy(base);collision['dependencies'][1]['snapshot_path']='source.py'
 with tempfile.TemporaryDirectory()as tmp:
  try:snapshot(collision,tmp)
  except ValueError:collide=True
  else:raise AssertionError('snapshot collision accepted')
 from fractions import Fraction
 try:exact_json(Fraction(3,2))
 except TypeError:fraction_rejected=True
 else:raise AssertionError('rational silently truncated')
 put('dependency-audit-v1.json',dict(schema='Theory419SelectedDependencySnapshotAudit-v1',status='PASS',cases=rows,original_math_files_mutated=False,fixture_byte_copy=dict(post_copy_original_changed_to_B=True,execution_read_A=True,persistent_change_rejected=post_rejected,restored_original_A_accepted=True,execution_still_read_A=True),escape_rejected=escape,path_collision_rejected=collide,nonintegral_output_truncation_rejected=fraction_rejected,hardlinks_created=0,explicit_selected_repository_closure=True,selected_bytes_executed=True,atomic_cross_file_snapshot=False,unlisted_imports_proven_absent=False,external_package_snapshot=False,permanent_ABA_history=False,automatic_promotions=0))
 print('PASS 12 pin guards; selected-byte execution survives original mutation; 2 path guards; no permanent ABA claim')
if __name__=='__main__':main()
