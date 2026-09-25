"""Pinned reading contracts and explicit receiver portfolios; never bindings."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory267_retrieval import DeterministicTextIndex
from theory269_retrieval import load_annotations,source_payload,digest

LIBRARY='theory271-reading-contracts.json'
# Main-read parent mathematics. A receiver label is a reading scope, NOT a sort.
ADDITIONS=[
 ('t270-ordinary','solid-module-comparison','condition','ordinary-product-exchange','theory270-solid.md',
  'All ordinary derived inputs, no amplitude bounds; fixed compact E over B. Native solid product comparison; not all solid inputs.'),
 ('t270-envelope','solid-module-comparison','condition','finite-envelope-exchange','theory270-solid.md',
  'Uniform finite cofiber/retract envelope of solid products of ordinary inputs. Increasing displayed depth is not an obstruction.'),
 ('t270-hodge','higher-chow-localization','supplied-witness','coarse-odd-cancellation','theory270-hodge.md',
  'The actual odd octic cycle has exactly zero coarse pushforward, so contraction cannot detect its nonzero resolved boundary.'),
 ('t270-support','higher-chow-localization','supplied-witness','exceptional-support-image','theory270-hodge.md',
  'Same actual smooth-model boundary is nonzero and supported in the exceptional inclusion image; no enumerated surface representative.'),
 ('t270-AC','ordinary-AC-ordered-relators','supplied-witness','native-target-stabilizer','theory270-ac.md',
  'Simultaneous row and ambient generator swap fixes literal ordered target and permutes all fourteen moves. No signed inversion theorem.'),
 ('t270-mellin','mellin-residue-contour','supplied-witness','triple-gamma-common-family','theory270-mellin.md',
  'Actual Gamma(s)^3 Gamma(a-s) vertical contour transfer for real log z, 1<a<2; order-three residue and uniform gamma decay. Complex sheets need a new guard.'),
 ('t270-formal','rational-equivariant-image','condition','equivariant-image-kernel','theory270-lean.md',
  'General variable additive equivariance and odd image kernel; local Chow or AC instantiation must separately supply a valid receiver.'),
 ('t270-retrieval','source-proposal-search','separator','receiver-relevance-separator','theory270-retrieval-review.md',
  'Lexical boundary and map words do not establish receiver compatibility; partial obligations and supplied witnesses differ.'),
 ('t269-support','higher-chow-localization','condition','support-quotient-presentation','theory269-hodge.md',
  'Actual Chow quotient by exceptional support on the global semistable model; relations in the whole central fibre must be kept.'),
 ('t269-endpoints','higher-chow-localization','supplied-witness','octic-global-model','theory269-hodge.md',
  'Endpoint and toric chart repairs give the projective smooth semistable octic model, not the coefficients of the named exceptional cycle.'),
 ('t269-escape','solid-module-comparison','separator','outer-shift-obstruction','theory269-solid.md',
  'Actual outer defect depends on product-defect shift, not merely a completion defect or growing presentation depth.'),
]

def build():
    old,annotations=load_annotations()
    cards=[]
    for a in annotations.values():
        cards.append({'id':a['id'],'receiver_scopes':a['receiver_scopes'],
          'polarities':a['polarities'],'family':a['semantic_obligation'],
          'text':a['scope_note'],'source':a['source'],
          'additional_source':a.get('additional_source'),'source_payload_sha256':a['source_payload_sha256'],
          'retained_debt':'reading scope only; actual instance, hypotheses, variance and native inputs remain required',
          'executable':False,'automatic_promotions':0})
    for rid,scope,polarity,family,path,note in ADDITIONS:
        campaign=rid.split('-')[0][1:];p=f'atlas-deltas/theory{campaign}/atlas/nodes.jsonl'
        rows=(ROOT/p).read_bytes().splitlines()
        hits=[(n+1,json.loads(b)['payload'])for n,b in enumerate(rows)if json.loads(b)['payload']['id']==rid]
        assert len(hits)==1,(rid,hits)
        n,payload=hits[0]
        cards.append({'id':rid,'receiver_scopes':[scope],'polarities':[polarity],'family':family,
          'text':note,'source':{'path':p,'line':n,'json_pointer':'/payload','sha256':file_sha(ROOT/p),'record_id':rid},
          'source_payload_sha256':digest(payload),'additional_source':{'path':path,'sha256':file_sha(ROOT/path)},
          'retained_debt':'source construction is not an instantiated query witness; preserve the named carrier and all guards',
          'executable':False,'automatic_promotions':0})
    assert len({c['id']for c in cards})==len(cards)
    install(LIBRARY,json_data({'schema':'Theory271ReadingContracts-v1','cards':cards,
      'selection':'52 historical source-reviewed cards plus11 main-read recent anchors; not random or exhaustive semantic coverage',
      'receiver_is_reading_scope_not_type':True,'families_are_review_groups_not_object_identifications':True,
      'questions_seen_before_annotation':True,'results_seen_before_annotation':False,'automatic_promotions':0}))

class ReceiverPortfolio:
    def __init__(self):
        packet=json.loads((ROOT/LIBRARY).read_text());cache={};self.cards={};self.pins={LIBRARY:file_sha(ROOT/LIBRARY)}
        for c in packet['cards']:
            if c['executable'] or c['automatic_promotions'] or c['id']in self.cards:raise ValueError('unsafe reading contract')
            if digest(source_payload(c['source'],cache))!=c['source_payload_sha256']:raise ValueError('source payload changed')
            for ref in(c['source'],c.get('additional_source')):
                if ref:
                    if file_sha(ROOT/ref['path'])!=ref['sha256']:raise ValueError('changed contract source')
                    self.pins[ref['path']]=ref['sha256']
            self.cards[c['id']]=c
        self.index=DeterministicTextIndex(list(self.cards.values()),concepts=True)
        self.scopes={s for c in self.cards.values()for s in c['receiver_scopes']}

    def select(self,question,scope,pool,limit=8,polarity=None):
        if scope not in self.scopes:raise ValueError('unknown reviewed reading scope; use bare lexical query')
        if type(limit)is not int or not 1<=limit<=16:raise ValueError('literal bounded review limit required')
        if polarity not in(None,'supplied-witness','condition','separator','missing-witness'):raise ValueError('unknown reading polarity')
        # Reviewed recent anchors have an independent searchable side index.
        # It rescues candidates outside the full lexical pool, not outside the atlas.
        ranked=self.index.search(question,64)['portfolio'];seen={r['id']for r in ranked}
        ranked+= [self.cards[r['id']] for r in pool if r['id']in self.cards and r['id']not in seen]
        selected=[];families=set();used=set();trace=[]
        main_cap=max(1,limit-2)
        for c in sorted(ranked,key=lambda r:(polarity is not None and polarity not in r['polarities'])):
            if len(selected)>=main_cap:break
            if scope not in c['receiver_scopes'] or c['family']in families:continue
            role='same-scope-source' if polarity is None or polarity in c['polarities'] else 'polarity-debt'
            selected.append({**deepcopy(c),'channel':role,'instance_supplied':False})
            families.add(c['family']);used.add(c['id'])
        # One source-annotated CROSS-RECEIVER surprise, never discarded as false mathematics.
        if len(selected)<limit:
            for c in ranked:
                if c['id']not in used and c['receiver_scopes'] and scope not in c['receiver_scopes']:
                    selected.append({**deepcopy(c),'channel':'cross-receiver-surprise',
                      'transfer_debt':'supply an actual receiver adapter; analogy only until checked','instance_supplied':False});used.add(c['id']);break
        # One unknown audit slot prevents a reviewed island from sealing the rest of the atlas off.
        if len(selected)<limit:
            for r in pool:
                if r['id']not in self.cards:
                    selected.append({**deepcopy(r),'channel':'unknown-source-review',
                      'receiver_scopes':[],'polarities':['unknown'],'family':None,
                      'retained_debt':'unreviewed meaning is not evidence of incompatibility',
                      'instance_supplied':False,'executable':False,'automatic_promotions':0});break
        for c in selected:trace.append({'id':c['id'],'channel':c['channel'],'family':c['family']})
        return {'schema':'Theory271ReceiverPortfolio-v1','question':question,'reading_scope':scope,
          'requested_polarity':polarity,'portfolio':selected,'selection_trace':trace,'review_cap':limit,
          'unused_slots':limit-len(selected),'library_cards':len(self.cards),
          'scope_labels_are_types':False,'bindings_verified':0,'automatic_promotions':0,
          'cross_receiver_and_unknown_slots_reserved':True,'source_contract_pins':self.pins,
          'no_path_claim':False,'authority':'guarded reading proposals only; actual constructor inputs are not supplied'}

if __name__=='__main__':build()
