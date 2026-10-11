import json,pathlib,hashlib,datetime,subprocess,gzip
P=pathlib.Path(__file__).parent
ROOT=pathlib.Path.cwd()
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
reads=[]
for path,start,end,anchor in [('/home/ogi-agent/github/openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections/02-tensors.tex',71,96,'lem:weight-one-maps'),('/home/ogi-agent/github/openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections/02-tensors.tex',200,238,'U(v), polarization, B(v)'),('/home/ogi-agent/github/openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections/03-surface.tex',10,135,'prop:surface-switch'),('../poly-assist/sources/arxiv/2610.01731/source/HodgeStd-padic.tex',1721,1749,'lem:Qstructure'),('../poly-assist/sources/arxiv/2609.33710/source/order-three-obstruction.tex',195,240,'third jet invariant module')]:
 f=pathlib.Path(path);b=f.read_bytes();text=b.decode().splitlines();reads.append(dict(source=pin(f),start_line=start,end_line=end,anchor=anchor,text='\n'.join(text[start-1:end])))
(P/'primary-source-reads-v1.json').write_text(json.dumps(dict(reads=reads,source_mirror_mutations=0,automatic_promotions=0),indent=2)+'\n')
# Actual independent command invocations, not just in-process function tests.
commands=[['campaign-code/theory361/run-python.sh',str(P/'hodge_cup_checker_v1.py'),str(P/'hodge-CM15-switch1-v1.json')],['campaign-code/theory361/run-python.sh',str(P/'hodge_cup_checker_v1.py'),str(P/'hodge-changed-valid-v1.json')],['campaign-code/theory361/run-python.sh',str(P/'hodge_cup_checker_v1.py'),str(P/'hodge-nonhodge-v1.json')],['python',str(P/'cycle_gram_checker_v1.py'),str(P/'gram-E-square-index3-v1.json')],['python',str(P/'cycle_gram_checker_v1.py'),str(P/'gram-E-square-changed-valid-v1.json')],['python',str(P/'cycle_gram_checker_v1.py'),str(P/'gram-hostile-singular-v1.json')]]
runs=[]
for cmd in commands:
 p=subprocess.run(cmd,capture_output=True,text=True);assert p.returncode in (0,2);o=json.loads(p.stdout);runs.append(dict(command=cmd,exit_code=p.returncode,result=o,stderr=p.stderr))
(P/'actual-public-cli-runs-v1.json').write_text(json.dumps(dict(runs=runs,automatic_promotions=0),indent=2)+'\n')
files=['primary-proofs-v1.md','hodge_cup_checker_v1.py','cycle_gram_checker_v1.py','execute_hodge_and_gram_v1.py','hodge-and-gram-execution-v1.json','cubic_liaison_v1.py','cubic329-actual-nonplane-liaison-v1.json','CM19_symmetric_fibres_v1.py','CM19-all-symmetric-special-fibres-v1.json','ruled_fibre_split_v1.py','ruled-E35-fibre-splitting-v1.json','ruled-E35-explicit-splitting-gauges-v1.json','primary-source-reads-v1.json','actual-public-cli-runs-v1.json','prospective-questions-v1.json','prospective-search-v1.json']
(P/'primary-seal-v1.json').write_text(json.dumps(dict(schema='Theory378GeometryPrimaryAdvisorySeal-v1',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),files=[pin(P/f)for f in files],root_adjudication_required=True,independent_review_required=True,complete_scope_coverage_still_running=True,native_ports=0,automatic_promotions=0),indent=2)+'\n');print('Primary packet sealed',len(files),'files',len(runs),'actual CLI runs')
