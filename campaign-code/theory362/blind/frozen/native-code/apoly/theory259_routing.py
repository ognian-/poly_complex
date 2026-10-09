"""Finite receiver plans plus conservative multi-view portfolio fusion.

Language cues are proposal scores, not truth/type certificates. Only explicit
manual translation and supplied-input construction can produce a witness.
"""
from copy import deepcopy
from collections import Counter
import gzip,json,re
from theory257_adjudication import ROOT,file_sha,digest,install,json_data
from theory258_lowering import QuestionLowerer,descriptor_library,tokens,scope_debt
from theory258_live_search import LiveQuestionSearch
from theory258_search import TextIndex

REGISTRY='adjudication/theory259/operational-records-v1.jsonl.gz'

FORMS={
 'rational_affine_fibre':('coefficient-affine-Q','Q affine rational linear matrix equation image fibre kernel lift',
   ['source_rank','target_rank','matrix','offset','rhs','coefficient'],['coefficient Q','actual finite matrix and named rhs'],
   [['affine','linear','matrix','equation','image','fibre','fiber','lift','preimage'],['rational','fraction','fractions','q']]),
 'integral_affine_lift':('coefficient-affine-Z','Z integral integer linear matrix equation lattice image torsion divisibility Smith affine lift',
   ['source_rank','target_rank','matrix','offset','rhs','coefficient'],['coefficient Z','integral Smith/unimodularity witnesses','Sage absence is not nonexistence'],
   [['affine','linear','matrix','equation','image','lift','preimage','smith'],['integer','integers','integral','lattice','divisible','divisibility','z']]),
 'graph_modular_homology':('graph-cohomology-Zmod','graph cycle triangle modular cohomology homology H0 H1 coboundary finite coefficient forest',
   ['vertices','edges','modulus'],['actual finite graph without filled two-cells','integer modulus at least one','Z/n is not assumed a field'],
   [['graph','cycle','triangle','edges','vertices','forest'],['cohomology','homology','coboundary','modulo','modulus','modular','h1','h0']]),
 'signed_bicomplex_totalization':('cochain-totalization','signed totalization cochain bicomplex double complex horizontal vertical differential square',
   ['coefficient','variance','cells','horizontal','vertical'],['cochain variance','commuting input squares','both component differentials square to zero'],
   [['bicomplex','totalization','totalise','totalize','horizontal'],['bicomplex','totalization','totalise','totalize','vertical','differential']]),
 'finite_action_groupoid':('finite-action-isotropy','group action groupoid orbit stabilizer isotropy quotient automorphism',
   ['group','action'],['actual finite group table and action','orbit sets do not retain isotropy'],
   [['groupoid','action','stabilizer','stabilizers','isotropy'],['orbit','orbits','groupoid','isotropy','stabilizer','stabilizers']]),
 'action_groupoid_comparison':('finite-action-comparison','compare functor action groupoid equivalence orbit stabilizer full faithful essential surjective',
   ['source','target','object_map','group_map'],['actual group homomorphism and equivariant object map','check arrows not just orbits'],
   [['groupoid','action','stabilizer','isotropy'],['compare','comparison','equivalent','equivalence','functor','faithful']]),
 'exterior_degree':('exterior-nonvacuity','exterior wedge alternating generators degree empty zero nonzero vacuous',
   ['generator_degrees','degree','coefficient'],['plain exterior algebra over Q','positive generator weights','nonzero requires actual basis witness'],
   [['exterior','wedge','wedges','alternating'],['degree','generators','generator','zero','empty','nonzero']]),
 'incidence_fold':('block-incidence-transform','finite poset partition blocks downset counts zeta Moebius Mobius incidence fold inverse',
   ['order','partition'],['actual finite poset','nonempty partition blocks','constant blockwise downset counts'],
   [['poset','zeta','moebius','mobius','möbius','downset'],['partition','blocks','block','fold','inverse','inversion','counts']]),
 'partial_trace_chains':('partial-trace-cubes','partial action trace monoid independent labels cubical chains domain commuting square',
   ['states','actions','independent','max_cells'],['equal partial composition domains and endpoints','pairwise independent labels','explicit enumeration cap'],
   [['partial','trace','independent'],['action','actions','monoid','labels','cubical','domains','commuting']]),
 'monic_graph_dpo':('monic-graph-DPO','graph rewriting monic matching span double pushout complement boundary dangling interface',
   ['interface','left','right','host','interface_to_left','interface_to_right','match','boundary'],['monic graph maps','dangling condition','exposed interface retained'],
   [['graph','graphs','dpo','pushout'],['rewrite','rewriting','matching','complement','dangling','boundary','pushout']])}

