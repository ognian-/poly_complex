from pathlib import Path
import json,gzip,hashlib,os
D=Path(__file__).resolve().parent;R=D.parents[2];OLD=R/'campaign-code/theory428/integral-history'
def read(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=os.path.relpath(p,R),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,j):return dict(manifest=pin(p),json_pointer=j,full_record_preserved=True)
def write(n,o):
 b=(json.dumps(o,ensure_ascii=False,indent=None if n.endswith('gz')else 2)+'\n').encode();(D/n).write_bytes(gzip.compress(b,mtime=0)if n.endswith('gz')else b)
role=read('campaign-code/theory429/opening-engineering/projection-v1/integral-history-view-v1.json');records=read(D/'mathematical-family-records-v1.json')['records'];rec={x['family_id']:x for x in records};tests=read(D/'per-test-results-v1.json')['rows'];byord={x['ordinal']:i for i,x in enumerate(tests)}
apps=[('2609.19560v1','../poly-assist/sources/arxiv/2609.19560v1/source/main_arxiv.tex','496-531','unit','New integral unit contraction on strand25 and triple-word homotopy; field theorem is not imported over integers.'),('2609.31389','../poly-assist/sources/arxiv/2609.31389/source/vaaler.tex','149-158','metric','Previously unconverted hollow quadratic rounding is executed on actual normalized Work2/Q8 Grams and exact KKT-box corners.'),('2609.30700','../poly-assist/sources/arxiv/2609.30700/source/cgmm.tex','886-905,1080-1100,1249-1307','choice','Previously unconverted probability-chain/prism mechanism is rebuilt on literal original cubical boundaries with actual initialized history marginals; strict cups/positivity fail and remain visible.'),('milne-cft-v403-II3','campaign-code/theory427/root/sources/milne-cft-v403.pdf','ChapterII Proposition1.11 pp62-63 (not the separate II3 norm-shift application)','q8','Finite regular-module/Shapiro idea becomes explicit integral Q8 orbit sections; actual translations and their denominator3 graph are derived in the original marking.'),('hatcher-AT-20261016','campaign-code/theory427/integral-history/hatcher-AT-20261016.pdf','Section4.2 relative Hurewicz and wedge/product; printedp475 suspended Hopf composition','postnikov','Relative wedge/product proof yields complete native pi5, then actual affine/deck exterior action executes finite supports.'),('2609.23831v1','../poly-assist/sources/arxiv/2609.23831v1/source/main.tex','235-245 and2557-2673: connection pullback, based holonomy and flatness','thin','Curved pullback receiver retains actual central gauge and subgroup induction, reducing rank16 to8 without claiming flatness.')]
# Discover actual source filename rather than fabricate a source path.
for i,a in enumerate(apps):
 if not(R/a[1]).exists():
  candidates=list((R/'../poly-assist/sources/arxiv/2609.23831v1/source').glob('*.tex'));assert len(candidates)==1;apps[i]=(a[0],os.path.relpath(candidates[0],R),*a[2:])
rows=[]
for sid,path,anchor,k,desc in apps:rows.append(dict(source_id=sid,source_body=pin(path),exact_anchor=anchor,prospective_questions=pin(D/'search-freeze-v1.json'),actual_receiver=rec[k]['actual_receiver'],consumer_test_ordinals=rec[k]['consumer_test_ordinals'],family_id=k,new_implementation_and_hypothesis_comparison=desc,implementation_evidence=rec[k]['evidence'],authority='source-informed receiver-local proof/checker; root adjudication required',native_composable=False,original_source_predicate_closed=False,new_paper_body_credit=0,reading_setup_and_generated_rows_credit=0,automatic_promotions=0))
write('source-to-execution-v1.json',dict(schema='Theory429IntegralSourceToExecution-v1',rows=rows,source_rows_counted_by_mathematical_family=True,automatic_promotions=0))
ifs=read(D/'interface-applications-v1.json')['families'];mapping=[14,21,31,0,1,1,0,14,31,32,24,26,2,29,15,2,14,5,1,26,36,1,37,37,12,13,8,6,4,17,16,33,8,11,3,19,20,19,27,18,22,22,27,19,27,20];orig=[]
for i,o in enumerate(read(OLD/'original46-source-comparisons-v1.json')['rows']):
 z={k:v for k,v in o.items()if k not in ['current428_hypothesis_comparison','historical_comparison']};z.update(current429_hypothesis_comparison=ifs[mapping[i]]['current429_receiver_local_comparison'],historical_comparison=ref(OLD/'original46-source-comparisons-v1.json',f'/rows/{i}'),current_interface_application=ref(D/'interface-applications-v1.json',f'/families/{mapping[i]}'));orig.append(z)
