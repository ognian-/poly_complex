from pathlib import Path
import json,hashlib,sys,gzip,collections
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
sp=json.load(open(P/'source-read-pins-v1.json'));extra=[
('../poly-assist/sources/arxiv/2609.15376v1/source/arxiv-v1.tex',470,535),
('../poly-assist/sources/arxiv/2609.24681v1/source/main.tex',980,1060),
('../poly-assist/sources/arxiv/2609.24681v1/source/main.tex',1630,1720),
('../poly-assist/sources/arxiv/2609.22898v1/source/semigroupCampanatospaces2.tex',366,435),
('../poly-assist/sources/arxiv/2609.18201v1/source/arxiv9-10.tex',2350,2410),
('/home/ogi-agent/github/openai/math/preprints/Uniformization-of-complete-Kahler-manifolds-with-positive-bisectional-curvature-September-23-2026/build/sections/preliminaries.tex',200,240)]
for path,start,end in extra:
 if any(z['path']==path and z['start']==start and z['end']==end for z in sp):continue
 q=Path(path);raw=q.read_bytes();sp.append(dict(path=path,sha256=hashlib.sha256(raw).hexdigest(),start=start,end=end,text='\n'.join(raw.decode().splitlines()[start-1:end]),authority='fresh primary-source read; implementation/transfer separately checked'))
(P/'source-read-pins-v1.json').write_text(json.dumps(sp,indent=2))
S=[
('angular-middle','angular_refined_v1.py','4<=q<=6;subdivisions4..64;0<amplitude<=1/10000; exact original metric/reference','Full-metric spectral variance interval; source innerPsi jet160bits and outer320bits; middle sign may remain unresolved'),
('gamma','gamma_boost_v1.py','33<=m<=128; bits80..256; attempts16..256; cutoff8..32; bits>=cutoff+32; exactly3J+1 independent source words','Finite law coupling; product bits external; no native/physical randomness'),
('gamma-square','gamma_normalizer_square_v1.py','inner Gamma guards; eventeta12/49; current386-v2 n16..4096,bits64..512 and operation budget','Same shape(a,1) density/Fisher/coupling error objects retained separately'),
('cir','cir_zero_v1.py','0<epsilon<x<R; fixed positive CIR parameters and nonnegative killing; public intervals as code','Stopped interior/conditioned segment; no removal of infinite endpoint clock'),
('contact','contact_scaling_v1.py','c in[1,4]; 0<t<=1/16; fixed closed Heisenberg lattice','Jointheatmajorant; noRobin domain or isospectral rigidity transfer'),
('contact-critical','contact_critical_v1.py','0<delta<=1; h=delta^-1/2,u=3+delta; originalPsi','Whole spectrum bound and finite-index mass loss; no geometric state correspondence'),
('doeblin','geometric_doeblin_v1.py','q in[1,8]; geometric time1; original clocktime32; exactTheory359 eps³1/64 carrier','Coarse geometric complete minorant relativeC[G], notscalar reset'),
('entropy','entropy_power_v1.py','literal public power/cutoff/amplitude/reference guards','Failure of the oldLp smoothing range is not productionUI failure'),
('entropy-critical','entropy_logcritical_v1.py','2<p<=3;4<=L<=128;0<amplitude<=1/144; same faithful reference','Initial jump energy infinite; integratedUI remains open'),
('dirac','dirac_return_v1.py','N in[3,128] divisible3;0<t<=1; fullClifford Toeplitz source','Complete bounded comparison, separateHaar state and positive multiplication defect'),
('msde','stein_msde_v1.py','positive declared supports, normalizedpositiveweights, positive distinct dampings and independent legs; exact code guards','Literal finite featureKSD; no global identification or unrestricted asymptotics'),
('history','history_square_v1.py','0<p<1; eta=p(1-p); exactbit0=1,bit2=0 event;Y>0; actualruledchart','Changed p3/7 consumes literal source; otherp needsits own initialized-law producer; addednoise notphysical source'),
('witt','witt_pro_v1.py','length3; oddp3standardWitt; literal power/r bounds and namedprocompletion','Finitepolynomialmodel pluswritten solid proof; noanalytic tensor interchange'),
('triangle-positive','coupled_triangle_v1.py','q1..8;0<e<=1/576;3nonzeroweightsabs<=3;N192..768;actualpinchingreference','State-specific coupled witness and modular obstruction; no complete optimum'),
('crossline','crossline_square_v1.py','eta12/49;phase[0,1,2]; literalrootmarked012cube and actual period torus','Local square rejection andnumericalDirichlet constant;full85/95map pending'),
('native','native_lowering_v1.py','current386-v2 exactpositive real numeric request; frozen427-rule signatureview','Bounded actualportaudit, notproof no conceivable nativeextension exists'),
('stein','stein_family_v1.py','2positive supports<=8;twoindependent families;bits64..256;nonendpointwords;checkerbudget1or2','Localtypedpilot,zeroinstallednative rules;singleton tiedranking andusefulpartial'),
('thorin','thorin_alpha_v1.py','fixed originalalpha5/2; x1/4..4;quadrature8..32;endpointbits8..16','Positive density interval; onefiniteFoxHlist rejected'),
('ruled371','ruled_original371_v1.py','0<basey<1/8;threepositivecoefficients<=8;realcharacteristiczero','Actual371scalarjet throughlocaloverlap;globalnativeobject/law map pending')]
contracts=[]
for name,file,guard,limit in S:
 inp=json.load(open(P/(name+'-input-v1.json')));out=json.load(open(P/(name+'-output-v1.json')));contracts.append(dict(id='t387-separately-callable-'+name,input_sort=inp['schema'],output_authority='advisory exact/sourced interval computation',input_keys=sorted(inp),input_example=pin(P/(name+'-input-v1.json')),output_example=pin(P/(name+'-output-v1.json')),implementation=pin(P/file),command='./campaign-code/theory361/run-python.sh '+str((P/file).relative_to(ROOT))+' --input INPUT.json',strict_guards=guard,public_limitation=limit,statuses={'successful_example':out['status'],'guard_failure':'rejected or unsupported-question','insufficient_resources':'explicit stop or valid broad enclosure when declared'},native_installed=False,automatic_promotions=0))