def words(q):
    return set(re.findall(r'[\w]+',q.lower(),re.UNICODE))|set(tokens(q))

def forms():
    rows=[]
    for kind,(family,description,inputs,guards,cues) in FORMS.items():
        source='theory259-incidence.md' if kind in ('incidence_fold','partial_trace_chains','monic_graph_dpo') else 'theory259-receivers.md'
        rows.append({'id':'T259.native.'+kind,'family':family,'description':description,
          'roles':{key:{'category':'actual supplied '+key} for key in inputs},
          'relations':[['all-inputs-belong-to-one-specified-receiver',*inputs]],
          'guards':guards,'source':{'path':source,'sha256':file_sha(ROOT/source),'anchor':kind},
          'atlas_ids':[],'output':['checked finite construction or scoped obstruction'],
          'native_kind':kind,'origin':'main-reviewed finite native interface','cue_groups':cues})
    return rows

def cue_score(question,row):
    groups=row.get('cue_groups')
    if not groups:return 0
    w=words(question)
    if not all(w&set(g) for g in groups):return 0
    return 1+sum(len(w&set(g)) for g in groups)/20

class ReceiverRouter(QuestionLowerer):
    def __init__(self):
        super().__init__(descriptor_library()+forms())
        for path in ('apoly/theory259_routing.py','apoly/theory259_incidence.py','apoly/theory259_receivers.py'):
            self.pins[path]=file_sha(ROOT/path)
        self._verify()

    def propose(self,question,limit=4):
        # The parent performs source checks and yields every bounded descriptor contact.
        packet=super().propose(question,16)
        if type(limit)!=int or not 1<=limit<=16:raise ValueError('bounded review cap required')
        allcards=packet['portfolio']+packet['alternatives']
        for c in allcards:
            c['cue_score']=cue_score(question,self.by_id[c['descriptor_id']])
            c['cue_authority']='heuristic interpretation only; no type/guard fact added'
            c['constructor_module']=('apoly/theory259_incidence.py' if c['native_kind'] in ('incidence_fold','partial_trace_chains','monic_graph_dpo')
              else 'apoly/theory259_receivers.py' if c['descriptor_id'].startswith('T259.native.') else 'apoly/theory258_constructors.py') if c['native_kind'] else None
        allcards.sort(key=lambda c:(-c['cue_score'],-c['score'],c['descriptor_id']))
        packet.update(schema='Theory259ReceiverPlans-v1',portfolio=allcards[:limit],alternatives=allcards[limit:],review_cap=limit)
        packet['funnel']['reviewed_cap']=min(limit,len(allcards))
        packet.pop('freeze_digest',None);packet['freeze_digest']=digest(packet)
        return packet

    def instantiate(self,packet,candidate_id,payload,*,reviewer,evidence):
        self.verify_packet(packet)
        if not isinstance(reviewer,str) or not reviewer.strip() or not isinstance(evidence,str) or not evidence.strip():raise ValueError('manual translation review/evidence required')
        card=next((x for x in packet['portfolio'] if x['id']==candidate_id),None)
        if card is None or card['native_kind'] is None:raise ValueError('no native receiver inside frozen portfolio')
        if self._probe_counts[packet['freeze_digest']]>=1:raise ValueError('one actual probe per question packet')
        mod=card['constructor_module'];self._probe_counts[packet['freeze_digest']]+=1
        if mod=='apoly/theory259_incidence.py':from theory259_incidence import construct
        elif mod=='apoly/theory259_receivers.py':from theory259_receivers import construct
        else:from theory258_constructors import construct
        actual=deepcopy(payload);result=construct(card['native_kind'],actual)
        out={'schema':'Theory259NativeAdjudication-v1','candidate_id':candidate_id,'kind':card['native_kind'],
          'question_digest':packet['question_digest'],'interpretation_digest':packet['freeze_digest'],
          'actual_input':actual,'actual_input_digest':digest(actual),'result':result,'result_digest':digest(result),
          'checker':{'path':mod,'sha256':self.pins[mod]},'reviewer':reviewer,'evidence':evidence,
          'retained_scope_debt':card['scope_debt'],'automatic_promotions':0,
          'authority':'finite supplied-input check; original question identification is manually adjudicated separately'}
        out['digest']=digest(out);self._issued_adjudications[out['digest']]=deepcopy(out);return out

    def feedback(self,packet,adjudication):
        # Parent records exact objects and no guard promotion. Its outcome vocabulary
        # lacks unavailable backends, so preserve those explicitly as inconclusive.
        if adjudication['result']['status']!='dependency-unavailable':return super().feedback(packet,adjudication)
        self.verify_packet(packet)
        unsigned=deepcopy(adjudication);h=unsigned.pop('digest',None)
        if digest(unsigned)!=h or unsigned['interpretation_digest']!=packet['freeze_digest'] or unsigned['question_digest']!=packet['question_digest']:
            raise ValueError('adjudication freeze/question changed')
        if self._issued_adjudications.get(adjudication.get('digest'))!=adjudication:raise ValueError('unissued result')
        if file_sha(ROOT/adjudication['checker']['path'])!=adjudication['checker']['sha256']:raise ValueError('checker changed')
        return {'schema':'Theory259UnavailableFeedback-v1','outcome':'inconclusive','adjudication':deepcopy(adjudication),
          'retained_alternatives':deepcopy(packet['alternatives']),'guard_updates':{},'original_question_discharged':False,
          'checker_accounting':{'construction_calls':1,'additional_feedback_constructor_calls':0},'automatic_promotions':0}

