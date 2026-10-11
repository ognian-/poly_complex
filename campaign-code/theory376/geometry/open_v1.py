"""Freeze literal geometry questions before searches and construction."""
import datetime,gzip,hashlib,json,pathlib,runpy
P=pathlib.Path(__file__).resolve().parent; ROOT=P.parents[2]
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x):
 p=P/n;assert not p.exists();b=canonical(x);p.write_bytes(gzip.compress(b,mtime=0) if n.endswith('.gz') else b+b'\n');return pin(p)
a=runpy.run_path(str(ROOT/'campaign-code/theory376/continuity-prep/read_inventory_v1.py'))['Adapter']()
A=a.compact_lane_payload('geometry',all_contexts=True)
A['full_parents']=[a.parent_payload(q['commitment_id'],True) for q in A['questions']]
A['documents']=a.documents
A['assignment']=a.assignment('geometry')
A['counts']=a.counts('geometry')
A['source_actions']=a.source_action_payload('geometry')['source_actions']
ip=write('inventory-exposure-v1.json.gz',A)
proposals=[]
for i,b in enumerate(A['incidences']):
 o=b['original_operative_row'];c=b['current_context']
 proposals.append(dict(id=f'binding-{i}',commitment_id=b['commitment_id'],facet_id=b['facet_id'],original_operative_row=o,current_context=c,full_contexts=b['complete_context_occurrences'],question=o.get('remaining_operand'),proposal='Inspect the literal retained source mechanism and the exact current receiver for '+str(o.get('remaining_operand'))+'; test the explicit registered guards '+json.dumps(o.get('guards'),ensure_ascii=False)+' and retain each historical/current guard. Then probe a source construction or expose its missing native input; a local example will not close its parent.',falsifier='Any coefficient, domain, orientation, branch, grading, variance, properness or native-realization mismatch in these literal guards rejects transfer.'))
for q in A['questions']:proposals.append(dict(id='parent-'+q['commitment_id'],literal_question=q,proposal='Seek a construction satisfying the literal completion test; preserve original next action and distinguish scoped progress from parent closure.'))
for q in A['source_actions']:proposals.append(dict(id='GLOBAL-'+str(q['inventory_ordinal']),literal_action=q,proposal='Read original primary source passages, instantiate every hypothesis on its literal receiver, and test the proposed operation before treating it as an executable producer.'))
proposals.extend([
dict(id='cm19-cycle-frontier',question='Actual proper CH2(C x B) producers for six mixed exceptional H4 classes and three L-linear H1(C)(-1)->D actions',proposal='Test whether actual primitive CM19 B is a factor of a Fermat/Jacobi-sum Jacobian; inspect split-Weil source construction for a concrete same-surface producer; derive exact bounded obstruction to decomposable divisor/isogeny routes if no actual correspondence emerges.',guards='Keep actual primitive type, rational coefficient descent, physical integral marking debt, connected proper smooth receiver, ordered factors; C^3 divisors are inputs only.'),
dict(id='cm15-phase-frontier',question='Actual nonsplit and 2-adic unitary splitting phases after sufficient matrix depths',proposal='Inspect source splitting normalization, compare its unitary lift with a canonical stabilizing theta lift and derive a computable ratio-character/conductor test.',guards='Ambient/OE matrix bounds are inputs only; all12 cycles, gluing and degree2025 polarization remain separate.'),
dict(id='native-geometry-frontier',question='Full marked physical C5 comparison after all-positive fine radial square',proposal='Use already supplied physical periods as an input; inspect which proposed geometric categorical/prismatic extensions require maps beyond signed carrier naturality.',guards='Do not reopen physical C5 period existence; retain original Fermat/full84/Postnikov/forcing obligations.'),
dict(id='orthogonal-abelian-coniveau',question='Can coniveau-one support or an explicit low-dimensional abelian quotient produce D without assuming the Hodge conjecture?',proposal='Analyze the simple primitive CM19 H1 representation, isogeny decomposition and codimension-two Kunneth projectors; test hypothetical projection routes against the missing mixed H4 target.',guards='Hodge level one and abelian realization do not imply algebraic support.'),
])
qp=write('question-proposal-v1.json.gz',dict(schema='Theory376GeometryProspectiveQuestionProposal-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),inventory=ip,records=proposals,constructor_selected=False,automatic_promotions=0))
vp=a.verify()
write('question-proposal-seal-v1.json',dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),baseline='0aaa59e885b83b812ab45ec901e9e44bdf51937e',scope=pin(ROOT/'planning/after-theory375/scope-v1.json'),blind_seal=pin(ROOT/'campaign-code/theory376/blind/question-proposal-seal-v1.json'),inventory=ip,questions=qp,verified_documents=vp,counts=A['counts'],automatic_promotions=0))
print(json.dumps(dict(counts=A['counts'],parents=[dict(id=q['commitment_id'],question=q['question'],completion_test=q['completion_test'])for q in A['questions']],facets=[dict(facet_id=b['facet_id'],original=b['original_operative_row'])for i,b in enumerate(A['incidences'])if b['facet_id']not in [x['facet_id']for x in A['incidences'][:i]]],sample_context=A['incidences'][0]['complete_context_occurrences'],sample_source_action=A['source_actions'][0]),ensure_ascii=False))
