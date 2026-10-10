"""Resume frozen queries after a strict UTF8 source decoding failure."""
import pathlib,json,gzip,hashlib,datetime,collections
P=pathlib.Path(__file__).parent
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x):
 p=P/n;assert not p.exists();p.write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n');return pin(p)
q=json.load(open(P/'complete-facet-prospective-questions-v1.json'));query=json.loads(gzip.decompress((P/'complete-facet-source-queries-v1.json.gz').read_bytes()));primary={};funnel=[]
for pool in query['pools']:
 for r in pool['results']:
  funnel.append(dict(facet_id=r['facet_id'],library=pool['library'],recorded=pool['total_rows'],eligible=len(r['full_eligible_order']),selected_count=len(r['selected'])))
  for s in r['selected']:
   row=s['record']
   for an in row.get('anchors',[]):
    if all(k in an for k in ['path','start_line','end_line']):primary.setdefault((an['path'],an['start_line'],an['end_line']),[]).append(dict(facet_id=r['facet_id'],mechanism_id=row.get('mechanism_id'),retrieval_score=s['score'],record_path=s['path'],record_line=s['line'],expected_source_sha256=an.get('sha256')))
reads=[];unavailable=[];encodings=[]
for (path,start,end),uses in sorted(primary.items()):
 p=pathlib.Path(path)
 if not p.is_file():unavailable.append(dict(path=path,start_line=start,end_line=end,uses=uses,reason='literal primary unavailable'));continue
 raw=p.read_bytes()
 if raw.startswith(b'%PDF'):unavailable.append(dict(source=pin(p),start_line=start,end_line=end,uses=uses,reason='binary PDF lacks this literal text-line receiver; no source claim'));continue
 try:s=raw.decode('utf-8');encoding='UTF8'
 except UnicodeDecodeError:s=raw.decode('latin-1');encoding='Latin1 lossless one-byte decoding; UTF8 failed';encodings.append(dict(source=pin(p),decoding=encoding,mathematical_transport_not_inferred=True))
 lines=s.splitlines();reads.append(dict(source=pin(p),start_line=start,end_line=end,actual_literal_lines=lines[start-1:end],literal_encoding=encoding,uses=uses,source_digest_matches_all_supplied_anchors=all(not u['expected_source_sha256']or u['expected_source_sha256']==pin(p)['sha256']for u in uses)))
sref=write('complete-facet-primary-source-reads-v1.json',dict(schema='Theory372GeometryActualFacetPrimaryAnchorReads-v1',source_queries=pin(P/'complete-facet-source-queries-v1.json.gz'),reads=reads,unavailable=unavailable,decoding_qualifications=encodings,mathematical_receiver_maps_not_inferred=True,source_mirror_mutations=0,automatic_promotions=0))
write('complete-source-first-attempt-qualification-v1.json',dict(schema='Theory372GeometrySourceDecodeAttemptQualification-v1',first_script=pin(P/'freeze_complete_facets_v1.py'),failure='Strict UTF8 decoding failed on one pinned primary source after full questions and query orders were already frozen; no final source-read packet or seal was written.',retry='Resume the exact saved full query order; UTF8 or explicitly lossless Latin1 byte decoding, no mirror changes, no reranking, binary PDF receiver rejected.',qualified_sources=encodings,automatic_promotions=0))
write('complete-facet-before-probe-seal-v1.json',dict(schema='Theory372GeometryCompleteFacetBeforeProbeSeal-v1',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),questions=pin(P/'complete-facet-prospective-questions-v1.json'),source_queries=pin(P/'complete-facet-source-queries-v1.json.gz'),primary_reads=sref,funnel=funnel,facets=len(q['questions']),bindings=sum(len(x['variants'])for x in q['questions']),parents=len(q['parent_questions']),source_actions=len(q['literal_source_actions']),source_primary_anchors=len(reads),unavailable_primary_anchors=len(unavailable),native_constructors_for_unassigned_original_receivers_run=False,automatic_promotions=0))
print(json.dumps(dict(status='SEALED',facets=len(q['questions']),bindings=sum(len(x['variants'])for x in q['questions']),primary_anchors=len(reads),unavailable=len(unavailable),encoding_qualifications=len(encodings))))
