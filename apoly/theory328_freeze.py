"""Freeze baseline and prospective questions before new constructions."""
import json
import subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha

BASELINE = 'be948d40a09af157bb23d0d8cbea1f9b420e8962'
QUESTIONS = [
 ('Q1','Can actual polynomial plane producers recover a primitive signed class beyond divisor products?', 'polynomial ideal quadric cubic primitive nondivisor algebraic cycle class signed rational'),
 ('Q2','What exact comparison distinguishes full Hodge realization from a small intersection panel?', 'fundamental chain Betti comparison Hodge full class span primitive Hilbert polynomial'),
 ('Q3','Which ambient chain and globally patched primitive realize the fixed Kummer regulator?', 'Kummer global membrane relative chain Gauss Manin regular forcing normalization'),
 ('Q4','Can exact incident synthesis give a constructive minimality or certificate-size law?', 'incident filling offset tensor rank native segment Steiner minimal certificate'),
 ('Q5','What changes degree when a marked complex correspondence becomes a tropical cycle?', 'marked graph isogeny fibre integration tropical collapse homology degree correspondence'),
 ('Q6','Can the all-arity relative action reach a native singular or sheaf receiver?', 'relative log all arity sheaf singular Betti Tate period gauge realization'),
 ('Q7','Which actual Green geometry transports mixed projector response and a near-zero gap?', 'spectral mixed projector Green metric domain internal gap nonzero coupling correction'),
 ('Q8','Can a nonabelian deck family certify a logarithmic trace limit with the right kernel?', 'nonabelian deck equivariant graph cover trace logarithmic determinant kernel'),
 ('Q9','What geometric realization or nonperfect example sharpens the derived Artin boundary?', 'Artin trace Koszul coefficient realization perfect completion restricted product'),
 ('Q10','Can infinity and stacky charts reconstruct missing branches and full inertia?', 'quartic infinity root reconstruction monodromy stack tangent inertia transition'),
 ('Q11','What geometric norm comparison is valid for smooth Kummer Green currents?', 'smooth Kummer Green current actual metric energy geometric norm irrational period'),
 ('Q12','Can residual-directed synthesis enlarge geometric producer spans without automatic promotion?', 'geometric compiler construction sketch residual producer span partial missing adapter')]

def build():
    head = subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    assert head == BASELINE
    cfg = json.loads((ROOT/'search-current.json').read_text())
    paths = ['AGENTS.md','SETUP.md','theory328-plan.md','search-current.json','search-manual.md',
             'benchmark-halo-protocol.md','corpus-observatory.md',
             'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
             'theory327-successor.md','theory327-main-integration.md',
             'theory327-conditioned-halo.json','theory327-closure.json',
             'apoly/theory323_cache.py','apoly/theory323_source.py'] + list(cfg['data'].values())
    install('theory328-baseline.json',json_data({
        'schema':'Theory328Baseline-v1','commit':head,'data':cfg['data'],
        'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
        'inherited_obligations':'fifteen broad gates and all eight Theory327 successor fronts',
        'automatic_promotions':0}))
    install('theory328-search-questions.json',json_data({
        'schema':'Theory328FrozenQuestions-v1','baseline_commit':head,
        'origin':'authorized recorded frontier and discussed compiler strategy before new implementation',
        'questions':[{'id':i,'question':q,'query':s} for i,q,s in QUESTIONS],
        'automatic_promotions':0}))
    blind = ['theory328-blind-hodge-kahler.md','theory328-blind-hodge-kahler.json',
             'theory328-blind-lie-condensed.md','theory328-blind-lie-condensed.json']
    assert all((ROOT/p).is_file() for p in blind)
    install('theory328-blind-halo.json',json_data({
        'schema':'Theory328BlindHalo-v1','baseline':head,
        'packets':[{'path':p,'sha256':file_sha(ROOT/p)} for p in blind],
        'clients':['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],
        'fresh_role_count':2,'standing_obligations':15,'blind_hard_discharges':0,
        'ordering':'paired blind baseline packets precede mathematical/corpus conditioning',
        'visibility':'Theory327 baseline only; new scope and expected outcomes hidden',
        'automatic_promotions':0}))
    print('PASS Theory328 baseline',head,len(QUESTIONS),'questions',flush=True)

if __name__ == '__main__':
    build()
