import pathlib,json,hashlib,subprocess,datetime
P=pathlib.Path(__file__).parent
S=[]
def read(path,a,b,actions,purpose):
 p=pathlib.Path(path);raw=p.read_bytes();lines=raw.decode().splitlines();S.append(dict(path=path,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),start_line=a,end_line=b,literal_action_ordinals=actions,purpose=purpose,excerpt='\n'.join(lines[a-1:b]),campaign='Theory383',read_only=True,source_authority_not_automatic=True))
K='../openai/math/preprints/A-Conditional-Reduction-for-Algebraic-Kuga-Satake-Correspondences-September-10-2026/build/sections/'
M='../openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections/'
read(K+'introduction.tex',9,71,[0,1,10],'prescribed tensor and generic full-SO guard')
read(K+'generic.tex',271,308,[0,10],'independent ordered-factor amplification after actual seed and representation hypotheses')
read(K+'cycles.tex',41,62,[0,1,10],'rational cycle-span descent and surface-to-correspondence direction without generic group hypothesis')
read('../openai/math/preprints/Algebraic-Kuga-Satake-correspondences-and-Hodge-conjectures-on-a-K3-quadratic-locus-September-30-2026/build/paper.tex',375,410,[10],'actual NS projector and exterior projector coefficient guards')
read(M+'04-theta.tex',832,852,[],'actual finite-level antecedent before continuity')
read(M+'04-theta.tex',901,1058,[],'nonzero input, same compact quotient, approximation and individual-factor common cover')
read(M+'05c-cm-types.tex',318,425,[],'actual rational Betti active eigenspaces and rational-map extraction')
read(M+'06-assembly.tex',10,96,[],'four actual H1 maps and nonzero ordered cup on one surface')
read(M+'03-surface.tex',10,124,[0,10],'exact codim2 four-factor kernel and ordered sign')
read('../poly-assist/sources/arxiv/2609.35157/source/main.tex',150,181,[2],'double-octic exclusion and ordered exceptional parity; local mechanism only')
read('../poly-assist/sources/arxiv/2609.30586v1/source/arxiv_v1.tex',948,994,[9],'full formal-Lie two-term fibre and actual comparison maps')
read('../poly-assist/sources/arxiv/2609.30586v1/source/arxiv_v1.tex',1114,1152,[9],'nilpotent alpha_p endpoint/cokernel counterexample')
read('../poly-assist/sources/arxiv/2609.12033/source/main.tex',208,226,[11],'closed connected spin moment receiver theorem')
read('../poly-assist/sources/arxiv/2609.12033/source/main.tex',436,475,[11],'MC, moment retraction and transformed-response variance')
read('../poly-assist/sources/arxiv/2609.19341v1/source/hodge_realization.tex',409,444,[31],'logarithmic complex weight filtration')
read('../poly-assist/sources/arxiv/2609.19341v1/source/hodge_realization.tex',532,574,[31],'full mixed boundary cone versus smaller F-filtered kernel')
read('../poly-assist/sources/arxiv/2609.22737v1/source/KV-affineCY.tex',1143,1215,[35],'oriented support criterion and actual logCY family antecedent')
read('../poly-assist/sources/arxiv/2609.22737v1/source/KV-affineCY.tex',1396,1446,[35],'actual affine logCY definition and compactification hypothesis')
read('../poly-assist/sources/arxiv/2610.01829/source/CohomologyJbar2_v2.tex',473,499,[36],'general stability and rigidified separating-node sheaf product')
read('../poly-assist/sources/arxiv/2610.01731/source/HodgeStd-padic.tex',1721,1749,[37],'cycle Gram rational inversion does not give integral saturation')
read('../poly-assist/sources/arxiv/2609.17506v1/source/Singular-hitting-measure.tex',455,495,[41],'scalar-character centering and harmonic distinction')
read('../poly-assist/sources/arxiv/2609.17506v1/source/Singular-hitting-measure.tex',552,593,[41],'surface relator coordinates and finite-order character cover')
read('../poly-assist/sources/arxiv/2609.24114v1/source/Imaginary_Non-CM_Fields_of__2_-Power_Degree.tex',334,397,[42],'Galois CM central conjugation guard, not field/type correspondence existence')
(P/'literal-source-reads-v1.json').write_text(json.dumps(S,indent=2,ensure_ascii=False))
# Direct source service contracts. Receiver geometry proofs remain separate from code checks.
services=[];cli=[]
def pin(p):
 p=pathlib.Path(p);r=p.read_bytes();return dict(path=str(p),bytes=len(r),sha256=hashlib.sha256(r).hexdigest())
