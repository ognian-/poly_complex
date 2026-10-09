"""Byte-preserving read-only mirror aliases and fresh proof passage pins."""
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
qs=json.loads((OUT/'questions-before-proposals.json').read_text())['questions']
inventory={}
for q in qs:
 for ref in q['historical_source_context_refs']+q['source_context_refs']:
  source=ref.get('physical_source',{});path=source.get('path')
  if not path:continue
  r=inventory.setdefault(path,dict(physical_path=path,source_ids=[],parent_associations=[],retained_original_source_records=[]))
  sid=ref.get('source_id',source.get('source_id'))
  if sid not in r['source_ids']:r['source_ids'].append(sid)
  if q['commitment_id']not in r['parent_associations']:r['parent_associations'].append(q['commitment_id'])
  if source not in r['retained_original_source_records']:r['retained_original_source_records'].append(source)
for path,r in inventory.items():
 p=(ROOT/path).resolve();b=p.read_bytes();r.update(canonical_physical_path=str(p),sha256=sha256(b).hexdigest(),bytes=len(b))
 r['original_byte_pins_match']=all(s.get('sha256',r['sha256'])==r['sha256']for s in r['retained_original_source_records'])
 assert r['original_byte_pins_match'],path
# Sections not covered by the preceding fresh reads: selected proof mechanism,
# independent of whether its source was already known.
ranges={
 'hermitian':[(2179,2239)],'cm-surface':[(81,156)],'ks-target':[(5047,5105)],
 'cm-fourfold':[(2427,2468)],'surface-saturation':[(527,590)],'cm-types':[(318,370)],
 'definable-hodge':[(839,878)],'supports-intro':[(519,562)],'multirees':[(1169,1199)],
 'simpson-flat':[(1340,1399)],'jacobian-gluing':[(586,635)],'partial-cylinder':[(441,495)],
 'nygaard':[(439,519)],'relative-perf':[(4707,4759)],'moment-curvature':[(529,575)],
 'floer-functor':[(184,215)],'leftkan':[(71,122)],'eml-generators':[(288,317)],
 'metric-pushforward':[(985,1040)],'thorin':[(2253,2305)],'original-milnor':[(125,171)],
 'cube-borel':[(210,254)],'cube-potential':[(245,295)],'cube-cell':[(316,365)],
 'cbf-form-domain':[(374,421)],'stable-negative-moment':[(1180,1257)],'hsi':[(850,884)],
 'integral-correction':[(3203,3243)],'exterior-signs':[(754,812)],'cylinder-arity':[(276,335)],
 'campanato-analytic':[(664,725)],'lattice-panels':[(729,779)],'ricci-period':[(1443,1473)],
 'lattice-links':[(807,860)],'ricci-spectral':[(2401,2434)],'projectors':[(728,783)],
 'original-filtration':[(1630,1704)],'gale-support':[(3320,3375)],'supports-cover':[(991,1045)],
 'lattice-setup':[(840,885)],'lattice-boundary':[(389,438)],'lattice-transfer':[(1119,1161)],
 'recorder-history':[(322,375)],'recorder-solid':[(437,510)],'recorder-routing':[(166,218)],
 'recorder-guards':[(510,620)],'milnor-field':[(373,430)],'milnor-compat':[(128,181)],
 'original-cube':[(346,389)],'clique-tree':[(503,546)],'cylinder-tree':[(272,313)]}
(OUT/'passages').mkdir(exist_ok=True)
selected=[]
for sid,intervals in ranges.items():
 row=next(r for r in inventory.values()if sid in r['source_ids']);lines=Path(row['canonical_physical_path']).read_bytes().splitlines(keepends=True)
 for start,end in intervals:
  b=b''.join(lines[start-1:end]);p=OUT/'passages'/f'{sid}-{start}-{end}.tex'
  assert not p.exists();p.write_bytes(b)
  selected.append(dict(source_id=sid,physical_path=row['physical_path'],canonical_physical_path=row['canonical_physical_path'],source_sha256=row['sha256'],start_line=start,end_line=end,path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest(),authority='fresh selected proof-section read; complete source proof remains unimported'))
manifest=dict(schema='Theory361CorpusPassagePins-v1',automatic_promotions=0,historical_source_identities=sum(len(r['source_ids'])for r in inventory.values()),historical_physical_paths=len(inventory),historical_inventory=list(inventory.values()),fresh_selected_spans=selected,source_mirrors_read_only=True,questions_pin=sha256((OUT/'questions-before-proposals.json').read_bytes()).hexdigest())
(OUT/'source-pins.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
print(len(inventory),'physical paths;',len(selected),'fresh pinned selected passages')
