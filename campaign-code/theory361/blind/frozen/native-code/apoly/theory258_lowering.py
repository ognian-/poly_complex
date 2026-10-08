"""Source-anchored question interpretations, separate from native execution.

Deterministic concept retrieval is a proposal heuristic, not a semantic
entailment engine. Every role, relation and guard remains unprovided until a
separate finite receiver checks actual data. No held-out question is read here.
"""
from __future__ import annotations
from collections import Counter, defaultdict
from copy import deepcopy
import argparse
import gzip
import json
import math
import re
from pathlib import Path

from mechanism_discovery import digest, append_probe, validate_state
from theory257_adjudication import ROOT, file_sha, install, json_data

LIBRARY = 'theory257-techniques-v2.json'
STOP = set('the a an and or to of in on by for with from as is are be can could does do '
           'this that these those its their what which how when we it into only all any '
           'some than same not no without have has at through under possible actually '
           'given construct construction mathematical question data supplied native '
           'record candidate recipe source target test compare comparison finite free'.split())
# These normalize retrieval language only; they never identify mathematical sorts.
NORMAL = {'fibers':'fibre','fiber':'fibre','fibres':'fibre','preimage':'fibre',
          'preimages':'fibre','lifts':'lift','lifting':'lift','lifted':'lift',
          'quotients':'quotient','representatives':'representative',
          'collapsing':'fold','collapsed':'fold','collapse':'fold','folding':'fold',
          'nonnegative':'positive','positivity':'positive','oriented':'signed',
          'differentials':'differential','boundaries':'boundary','cycles':'cycle',
          'periods':'period','classes':'class','maps':'map','groups':'group',
          'coefficients':'coefficient','marginals':'marginal','chains':'chain',
          'objects':'object','kernels':'kernel','retaining':'retain','preserving':'preserve',
          'homology':'homology','retraction':'contraction','retract':'contraction'}


def tokens(text, concepts=True):
    text = re.sub(r'([a-z])([A-Z])', r'\1 \2', str(text))
    words = re.findall(r'[a-z]+|\d+', text.lower())
    return frozenset((NORMAL.get(w,w) if concepts else w) for w in words
                     if len(w)>1 and not w.isdigit() and w not in STOP)


def strings(value):
    if isinstance(value,str): return [value]
    if isinstance(value,dict): return [s for v in value.values() for s in strings(v)]
    if isinstance(value,(list,tuple)): return [s for v in value for s in strings(v)]
    return []


NATIVE_FORMS = {
 'quotient_descent': {
   'description':'finite binary operation quotient representative fibre relational transfer functional descent congruence',
   'inputs':{'quotient':'finite surjection as integer labels','target_size':'positive integer','operation':'complete binary operation table'},
   'guards':['finite carrier','surjective quotient','operation closed on carrier'],
   'output':'relation with witness fibres; operation only if fibre-constant',
   'coefficient':'finite sets with a supplied binary operation',
   'old_contracts':['T257.quotient-relational.v1','T257.quotient-descent.v1']},
 'signed_chain_fold': {
   'description':'signed oriented chain differential occurrence fold kernel boundary inclusion basis',
   'inputs':{'source':'finite free integral chain complex','target':'finite free integral chain complex','targets':'degreewise occurrence targets','signs':'degreewise signs','coefficient':'Z'},
   'guards':['coefficient Z','both boundary squares zero','signed maps commute with boundary','surjective occurrence maps'],
   'output':'actual integral kernel complex and inclusion', 'coefficient':'Z',
   'old_contracts':['T257.occurrence-kernel.v1','fold.chain-fibre-retention.v1']},
 'rational_chain_contraction': {
   'description':'rational chain complex homology contraction retraction cycle boundary splitting homotopy Betti basis',
   'inputs':{'ranks':'finite chain ranks','boundaries':'complete rational matrices','coefficient':'Q'},
   'guards':['finite dimensional over Q','boundary squares zero'],
   'output':'homology projection inclusion and chain homotopy','coefficient':'Q',
   'old_contracts':['T257.coefficient-recovery.v1']},
 'rational_hall_transport': {
   'description':'positive nonnegative rational transport bipartite support marginal Hall cut flow cone obstruction',
   'inputs':{'left':'nonnegative rational marginals','right':'nonnegative rational marginals','support':'bipartite edges'},
   'guards':['nonnegative rational masses','equal total mass','finite bipartite support'],
   'output':'nonnegative transport witness or negative Hall cut','coefficient':'Q',
   'old_contracts':['T257.positive-transport.v1']},
 'finite_affine_lift': {
   'description':'finite abelian group homomorphism affine lift cokernel obstruction fibre torsor kernel element congruence',
   'inputs':{'source_moduli':'cyclic factor moduli','target_moduli':'cyclic factor moduli','matrix':'homomorphism matrix','rhs':'named target element','enumeration_budget':'finite budget'},
   'guards':['well-defined homomorphism','compatible dimensions','integer moduli','bounded enumeration'],
   'output':'actual affine fibre and kernel, or empty-fibre obstruction','coefficient':'finite abelian groups',
   'old_contracts':['T257.affine-lift.v1']},
}