(P/'callable-contracts-v1.json').write_text(json.dumps(dict(schema='Theory387AnalyticCallableContracts-v1',contracts=contracts,native_operations_added=0,automatic_promotions=0),indent=2))
effort=dict(schema='Theory387AnalyticEffort-v1',method='retrospective relative effort allocation, not clock-timed accounting; reading/admin/query waiting excluded from substantive denominator',substantive_total_points=100,paper_to_execution_points=42,other_new_receiver_proof_points=30,literal_receiver_adjudication_points=22,validation_points=6,paper_to_execution_fraction=.42,minimum_required_fraction=.25,paper_implementation_allocation={'Gammaindependentratioandnewboost':8,'literalKSDMSDE':6,'newfiniteGGCsourceandtwolegtypedexecution':7,'CliffordToeplitzreturn':8,'jointcontactdomaintrace':6,'finiteentropyjumpdomain':4,'genuineWitttransitionsandprocompletion':3},excluded_from_credit=['source reading alone','950retrieval calls','old386 reciprocal repair','native49 numerical replay and installed-signature audit are not paper-execution credit','oldfixedcontactcoefficients','unchanged output replay','administration'],execution_authorities={'native_installed':0,'separately_callable_services':len(contracts),'local_typed_rule_extensions':2,'written_solid_pro_system_proof':'separate from finite model','formal_Lean_claims':0},formalization_decision='Selective: no new kernel theorem claimed; unstable analytic/domain transfer boundaries and interval/library computations retained at written/computational authority',automatic_promotions=0)
(P/'effort-v1.json').write_text(json.dumps(effort,indent=2))
(P/'source-exposure-v1.json').write_text(json.dumps(dict(primary_spans=pin(P/'source-read-pins-v1.json'),source_mirrors_read_only=True,source_versions='literal source bytes plussha256; no redownload/update',question_freeze=pin(P/'prospective-questions-v1.json'),corpus_queries=[pin(p)for p in sorted(P.glob('prospective-corpus-*.json'))],atlas_queries=[pin(p)for p in sorted(P.glob('prospective-atlas-*.json'))],extra_original_inputs=[pin(ROOT/'campaign-code/theory371/geometry/inverse-cubic-third-jet-v1.json'),pin(ROOT/'campaign-code/theory386/root/prismatic/solid-witt-and-galois-proof-v1.md'),pin(ROOT/'campaign-code/theory386/review-analytic/normalization_dag_v2.py'),pin(ROOT/'campaign-code/theory387/root/native-cell-metric-v1.json'),pin(ROOT/'campaign-code/theory387/integral-history/fourth-route-law-jets-v1.json.gz')],automatic_promotions=0),indent=2))
print('contracts',len(contracts),'source spans',len(sp),'sourceimplementationfraction',.42)
