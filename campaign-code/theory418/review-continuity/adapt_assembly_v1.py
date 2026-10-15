from pathlib import Path
import re,ast,difflib
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
old=R/'campaign-code/theory417/review-continuity/assemble_v3.py';s=old.read_text();s=s.replace('Theory417','Theory418').replace('theory417/','theory418/').replace("id='t418-'","id='t419-'").replace("removeprefix('t417-')","removeprefix('t418-')").replace('successor_campaign=418','successor_campaign=419').replace('current_campaign=417','current_campaign=418')
for a,b in [('2275','2272'),('5070','5067'),('283','286'),('155','158'),('950','992'),('4604','4824'),('859','905'),('558','557'),('112','119')]:s=re.sub(r'\b'+a+r'\b',b,s)
s=s.replace('all558_opening','all557_opening').replace('all2275_opening','all2272_opening').replace('and112_supplement','and119_supplement')
s=s.replace("sem=pin(P+'semantic-review-v3.md')","sem=mp")
s=s.replace("reviews=[pin(D+p)for p in ['review-geometry/advisory-v2.json','review-integral/advisory-v1.json','review-marking/advisory-packet-v1.json']]","reviews=[]")
s=s.replace("pin(P+'semantic-final-addendum-v1.json')","pin(D+'root/research-qualification-v1.json')")
s=s.replace("pin(P+'family-quotient-v2.json')","pin(P+'family-quotient-v1.json')")
s=s.replace("P+'source-identity-applications-v2.json'","P+'source-identity-applications-v1.json'")
s=s.replace("for tail,key in [('analytic/new-discovery-questions-v1.json','questions'),('integral/new-discovery-candidates-v1.json','questions'),('geometry/new-discoveries-v1.json','discoveries'),('root/marking/new-discoveries-v1.json','discoveries'),('runtime/new-discoveries-v1.json','questions')]:", "for tail,key in [('analytic/new-discovery-questions-v1.json','questions'),('integral/new-discovery-candidates-v1.json','questions'),('geometry/new-discoveries-v1.json','discoveries'),('root/marking/new-discoveries-v1.json','discoveries'),('root/octic/new-discoveries-v1.json','discoveries'),('runtime/new-discoveries-v1.json','questions')]:")
s=s.replace("for ex in [P+'surprise-discovery-addenda-v1.json',(P+'normalized-gradient-question-proposal-v1.json'if a.prepublication else D+'root/normalized-gradient-question-admission-v1.json')]+a.extra_question:","for ex in a.extra_question:")
s=s.replace("for j in read(D+'runtime/new-discoveries-v1.json')['new_current_consumer_joins']:","for j in read(D+'runtime/new-discoveries-v1.json').get('new_current_consumer_joins',[]):")
s=s.replace("normalized_gradient_admission=None if a.prepublication else pin(D+'root/normalized-gradient-question-admission-v1.json'),","")
# Persistent discussion is a complete source of consumer-specific pending questions,
# not a count-only footer. Its actual attempts remain separately inspectable.
needle="for d in disc:d.update(parents="
pos=s.index(needle)
block="""discussion_views=defaultdict(list)
for f in DISCUSSION_FILES:
 for r,rr in rows(f):discussion_views[r['persistent_question_id'],r['consumer_test_ordinal']].append(rr)
discussion=read(IN['discussion_supplement'])['commitments'];expected_discussion={(q['persistent_question_id'],n)for q in discussion for n in q['consumer_test_ordinals']}
assert set(discussion_views)==expected_discussion and len(expected_discussion)==54
DQ=[]
for qi,q in enumerate(discussion):
 rr=ref(IN['discussion_supplement'],'/commitments/'+str(qi));r=deepcopy(q);r['id']=q['persistent_question_id'];r['next_exact_test']=q['success_predicate'];addquestion(r,rr,'mandatory-adopted-discussion')
 for n in q['consumer_test_ordinals']:
  DQ.append(dict(persistent_question_id=q['persistent_question_id'],consumer_test_ordinal=n,full_original_question=rr,actual_current_consumer_passes=discussion_views[q['persistent_question_id'],n],current_qualified_producer=selected(n),full_original_success_predicate=q['success_predicate'],persistent_question_closed=False,independent_execution_credit=0,automatic_promotions=0))
dqp=out('discussion-consumer-results',dict(schema='Theory418CompleteDiscussionConsumers-v1',rows=DQ,exact_question_count=5,exact_consumer_count=54,mandatory_question_ids=sorted({q['persistent_question_id']for q in discussion}),all_original_predicates_retained=True,all_sustained_until_exact_completion=True))
"""
s=s[:pos]+block+s[pos:]
s=s.replace("mandatory_current_receiver_qualifications=IN['mandatory_current_receiver_qualifications'],", "mandatory_discussion_consumer_followups=[ref(dqp,'/rows/'+str(i)) for i,r in enumerate(DQ) if r['consumer_test_ordinal']==n],mandatory_current_receiver_qualifications=IN['mandatory_current_receiver_qualifications'],")
s=s.replace("inherited_typed_result_consumer_annotations=pin('campaign-code/theory415/review-continuity/typed-result-consumer-annotations-v1.json'),", "mandatory_discussion_question_ids=sorted({q['persistent_question_id']for q in discussion}),mandatory_discussion_supplement=IN['discussion_supplement'],mandatory_discussion_consumer_results=dqp,inherited_typed_result_consumer_annotations=pin('campaign-code/theory415/review-continuity/typed-result-consumer-annotations-v1.json'),")
s=s.replace("appended_new_discovery_questions=len(newinv),", "appended_new_discovery_questions=len(newinv),mandatory_discussion_consumers=dqp,mandatory_discussion_question_count=5,mandatory_discussion_consumer_count=54,")
s=s.replace("source_reading_or_registration_credit=0,automatic_promotions=0))", "source_reading_or_registration_credit=0,automatic_promotions=0))")
# Preserve a new question's own receiver-specific next obligation verbatim where
# supplied, while also linking the current broad test; never replace it by a tag.
s=s.replace("d['current_operative_qualification']=qual(d['tests'])", "d['current_operative_qualification']=qual(d['tests'])\n for n in ns:\n  if str(n) in r.get('declared_primary_next_questions_by_consumer',{}):d['declared_primary_next_questions_by_consumer'][str(n)]['exact_new_primary_consumer_question']=deepcopy(r['declared_primary_next_questions_by_consumer'][str(n)])")
ast.parse(s);(O/'assemble_v1.py').write_text(s)
(O/'assembly-adaptation-v1.patch').write_text(''.join(difflib.unified_diff(old.read_text().splitlines(True),s.splitlines(True),fromfile=str(old.relative_to(R)),tofile=str((O/'assemble_v1.py').relative_to(R)))))
print('Prepared current complete continuity assembler; no assembly run or authority admission.')
