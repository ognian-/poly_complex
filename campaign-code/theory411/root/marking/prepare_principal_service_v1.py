from pathlib import Path
import json,hashlib
D=Path(__file__).parent
pin=lambda p:dict(path=str(p.resolve().relative_to(Path.cwd().resolve())),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
a=json.load(open(D/'norm-principal-lattice-output-v2.json'));src=Path('campaign-code/theory410/root/marking/conic-elliptic-maps-output-v1.json');maps=json.load(open(src))['maps'];lookup={r['catalog_index']:i for i,r in enumerate(maps)}
for f in a['generator_functions']:
 idx=f['catalog_index'];sign=1
 if f['kind']=='sheet' and idx%24>=6:idx-=6;sign=-1
 assert idx in lookup
 f['polynomial_input']=dict(manifest=pin(src),json_pointer=f"/maps/{lookup[idx]}/"+('Q2'if f['kind']=='q'else'B3'),homogenization_degree=2 if f['kind']=='q'else 3)
 f['literal_factor']='u^2+homogeneous(Q2)'if f['kind']=='q'else('V-homogeneous(B3)'if sign==1 else'V+homogeneous(B3)')
a.update(schema='Theory411NormPrincipalData-v1',receiver='Theory411-actual-common-K192-anti24-35-48-59',implementation_scope='Explicit homogeneous factor recipes with exact retained polynomial inputs; no expanded numerator required.',source_pins=[pin(D/'norm-function-factor-output-v1.json'),pin(D/'norm-principal-lattice-output-v2.json'),pin(src)])
(D/'norm-principal-data-v1.json').write_text(json.dumps(a,indent=2)+'\n');print(pin(D/'norm-principal-data-v1.json'))
