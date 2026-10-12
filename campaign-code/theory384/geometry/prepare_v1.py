import json,gzip,sys,pathlib,hashlib,datetime
sys.path.insert(0,'campaign-code/theory381-385/continuation-prep')
from read_inventory_v1 import Adapter
P=pathlib.Path(__file__).parent
A=Adapter('campaign-code/theory384/continuity-prep/adapter-input-v1.json');D=A.compact_lane_payload('geometry')
(P/'full-assigned-inputs-v1.json.gz').write_bytes(gzip.compress(json.dumps(D,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode(),mtime=0))
T=json.load(open('campaign-code/theory383/root/successor-test-portfolio-v1.json'))['tests'];q=[dict(ordinal=i+1,**t)for i,t in enumerate(T)if 16<=i<=26 or i==31];seen={}
for b in D['incidences']:seen.setdefault(b['facet_id'],b)
qf=[dict(facet_id=f,question=b['literal_historical_question'],remaining=b['latest_receiver']['latest_root_current_residual'],original_operative=b['original_operative_row'])for f,b in seen.items()]
pin=lambda f:dict(path=f,sha256=hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest(),bytes=pathlib.Path(f).stat().st_size)
(P/'before-search-v1.json').write_text(json.dumps(dict(schema='Theory384GeometryProspectiveFreeze-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),blind=pin('campaign-code/theory384/blind/seal-v1.json'),baseline=pin('theory384-baseline.json'),scope=pin('campaign-code/theory384/root/mathematical-scope-v1.md'),inputs=pin(str(P/'full-assigned-inputs-v1.json.gz')),tests=q,facets=qf,source_reverse_questions=['actual finite Weil theta phase stabilizer rational Betti ordered four cup CM15 CM19','integral symplectic lattice cyclic sixfold cover K3 pull push prime two three Clifford special unitary','proper Weierstrass Rees compactification graph closure response boundary supported','surface unitary character harmonic finite cellular energy prime19 centered gauge','genus2 compactified Jacobian one node torsion boundary localization multiplicity','Fano cubic fourfold incidence divisor surface ruled conic pencil Beauville','relative spin determinant orientation moment correspondence curved Maurer Cartan'],constructor_chosen=False,automatic_promotions=0),indent=2,ensure_ascii=False))
print('frozen',len(D['incidences']),len(qf),len(q),len(D['source_actions']))
