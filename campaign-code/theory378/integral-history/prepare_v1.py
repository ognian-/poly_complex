from pathlib import Path
import json,hashlib,datetime,subprocess
O=Path(__file__).resolve().parent
queries=['quantitative integral filling exterior Schreyer rational cochain correction native', 'finite filtered Nygaard thickness nonsplit minors specialization', 'rank two rank three Laurent native X3 attachment Postnikov', 'Work2 unequal overlapping circuits phase minimizer all84', 'EML nonaffine inverse generating shared argument DAG fold', 'initialized recorder complete tail history free Magnus higher observer', 'CM15 rational H1 Hodge maps same surface ordered cup product', 'source graph circuit filtration actual degree Frobenius cube prior']
sources=['../poly-assist/sources/arxiv/2610.02987/source/chainext.tex','../poly-assist/sources/arxiv/2609.37610/source/main.tex','../poly-assist/sources/arxiv/2610.05892/source/generic_hodge_special_hodge_witt_1_.tex']
def pin(p):
 b=Path(p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
q=dict(schema='Theory378IntegralProspective-v1',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),questions=queries,source_inputs=[pin(p)for p in sources],units={'I1':'Generic certified integral correction and exterior-sign verifier','I2':'Finite specialized minors checker','I3':'Native rank2/3 maps Laurent actions and unequal Work2 circuits','I4':'Changed source/EML/Fold/history/group receiver probes'},protected_units=['I1','I2'],prospective=True,automatic_promotions=0)
(O/'before-construction-question-freeze-v1.json').write_text(json.dumps(q,indent=2)+'\n')
for i,q in enumerate(queries):
 r=subprocess.run(['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py','query',q,'--reviewed-only','--limit','5'],text=True,capture_output=True)
 (O/f'before-search-{i:02d}-v1.json').write_text(json.dumps(dict(question=q,returncode=r.returncode,stdout=r.stdout,stderr=r.stderr),indent=2)+'\n')
 print(i,r.returncode,flush=True)
