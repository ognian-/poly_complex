"""Serialize root's completed source-local review; never infer a native binding."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,file_sha,install,json_data

DECISIONS={
 'E1-role':('conditional-bridge','The actual graph/deck declarations preserve native edge ingredients but no attaching loop or cochain restriction. Root independently constructs signed square completion, integer fillings and cochains; no historical record is a new input packet.'),
 'E1-generic':('rejected-contact','Automaton-denial congruence and branch-transport vocabulary provide neither graph incidence nor native attaching words.'),
 'E2-role':('conditional-bridge','The strict coalgebra inverse needs actual noncommutative jets and invertible unary map. It is a different receiver from signed cover Hom/bar. Forest ranking does not construct higher maps.'),
 'E2-generic':('rejected-contact','Higher-jet separator and strict coalgebra comparison do not supply the requested signed ordinary-dimensional carrier or hierarchy.'),
 'E3-role':('conditional-bridge','Build/recover is one pointed square-zero family. Its over/under-base guard supports the new noninvertible finite module realization only after actual R-linear maps and image sections are supplied; it does not create a natural section.'),
 'E3-generic':('observer-level-analogy','Pointed Coxeter support and augmentation recovery share words, not a fixed-ring commuting square. Reflection flag is not a supplied faithfulness proof.'),
 'E4-role':('conditional-bridge','The named free-group pushforward and finite-free completion label supply no R_B section-fibre transition. New finite all-arrow affine obstruction is proved independently; continuous and inverse-limit realization remain separate debt.'),
 'E4-generic':('observer-level-analogy','A p-power torsor inverse system and transition-truncation coherence suggest occurrence retention, but no finite module transition square or section-choice fibre is supplied.'),
 'E5-role':('conditional-bridge','An anisotropic heat-product declaration and fixed-domain Schur wall expose distinct roles. The actual form/domain/current comparison is missing in the returned pair; root supplies a same-domain constant homothety proof separately. P15420 is not an atlas-node seed, so V3 did not realize both channels.'),
 'E5-generic':('rejected-contact','A compact spectral determinant client, EML guard and exponential Fox macro do not provide a changed-metric mixed-boundary heat comparison or general operator-contour interchange.'),
 'E6-role':('conditional-bridge','Fano spectrum and edge-potential Hessian declaration are not the supplied congruence graph. Neither requested ID is an atlas-node seed. The real pinned graph diagnostic recovers an existing sign collision; new filled spectrum uses actual d0,d1 and explicit unit cell metric.'),
 'E6-generic':('observer-level-analogy','A local period frame and collision-orientation label expose no incidence/potential binding for the congruence receiver.'),
 'E7-role':('rejected-contact','Augmentation recovery and D(Z2) tube trace spectrum are different coefficient/category receivers. Actual CM id/psi maps were missed at this cap; source-side placeholder holes are not inhabited Q-correspondence ports.'),
 'E7-generic':('observer-level-analogy','Relative rational Chow projector and branch residual are not the requested image square or native coefficient comparison.'),
 'E8-role':('conditional-bridge','Filtered-period and unrestricted Hodge obligations specify genuine missing inputs, not an algebraic-cycle producer. Native finite torus fillers do not establish projective Chow effectivity. Miss is bounded by this frozen atlas and budget.'),
 'E8-generic':('rejected-contact','The open period obligation and Tate-cube label supply no named projective receiver or same-object cycle-class map; generic source-side holes must not be reused as native inputs.')}

def build():
    path='theory344-exploration-portfolio.json';p=json.loads((ROOT/path).read_text());rows=[];passages=[]
    assert len(p['cards'])==16 and p['native_checker_calls']==0 and p['automatic_promotions']==0
    for c in p['cards']:
        for r in c['exact_records']:
            a=r['source_pointer'];assert file_sha(ROOT/a['source'])==a.get('source_digest',a.get('source_sha256'))
            assert r['exact_payload']['id']==r['id']
        for s in c['exact_source_passages']:
            assert file_sha(ROOT/s['path'])==s['sha256']
            assert ''.join((ROOT/s['path']).read_text().splitlines(keepends=True)[s['start']-1:s['end']])==s['exact_passage']
            passages.append(dict(path=s['path'],sha256=s['sha256'],lines=[s['start'],s['end']],root_genuinely_read=True))
        status,why=DECISIONS[c['id'].removeprefix('T344-EC-')]
        rows.append(dict(candidate_id=c['id'],question=c['question'],record_ids=c['record_ids'],
            disposition=status,root_argument=why,missing_inputs=deepcopy(c['missing_inputs']),
            source_target_context_debt=deepcopy(c['source_target_context_debt']),reopening=c['reopening'],
            native_binding_to_historical_record=False,automatic_promotions=0))
    install('theory344-exploration-adjudication.json',json_data(dict(schema='Theory344RootExplorationAdjudication-v1',
        portfolio=dict(path=path,sha256=file_sha(ROOT/path)),cards=rows,source_passages=passages,
        all_selected_cards_root_read=True,all_exact_selected_declarations_root_read=True,
        search_first_native_theorem_claims=0,prospective_search_native_checker_calls=0,
        source_namespace_gap_retained=True,global_recall_measured=False,ranking_gain_claimed=False,
        actual_construction_origin='manual native proofs;prospective contacts independently expose relevance/debt,not theorem origins',
        automatic_promotions=0)))
    print('PASS root adjudication',len(rows),'cards',len(passages),'passages',flush=True)

if __name__=='__main__':build()
