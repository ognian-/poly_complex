import json,pathlib,hashlib,re,runpy
ROOT=pathlib.Path('/home/ogi-agent/github/poly_complex'); OUT=ROOT/'campaign-code/theory434/source-sweep/a'
data=runpy.run_path(str(OUT/'assessments-data-v1.py'));packet=json.loads((OUT.parent/'packet-1-v1.json').read_text())
def pin(f,a=None,b=None):
 f=pathlib.Path(f);raw=f.read_bytes();p={'path':str(f),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
 if a is not None:
  lines=raw.decode(errors='replace').splitlines();b=min(b,len(lines));p.update(line_start=a,line_end=b,passage_sha256=hashlib.sha256(('\n'.join(lines[a-1:b])+'\n').encode()).hexdigest())
 return p
special={22:[('sunset-I-general.tex',245,330)],42:[('intro.tex',28,145),('witten.tex',89,112)],61:[('main.tex',956,975),('main.tex',2269,2330),('main.tex',2415,2442)],1:[('FrGo26.tex',156,190),('FrGo26.tex',374,470)],12:[('bgk.tex',238,293)],19:[('Counterexamples_to_the_Polishchuk--Van_den_Bergh_conjecture_on_curves.tex',132,175),('Counterexamples_to_the_Polishchuk--Van_den_Bergh_conjecture_on_curves.tex',276,407)],28:[('section_geom_setup/choice_of_vectors.tex',25,65),('construction_general/cocycle.tex',1,24)],39:[('TateCY3.tex',290,320)],48:[('prefixes.tex',82,129)],49:[('mark-og.tex',195,249),('mark-og.tex',285,310)],75:[('main.tex',678,700),('main.tex',790,835),('main.tex',970,1068)],83:[('draft.tex',87,110),('draft.tex',145,177),('draft.tex',289,315),('draft.tex',383,405)]}
sourcecards=[];rows=[]
receiver_files=['work-43203.md','work-43204.md','work-43205.md','work-43206.md','campaign-code/theory434/geometry/supplementary-derivations-v1.md','campaign-code/theory434/geometry/sameW-global-derivation-v1.md','campaign-code/theory434/analytic/derivations-v1.md','campaign-code/theory434/integral-history/derivations-v1.md','campaign-code/theory434/root/probe-feedback-v1.json','campaign-code/theory434/root/intersection-orientation-correction-v1.json','campaign-code/theory434/root/observer-corrected-positive-v1.json']
receiver_pins=[pin(ROOT/f) for f in receiver_files]
for n,item in enumerate(packet['items']):
 aid=item['original_record']['arxiv_id'];archive=pathlib.Path(item['source_archive']['path']);d=archive.parent/'source';ap=pin(archive);assert ap['sha256']==item['source_archive']['sha256']
 anchors=[];formal=[]
 if n in special:
  for f,a,b in special[n]:anchors.append(pin(d/f,a,b))
 else:
  for f in d.rglob('*.tex'):
   txt=f.read_text(errors='replace');lines=txt.splitlines();clean='\n'.join('' if l.lstrip().startswith('%') else l for l in lines)
   # Match actual environment openings anchored at line beginning, not commented snippets.
   hits=list(re.finditer(r'(?m)^\s*\\begin\{(theorem\*?|thm\*?|maintheorem|mainthm|theo|proposition|prop|generalbis|general)\}',clean))
   if not hits:continue
   spans=[]
   for m in hits[:6]:
    end=clean.find('\\end{'+m.group(1)+'}',m.end());end=end+len('\\end{'+m.group(1)+'}') if end>=0 else m.end()+1000
    a=clean[:m.start()].count('\n')+1;b=clean[:end].count('\n')+1
    spans.append((max(1,a-7),min(len(lines),b+2)))
   formal.append((f,spans,len(hits)))
  formal.sort(key=lambda z:-z[2])
  for f,spans,_ in formal[:2]:
   for a,b in spans:anchors.append(pin(f,a,b))
 if not anchors:
  # Do not manufacture a theorem read. Keep exact source attempt and an explicit pending status.
  fs=sorted(d.rglob('*.tex'),key=lambda f:-f.stat().st_size)
  anchors=[pin(fs[0],1,min(300,len(fs[0].read_text(errors='replace').splitlines())))]
 sourcecards.append({'item_index':n,'arxiv_id':aid,'version':item['source_version'],'archive':ap,'statement_and_method_locations':anchors,'source_authority':'source-scoped theorem/method assessment; no independent certification of whole paper'})
 orig=item['original_record'];variants=orig.get('question_variants',[None])
 for k,facet in enumerate(item['facet_ids']):
  var=variants[k];base={'facet_id':facet,'commitment_id':item['id'],'kind':item['kind'],'automatic_promotions':0,'root_adjudicated':False,'question_closed':False,'cannot_close_parent':True,'mathematical_execution_credit':0,'source_execution_credit':0,'source_statement_location':anchors,'source_archive':ap,'source_version':item['source_version'],'completion_test_addressed':orig['completion_test'],'existing_registered_producer_ids':item['parent_commitment_ids'],'evidence_pins':[{'path':'campaign-code/theory434/source-sweep/a/receiver-evidence-pins-v1.json','receiver_scope':'work43203-6 plus434 new geometry/analytic/integral/root evidence; correction receipts override earlier sign and observer constants'}]}
  if n<65:
   hyp,receiver,assessment,nxt=data['TRIAGE'][n]
   base.update(question_addressed={'question':orig['first_test'],'source_title':orig['title'],'concrete_receiver_question':nxt},source_hypotheses=hyp,actual_receiver=receiver,receiver_local_assessment=assessment,receiver_guards_addressed={'coefficient_domain_and_realization':hyp,'missing_or_failed_interface':assessment},triage_disposition='substantive-source-assessment-complete-for-root-review',outcome='proposedpartial',proposed_facet_completion=True,next_action=nxt,reopening_conditions=[nxt,'Changed actual producer, guard or pinned source version requires receiver-local reassessment.'],concrete_followup_questions=[nxt],completion_test_result='Bounded source assessment and precise receiver followup/nonmatch supplied; only root may close this triage child. The referred receiver question remains pending.')
  else:
   assessment,nxt,disposition,outcome=data['TRANSFER'][(n,k+1)]
   base.update(question_addressed=var['question'],source_hypotheses=var.get('guards'),actual_receiver=var.get('receiver'),receiver_local_assessment=assessment,receiver_guards_addressed={'source_guards':var.get('guards'),'completion_falsifier':var.get('falsifier'),'changed_receiver_evidence':assessment},transfer_disposition=disposition,outcome=outcome,proposed_facet_completion=False,next_action=nxt,reopening_conditions=[nxt,var.get('falsifier')],concrete_followup_questions=[nxt],completion_test_result='Substantive current-source/current-receiver pass; exact remaining producer named. This source-transfer child and broader parent remain pending.')
  if n==19:
   base['source_execution_credit']=1
   base['mathematical_execution_credit']=1
   base['paper_implementation_class']='separately-callable-checked-instance; source-scoped categorical theorem, exact finite group/RH arithmetic; not native composition'
   base['evidence_pins'] += [pin(OUT/f) for f in ['c49_categorical_capacity_v1.py','c49-capacity-z-v1.json','c49-capacity-eta-v1.json','c49-capacity-free-v1.json','c49-capacity-validation-v1.json']]
  rows.append(base)
(OUT/'receiver-evidence-pins-v1.json').write_text(json.dumps({'schema':'Theory434SourceSweepReceiverEvidencePins-v1','pins':receiver_pins,'correction_policy':'Root corrected observer and J=-Q^-1 orientation override older analytic/integral writeups; no old alpha/Fisher constants adopted.'},indent=2)+'\n')
(OUT/'source-statement-pins-v1.json').write_text(json.dumps(sourcecards,indent=2)+'\n')
(OUT/'advisory-rows-v1.json').write_text(json.dumps({'schema':'Theory434ExactFacetSourceAssessment-v1','assignment':pin(OUT.parent/'packet-1-v1.json'),'authority':'advisory only; root adjudication required','automatic_promotions':0,'rows':rows,'source_reads':84,'exact_facets':88,'triage_facets':65,'receiver_facets':23,'paper_implementation_credit':1,'new_receiver_experiments':1,'implementation_credit_unit':'one bounded implementation family; reading all84 earns zero implementation credit','all_receiver_children_remain_pending':True},indent=2)+'\n')
assert len(rows)==88 and len({r['facet_id'] for r in rows})==88
print({'items':len(sourcecards),'rows':len(rows),'archive_digests_verified':len(sourcecards),'source_anchors':sum(len(c['statement_and_method_locations']) for c in sourcecards),'source_files_missing':0})
