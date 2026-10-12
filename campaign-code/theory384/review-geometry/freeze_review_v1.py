from pathlib import Path
import json,hashlib,datetime
P=Path(__file__).parent;G=P.parent/'geometry'
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
primary=json.load(open(G/'primary-seal-v1.json'))
for r in primary['files']:
 b=Path(r['path']).read_bytes();assert len(b)==r['bytes']and hashlib.sha256(b).hexdigest()==r['sha256']
assert json.load(open(P/'review-validation-v1.json'))['status']=='PASS'
files=[pin(p)for p in sorted(P.rglob('*'))if p.is_file() and p.name!='seal-v1.json' and '__pycache__'not in p.parts]
assert all(r['bytes']<100_000_000 for r in files)
x=dict(schema='Theory384GeometryIndependentReviewSeal-v1',status='QUALIFIED-ADVISORY',campaign=384,lane='review-geometry',sealed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),primary_seal=pin(G/'primary-seal-v1.json'),files=files,record_count=10,checked_service_count=2,coverage=dict(bindings=592,facets=200,parents=16,families=13,source_actions=12,completed_whole_inputs=50,completed_clause_inputs=9,root_producer_applications=50),independent_exact_reconstruction=dict(CM11_blocks=2,unit_smith_ranks=[170,130],X3_cell_equations=1999080,K3_candidate_lattice=True,CM15_split_primes=[61,151],standalone_CLI_calls=26,Grassmann_pushforward=True),qualification='Actual K3 marking and all-K3 source object theorem remain pending; literal 2g−s effectivity is distinct from effective5g.',estimated_substantive_effort=5,protected_paper_to_execution=1.5,root_authority_mutated=False,primary_files_modified=False,automatic_promotions=0,native_ports=0,whole_parent_closures=0,intentional_padding_hostile_files=[str(p)for p in P.glob('*oversize-input-v1.json')])
(P/'seal-v1.json').write_text(json.dumps(x,indent=2)+'\n');print(json.dumps(pin(P/'seal-v1.json')))
