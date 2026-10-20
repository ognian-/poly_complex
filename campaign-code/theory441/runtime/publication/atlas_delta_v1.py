"""Thin reuse of Theory437 append-only delta construction; no installation."""
from pathlib import Path
from hashlib import sha256
import json
import sys
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT/'apoly'))
from federated_atlas import manifest_chain, canonical as atlas_canonical
from theory253_global_index import grammar_chain

def need(v, reason):
 if not v: raise ValueError(reason)
def parse(raw): return json.loads(raw)
def pin(path):
 raw=(ROOT/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def build(s, baseline, records, a, put, record_ref, mathadm, library):
 N=len(records);SCOPED=sum(r['record_kind']=='scoped-result' for r in records);PENDING=N-SCOPED
 for field in ['current_written_atlas','current_written_grammar','current_written_coordinates']:
  s.observe(baseline[field])
 # Exact append-only atlas/grammar/coordinate construction retained from Theory437.
 parentatlas=baseline['current_written_atlas']['path'];chain,base=manifest_chain(ROOT,parentatlas);target=parse(base.read_bytes());cols=('nodes','edges','higher_cells','proof_routes','residual_signatures')
 for entry in chain:
  m=entry['data']
  for col in cols:
   need(len(target[col])==m['collections'][col]['parent_length'],'Atlas parent length')
   raw=(ROOT/m['deltas'][col]['path']).read_bytes();need(sha256(raw).hexdigest()==m['deltas'][col]['file_sha256'],'Atlas delta changed')
   for line in raw.splitlines():
    item=parse(line);need(item['collection']==col and item['ordinal']==len(target[col]),'Atlas ordinal changed');target[col].append(item['payload'])
   need(len(target[col])==m['collections'][col]['target_length'],'Atlas target length')
  target=dict(m['top_level_overlay'],**{c:target[c]for c in cols})
 digest=lambda x:sha256(atlas_canonical(x).encode('ascii')).hexdigest();old=chain[-1]['data'];need(digest(target)==old['target_semantic_digest'],'Atlas parent semantic digest')
 parent_ids={}
 for cid in sorted({cid for r in records for cid in r['parents']}):
  exact={'compiler-definable-algebraization':'t359-question-compiler-definable-algebraization','hodge-kuga-satake-tensor':'t359-question-hodge-kuga-satake-tensor'};need(cid in exact,'Unreviewed atlas parent');matches=[r for r in target['nodes']if r['id']==exact[cid]];need(len(matches)==1,'Missing exact inherited atlas parent '+cid);parent_ids[cid]=exact[cid]
 add={c:[]for c in cols}
 for r in records:
  add['nodes'].append(dict(r,name=r['statement'],lineage='theory441',carrier=record_ref['path'],root_admission=mathadm,executor=None))
  for cid in sorted(set(r['parents'])):add['edges'].append(dict(id='t441-rel-'+r['id']+'-'+cid,source=r['id'],target=parent_ids[cid],kind='enriches-pending-receiver',strength='scoped-written'if r['record_kind']=='scoped-result'else'pending-written',guards=r['guards'],parent_commitment_id=cid,semantic_executable=False,automatic_promotions=0,evidence=record_ref,full_parent_closed=False,open_frontier=True))
  add['proof_routes'].append(dict(id='t441-route-'+r['id'],name=r['statement'],carrier=record_ref['path'],authority_class=r['authority_class'],evidence=r['evidence'],root_admission=mathadm,semantic_executable=False,automatic_promotions=0,full_parent_closed=False,construction_defined=r['record_kind']=='scoped-result',callable_services=r.get('callable_services',[])))
  add['residual_signatures'].append(dict(id='t441-residual-'+r['id'],parent_ids=r['parents'],question=r['remaining_operand'],guards=r['guards'],status='pending',automatic_promotions=0,evidence=record_ref,semantic_executable=False))
 meta={};deltas={}
 for col in cols:
  n=len(target[col]);target[col].extend(add[col]);need(len({r['id']for r in target[col]})==len(target[col]),'Atlas ID collision')
  path='atlas-deltas/theory441/atlas/'+col+'.jsonl';raw=b''.join((atlas_canonical(dict(collection=col,ordinal=n+i,payload=r))+'\n').encode('ascii')for i,r in enumerate(add[col]));p=put(path,raw,True);meta[col]=dict(parent_length=n,delta_length=len(add[col]),target_length=len(target[col]),target_collection_digest=digest(target[col]));deltas[col]=dict(path=path,file_sha256=p['sha256'],record_count=len(add[col]))
 target.update(active_search='theory441-search-current-v1.json',reviewed_mathematical_extension=dict(manifest=library,authority_boundary='Root-admitted guarded written mathematics and separately callable checks; no new native Source rules or whole-parent closure.'),current_campaign_native_additions=dict(admission=None,new_native_rules=0,new_native_interfaces=0,component_dispatch=True,source_owner_replaced=False,automatic_promotions=0),new_counts={c:len(add[c])for c in cols},global_counts={c:len(target[c])for c in cols})
 atlas=put('atlas-deltas/theory441/atlas/manifest.json',dict(format_version=2,parent_manifest=parentatlas,parent_manifest_sha256=pin(parentatlas)['sha256'],parent_semantic_digest=old['target_semantic_digest'],target_semantic_digest=digest(target),collections=meta,deltas=deltas,top_level_overlay={k:v for k,v in target.items()if k not in cols}))
 pg=baseline['current_written_grammar']['path'];og,_=grammar_chain(ROOT,pg);gm=s.read(pg);written=[dict(id='t441-written-'+r['id'],name='Theory441['+r['record_kind']+':'+r['id']+']',record_kind=r['record_kind'],arity=1,input_sorts=['WrittenReceiverSpecification390'],output_sort='ScopedWrittenResult390'if r['record_kind']=='scoped-result'else'PendingWrittenQuestion390',receiver_record_id=r['id'],guards=r['guards'],authority_class=r['authority_class'],semantic_executable=False,native_binding=None,evidence=record_ref,callable_services=r.get('callable_services',[]),automatic_promotions=0)for r in records]
 need(len({r['id']for r in og+written})==len(og)+N,'Grammar ID collision');gpath='atlas-deltas/theory441/grammar.jsonl';gp=put(gpath,b''.join((atlas_canonical(dict(ordinal=len(og)+i,payload=r))+'\n').encode('ascii')for i,r in enumerate(written)),True)
 grammar=put('atlas-deltas/theory441/grammar-manifest.json',dict(format_version=2,kind='grammar-delta',parent_manifest=pg,parent_manifest_sha256=pin(pg)['sha256'],parent_length=len(og),parent_target_digest=gm['target_digest'],delta_length=N,delta_path=gpath,delta_sha256=gp['sha256'],target_length=len(og)+N,target_digest=digest(og+written)))
 put('theory441-mechanism-contracts-v1.json',dict(schema='ReviewedWrittenMechanismDelta-v1',parent_inventory=pin('theory440-mechanism-contracts-v1.json'),contracts=written,root_admission=mathadm,native_rule_declarations=[],native_interface_declarations=[],new_native_rules=0,new_native_interfaces=0,new_written_contracts=N,new_scoped_written_contracts=SCOPED,new_pending_question_contracts=PENDING,automatic_promotions=0,semantic_executable=False))
 byid={r['id']:r for r in records};coords=[]
 for label,ident,values in a['coordinates']:
  need(ident in byid,'Unknown coordinate producer');r=byid[ident];coords.append(dict(id='t441-coordinate-'+label,name=label,coordinate_type='Scoped exact invariants and guarded parameters',carrier=ident,coefficient='See exact receiver guards',axes=[dict(name='named_invariant',labels=list(values))],values=values,exact=True,evidence=r['evidence'],guards=r['guards'],authority=r['authority_class'],semantic_executable=False,automatic_promotions=0))
 need(len({r['id']for r in coords})==len(coords),'Coordinate ID collision');cr=put('theory441-coordinate-delta.jsonl',b''.join((atlas_canonical(r)+'\n').encode('ascii')for r in coords),True);pc=s.read(baseline['current_written_coordinates']['path']);coordinate=put('theory441-coordinate-delta.json',dict(schema='CoordinateRegistryAppendDelta-v1',parent_manifest=baseline['current_written_coordinates'],parent_delta=pc['jsonl'],parent_delta_sha256=pc['jsonl_sha256'],parent_count=pc['target_count'],new_count=len(coords),target_count=pc['target_count']+len(coords),jsonl=cr['path'],jsonl_sha256=cr['sha256'],digest=digest(coords),records=coords,main_adjudicated=True,automatic_promotions=0))
 return dict(atlas=atlas,grammar=grammar,coordinates=coordinate,global_counts={c:len(target[c]) for c in cols},new_counts={c:len(add[c]) for c in cols})
