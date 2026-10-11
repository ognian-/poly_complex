import json,pathlib,subprocess,hashlib,datetime
P=pathlib.Path(__file__).parent
queries={
'cm11-tate-weights':'CM11 integral specialization Frobenius Tate cycle weights all powers nondegenerate divisors',
'cm15-nondivisor':'CM15 Albanese surface ball theta nonzero ordered four cup nondivisor',
'cm19-mixed':'CM19 mixed CH2 seed elliptic ninefold cyclic cover four branch Prym',
'cubic-fano':'cubic329 Fano nontautological curve incidence Beauville Donagi inverse cylinder',
'moment-floer':'moment Lagrangian toric potential bounding cochain Clifford torus response Floer',
'full-jets':'elliptic ruled invariant jet Green Griffiths vertical separation supports',
'compactification':'integral boundary multi Rees cycle specialization separating Jacobian retained choices'}
freeze=dict(schema='Theory380GeometryProspectiveQuestions-v1',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),queries=queries,constructor_chosen=False,automatic_promotions=0)
(P/'before-search-v1.json').write_text(json.dumps(freeze,indent=2))
rows=[]
for key,q in queries.items():
 p=subprocess.run(['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py','query',q,'--reviewed-only','--limit','5'],text=True,capture_output=True)
 out=P/f'search-{key}-v1.json';out.write_text(p.stdout)
 rows.append(dict(key=key,query=q,returncode=p.returncode,output=str(out),sha256=hashlib.sha256(out.read_bytes()).hexdigest(),stderr=p.stderr))
(P/'search-receipt-v1.json').write_text(json.dumps(rows,indent=2))
print('frozen',len(rows),'queries')
