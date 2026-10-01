"""Serialize root's receiver-local dispositions; verify exact source inputs."""
from copy import deepcopy
from hashlib import sha256
import json
from theory257_adjudication import ROOT,file_sha,install,json_data

DECISIONS={
'C01':('certified-bounded-separator','Shared-boundary staircase pullback obstruction retained;signs do not repair improper algebraic intersections.'),
'C02':('conditional-bridge','Intrinsic nilpotent ranks and commuting arrow groupoid are useful;ETP action/restriction producer absent;no Q-to-F3 coefficient cast.'),
'C03':('rejected-contact','The modulus boundary obstruction is not an R_B-linear ETP restriction;semantic lexical miss.'),
'C04':('conditional-bridge','ProofPathFamily and ExpansionDictionary must be supplied;new native forest retains all map recipes,not historical binding.'),
'C05':('observer-level-analogy','Fusion and cover routes share endpoint/coherence pattern;without map-preserving dictionary this is not a cross-receiver identification.'),
'C06':('conditional-bridge','Gamma separating-contour confluence offers a uniformity mechanism;no force-to-Gamma identity supplied. New Schur/Fox proof was root-first.'),
'C07':('conditional-bridge','Vertical finite permutation isotropy is not an R_B kernel;retain actual observer action and coefficient-compatible arrow debt.'),
'C08':('validated-separator','Exact rational C3 average is a projector;in F3 the norm is nonzero square-zero and cannot replace the missing 1/3.'),
'C09':('observer-level-analogy','Low-Postnikov homological vanishing leaves diagonal choices;no CM correspondence choice fibre/action supplied.'),
'C10':('conditional-bridge','Inversion of actual multiplication graphs supplies a sign probe;CM id/psi receiver square absent and ClaimReceipt is not a map.'),
'C11':('validated-native-bridge','Actual historical (Z3)^4 graph embeds signed/deck-equivariantly into the native4D torus throughdegree1;not homology equivalence or global building.'),
'C12':('conditional-bridge','All three F2Q3PortLattice,SaturatedHochschildBoundary,GL2ActionProof inputs absent;literal signature alone cannot execute.'),
'C13':('validated-separator','Finite positive controls with equal masses have first moments7/3 and5/3;neither is an actual Abel or PSL2Z spectrum.'),
'C14':('certified-bounded-separator','Actual projection p(p-1)=0 is necessary for the two-atom trace/Fox law;no tracial projector supplied by time-dependent Schur division.')}

def build():
    path='theory343-exploration-portfolio.json';portfolio=json.loads((ROOT/path).read_text());rows=[];verified=[]
    assert len(portfolio['cards'])==14 and portfolio['native_checker_calls']==0
    for card in portfolio['cards']:
        for passage in card['exact_source_passages']:
            p=ROOT/passage['path'];assert file_sha(p)==passage['sha256']
            lines=p.read_text().splitlines(keepends=True)
            assert ''.join(lines[passage['start']-1:passage['end']])==passage['exact_passage']
            verified.append(dict(path=passage['path'],sha256=passage['sha256'],lines=[passage['start'],passage['end']],root_genuinely_read=True))
        for record in card['exact_records']:
            pointer=record['source_pointer'];source=pointer['source']
            expected=pointer.get('source_digest',pointer.get('source_sha256'))
            assert file_sha(ROOT/source)==expected
            assert record['exact_payload']['id']==record['id']
        status,why=DECISIONS[card['id']]
        rows.append(dict(candidate_id=card['id'],question=card['question'],record_ids=card['record_ids'],
            disposition=status,root_argument=why,missing_types=deepcopy(card['missing_types']),
            hard_mismatches=deepcopy(card['hard_mismatches']),reopening=card['reopening'],
            native_binding_to_historical_record=False,automatic_promotions=0))
    install('theory343-exploration-adjudication.json',json_data(dict(schema='Theory343RootCrossLineageAdjudication-v1',
        portfolio=dict(path=path,sha256=file_sha(ROOT/path)),cards=rows,source_passages=verified,
        all_selected_cards_root_read=True,source_prompted_new_native_adapter='finite congruence graph -> signed4D native torus chains',
        source_prompted_other_composition='finite module -> pointed square-zero algebra square',
        native_probes='theory343-cross-evidence.json;theory343-uniform-evidence.json',
        search_first_native_theorem_claims=0,unmeasured_global_recall=True,
        actual_construction_origin='source contacts then manual proof and exact checks;not ranking or sort matching',
        automatic_promotions=0)))
    print('PASS root cross-lineage adjudication',len(rows),'cards',len(verified),'passages')

if __name__=='__main__':build()
