"""Explicit v2: preserve inherited serializer and append root-admitted errata."""
from pathlib import Path
from hashlib import sha256
import inherited_logic_v1 as impl
loader=Path(impl.__file__)
assert sha256(loader.read_bytes()).hexdigest()=='9585bdd171b55aed48370fc8e50e826d8db45e8a97e111dc206074fecc69282e'
source=impl.source_for('publication-engineering/assemble_authorized_inputs_v1.py')
old=" p.write(H+'reviewed-record-receiver-qualifications-v1.json',q)"
new=""" extra_path=H+'historical-qualification-admission-v1.json'
 extra=p.read(extra_path);authority(extra,'Additional historical qualifications')
 need(type(extra['qualifications'])is list and extra['qualifications'],'Empty qualification extension')
 known={x['record_id']for x in q['qualifications']}
 for item in extra['qualifications']:
  need(item['record_id']not in known,'Duplicate historical qualification')
  authority(item,'Historical qualification');need(item['native_execution']is False,'Erratum cannot add native authority')
  for evidence in item['evidence']:p.check(evidence)
  historical=p.read(item['historical_record_manifest']['path']);p.check(item['historical_record_manifest'])
  original=next(r for r in historical['records']if r['id']==item['record_id'])
  need(sha256(json.dumps(original,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()==item['historical_record_sha256'],'Wrong historical record hash')
  q['qualifications'].append(item);known.add(item['record_id'])
 q['additional_current_qualification_admission']=p.pin(extra_path)
 p.write(H+'reviewed-record-receiver-qualifications-v1.json',q)"""
assert source.count(old)==1
exec(compile(source.replace(old,new),str(Path(__file__)),'exec'),globals())
