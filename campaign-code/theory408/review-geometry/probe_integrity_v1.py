from pathlib import Path
import json,importlib.util,tempfile,shutil
D=Path(__file__).parent;rows=[]
for kind in ['integral','special84']:
 p=D/(kind+'_reviewed_service_v1.py');spec=importlib.util.spec_from_file_location('review_guard_'+kind,p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 pin=json.loads((D/(kind+'-transitive-pins-v1.json')).read_text())['dependencies'][0]
 with tempfile.TemporaryDirectory(dir=D)as tmp:
  base=Path(tmp); m.ROOT=base;bad=base/pin['path'];bad.parent.mkdir(parents=True);bad.write_text("raise RuntimeError('UNVERIFIED_PRODUCER_EXECUTED')\n")
  try:m.run_file('never-read.json');raise AssertionError('drift admitted')
  except ValueError as e:assert 'before import' in str(e);rows.append({'service':kind,'case':'changed-first-producer-before-import','status':'rejected','reason':str(e)})
  bad.unlink()
  try:m.run_file('never-read.json');raise AssertionError('missing dependency admitted')
  except FileNotFoundError:rows.append({'service':kind,'case':'missing-dependency-before-import','status':'rejected'})
(D/'integrity-control-receipt-v1.json').write_text(json.dumps({'schema':'Theory408IndependentPreImportIntegrityControls-v1','status':'PASS','rows':rows,'mutations':'Isolated temporary fixture under review directory only; no sealed files changed.','automatic_promotions':0},indent=2)+'\n');print('PASS4 isolated preimport integrity controls')
