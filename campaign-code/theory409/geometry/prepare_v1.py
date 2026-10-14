import json,hashlib,pathlib,subprocess,datetime,gzip
D=pathlib.Path(__file__).parent
Q=[('atlas-normal',['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','query','normalization normal bundle global W Atiyah','--reviewed-only','--limit','5']),('atlas-family',['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','query','conic family monodromy common field pencil','--reviewed-only','--limit','5']),('corpus-global',['python3','apoly/corpus_card_search.py','normalization Atiyah semiregularity cotangent','--limit','6']),('corpus-arithmetic',['python3','apoly/corpus_card_search.py','Weil restriction explicit isogeny supersingular polarization','--limit','6']),('corpus-surprise',['python3','apoly/corpus_card_search.py','compactified Jacobian miniversal cusp nonplanar cycle','--limit','6'])]
(D/'prospective-freeze-v1.json').write_text(json.dumps({'schema':'Theory409GeometryProspective-v1','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseline':'24bf27ac18db694a66bf528c7911f9c60059a505','blind_root_adoption':'campaign-code/theory409/root/blind-adjudication-v1.json','queries':Q,'planned_substantive_units':60,'planned_paper_execution_units':20,'automatic_promotions':0,'candidate_services_only_if_useful':True},indent=2)+'\n')
rows=[]
for name,c in Q:
 r=subprocess.run(c,text=True,capture_output=True);(D/(name+'-search-v1.json')).write_text(r.stdout);rows.append({'query_id':name,'command':c,'returncode':r.returncode,'sha256':hashlib.sha256(r.stdout.encode()).hexdigest(),'stderr':r.stderr})
(D/'search-execution-v1.json').write_text(json.dumps(rows,indent=2)+'\n')
p=json.load(open('campaign-code/theory409/opening-continuity/geometry-portfolio-v1.json')); ins=p['complete_inputs']; manifest=[]
for k,v in ins.items():
 f=pathlib.Path(v['path']);b=f.read_bytes();assert hashlib.sha256(b).hexdigest()==v['sha256'],(k,f);manifest.append({'id':k,'path':str(f),'sha256':v['sha256']})
(D/'input-pin-validation-v1.json').write_text(json.dumps({'inputs':manifest,'all_pinned':True},indent=2)+'\n')
print('searched',len(rows),'pinned',len(manifest))
