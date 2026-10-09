"""Manual receiver-local reading of completed actual display portfolios."""
import sys
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'recurrent'))
from common_v1 import ROOT,canonical,read,pin

REVIEWS={
'376-eml-affine-jet':('t357-raw-eml','useful-existing-partial',
 'The actual234-node value/Jacobian/Hessian evaluator is a pertinent typed jet input. Its availability does not prove that the full source-prefix affine branch is admitted.',
 'Compose the actual evaluator with supplied source-prefix and branch guards; the initialized history/whole-box chain producer remains separate.'),
'376-object-retained-transition':('t356-object','useful-existing-partial',
 'The executed same-dimension distinct transition objects stress object-per-dimension choice retention. They are examples rather than a classification of all admitted state/history objects.',
 'Compare their retained arity/history fields with the newly initialized full-tail certificate before proposing a functor or object equivalence.'),
'376-rdic-smooth-core':('t145-work-5798','useful-existing-partial',
 'Separated base dissipation is an earlier RDIC lead. The new actual forcing balance still retains work and min(mu,1), so the old separation cannot be cast to unforced decay.',
 'Instantiate the old dissipation interface on the actual weighted/forced carrier with its adjoint stationary compatibility.'),
'categorical-moment-floer-adapter':('ecf-polygon','guarded-candidate',
 'A polygon/gradient-tree relation is an actual atlas lead for the missing adapter, but the current ordinary moment map loses80 classes and no common-potential Floer counts are supplied.',
 'Supply branes, Novikov/local-system choices and the actual common-potential polygon count before comparing categorical response.'),
'compiler-cm-primitive-field-extension':('t357-cm-switch','useful-existing-partial',
 'Four actual non-permutation biquadratic CM maps with divisor kernels are useful producer inputs. Primitive CM types and the fixed cubic329 target are different receivers.',
 'Use the actual four maps to construct one marked switch tensor and test extension to the primitive target with explicit field/type guards.'),
'compiler-general-higher-fillers':('rwo-P893','guarded-candidate',
 'The Work2 higher-seam residual is cross-lineage context for the actual new5/7 signed chain constructions. A residual signature does not provide an integral polynomial/cochain map.',
 'Apply the full-map same-apex correction to an actual ordered Work2 integral receiver and retain all seam/coefficient signs.'),
}
watch=read('campaign-code/theory367/postchange/current-v1/receipt.json');rows={r['identity']:r for r in watch['requests']}
accepted=[];crowded=[]
for parent,(identifier,label,argument,action)in REVIEWS.items():
    w=rows[parent];actual=read(w['raw']['path'])['actual_query'];port=actual['reviewed_metadata_families']['discovery_portfolio']
    found=[r for r in port if r['source_record']['id']==identifier];assert len(found)==1
    accepted.append(dict(parent=parent,actual_watch=w['raw'],source_record=found[0]['source_record'],
        display_visibility_label=label,receiver_local_argument=argument,next_action=action,
        automatic_promotions=0,native_execution_claimed=False,new_theorem_from_ranking=False,
        first_origin_claimed=False,scope='Later breadth/feedback on actual current retrieval; historical result was not reexecuted as a trust ritual.'))
for parent in ['376-fold-full-tail-history','376-poly-whole-box-map','compiler-definable-algebraization','compiler-general-five-fillers']:
    w=rows[parent];port=read(w['raw']['path'])['actual_query']['reviewed_metadata_families']['discovery_portfolio']
    assert len(port)==4 and all('RESIDUAL-question-'+parent in r['source_record']['id']for r in port[1:])
    crowded.append(dict(parent=parent,actual_watch=w['raw'],visible_ids=[r['source_record']['id']for r in port],
        finding='Exact reviewed node history grouping exposes three residual-history occurrences at the display cap, rather than three distinct mechanisms.',
        bound='These four literal parent queries and this frozen metadata display; no global impossibility or missing corpus claim.',
        reopening='Review literal residual-to-question and mechanism-to-contract bindings as additional display families, keeping all raw authorities/guards and full siblings.'))
data=dict(schema='Theory367RootCurrentRankingReading-v1',adjudicated_by='root',automatic_promotions=0,
    completed_original14_receipt=pin('campaign-code/theory367/postchange/current-v1/receipt.json'),
    manual_rows=accepted,residual_crowding_rows=crowded,
    conclusions='Six pertinent historical constructions/candidates are newly visible in the four-slot family display. Four literal queries still crowd residual history. Neither observation is new proof, first-origin discovery, or held-out generalization.',
    independently_useful_training_examples=0,training_ESS=0)
out=ROOT/'campaign-code/theory367/continuity-prep/root-current-ranking-reading-v1.json'
with out.open('xb')as f:f.write(canonical(data)+b'\n')
facets=read('campaign-code/theory367/continuity-prep/root-selected-successor-facets-v1.json')
facets['append_only_predecessor']=pin('campaign-code/theory367/continuity-prep/root-selected-successor-facets-v1.json')
facets['facets'].append(dict(facet_id='t367-residual-history-and-contract-display-binding',
    question='Can literal residual-to-question and mechanism-to-contract bindings broaden useful action visibility without conflating mathematical authorities?',
    remaining_operand='Manually review exact residual, mechanism and historical-node links; freeze an extended family map; test full-pool display and useful action proposals under equal checker budgets and unchanged guard retention.',
    guards=['This is exact reviewed display identity, not mathematical equivalence.',
            'Retain every residual, raw sibling, source/candidate/native authority and proof guard.',
            'Four actual crowded queries are a bounded diagnosis, not a claim that the atlas or corpus is unusable.',
            'No model training, native construction or promotion follows from candidate display diversity.'],
    evidence=[pin(out)],parents=['search-prospective-cross-lineage'],automatic_promotions=0,
    full_parent_closed=False,authority='root current retrieval diagnosis; future display extension remains pending'))
out2=ROOT/'campaign-code/theory367/continuity-prep/root-selected-successor-facets-v2.json'
with out2.open('xb')as f:f.write(canonical(facets)+b'\n')
print({'manual_rows':len(accepted),'bounded_crowded_queries':len(crowded),'new_successor_facets':len(facets['facets'])})
