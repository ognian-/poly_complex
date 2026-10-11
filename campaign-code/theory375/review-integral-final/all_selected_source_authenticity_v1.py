from pathlib import Path
import datetime,gzip,hashlib,json
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
A=ROOT/'campaign-code/theory375/integral-history'
def sha(b):return hashlib.sha256(b).hexdigest()
files={};unique=set();excluded=set();totals=[];unread_records=0;unread_paths=set()
for name,key in [('actual-selected-primary-spans-v1.json.gz','primary_read_spans'),
                 ('all772-after-feedback-primary-spans-v1.json.gz','actual_afterfeedback_primary_spans')]:
 d=json.loads(gzip.decompress((A/name).read_bytes()));rows=d['rows'] if isinstance(d,dict) else d
 n=0;auth=0
 for r in rows:
  for s in r[key]:
   if 'actual_pin' not in s:continue
   pin=s['actual_pin'];p=Path(pin['path']);p=p if p.is_absolute() else ROOT/p
   if str(p) not in files:
    b=p.read_bytes();files[str(p)]=(b,b.decode(errors='replace').splitlines())
   b,lines=files[str(p)]
   assert len(b)==pin['bytes'] and sha(b)==pin['sha256']
   if 'span' not in s:
    assert 'unread' in s['status']
    unread_records+=1;unread_paths.add(str(p));continue
   if p.suffix.lower() not in {'.tex','.md','.txt'}:
    excluded.add(str(p));continue
   anchor=s['anchor'];captured='\n'.join(lines[anchor['start_line']-1:anchor['end_line']])
   assert captured==s['span'] and sha(captured.encode())==s['span_sha256']
   unique.add((str(p),anchor['start_line'],anchor['end_line'],s['span_sha256']))
   n+=1;auth+=1
 totals.append(dict(path=str((A/name).relative_to(ROOT)),rows=len(rows),authenticated_text_span_occurrences=n))
out=dict(schema='Theory375FreshIntegralAllSelectedPrimaryAuthenticity-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
 status='PASS',artifact_sets=totals,actual_source_files=len(files),distinct_text_spans=len(unique),
 excluded_nontext_sources=sorted(excluded),nontext_exclusions_are_existing_author_qualification=True,
 explicit_unread_span_occurrences=unread_records,explicit_unread_source_paths=sorted(unread_paths),
 scope='Actual source text/authenticity only; selected spans do not import unread complete proofs or certify receiver relevance',
 mirror_mutations=0,source_theorem_imports=0,automatic_promotions=0)
(OUT/'all-selected-source-authenticity-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='PASS',source_files=len(files),distinct_text_spans=len(unique),excluded_nontext=len(excluded))))
