"""Prospective raw tuple selection. No search or spectral result is consumed."""
import hashlib
import itertools
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
BASELINE='92f9a812d3531a80878ff65ad541db0a6b7bcedf'


def build():
    alphabet=(1,-1,2,-2)
    words=[()]+[w for n in range(1,6) for w in itertools.product(alphabet,repeat=n)
        if all(a != -b for a,b in zip(w,w[1:]))]
    exponent=lambda w,g:sum((1 if a>0 else -1) for a in w if abs(a)==g)
    reservoir=[]
    for r in words:
        for s in words:
            if len(r)+len(s)!=5:continue
            determinant=exponent(r,1)*exponent(s,2)-exponent(r,2)*exponent(s,1)
            if abs(determinant)!=1:continue
            raw=json.dumps((r,s),separators=(',',':'))
            key=hashlib.sha256(('theory268-paid-fold-v1:'+raw).encode()).hexdigest()
            reservoir.append((key,(r,s)))
    reservoir.sort()
    files=['apoly/theory264_ac_receiver.py','apoly/presentation_residual_core.py',
        'apoly/theory267_ac_graph.py','apoly/theory267_ac_masks.py',
        'apoly/theory268_ac_inputs.py','apoly/theory268_ac_transport.py',
        'apoly/theory268_ac_experiment.py','apoly/test_theory268_ac.py',
        'theory267-ac.md','theory267-ac-v3.json',
        'atlas-deltas/theory267/atlas/manifest.json','atlas-deltas/theory267/grammar-manifest.json']
    sibling=ROOT.parent/'Andrews-Curtis/competition/tools/verifier'
    external=[sibling/'core.py',sibling/'stable_core.py',sibling/'data/move_spec.json',sibling/'data/stable_move_spec.json']
    return {'schema':'Theory268PaidFoldProspectiveFreeze-v1','baseline_commit':BASELINE,
        'selection':'12 least salted SHA256 raw ordered freely reduced rank-two tuples of total length exactly5 and determinant +/-1; no reachability, primitive-word, spectral or solver-success filter',
        'salt':'theory268-paid-fold-v1:','reservoir_size':len(reservoir),
        'cases':[{'id':f'fresh-{i:02d}','selection_hash':key,'source':s} for i,(key,s) in enumerate(reservoir[:12])],
        'controls':[{'id':'nonunimodular','source':((1,1),(2,2))},
                    {'id':'wrong-fibre-target','source':((2,),(1,))}],
        'graph':{'total_length_cap':5,'ordinary_native_rows':14,'simple_undirected_for_guide':True,
            'fold':'literal row-swap orbits with retained S2 fibre orientation',
            'heat_steps':8,'heat_operator':'(I-L/(2*maximum_simple_degree))^8 applied to goal-orbit indicator; exact integer numerators; no floating eigensolver'},
        'arms':['symbolic-length','heat-literal','heat-fold'],
        'native_probe_budget':384,'limits':{'max_path_length':40,'max_total_relator_length':5,'max_work':600},
        'goal':((1,),(2,)),
        'priority':'symbolic: total length,FIFO; heat arms: descending exact heat numerator,total length,FIFO; native move order0..13; Pareto path-length/work labels; folded arm keeps one chosen literal fibre for each orbit/label',
        'goal_rule':'Every arm may stop at target orbit only after paid native final row-swap alignment to the exact ordered goal; alignment calls count in online native quota.',
        'budget_scope':'Equal online attempted native-apply caps, including legal noops, rejected endpoints and paid final alignment. Exact graph and heat preprocessing are separately reported shared model costs, not free or hidden in a speed claim. Final local/sibling replay and Fox audits are outside proposal quotas. Python/runtime/heap arithmetic not equated.',
        'preprocessing_budget':{'native_graph_calls':50000,'heat_integer_terms':1000000},
        'holdout':'Fresh literal total-length5 tuples, disjoint from T266/T267 panels, but same raw-word/presentation lineage; no whole-lineage/temporal holdout or training.',
        'nonclaims':['general AC','optimal native cost','graph disconnection is full nonreachability','free row swap','spectral score proves reachability','all-in speedup'],
        'pins':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in files},
        'read_only_sibling_pins':{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in external},
        'automatic_promotions':0}


if __name__=='__main__':
    print(json.dumps(build(),sort_keys=True,indent=2))