def fuse(views,router_packet,limit=4):
    """Conservative family deduplication: known contracts, else exact record IDs.

    Do not merge unrelated mechanisms just because they occur in one large
    source JSONL, publication factory or broad role class.
    """
    rows=[];mapping={}
    for c in router_packet['portfolio']+router_packet['alternatives']:
        for rid in c['atlas_ids']:mapping.setdefault(rid,set()).add(c['family'])
    for view,data in views.items():
        for rank,c in enumerate(data['portfolio'],1):
            known=mapping.get(c['id'],set())
            family=next(iter(known)) if len(known)==1 else 'record:'+c['id']
            rows.append({'view':view,'view_rank':rank,'family':family,'card':deepcopy(c),
                         'fusion_score':1/(8+rank),'receiver_cue':False})
    for rank,c in enumerate(router_packet['portfolio']+router_packet['alternatives'],1):
        rows.append({'view':'receiver_plans','view_rank':rank,'family':c['family'],'card':deepcopy(c),
                     'fusion_score':1/(8+rank)+c['cue_score'],'receiver_cue':c['cue_score']>0})
    rows.sort(key=lambda r:(-r['fusion_score'],r['view'],r['card']['id']))
    chosen=[];families=set();seen_ids=set();folded=[]
    for r in rows:
        key=r['card'].get('descriptor_id',r['card']['id'])
        if r['family'] in families or key in seen_ids:
            folded.append(r);continue
        chosen.append(r);families.add(r['family']);seen_ids.add(key)
    return {'portfolio':chosen[:limit],'alternatives':chosen[limit:],'deduplicated_routes':folded,
      'review_cap':limit,'deduplication':'only explicit contract family, otherwise exact global record identity',
      'abstained':not chosen,'automatic_promotions':0,'guard_updates':{},
      'scope':'union of source proposals; cues and family identity are not executable port bindings'}

