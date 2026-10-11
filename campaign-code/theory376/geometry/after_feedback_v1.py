"""Fresh changed-producer queries and primary reads after mathematical feedback."""
import datetime,gzip,hashlib,json,pathlib,re,sys
P=pathlib.Path(__file__).resolve().parent;ROOT=P.parents[2];sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_search import ReviewedFrontier
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def read(p):b=pathlib.Path(p).read_bytes();return json.loads(gzip.decompress(b)if b[:2]==b'\x1f\x8b'else b)
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x):p=P/n;assert not p.exists();b=canon(x);p.write_bytes(gzip.compress(b,mtime=0)if n.endswith('.gz')else b+b'\n');return pin(p)
F=read(P/'205-authored-facet-passes-v1.json')['facets'];parents=read(P/'16-primary-parent-passes-v1.json')['parents'];profiles=read(P/'selected-source-profiles-and-primary-reads-v1.json.gz')['profiles']
Q=[]
for f in F:Q.append(dict(id=f['facet_id'],kind='facet',question=f['authored_prospective_test'],proposal=profiles[f['role']]['actual_new_receiver_adjudication'],role=f['role']))
for p in parents:Q.append(dict(id=p['commitment_id'],kind='parent',question=p['question'],proposal=p['actual_source_receiver_pass']))
extra=[('CM19-one-seed','proper rational CH2 nonzero mixed H1 elliptic H3 CM19 cyclic eta cubed Chow algebraic Kunneth projector six directions','cm19'),('CM19-nontautological','nonproduct surface rational H1 map nonzero ordered four-factor period parity divisor isogeny Fourier obstruction primitive CM type','cm19'),('CM15-good-prime','unramified nonsplit special unitary rank3 compact perfect congruence adjoint coinvariants ratio character Weil splitting','cm15'),('CM15-bad-prime','p-adic Lie lattice bracket saturation commutator congruence explicit conductor unitary theta finite Schwartz level2','cm15')]
for i,q,r in extra:Q.append(dict(id=i,kind='changed-frontier',question=q,proposal=profiles[r]['actual_new_receiver_adjudication'],role=r))
qp=write('after-feedback-question-proposal-v1.json.gz',dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),changed_inputs=[pin(P/'CM19-one-seed-cyclic-producer-reduction-v1.json'),pin(P/'CM15-integral-Lie-bracket-saturation-v1.json'),pin(P/'auxiliary-guard-pilots-v1.json')],questions=Q,automatic_promotions=0))
owner=ReviewedFrontier(read(ROOT/'theory375-search-current-v1.json'),root=ROOT);results=[]
for q in Q:
 text=q['question']+' '+q['proposal'];assert len(text)<=4096;results.append(dict(question_id=q['id'],query=text,result=owner.query(text,4),feedback='Actual changed-producer query. Retrieved records remain advisory and supply no new native map or missing geometric seed.'))
owner.verify();owner.close()
catalog=read(P/'physical-catalog-v1.json.gz')['records'];tokens=lambda x:set(re.findall('[a-z0-9][a-z0-9]{2,}',x.lower()));ct=[tokens(canon(c['record']).decode())for c in catalog];orders=[];spans=[]
for q in [q for q in Q if q['kind']in ['parent','changed-frontier']]:
 qt=tokens(q['question']+' '+q['proposal']);rank=sorted([(len(qt&t),i)for i,t in enumerate(ct)],key=lambda x:(-x[0],x[1]));sel=rank[:3];orders.append(dict(id=q['id'],eligible_order=[[i,s]for s,i in rank if s],selected=[i for s,i in sel]))
 for _,i in sel:
  for an in catalog[i]['record'].get('anchors',[]):
   if not all(k in an for k in ['path','start_line','end_line']):continue
   p=(ROOT/an['path']).resolve();raw=p.read_bytes();assert not an.get('sha256')or hashlib.sha256(raw).hexdigest()==an['sha256'];lines=raw.decode(errors='replace').splitlines();spans.append(dict(question_id=q['id'],catalog_index=i,source=pin(p),start_line=an['start_line'],end_line=an['end_line'],literal_lines=lines[an['start_line']-1:an['end_line']]))
out=write('after-feedback-source-search-and-primary-reads-v1.json.gz',dict(schema='Theory376GeometryAfterFeedback-v1',question_seal=qp,actual_current_reviewed_queries=results,physical_query_orders=orders,actual_primary_reads=spans,full_semantic_source_verification_claimed=False,corpus_mutations=0,changed_native_ports=0,automatic_promotions=0))
print(json.dumps(dict(status='PASS-AFTER-FEEDBACK',questions=len(Q),reviewed_queries=len(results),physical_queries=len(orders),primary_spans=len(spans),receipt=out)))
