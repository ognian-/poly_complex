from pathlib import Path
import ast,json,hashlib
D=Path(__file__).parent;SRC=Path('campaign-code/theory405/integral-history')
def ref(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
producer_seal=json.load(open(SRC/'seal-v1.json'))
assert all(ref(x['path'])['sha256']==x['sha256'] and ref(x['path'])['bytes']==x['bytes'] for x in producer_seal['files'])
for p in D.glob('*.py'):ast.parse(p.read_text())
records=json.load(open(SRC/'proposed-records-v1.json'))['records']
maps={
 'work2':([1,54],['independent-exact-receipts-v1.json'],['One free27-element orbit; no global equivariant section, coefficient bound or full fan.']),
 'attachment':([2,3,16,38,46,60],['independent-exact-receipts-v1.json'],['Actual43-cell completed torus block and retained wedge model only; original160Heisenberg/native singular comparisons remain.']),
 'q8':([4,73],['independent-exact-receipts-v1.json','q8-variance-review-v1.json'],['Literal rank9 module is H_2(N,Z), not fullH^2(N,Z).','Positive cohomological LHS operands require reviewed dual/UCT odd-torsion adapter; p0 and LHS differentials remain.']),
 'signed':([5],['independent-exact-receipts-v1.json'],['Uniform integral first-syzygy generation d>=6; higher/minimal resolution and geometric adapter remain.']),
 'force':([6,36],['independent-symbolic-receipts-v1.json'],['Horizontal endpoints individually possible; common flux, y endpoints, boundary and initialization are not solved.']),
 'density':([7],['independent-symbolic-receipts-v1.json'],['Pullback density and metric together on a coordinate strip; no unchanged global torus density.']),
 'finite_chamber':([25,67],['independent-symbolic-receipts-v1.json'],['Only declared finite chamber coefficient algebra and unital embedding obstruction; whole building remains.']),
 'GKSL':([28,58,66],['independent-symbolic-receipts-v1.json'],['Fixed algebra I81 tensorM2 differs from invariant directsum81M2; only all-observables-conserved M6 embedding excluded.']),
 'cable':([37,55,61],['independent-exact-receipts-v1.json'],['Constant-edge lift fails operator domain; form-domain and closed-resolvent input remain legitimate.']),
 'residue':([39],['independent-exact-receipts-v1.json'],['No nonzero power splits the original torsion-free lattice extension; mod3 identity does not split it.']),
 'machine':([40,44,56,63,75],['machine-review-receipts-v2.json','machine-service-candidate-v2.json'],['Use corrected review-owned v2: source initial tape has all negative cells blank and two startup transitions.','Tape computes the integer DAG; host normalizes rational outputs.','Public counts<=10^6, history<=8; no native seven-rule or analytic EML/physical realization.']),
 'crystal':([42],['independent-exact-receipts-v1.json'],['Canonical rational crystalline projector; polynomial denominator9 does not exclude every integral lattice projector.']),
 'witt':([48],['independent-symbolic-receipts-v1.json'],['Finite ordinary W4 subgroup only; F lower-bound proof uses established W3 independence, no singular V injectivity assumption.']),
 'historical':([53],['independent-symbolic-receipts-v1.json'],['Singular seven-chain and degree-minus-two slant; not algebraic cycle or original poly map.']),
 'graded_projection':([72],['independent-exact-receipts-v1.json'],['Rational cochain homotopy and cohomology cups only; different positive metric and nonunit denominators retained.']),
 'octic':([79],['independent-symbolic-receipts-v1.json'],['Actual selected degree64 chart shows excess; no proper cycle pullback, universal multiplicity64 or full24class columns.']),
 'elliptic':([83],['period-review-receipts-v1.json'],['Actual chosen elliptic Betti/deRham bases; original Pham-to-elliptic marking is a separate root result.'])}
reviews=[]
for rec in records:
 family=next(k for k,v in maps.items()if rec['ordinal']in v[0]);_,files,guards=maps[family]
 reviews.append({'ordinal':rec['ordinal'],'record_id':rec['id'],'family':family,'status':'ACCEPT-WITH-CORRECTION'if family in['q8','machine']else'ACCEPT-SCOPED','severity':'required-typing-or-execution-correction'if family in['q8','machine']else'none','reviewed_authority':['independently-reconstructed-exact-local-computations','written-receiver-local-argument'],'qualifications':guards,'evidence':[ref(D/f)for f in files],'full_parent_closed':False,'native_composable':False,'formal_kernel_checked':False,'automatic_promotions':0})
assert len(reviews)==len({r['ordinal']for r in reviews})==34
(D/'per-ordinal-reviewed-qualifications-v1.json').write_text(json.dumps({'schema':'Theory405IntegralPerOrdinalReview-v1','reviews':reviews,'automatic_promotions':0},indent=2)+'\n')
successful=['reconstruct-exact-v2.log','machine-review-v2.log','period-review-v3.log','review-symbolic-v2.log','q8-variance-review-v1.log','correspondence-image-review-v2.log']
assert all('PASS'in(D/f).read_text()and'Traceback'not in(D/f).read_text()for f in successful)
validation={'schema':'Theory405IntegralReviewValidation-v1','status':'PASS-WITH-REQUIRED-CORRECTIONS','producer_seal':ref(SRC/'seal-v1.json'),'all_producer_sealed_files_unchanged':True,'record_count':34,'reviewed_family_count':len(maps),'code_ast_files':len(list(D.glob('*.py'))),'log_qualifications':['Initial generic signed saturation was interrupted and replaced by explicit unit-pivot and right-inverse checking.','Period check first hit two Sage API mismatches; final v3 log passes.','Default Python lacks sympy; symbolic check uses the documented Sage runtime and final v2 log passes.','Correspondence basis was initially tested as rows; source stores a column basis, now explicitly checked and qualified.'],'successful_logs':[ref(D/f)for f in successful],'automatic_promotions':0}
(D/'validation-v1.json').write_text(json.dumps(validation,indent=2)+'\n')
receipts=['independent-exact-receipts-v1.json','independent-symbolic-receipts-v1.json','q8-variance-review-v1.json','period-review-receipts-v1.json','machine-review-receipts-v2.json','correspondence-image-review-v1.json']
packet={'schema':'Theory405IndependentIntegralReviewAdvisory-v1','status':'PASS-WITH-REQUIRED-CORRECTIONS','reviewed_records':34,'reviewed_families':len(maps),'producer_packet':ref(SRC/'advisory-packet-v1.json'),'producer_seal':ref(SRC/'seal-v1.json'),'review':ref(D/'review-v1.md'),'per_ordinal_qualifications':ref(D/'per-ordinal-reviewed-qualifications-v1.json'),'required_corrections':['Q8: homology lattice versus cohomology coefficient requires explicit dual/UCT positive-degree adapter; superscript group cohomology throughout.','Machine: adopt reviewed v2 two-step source initialization; rational normalization remains host reporting.'],'corrected_service_candidate':ref(D/'machine-service-candidate-v2.json'),'independent_receipts':[ref(D/f)for f in receipts],'validation':ref(D/'validation-v1.json'),'relevant_source_pins':[ref(p)for p in ['campaign-code/theory402/integral-history/hesselholt-text-v1.txt','../poly-assist/sources/arxiv/2609.37610/source/main.tex','/home/ogi-agent/github/openai/math/lean/ComparatorChallenges/BalancedThreeStack.lean']],'effort_estimate':{'unit':'relative substantive review/repair effort; not measured elapsed time or independent sample count','total':17,'source_to_execution':7,'source_components':['Signed source-field-to-integral proof and exact reconstruction','W4 basic differential/FVR receiver proof','Literal OAI source initialization repair and executable public probes']},'root_marking_credit':'Exact Smith/adjoint image check only; no duplicate geometric or period-enumeration adjudication.','root_adoption_required':True,'automatic_promotions':0}
(D/'advisory-packet-v1.json').write_text(json.dumps(packet,indent=2)+'\n')
files=[ref(p)for p in sorted(D.iterdir())if p.is_file()and p.name!='seal-v1.json'];(D/'seal-v1.json').write_text(json.dumps({'schema':'Theory405IndependentIntegralReviewSeal-v1','files':files,'root_adoption_required':True,'automatic_promotions':0},indent=2)+'\n')
print(json.dumps({'packet':ref(D/'advisory-packet-v1.json'),'seal':ref(D/'seal-v1.json'),'files':len(files)}))
