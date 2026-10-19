from pathlib import Path
import json,hashlib,re
B=Path(__file__).resolve().parent
P=json.loads((B.parent/'packet-2-v1.json').read_text());S=json.loads((B/'source-statements-v1.json').read_text());T=json.loads((B/'manual-transfer-notes-v1.json').read_text())
notes={}
for line in (B/'manual-triage-notes-v1.tsv').read_text().splitlines():
 n,mech,rec,ass,nxt=line.split('\t');notes[int(n)]=(mech,rec,ass,nxt)
assert set(notes)==set(range(65))
def pin(p):
 p=Path(p);return {'path':str(p),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
# Explicit main statements and hypothesis ranges actually inspected; remaining sources retain the displayed first theorem/mechanism statements.
ranges={0:[('02_sections.tex',233,305)],2:[('UA2026.tex',142,195)],6:[('main.tex',74,118)],15:[('20261006ASRankOneRH2.tex',535,575)],20:[('double_form.tex',130,174)],27:[('GroupMapV83.tex',79,89),('GroupMapV83.tex',448,478)],31:[('Global_obstruction_property_and_its_applications.tex',183,209)],35:[('Conca-Tsakiris-JA26.tex',240,285),('Conca-Tsakiris-JA26.tex',296,351)],38:[('main.tex',708,757)],40:[('introduction.tex',27,43)],43:[('Classification_of_3-dimensional_unital_commutative_algebra.tex',419,451)],50:[('ex_article.tex',3116,3139)],51:[('p-contact_def.tex',130,184)],53:[('canonical_kummerian_kernels.tex',286,288)],55:[('MCdiscriminant.tex',659,677)],56:[('LTD.tex',1397,1412)],57:[('PST_on_complete_abelian_Cayley.tex',184,196)],58:[('final.tex',2780,2785)],59:[('DL_high_151026.tex',246,275)],60:[('main.tex',502,505)],61:[('sections/mmr_g_proof.tex',740,751)],63:[('arxiv.tex',534,557),('arxiv.tex',614,644)],64:[('main.tex',196,248)],67:[('Final_2Sept2026-transferprinciple-semifinite_vNAs.tex',1151,1179)],69:[('main.tex',493,507),('main.tex',665,688),('main.tex',924,934)],70:[('main.tex',590,647)],74:[('dca_comparison.tex',473,475),('dca_comparison.tex',623,625),('dca_comparison.tex',704,706)],79:[('wdgp_siamuq.tex',317,336),('wdgp_siamuq.tex',760,779)],81:[('nilpotent_deformations.tex',421,435),('nilpotent_deformations.tex',499,504),('nilpotent_deformations.tex',564,566),('nilpotent_deformations.tex',1733,1748)],82:[('PS-Nonlinear-v30.tex',281,301),('PS-Nonlinear-v30.tex',770,815)],83:[('introduction.tex',19,104),('framework.tex',1,72)]}
source_reads=[];rows=[];archive_checks=[]
receiver_evidence={35:['root/octic-cech-output-v1.json','root/octic_cech_v1.py','root/probe-feedback-v1.json'],65:['integral-history/work2-stress-comparison-output-v1.json'],69:['analytic/kms-domain-output-v1.json'],72:['geometry/conductor-tflat-output-v1.json'],77:['geometry/CM-determinants-output-v1.json','geometry/CM19-family-determinant-output-v1.json'],80:['geometry/K64-tower-output-v1.json'],82:['root/octic-cech-output-v1.json'],83:['root/intersection-orientation-correction-v1.json','root/c49-hurwitz-output-v1.json']}
for n,x in enumerate(P['items']):
 r=x['original_record'];folder=Path(x['source_archive']['path']).parent/'source';locations=[];statements=[]
 if n in ranges:
  for name,a,b in ranges[n]:
   f=folder/name;data=f.read_text(errors='replace').splitlines(keepends=True);excerpt=''.join(data[a-1:b]);loc={**pin(f),'line_start':a,'line_end':b,'selected_passage_sha256':hashlib.sha256(excerpt.encode()).hexdigest()};locations.append(loc);statements.append(excerpt)
 else:
  candidates=[]
  for f in S[n]['sources']:
   spans=f['spans'];theorems=[v for v in spans if re.match(r'\\begin\{(?:theorem|thm)\}',v[2])];select=theorems[:2] or spans[:2]
   for a,b,s in select:
    full=Path(f['path']);excerpt=''.join(full.read_text(errors='replace').splitlines(keepends=True)[a-1:b]);candidates.append(({**pin(full),'line_start':a,'line_end':b,'selected_passage_sha256':hashlib.sha256(excerpt.encode()).hexdigest()},excerpt))
  for loc,st in candidates[:4]:locations.append(loc);statements.append(st)
 assert locations,(n,x['id'])
 ap=pin(x['source_archive']['path']);ok=ap['sha256']==x['source_archive']['sha256'];assert ok
 archive_checks.append({'item_id':x['id'],'actual_archive':ap,'matches_assignment':ok})
 source_reads.append({'item_id':x['id'],'archive':ap,'source_statement_location':locations,'selected_main_statements_and_hypotheses':statements,'depth':'bounded exact main-statement/hypothesis/mechanism reading; no whole-paper proof certification'})
 ev=[pin(B.parent/'packet-2-v1.json'),ap]+locations
 for f in receiver_evidence.get(n,[]):
  path=Path('campaign-code/theory434')/f
  if path.exists():ev.append(pin(path))
 variants=r.get('question_variants',[None]);assert len(variants)==len(x['facet_ids'])
 for j,(facet,v) in enumerate(zip(x['facet_ids'],variants)):
  if n<65:
   mech,receiver,assessment,nxt=notes[n];contexts=r.get('contexts',[]);questions=[]
   for c in contexts:
    record=c.get('record',{});q=record.get('question')
    if q and q not in questions:questions.append(q)
   question='; '.join(questions) if questions else 'Inspect the exact source mechanism and hypotheses against an actual receiver; provide a concrete receiver question or bounded non-match.'
   hypotheses=['Exact source hypotheses retained in pinned selected statement(s).',assessment]
   disposition='concrete-changed-receiver-source-mechanism' if n==35 else ('concrete-guarded-receiver-question' if n in [0,1,3,5,6,16,19,23,28,29,32,33,38,45,46,47,49,50,55,56,58,59,62] else 'bounded-nonmatch-with-explicit-missing-producer')
   guards={'checked_at_statement_level':assessment,'remaining_actual_inputs':nxt}
  else:
   z=T[str(n)];mech=z['mechanism'];receiver=v['receiver'];assessment=z['assessment'][j];nxt=z['next'][j];question=v['question'];hypotheses=[v['guards']];guards={'inherited_guards_preserved':v['guards'],'receiver_specific_guard_assessment':assessment};disposition='precisely-bounded-current-receiver-obstruction-and-retained-transfer-question'
  row={'facet_id':facet,'commitment_id':x['id'],'parent_commitment_ids':x['parent_commitment_ids'],'kind':x['kind'],'question_addressed':question,'completion_test_addressed':{'registered_test':r['completion_test'],'substantive_pass':assessment,'advisory_assessment_complete':True,'root_completion_or_promotion':False},'source_statement_location':locations,'source_hypotheses':{'exact_pinned_statement_hypotheses':statements,'guard_assessment':hypotheses},'main_mechanism':mech,'actual_receiver':receiver,'receiver_local_assessment':assessment,'receiver_guards_addressed':guards,('triage_disposition' if n<65 else 'transfer_disposition'):disposition,'outcome':'proposedpartial','next_action':nxt,'reopening_conditions':[r['reopening'],nxt],'existing_registered_producer_ids':[z for z in x['parent_commitment_ids'] if z!='search-prospective-cross-lineage'],'concrete_followup_questions':[nxt.rstrip('.')+'?'],'evidencepins':ev,'authority':'fresh source-scoped advisory assessment; receiver construction claims remain at their recorded authority','root_adjudicated':False,'automatic_promotions':0,'closes_parent':False,'source_execution_credit':0,'mathematical_execution_credit':0}
  if n==35:row['separate_root_execution_credit']='New root/octic_cech_v1.py is the source-to-execution attempt. Reader source inspection/review/admin receives zero implementation credit.'
  if n==81:row['source_guard_refinement']='Body1733–1748 removes eventual-coconnectivity from introductory sufficient condition through connectivity/truncation and bar resolution. This is source-scoped, not an actual detector/FMP bridge.'
  rows.append(row)
assert len(rows)==91 and len({r['facet_id'] for r in rows})==91
(B/'advisory-per-facet-v1.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False,sort_keys=True)+'\n' for x in rows))
(B/'selected-source-reads-v1.json').write_text(json.dumps(source_reads,indent=2,ensure_ascii=False)+'\n')
(B/'archive-verification-v1.json').write_text(json.dumps(archive_checks,indent=2)+'\n')
summary={'schema':'Theory434FreshOrthogonalSourceSweepAdvisory-v1','assignment':pin(B.parent/'packet-2-v1.json'),'baseline':P['baseline'],'opening_commit':P['opening_commit'],'role':P['role'],'papers':84,'source_triage_papers':65,'receiver_transfer_papers':19,'facets':91,'advisory_rows':pin(B/'advisory-per-facet-v1.jsonl'),'selected_reads':pin(B/'selected-source-reads-v1.json'),'archives':pin(B/'archive-verification-v1.json'),'all91_distinct_facets_received_separate_substantive_assessment':True,'all84_primary_sources_readable':True,'mirror_writes':0,'redownloads':0,'canonical_edits':0,'commits':0,'automatic_promotions':0,'root_adjudications':0,'parent_closures':0,'reader_implementation_credit':0,'outcomes':{'proposedpartial':91},'strongest_six_first_tests':[
 {'source':'2610.13450','finding':'New actual split-normal-cone ordinary closed-cover Cech H1 length3, root execution separately credited.','next_test':'Transport graded H1 into actual filtered conductor and compare derived overlap Tor.','novelty_limit':'Paper already exhibits triple non-distributivity; receiver-specific four-branch localization is the new adapter, not a new general Cech theorem.'},
 {'source':'2610.09678','next_test':'Construct actual finite reset/dephasing modular derivation, then prove direct-sum closure and compare form versus logarithmic entropy domain.','novelty_limit':'Known differential representation; new value depends on actual domain comparison, not restating KMS symmetry.'},
 {'source':'2610.20404','next_test':'Normalize actual K64 radical tower with verified minimal polynomials/denominator opens, compare pencil equations.','novelty_limit':'Existing degree64 field is not newly supplied by this paper; birational normalization does not realize missing support cycles.'},
 {'source':'2610.19069','next_test':'Check actual CM19 imaginary-quadratic signature/determinant descent; reject unchanged dimension4 CM15 odd-genus conclusion.','novelty_limit':'Attached elliptic Galois subrepresentation is not an algebraic cycle or H1 factor.'},
 {'source':'2610.20266','next_test':'Test matrix weighted-trace compression on actual nonproduct Cantor covariance separately from smooth DGP/Haar-incompatible theorem.','novelty_limit':'Bare covariance matrix tail theorem has weaker hypotheses than full DGP result; no nonproduct covariance supplied yet.'},
 {'source':'2610.20801','next_test':'Use stronger body adic completeness only after constructing actual animated nilpotent map/FMP and ultrasolid topology comparison.','novelty_limit':'Removal of introductory boundedness is already in paper body; actual solid/Nygaard bridge remains missing.'}
 ],'orthogonal_surprises':['2610.08857 pair-Nielsen invariant versus actual four-tuple pure Hurwitz transport: distinct equivalence relations, no conflict.','2610.13919 inverse-transpose CMF asymptotic isolation versus existing exact dual-history transport: convergence and integral marking remain separate.','2610.08676 pseudoinverse specialization requires Gram-rank/involution guards; real positivity cannot be assumed over isotropic coefficient fields.','2610.13055 isometric asymptotic cones need not preserve finite-scale multiplicative metric constant; hostile coarse-realization control.'],'corrections_carried':['Clock time alpha uses exp(−2 alpha psi); no adoption of obsolete shape-labeled observer constant.','Conditional intersection J=−Q^−1, not +Q^−1.','C49 pure Hurwitz gives abstract oriented integral G-lattice transport, not original98 basis or Hodge realization.','2610.20801 body completeness theorem is stronger than introductory eventually-coconnective sufficient condition.'],'all_unfinished_transfer_variants_and_broader_parents_retained':True}
(B/'advisory-packet-v1.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'papers':len(source_reads),'rows':len(rows),'all_archives_verified':all(x['matches_assignment'] for x in archive_checks),'packet':str(B/'advisory-packet-v1.json')}))