def descriptor_library():
    library=json.loads((ROOT/LIBRARY).read_text())
    rows=[]
    for c in library['contracts']:
        # Generic guards/authority labels never contribute ranking terms.
        text=' '.join(strings({k:c[k] for k in ('family','roles','relations','move','positive_instance','expansion')}))
        rows.append({'id':c['id'],'family':c['family'],'description':text,
                     'roles':deepcopy(c['roles']),'relations':deepcopy(c['relations']),
                     'guards':list(c['required_guards']), 'source':deepcopy(c['source']),
                     'atlas_ids':list(c['atlas_ids']), 'output':deepcopy(c.get('output_holes',[])),
                     'native_kind':None,'origin':'reviewed-technique-contract'})
    for kind, form in NATIVE_FORMS.items():
        rows.append({'id':'T258.native.'+kind,'family':'native-'+kind,
                     'description':form['description'],'roles':deepcopy(form['inputs']),
                     'relations':[['supplied-inputs-of',k,kind] for k in form['inputs']],
                     'guards':form['guards'],'source':{'path':'theory258-constructors.md',
                        'anchor':kind,'sha256':file_sha(ROOT/'theory258-constructors.md')},
                     'atlas_ids':[], 'output':form['output'],'native_kind':kind,
                     'origin':'manually-reviewed-finite-receiver'})
    tower='theory256-finite-free-tower-boundary.md'
    for slug,description,guards,output in [
        ('ordinary-tower','ordinary graph cochain coefficient reduction tower inverse limit completion Mittag Leffler p adic tensor solid condensed',
         ['fixed finite graph','prime p','surjective reduction tower','ordinary abelian category only'],
         'ordinary cohomology/limit comparison; completed solid realization remains separate'),
        ('derived-limit-obstruction','unbounded completion inverse limit derived obstruction finite stage freeness tensor exchange solid condensed lim1 product shift',
         ['actual tower and bonding maps','ordinary abelian category','completed solid functor still missing'],
         'test tower-level obstruction; multiplication by p on Z has lim1 = Z_p/Z')]:
        rows.append({'id':'T258.scoped.'+slug,'family':'tower-guard',
          'description':description,'roles':{'graph':'fixed finite graph','coefficients':'explicit coefficient tower',
              'bonding_maps':'actual degreewise maps','receiver':'specified ordinary or completed category'},
          'relations':[['acts-on-cochains','coefficients','graph'],['compares-limit-in','bonding_maps','receiver']],
          'guards':guards,'source':{'path':tower,'anchor':'Finite graph, surjective tower' if slug=='ordinary-tower' else 'Finite-free stages do not control arbitrary towers',
                 'sha256':file_sha(ROOT/tower)},'atlas_ids':[], 'output':output,'native_kind':None,
          'origin':'main-source-reviewed-existing-theorem-question'})
    return rows


def scope_debt(question):
    q=question.lower()
    checks={
      'algebraic-cycle realization not supplied':r'algebraic|chow|hodge',
      'completed/solid receiver and infinite-limit laws not supplied':r'solid|condensed|unbounded|infinite|complet',
      'global equivariant/ambient extension not supplied':r'global|ambient|lattice|rigidity|measur',
      'integral torsion must not be discarded by rationalization':r'integer|integral|torsion|\bz\b',
      'native filler not supplied by observer vanishing':r'filler|fill|boundary',
      'comparison of alternative interpretations is unproved':r'\bor\b|\bboth\b|equivalent',
    }
    return [debt for debt,pattern in checks.items() if re.search(pattern,q)]