for name,code,ischema,oschema,env,props in [
 ('bar3','bar_degree3_v1.py','Theory383BinomialBar3Input-v1','Theory383BinomialBar3Output-v1','sage',dict(rank=dict(type='integer',minimum=1,maximum=10),scale=dict(type='integer',minimum=2,maximum=5),quotient=dict(const='none'),requested_comparison=dict(const='graded-integral-cohomology'))),
 ('k3-product','k3_product_correspondence_v1.py','Theory383K3ProductInput-v1','Theory383K3ProductOutput-v1','python',dict(finite_branch_points=dict(type='array',minItems=5,maxItems=5,uniqueItems=True,items=dict(type='integer',minimum=-20,maximum=20)),exponent=dict(const=6),coefficient_ring=dict(enum=['Q','Z[1/6]']),claim_integral_isomorphism=dict(const=False))),
 ('supported-rees','supported_rees_v1.py','Theory383SupportedReesInput-v1','Theory383SupportedReesOutput-v1','python',dict(a=dict(type='integer',minimum=-100,maximum=100),b=dict(type='integer',minimum=-100,maximum=100),torus_mode=dict(enum=['unchanged','two-boundary-axes']),full_boundary=dict(const=True),claim_logCY=dict(const=False)))]:
 props={'schema':dict(const=ischema),**props};schema={'$schema':'https://json-schema.org/draft/2020-12/schema',**dict(type='object',additionalProperties=False,required=list(props),properties=props)};sp=P/f'{name}-input-schema-v1.json';sp.write_text(json.dumps(schema,indent=2))
 for kind in ['positive','changed','hostile']:
  ip=P/f'{name}-{kind}-input-v1.json';op=P/f'{name}-{kind}-output-v1.json';out=json.loads(op.read_text());assert out['status']==('guard-rejected'if kind=='hostile'else'checked');cli.append(dict(service=name,kind=kind,input=pin(ip),output=pin(op),exit_code=2 if kind=='hostile'else 0,status=out['status'],invocation=(['./campaign-code/theory361/run-python.sh']if env=='sage'else['python'])+[str(P/code),'--input',str(ip)]))
 services.append(dict(id='t383-'+name,name=name,implementation=pin(P/code),environment=env,arguments=['--input','{input}'],input_schema=ischema,schema_artifact=pin(sp),output_schema=oschema,max_input_bytes=100000,timeout_seconds=60,positive_example=pin(P/f'{name}-positive-input-v1.json'),changed_example=pin(P/f'{name}-changed-input-v1.json'),hostile_example=pin(P/f'{name}-hostile-input-v1.json'),dependencies=([dict(module='sympy',runtime='local Sage10.9 Python via campaign-code/theory361/run-python.sh')]if env=='sage'else[dict(module='Python3 standard library')]),evidence=[pin(P/'primary-proofs-v1.md')],authority='Separately callable checked instance; written geometry proof remains necessary; advisory for root registration',semantic_executable=True,native_composable=False,native_ports=0,automatic_promotions=0))
(P/'proposed-checked-services-v1.json').write_text(json.dumps(dict(services=services,registered=False,automatic_promotions=0),indent=2));(P/'public-cli-receipt-v1.json').write_text(json.dumps(dict(rows=cli,direct_invocations=True,public_registry_not_mutated=True,automatic_promotions=0),indent=2))
(P/'source-to-receiver-search-receipt-v1.json').write_text(json.dumps(dict(before_constructor_questions=pin(P/'before-search-v1.json'),actual_queries=pin(P/'search-receipt-v1.json'),source_reads=pin(P/'literal-source-reads-v1.json'),source_to_receiver_links={'Hermitian rational Gram':'actual CM11 integral cubic Smith blocks','six-line ordered cover':'proper K3 resolution and H2 tensor graph','moment spin response':'compact original disk2chain','same-stack compactified Jacobian':'two-node normalization sheaves and fibre Chow test','logCY support':'actual affine pole Rees with failed logCY antecedent','CM theta extraction':'actual finite-level K_ab/rationalH1 missing operand','conditional KS':'actual abelian seed but generic-SO antecedent fails'},automatic_promotions=0),indent=2))
print('PASS',len(S),'source spans and',len(services),'proposed direct services')
