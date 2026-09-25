"""Main translated selected cards; bounded construction is not answer generation."""
import gzip,json
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory259_evaluate import verify_freeze
from theory259_routing import FusedSearch

def translations():
    affine=lambda a,b,c,n=None:{'source_rank':n if n is not None else len(a[0]),'target_rank':len(a),
      'matrix':a,'offset':[0]*len(a),'rhs':b,'coefficient':c}
    square={'coefficient':'Q','variance':'cochain','cells':[{'p':p,'q':q,'rank':1} for p in (0,1) for q in (0,1)],
      'horizontal':[{'source':[p,q],'matrix':[[1]] if p==0 else []} for p in (0,1) for q in (0,1)],
      'vertical':[{'source':[p,q],'matrix':[[1]] if q==0 else []} for p in (0,1) for q in (0,1)]}
    triangle={'ranks':[3,3],'boundaries':[[[-1,0,1],[1,-1,0],[0,1,-1]]],'coefficient':'Z'}
    nums=[1,2,3,6,9,18]
    return {
      ('T259-Q01','fused'):('integral_affine_lift',affine([[12,6],[6,-6]],[0,0],'Z'),
        'Use the Gram map L -> L-dual and rhs0 to obtain its Smith witnesses. Pairings, determinant and unknown ambient saturation remain separate hand arguments.'),
      ('T259-Q04','fused'):('rational_affine_fibre',affine([[],[]],[1,1],'Q',0),
        'The complete empty candidate list is the actual zero-dimensional source. Its unique map has two rows and zero columns. No statement about other cycles.'),
      ('T259-Q06','fused'):('signed_bicomplex_totalization',square,
        'Construct the unsigned commuting square totalizer. Swap middle basis by [1,0] to the requested order. Failure of f-naturality is checked manually, not supplied by this API.'),
      ('T259-Q08','interpretations'):('rational_chain_contraction',
        {'ranks':[0,1,2,0],'boundaries':[[],[[1,-1]],[[],[]]],'coefficient':'Q'},
        'Zero-extend the displayed native complex below degree1; this does not affect H2. Compute the native contraction only. The free extension is a separate hand proof, not a second probe.'),
      ('T259-Q09','interpretations'):('signed_chain_fold',
        {'source':triangle,'target':triangle,'targets':[[0,2,1],[2,1,0]],'signs':[[1,1,1],[-1,-1,-1]],'coefficient':'Z'},
        'The actual signed vertex/edge involution is a degreewise bijective occurrence map. Its square is verified; the H1 sign and unsigned failure are hand-derived separately.'),
      ('T259-Q10','fused'):('finite_action_groupoid',
        {'group':{'table':[[(i+j)%4 for j in range(4)] for i in range(4)],'identity':0},
         'action':[[0,1],[1,0],[0,1],[1,0]]},
        'Actual C4 table and stated action. Return hom sets/stabilizer groups; the skeleton and terminal nonequivalence follow by the reviewed groupoid argument.'),
      ('T259-Q12','fused'):('incidence_fold',
        {'order':[[int(y%x==0) for y in nums] for x in nums],'partition':[0,1,2,3,2,3]},
        'The radical quotient is this addressed partition. Probe constant-count preservation; explicit zeta inverses and endpoint numbers were hand-derived before retrieval, not extra hidden probes.'),
      ('T259-Q13','fused'):('graph_modular_homology',
        {'vertices':4,'edges':[[0,1],[1,2],[2,0]],'modulus':25},
        'Actual oriented graph and composite coefficient25. The integral SDR provides finite coordinates; the inverse-limit statement additionally uses the fixed graph and surjective tower theorem.')}

def build():
    verify_freeze();saved=json.loads(gzip.decompress((ROOT/'adjudication/theory259/heldout-retrieval-v1.json.gz').read_bytes()))
    engine=FusedSearch();plans=translations();out=[]
    try:
        for entry in saved['questions']:
            run=entry['run'];qid=entry['question_id']
            for arm in ('metadata','reviewed_roles','interpretations','fused'):
                spec=plans.get((qid,arm))
                if spec is None:
                    out.append({'question_id':qid,'arm':arm,'constructor_calls':0,
                      'status':'not-executed','reason':'No selected explicit native card was manually translated for this arm; not a claim that its sources lack mathematics.'});continue
                kind,payload,scope=spec
                cards=[x['card'] for x in run['fused']['portfolio'] if x['view']=='receiver_plans'] if arm=='fused' else run['baseline'][arm]['portfolio']
                card=next((c for c in cards if c.get('native_kind')==kind),None)
                if card is None:raise AssertionError('requested probe outside cap '+qid)
                if arm=='fused':
                    receipt=engine.instantiate_fused(run,card['id'],payload,reviewer='Theory259 main manual translation',evidence=scope)
                else:
                    p=run['baseline']['interpretations'];a=engine.parent.lowerer.instantiate(p,card['id'],payload,reviewer='Theory259 main manual translation',evidence=scope)
                    receipt={'adjudication':a,'feedback':engine.parent.lowerer.feedback(p,a),'actual_constructor_calls':1,'manual_card_cap':4}
                out.append({'question_id':qid,'arm':arm,'constructor_calls':1,'status':'executed',
                  'translation_scope':scope,'receipt':receipt,'original_benchmark_discharged':False})
    finally:engine.close()
    verify_freeze();assert sum(x['constructor_calls'] for x in out)==8
    install('adjudication/theory259/heldout-probes-v1.json',json_data({
      'schema':'Theory259HeldoutProbes-v1','translation_code_sha256':file_sha(ROOT/'apoly/theory259_heldout_probes.py'),
      'main_hand_answers_sha256':file_sha(ROOT/'theory259-hand-answers.md'),'decisions':out,
      'constructor_calls':8,'key_read_before_translation':False,'automatic_promotions':0,
      'comparison_scope':'opportunity-limited execution of explicit selected APIs; not equal numbers of executions or a score of all manually executable sources'}))
    print([(r['question_id'],r['arm'],r['receipt']['adjudication']['result']['status']) for r in out if r['constructor_calls']])

if __name__=='__main__':build()
