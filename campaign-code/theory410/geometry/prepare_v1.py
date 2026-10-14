import json,hashlib,pathlib,subprocess,datetime
D=pathlib.Path(__file__).parent
Q=[('atlas-global',['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','query','normalization pushforward global Ext Atiyah conductor W','--reviewed-only','--limit','5']),('atlas-family',['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','query','conic common complex field family monodromy','--reviewed-only','--limit','5']),('corpus-global',['python3','apoly/corpus_card_search.py','semiregularity normalization Atiyah conductor matrix factorization','--limit','7']),('corpus-arithmetic',['python3','apoly/corpus_card_search.py','CM Jacobian explicit isogeny polarization crystalline syntomic','--limit','7']),('corpus-surprise',['python3','apoly/corpus_card_search.py','compactified Jacobian deformation Kummer etale regulator Floer','--limit','7'])]
(D/'prospective-freeze-v1.json').write_text(json.dumps({'schema':'Theory410GeometryProspective-v1','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseline':'e75655eaac64d1431cc09ae1f9b03b33b9396e29','execution_open':'campaign-code/theory410/root/execution-scope-v1.json','queries':Q,'planned_substantive_units':90,'planned_paper_execution_units':30,'automatic_promotions':0},indent=2)+'\n')
rows=[]
for name,c in Q:
 r=subprocess.run(c,text=True,capture_output=True);(D/(name+'-search-v1.json')).write_text(r.stdout);rows.append({'query_id':name,'command':c,'returncode':r.returncode,'sha256':hashlib.sha256(r.stdout.encode()).hexdigest(),'stderr':r.stderr})
(D/'search-execution-v1.json').write_text(json.dumps(rows,indent=2)+'\n')
print('completed',len(rows),'searches',[(r['query_id'],r['returncode'])for r in rows])