write('original46-source-comparisons-v1.json',dict(schema='Theory429IntegralOriginal46SourceComparisons-v1',rows=orig,new_original46_executions=0,automatic_promotions=0))
sourcepath=role['current_complete_inputs']['source_followups']['path'];src=read(sourcepath);ids={z['source_id']for z in role['current_source_consumers']if z['source_kind']=='supplemental'}
# Explicit source-receiver dispatch: this is a semantic comparison, not new execution.
groups={
'q8':['carry-2609.19299v1','finite-transfer-2609.27799','nilmanifold-2609.40042v1','resolution-2609.24573v1','2609.24951v1-polynomial-Shapiro','2610.01948','milne-cft-v403-II3'],
'unit':['2609.33826-integral-transfer','2609.19560v1','2610.02987'],
'choice':['1212.4375-first-order-lumpability','2609.14957v1-conditional-fibre-law','2609.17802v1-conditional-coupling','conditional-dpp-2609.20556','2609.20556v1','2609.22685v1','2603.26321v2','OAI376'],
'boundary':['cantor-af-2610.01460','gardella-tracial-amenability-2024'],
'postnikov':['2401.04477v3','brown-higgins-sivera-20231109','hatcher-AT-20261016','ntnu-pi4s3-20261016','2609.23871v1'],
'thin':['2609.23831v1','2609.30976'],
'metric':['2609.20517v1','2609.21620v1','numerical-Cartan-2609.29598v1-polarized-integral-lattice','2609.21271v1-block-inversion'],
'analytic':['2609.15486v1','2609.19115v1-Green-separator','riesz-2609.24458v1','schur-2609.34751','farsi-1701.05321v1','lang-1998','pearson-bellissard-0802.1336v2','t415-graph-bidomain-2609.18351v1','2610.06136-fractional-Gamma-kernel','DLMF7.7.1-and8.4.6','DLMF8.8.5-inherited-positive-series','dlmf-gamma-beta-2026-10-15','Stacks07HQ','hesselholt-big-de-rham-witt-notes','t415-root-Cech-Cartier-2609.34819','2609.30236v1'],
'geometry':['2609.09509v2-stable-kernel-twist','2609.17703v1-prym-polarization','2609.23941v1','2609.27916-polarized-lattice','2610.01731','bruin-flynn-testa-1401.0580-genus2-3torsion','dembele-honda-tate-2023-dieudonne-kernel','huybrechts-K3-Picard-injectivity-Chow','kerz-saito-2015-finitefield-chow-modulus','milne-JV-Jacobian-divisorial-correspondence','milne-abelian-varieties','milne-monic-modular-integrality','milne-svi-Riemann-integral-Hodge','molin-neurohr-1707.07249','neurohr-thesis-2018','frauendiener-klein-1510.09063']}
assigned={sid:k for k,ss in groups.items()for sid in ss};assert set(assigned)==ids,(set(assigned)-ids,ids-set(assigned));supp=[]
oldss={r['source_id']:r for r in read(OLD/'supplemental-source-comparisons-v1.json')['rows']}
for sid in sorted(ids):
 idx=next(i for i,r in enumerate(src['additional_source_followups'])if r['id']==sid);k=assigned[sid]
 if k in rec:txt=rec[k]['statement']+' Guard: '+rec[k]['guards'][0]
 elif k=='analytic':txt='Current analytic producers: actual12-path common-time field; all signed edge orthants fail;324 Schur memory; noncentral form-domain entropy; length4 Witt visibility; beta16^-n error; rational bit cost; Gamma score/L2 threshold. The exact source receiver and original consumer map stay separate, as detailed in the current per-test pass.'
 else:txt='Root now supplies an actual polarized quaternion abelian carrier, classical CM classification and non-CM E0 obstruction; the literal translation projector has denominator3. These do not manufacture the source-specific proper cycle, original marking, field/type, regulator or tensor target preserved in the exact source watch.'
 row=dict(source_id=sid,current_source_watch=ref(sourcepath,f'/additional_source_followups/{idx}'),exact_original_hypotheses_and_applications_preserved=True,current_receiver_local_comparison=txt,source_execution_credit=0,original_source_predicate_closed=False,automatic_promotions=0)
 if sid in oldss:row['previous_specific_comparison']=oldss[sid]
 supp.append(row)
write('supplemental-source-comparisons-v1.json',dict(schema='Theory429IntegralSupplementalComparisons-v1',rows=supp,automatic_promotions=0));si={r['source_id']:i for i,r in enumerate(supp)};cons=[]
for z in role['current_source_consumers']:
 sid=z['source_id'];r=dict(**z,current_consumer_pass=ref(D/'per-test-results-v1.json',f'/rows/{byord[z["consumer_test_ordinal"]]}'),original_consumer_interface_supplied=False,full_parent_closed=False,reference_expansion_execution_credit=0,automatic_promotions=0)
 if z['source_kind']=='supplemental':r['specific_source_comparison']=ref(D/'supplemental-source-comparisons-v1.json',f'/rows/{si[sid]}')
 else:
  a=src['source_actions'][int(sid)];js=[i for i,x in enumerate(orig)if x['registered_producer_obligation']==a['registered_commitment_id']];assert js;r['specific_source_comparisons']=[ref(D/'original46-source-comparisons-v1.json',f'/rows/{i}')for i in js]
 cons.append(r)
write('source-consumer-passes-v1.json.gz',dict(schema='Theory429IntegralSourceConsumerPasses-v1',rows=cons,actual_new_implementations=pin(D/'source-to-execution-v1.json'),automatic_promotions=0));print('PASS6sourceapplications46literal',len(supp),'supplemental',len(cons),'consumers',flush=True)