class QuestionLowerer:
    def __init__(self,descriptors=None):
        self.rows=deepcopy(descriptors if descriptors is not None else descriptor_library())
        if len({r['id'] for r in self.rows})!=len(self.rows): raise ValueError('duplicate interpretation descriptor')
        self.by_id={r['id']:r for r in self.rows}
        self.features={r['id']:tokens(r['description']) for r in self.rows}
        self.freq=Counter(t for fs in self.features.values() for t in fs)
        self.pins={}
        for r in self.rows:
            path,sha=r['source']['path'],r['source']['sha256']
            if path in self.pins and self.pins[path]!=sha:
                raise ValueError('conflicting descriptor source digests: '+path)
            self.pins[path]=sha
        self.pins[LIBRARY]=file_sha(ROOT/LIBRARY)
        for path in ('apoly/theory258_constructors.py','apoly/theory258_lowering.py'):
            self.pins[path]=file_sha(ROOT/path)
        self.library_digest=digest(self.rows)
        self._issued_adjudications={}
        self._probe_counts=Counter()
        self._verify()

    def _verify(self):
        if digest(self.rows)!=self.library_digest: raise ValueError('descriptor mutation')
        for path,expected in self.pins.items():
            if file_sha(ROOT/path)!=expected: raise ValueError('source version changed: '+path)
        for r in self.rows:
            if r['source']['sha256']!=self.pins[r['source']['path']]:
                raise ValueError('descriptor source digest disagrees with pinned source')
            if r['source']['anchor'] not in (ROOT/r['source']['path']).read_text():
                raise ValueError('source anchor missing: '+r['id'])

    def propose(self,question,limit=4):
        self._verify()
        if not isinstance(question,str) or not question.strip() or type(limit)!=int or not 1<=limit<=16:
            raise ValueError('nonempty question and bounded positive review cap required')
        qt=tokens(question); scored=[]
        for row in self.rows:
            fs=self.features[row['id']];common=qt&fs
            # Two independent language contacts are needed, but still only suggest an interpretation.
            if len(common)<2:continue
            score=sum(math.log(1+len(self.rows)/(1+self.freq[t])) for t in common)
            score/=math.sqrt(max(1,len(fs)))
            scored.append((score,row,sorted(common)))
        scored.sort(key=lambda x:(-x[0],x[1]['id']))
        allcards=[]
        for score,r,common in scored:
            card={'descriptor_id':r['id'],'family':r['family'],'score':round(score,8),
                  'matched_concepts':common,'interpretation':r['description'],
                  'input_holes':deepcopy(r['roles']),'relation_holes':deepcopy(r['relations']),
                  'guard_debt':list(r['guards']),'scope_debt':scope_debt(question),
                  'output_request':deepcopy(r['output']),'source':deepcopy(r['source']),
                  'atlas_ids':list(r['atlas_ids']),'native_kind':r['native_kind'],
                  'execution_authorized':False,'mathematical_facts_added':0,
                  'authority':'question interpretation proposal; all semantic bindings unprovided'}
            card['id']=digest([question,self.library_digest,card])[:24]
            allcards.append(card)
        packet={'schema':'Theory258QuestionInterpretation-v1','question':question,
                'question_digest':digest(question),'library_digest':self.library_digest,
                'source_versions':deepcopy(self.pins),'portfolio':allcards[:limit],
                'alternatives':allcards[limit:],'review_cap':limit,
                'funnel':{'descriptors':len(self.rows),'contacts':len(allcards),'reviewed_cap':min(limit,len(allcards))},
                'abstained':not allcards,'automatic_promotions':0,
                'authority':'proposals only; matched language is not an inhabited mathematical port'}
        packet['freeze_digest']=digest(packet)
        return packet

    def verify_packet(self,packet):
        self._verify()
        p=deepcopy(packet);h=p.pop('freeze_digest',None)
        if digest(p)!=h or p['library_digest']!=self.library_digest or p['source_versions']!=self.pins:
            raise ValueError('interpretation freeze changed')
        # Recompute exact selection as well as the hash; a caller cannot re-sign a forged portfolio.
        if self.propose(p['question'],p['review_cap'])!=packet:raise ValueError('non-native interpretation packet')

    def instantiate(self,packet,candidate_id,payload,*,reviewer,evidence):
        self.verify_packet(packet)
        if not isinstance(reviewer,str) or not reviewer.strip() or not isinstance(evidence,str) or not evidence.strip():
            raise ValueError('explicit manual interpretation review and evidence required')
        card=next((r for r in packet['portfolio'] if r['id']==candidate_id),None)
        if card is None: raise ValueError('candidate outside review portfolio')
        kind=card['native_kind']
        if kind is None:raise ValueError('recipe has no native finite receiver; input obligations remain')
        if self._probe_counts[packet['freeze_digest']]>=1:
            raise ValueError('one constructor probe per frozen question packet')
        from theory258_constructors import construct
        actual=deepcopy(payload)
        self._probe_counts[packet['freeze_digest']]+=1
        result=construct(kind,actual)
        row={'schema':'Theory258ReceiverAdjudication-v1','candidate_id':candidate_id,
             'question_digest':packet['question_digest'],'interpretation_digest':packet['freeze_digest'],
             'kind':kind,'actual_input':actual,'actual_input_digest':digest(actual),
             'result':result,'result_digest':digest(result),
             'checker':{'path':'apoly/theory258_constructors.py','sha256':self.pins['apoly/theory258_constructors.py']},
             'reviewer':reviewer,'evidence':evidence,'retained_scope_debt':card['scope_debt'],
             'authority':'checked finite instance only; no theorem transfer to the original global question',
             'automatic_promotions':0}
        row['digest']=digest(row)
        self._issued_adjudications[row['digest']]=deepcopy(row)
        return row

    def feedback(self,packet,adjudication):
        self.verify_packet(packet)
        a=deepcopy(adjudication);h=a.pop('digest',None)
        if digest(a)!=h or a['interpretation_digest']!=packet['freeze_digest']:
            raise ValueError('adjudication freeze changed')
        # Only this process's actually executed result can enter feedback.
        # No extra checker invocation is hidden behind the one-probe budget.
        # An external receipt needs a fresh explicit execution, not re-signing.
        if self._issued_adjudications.get(h)!=adjudication:
            raise ValueError('unissued or mutated receiver result')
        if file_sha(ROOT/a['checker']['path'])!=a['checker']['sha256']:
            raise ValueError('receiver checker changed')
        state={'id':'T258:'+packet['question_digest'][:20],'question':packet['question'],
               'objects':{},'relations':[],'guards':{},'events':[],'branches':[],
               'source_versions':deepcopy(self.pins),'budgets':{'exact_checker_calls':1,'manual_review_cards':packet['review_cap']}}
        oid='finite-result:'+a['result_digest'][:20]
        outcome={'constructed':'exact-positive','obstructed':'exact-counterexample',
                 'rejected':'source-mismatch','budget-stop':'inconclusive'}[a['result']['status']]
        event={'id':h[:24],'candidate_id':a['candidate_id'],'evidence':a['evidence'],
               'outcome':outcome,'native_adjudication':deepcopy(adjudication),
               'new_objects':{oid:{'sort':'CheckedFiniteConstructorOutcome','category':'bounded-computational-result',
                    'axes':{'receiver':a['kind']},'data':a['result'],
                    'authority':'checked finite instance; original-question comparison remains open'}},
               'guard_updates':{}}
        out=append_probe(state,event)
        followups=[]
        result=a['result']
        if result['status']=='constructed' and a['kind']=='signed_chain_fold':
            followups.append({'parent_object':oid,
                'question':'Compute rational homology and a chain contraction of the supplied kernel complex.',
                'proposed_input':{**deepcopy(result['kernel']),'coefficient':'Q'},
                'comparison_debt':'Choose scalar extension Z to Q explicitly; integral torsion can be lost.',
                'execution_authorized':False})
        if result['status']=='constructed' and a['kind']=='quotient_descent' and not result['functional_descent']:
            followups.append({'parent_object':oid,
                'question':'Retain the quotient relation and its representative witness fibres when functional descent fails.',
                'comparison_debt':'A multivalued relation is not the originally requested single-valued operation.',
                'execution_authorized':False})
        for branch in followups:
            branch['interpretations']=self.propose(branch['question'],packet['review_cap'])
        return {'schema':'Theory258InterpretationFeedback-v1','state':out,
                'parent':packet['freeze_digest'],'retained_alternatives':deepcopy(packet['alternatives']),
                'remaining_review_portfolio':[deepcopy(c) for c in packet['portfolio'] if c['id']!=a['candidate_id']],
                'derived_question_branches':followups,
                'original_question_discharged':False,
                'checker_accounting':{'construction_calls':1,'additional_feedback_constructor_calls':0},
                'automatic_promotions':0}


def freeze():
    q=QuestionLowerer()
    paths=['apoly/theory258_lowering.py','apoly/theory258_search.py','theory258-development-questions.json','theory258-lowering-protocol.md',
           'apoly/theory258_constructors.py','theory258-constructors.md',LIBRARY]
    data={'schema':'Theory258QuestionImplementationFreeze-v1',
          'files':{p:file_sha(ROOT/p) for p in paths},'descriptors':q.rows,
          'library_digest':q.library_digest,'heldout_questions_read':False,'automatic_promotions':0}
    install('adjudication/theory258/lowering-freeze-v1.json',json_data(data))
    return data


def main():
    p=argparse.ArgumentParser();p.add_argument('--question');p.add_argument('--freeze',action='store_true')
    p.add_argument('--limit',type=int,default=4);a=p.parse_args()
    if a.freeze: print(json.dumps(freeze(),indent=2));return
    if not a.question:p.error('--question or --freeze required')
    print(json.dumps(QuestionLowerer().propose(a.question,a.limit),indent=2))

if __name__=='__main__':main()