class FusedSearch:
    def __init__(self,registry=None):
        self.parent=LiveQuestionSearch();self.router=ReceiverRouter()
        self.registry=registry or self.parent.registry_path
        if registry:
            rows=[json.loads(x) for x in gzip.decompress((ROOT/registry).read_bytes()).splitlines()]
            self.parent.reviewed=TextIndex([{'id':r['id'],'collection':r['collection'],'text':r['operative_claim'],
              'source':r['source_ref'],'relation_role':r['relation_role'],'retained_debt':r['retained_debt'],'authority':r['authority']} for r in rows],concepts=True)
            self.parent.registry_path=registry;self.parent.registry_sha=file_sha(ROOT/registry)
            self.parent.pins[registry]=self.parent.registry_sha
        self.pins={**self.parent.pins,**self.router.pins}

    def query(self,question):
        base=self.parent.query(question,16);plans=self.router.propose(question,16)
        fused=fuse({'metadata':base['metadata'],'reviewed_roles':base['reviewed_roles']},plans,4)
        baseline={a:{**base[a],'portfolio':base[a]['portfolio'][:4],
                     'alternatives':base[a]['portfolio'][4:]+base[a].get('alternatives',[])}
                  for a in ('metadata','reviewed_roles','interpretations')}
        for a in baseline:
            baseline[a]['review_cap']=4
            if 'lost_to_cap' in baseline[a]:baseline[a]['lost_to_cap']=max(0,baseline[a]['before_cap']-4)
            if 'funnel' in baseline[a]:baseline[a]['funnel']['reviewed_cap']=len(baseline[a]['portfolio'])
        # Recompute this executable baseline packet at its actual cap. Trimming
        # a signed cap-16 packet would leave a stale digest/native-selection proof.
        baseline['interpretations']=self.parent.lowerer.propose(question,4)
        # Promote no input interpretation: executing a fused native card requires
        # its original receiver-plan packet and an explicit four-card restriction.
        out={'schema':'Theory259FourViewRun-v1','question':question,'baseline':baseline,'fused':fused,
          'receiver_plans':plans,'source_versions':deepcopy(self.pins),'global_coverage':base['global_coverage'],
          'review_registry':base['review_registry'],'review_cap_each':4,'ranking_constructor_calls':0,'automatic_promotions':0}
        out['digest']=digest(out);return out

    def instantiate_fused(self,result,candidate_id,payload,*,reviewer,evidence):
        if self.query(result['question'])!=result:raise ValueError('mutated or non-native fused portfolio')
        selected=next((r for r in result['fused']['portfolio'] if r['card']['id']==candidate_id),None)
        if selected is None or selected['view']!='receiver_plans':raise ValueError('no native receiver in the four-card fused portfolio')
        receipt=self.router.instantiate(result['receiver_plans'],candidate_id,payload,reviewer=reviewer,evidence=evidence)
        feedback=self.router.feedback(result['receiver_plans'],receipt)
        selected_ids={r['card']['id'] for r in result['fused']['portfolio']}
        if 'state' in feedback:
            feedback['internal_candidate_pool_cap']=feedback['state']['budgets']['manual_review_cards']
            feedback['state']['budgets']['manual_review_cards']=4
        remaining=feedback.get('remaining_review_portfolio',[])
        feedback['retained_alternatives']+= [c for c in remaining if c['id'] not in selected_ids]
        feedback['remaining_review_portfolio']=[c for c in remaining if c['id'] in selected_ids]
        for branch in feedback.get('derived_question_branches',[]):
            branch['interpretations']=self.router.propose(branch['question'],4)
        feedback['review_boundary']={'fused_run_digest':result['digest'],
          'selected_ids':sorted(selected_ids),'manual_review_cards':4,
          'meaning':'internal receiver candidates are not extra reviewed cards'}
        return {'fused_run_digest':result['digest'],'adjudication':receipt,
                'feedback':feedback,
                'manual_card_cap':4,'actual_constructor_calls':1,'automatic_promotions':0}

    def close(self):self.parent.close()
