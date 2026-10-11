from pathlib import Path
import runpy,json,gzip,hashlib,datetime,subprocess
D=Path(__file__).resolve().parent
Q=[('work2','Which adjacent integer sectors extend the original Work2 phase polygon with exact full-cell certificates?'),('multiplicative','Can cubical subdivision produce an integral multiplicative homotopy on all sixteen character local systems for the original Laurent power map?'),('lie','Which next normalized Heisenberg matching cycles have explicit rational completed free Lie fillers with both endpoints?'),('recorder','Can initialized tag history yield a continuous invertible recorder retaining symbolic seams and Fold inverse data?'),('operation','Can actual EML bilinear generators produce original object metric and higher operation comparisons without illicit scalar division?'),('surprise','Do source chain diagonals reversible machines and integral transfer produce new Work2 group and categorical connections?')]
(D/'before-construction-question-freeze-v1.json').write_text(json.dumps(dict(schema='Theory380ProspectiveQuestions-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),questions=Q,constructors_selected=False,automatic_promotions=0),indent=2)+'\n')
for k,q in Q:
 r=subprocess.run(['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py','query',q,'--reviewed-only','--limit','7'],capture_output=True,text=True)
 (D/f'before-search-{k}-v1.json').write_text(json.dumps(dict(question=q,returncode=r.returncode,stdout=r.stdout,stderr=r.stderr),indent=2)+'\n')
a=runpy.run_path('campaign-code/theory380/continuity-prep/read_inventory_v1.py')['Adapter']();p=a.compact_lane_payload('integral-history')
(D/'full-input-v1.json.gz').write_bytes(gzip.compress(json.dumps(p,sort_keys=True).encode(),mtime=0))
facets={r['facet_id']:r for r in p['incidences']}
with (D/'facet-literal-summary-v1.txt').open('w')as f:
 for k,r in facets.items():f.write(k+' '+json.dumps(r['latest_theory379_receiver']['latest_primary_facet_pass'])+'\n')
(D/'source-action-summary-v1.json').write_text(json.dumps(p['source_actions'],indent=2)+'\n')
print(a.counts('integral-history'))
