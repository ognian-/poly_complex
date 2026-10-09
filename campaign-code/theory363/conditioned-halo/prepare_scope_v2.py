"""Pin the admitted mathematical frontier and issue compact scope advice.

Run after root publication. Does not mutate clients, atlas or grammar.
"""
from hashlib import sha256
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent


def ref(path):
    raw=(ROOT/path).read_bytes()
    return {"path":path,"bytes":len(raw),"sha256":sha256(raw).hexdigest()}


def main():
    publication=json.loads((ROOT/'theory363-publication.json').read_text())
    grammar=ROOT/'atlas-deltas/theory363/grammar.jsonl'
    if not grammar.is_file(): raise ValueError('Root grammar publication required')
    declarations=[json.loads(line)["payload"] for line in grammar.read_text().splitlines() if line]
    clients={}
    descriptions={
        'classical-hodge': {
            'reason':'The exact rational conic/hyperplane Chow isomorphism and same-physical compact cycle sum strengthen the literal Fermat X receiver. No named standing octic/cubic329/Kuga-Satake map or executable cycle-class/filtered-period output follows.',
            'disposition':'The actual middle projectors are conjugate by a finite numerical-nilpotence correction over Q; they are not equal as raw correspondences. Old and full conic cylinders generate the same physical integral H3. The five collar construction supplies chosen affine lifts only on ker psi, with nonzero psi obstructing the separate-collar method only. Root corrects the sealed author variance: homological b_* corresponds under PD to cohomological b_!, while b^* is the inverse/evaluation-dual map.',
            'guards':['same literal Fermat cubic and chosen complex orientation','integral Betti sum distinct from rational Chow isomorphism','genuine Kimura finite dimension from complete algebraic CK, not Betti or generic Schur casts','rational Q coefficients and retained 1/9 isogeny denominator','nonzero psi is bounded by separate-collar method; global affine j_* surjectivity remains','marked74-to10, Q/K deck and standing-target adapters absent'],
            'hostiles':['Betti-equal projectors without numerical nilpotence','integral motive cast from a Q conjugator','abstract rank-ten or cycle-family cast to another standing variety','global no-affine-lift claim from nonzero separate-collar charge'],
            'reopen':['Supply an actual correspondence to the selected standing octic/cubic329/Kuga-Satake receiver preserving coefficients and field/marking guards','Supply executable cycle-class and filtered-period square on that same standing receiver'],
            'tokens':['Chow','Compact','Collar']},
        'categorical-kahler': {
            'reason':'The dimension3 density/Nambu tensor and full-tail affine recorder preserve their own naturality/precision guards. No categorical same-object response, off-diagonal response, native arrow or nonlinear moment receiver is supplied.',
            'disposition':'The Nambu eight-tensor has a localized rational jet evaluator consuming r+2 precision, with a ninth-order Fourier separator. The recorder is a specified full-tail machine with right-neighbor inverse. Neither carries a categorical Kähler comparison on its actual carrier.',
            'guards':['same categorical carrier and coefficient/grading/variance remain required','positive oriented3D smooth density versus categorical response','input r+2/output r; no fixed truncated-quotient differentiation','full tail and output right neighbor; no native floor/forcing cast'],
            'hostiles':['Nambu/Fisher terminology cast to a categorical moment adapter','finite affine recorder table cast to native geometric surgery or global reconstruction'],
            'reopen':['Supply an actual same-carrier response/moment map with receiver-valid naturality, coefficient and grading guards','Supply native geometric arrow or exact same-receiver residual reduction'],
            'tokens':[]},
        'discrete-lie': {
            'reason':'Regular integral B_N actions retain every bounded PBW symbol and exact coefficient2 Fox/exterior data. No building/global apartment, measurable boundary, covolume/arithmeticity or equivariant native-chain standing output is supplied.',
            'disposition':'The regular unit detects bounded augmentation depth exactly; fixed N still has Delta^(N+1) kernel. Actual presentation Fox identities and coefficient2 torsion retain integral guards. Source characteristic-p, native cubical higher and building receivers remain separate.',
            'guards':['literal integral coefficient ring','bounded PBW module versus full group ring','actual attachingwords and highercells required','coefficient2 torsion is retained','same building/boundary receiver and incidence/all-action square required'],
            'hostiles':['faithful group action cast to full group-ring faithfulness','Fox2 identity cast to nilmanifold3cell or native cubical higher filler','ordinary integral action cast to local-field building globalization'],
            'reopen':['Supply same-receiver action-compatible higher-chain map preserving full group-ring/PBW, incidence and every named action','Supply measurable boundary/building realization preserving overlap, opposition, lattice and local-field guards'],
            'tokens':['PBW','Fox','Regular']},
        'condensed-perfectoid': {
            'reason':'Finite-free ordinary integral modules and dimension-uniform finite-ancilla original-clock decay do not supply the named solid/condensed completed-tensor, perfectoid tower/site or prismatic receiver.',
            'disposition':'The CP-reset construction retains the actual original clock and nonscalar expectation marginal, with a proved continuous test domain. Finite ancilla independence is a quantified finite-family result and does not assert infinite ancillary topology or completed-limit transport.',
            'guards':['named solid/condensed coefficient ring and completed tensor','actual perfectoid tower/site, untilt/place and effective descent','finite-free ordinary Z module distinct from solid generator','finite ancillary dimensions distinct from infinite ancillary domain'],
            'hostiles':['finite-free ordinary module cast to solid/prismatic comparison','finite ancilla uniformity cast to completed tensor-limit exchange or effective infinite descent'],
            'reopen':['Supply comparison on the exact solid finite-free generating class with literal source hypotheses','Supply topology-preserving base-change, completed tensor/limit equivalence and effective descent on the named perfectoid tower'],
            'tokens':[]},
    }
    for cid,d in descriptions.items():
        changed=[{'grammar_id':r['id'],'output_sort':r.get('output_sort'),'native_executable':False}
                 for r in declarations if r["id"] in {"classical-hodge":{"P45794","P45795","P45796"},"discrete-lie":{"P45802"}}.get(cid,set())]
        clients[cid]={'changed_typed_evidence':changed,'deep_attack_trigger':False,
            'guards':d['guards'],'hostile_mismatches':d['hostiles'],'reason_affected':d['reason'],
            'receiver_local_disposition':d['disposition'],'reopening_conditions':d['reopen'],
            'residual_change':'Standing residual ASTs and guards unchanged; nearby receiver evidence remains separate.',
            'sentinel_change_class':'nearby-receiver-evidence-strengthened; standing-hard-gates-unchanged' if changed else 'digest-preserving-no-change'}
    paths=['theory363-main-integration.md','theory363-publication.json','theory363-publication-spec.json',
           'atlas-deltas/theory363/grammar.jsonl','campaign-code/theory363/geometry/manifest-v1.json',
           'campaign-code/theory363/rdic-density/manifest-v2.json','campaign-code/theory363/work2-fold/manifest-v1.json']
    record={'schema':'Theory363ConditionedMathematicalScopeAdvisory-v1','role':'fresh conditioned four-client sentinel',
        'authority':'advisory comparison of root-published written receivers; root alone adjudicates',
        'automatic_promotions':0,'authoritative_edits':[],'clients':clients,'frontier_provenance':[ref(p) for p in paths],
        'scope':'Standing exact output signatures and bounded receiver-local trigger review',
        'native_constructor_replay_justification':'No positive trust replay; actual native inventory equality is checked after activation'}
    target=OUT/'mathematical-scope-advisory-v1.json'
    if target.exists(): raise ValueError('Append-only scope exists')
    target.write_text(json.dumps(record,sort_keys=True,indent=2)+'\n')
    print(json.dumps({'scope':str(target.relative_to(ROOT)),'clients':len(clients),'deep_triggers_advised':0}))


if __name__=='__main__': main()
