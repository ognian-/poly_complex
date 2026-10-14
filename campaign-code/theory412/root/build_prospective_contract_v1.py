"""Root's prospective Theory412 scope; preserve the complete inherited portfolio."""
from pathlib import Path
from hashlib import sha256
import json

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory412/'
def read(p): return json.loads((R/p).read_bytes())
def pin(p):
    b = (R/p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())

old = 'campaign-code/theory411/root/prospective-research-contract-v2.json'
c = read(old)
capture = read(D+'publication-engineering/predecessor-input-pins-v1.json')
scope = read(capture['roles']['complete_successor']['path'])
c.update(schema='Theory412ProspectiveResearchContract-v1', campaign=412,
         campaign_index=3, baseline=pin('theory412-baseline.json'),
         complete_scope=capture['roles']['complete_successor'],
         inherited_test_portfolio=capture['roles']['successor_portfolio'],
         previous_contract=pin(old),
         role_test_ordinals={k:v['ordinal_list'] for k,v in scope['assignments'].items()},
         revision='New prospective frontier selected from actual closed Theory411 results; complete commitments retained.')
c['mathematical_scope'] = (
    'Advance all89 inherited tests and every literal binding, historical owner, current watched producer, '
    'discovery and source consumer. Use the completed four-map Betti matrices, marked order9 torsion '
    'isomorphism,24-conic principal functions and declared joint conic family as inputs. Seek geometric '
    'gluing, mixed elliptic marking, full-catalog effectivity and original-family comparison while '
    'advancing the complete in-house and benchmark frontier.')
c['mathematical_priorities'] = [
    'Realize the marked elliptic image cokernel and genus2 order9 subgroup through actual C6-to-G/C3 pullback, norm, Prym or dual-isogeny geometry. Compute the actual polarized lattices and keep index9 elliptic-image obstruction distinct from index81 odd-character gluing; determine what complementary genus2 torsion is needed.',
    'Compute mixed Eplus integral Betti labels, image saturation and polarization with the four Eomega maps; compare original P and genuine geometric higher cochains/cups/de Rham data. The existing finite marked isomorphism and175 literal puncture addresses are inputs; global inverse and original attaching diagonal remain.',
    'Extend effective principal-function output beyond the specified24 conics by an actual new divisor identity, with multiplicities, degree and marked class. Determine all-order inclusion or obstruction of the original a-family in the declared joint conic family, then transport relative18/special84/original134 markings. Keep full174-divisor and312-product relations, composition and reconstruction bounds pending.',
    'Use the second same-W chart and actual Atiyah transitions toward global Ext/reduced obstruction for the same nonzero object. Advance global original octic24 equations and the non-complete-intersection reconstruction receiver.',
    'Advance Q8 oriented periodic comparison and actual quotient-row lifts, global attaching/cochain comparisons, cap support and signed repair; next Work2 phase walls and multiparameter chambers; original object-per-dimension metric/Jacobian/cup relations; fold/EML retained choices and recorder native lowering; cable memory and the initialized physical common clock.',
    'Advance original selected normalizer work domains and adaptive observers, genuine periods/Gamma/Fox-H, state-corrected resolvents, modular obstructions, genuinely noncommuting all-scale entropy, and actual RDIC/Cantor-Haar/AF actions. Changed enlarged receivers must retain their original-client mismatch.',
    'Advance CM15 nonproduct exceptional-cycle sources, CM19 beyond the bounded arithmetic exclusion with correct CM type, CM11 remaining trace/polarization degree and detector, theta/holonomy/Floer descent, full discrete-Lie action/building interfaces, and Nygaard/PD/AS3/Witt/Galois/solid comparisons on their literal receivers.',
    'Run fresh blind benchmark, exact-source, adapter and orthogonal surprise roles, independent reconstruction, actual current search and changed/hostile checked services, and equal-budget guarded trajectories. Every discovered relation and unfinished question survives into complete unopened Theory413.'
]
c['accepted_discussion_clarification'] = dict(
    new_binding_count=0,
    completed_inputs=[capture['roles']['selected_records'], pin('theory411-synthesis-v1.md'),
                      capture['roles']['qualifications'], pin('campaign-code/theory411/root/current-producer-precedence-v1.json')],
    statement=('Every inherited test and literal/source/discovery consumer remains mandatory, including '
               'both recovered original410 question IDs. Completed fixed Hodge40/catalog Chow, four Eomega '
               'Betti maps, marked finite torsion comparison,24-conic functions, declared local conic family, '
               '175addresses, uniform finite recorder and original GEM TV are inputs. Their geometric '
               'realization, broader effectivity, original-family transport and current guarded extensions '
               'remain distinct. All44 current qualifications persist; no new proof credit for recoveries.'))
c['hostile_controls'] += [
    'An abstract marked order9 isomorphism is not its geometric realization; index81 odd gluing is another quotient. Preserve the actual norm/pullback degrees and Prym dimensions.',
    'Five raw coefficients in the joint conic family include coordinate changes; first/second original-a jets do not prove all-order inclusion or a five-dimensional moduli family.',
    'The all-positive-parameter contour theorem does not guarantee that the bounded Arb service meets every requested tolerance; preserve domain/work/positivity refusal.',
    'A maximal isotropic subgroup of order9 is not full genus2 J[3]; a mixed Eplus geometric map is not an original-P target identification.',
    '31 analytic and other historical-owner peer-only bindings retain explicit current producer references with zero fabricated own-line execution credit.'
]
c['hostile_controls'] = [
    x.replace('Equal Hodge40 coordinates with differing cycle recipes do not prove rational equivalence or Chow-compatible composition.',
              'Outside the proved fixed352-generator catalog, equal Hodge coordinates do not prove rational equivalence. The additive fixed-catalog theorem does not prove Chow-compatible composition.')
    for x in c['hostile_controls']]
c['nonclaims'] = [
    'No general Hodge theorem, arbitrary reconstruction from approximate periods, global family transport or same-object semiregularity without its literal hypotheses.',
    'No geometric realization from an abstract torsion/lattice isomorphism, no full-catalog function algorithm from one subcatalog, and no original-family theorem from another etale coefficient family.',
    'No global Ext dimensions from local defects, no changed-receiver cure of an original obstruction, no automatic promotion or learned advantage without equal-cost held-out evidence.'
]
c['opening_reason'] = (
    'Open authorized campaign3 Theory412 from actually closed/pushed Theory411 with the complete89-test '
    'portfolio,44 current qualifications,647 discovery groups/3340 consumers and132 sources/539 consumers. '
    'Use completed marked elliptic/torsion and conic-function/family producers to investigate their actual '
    'geometric realization and larger effectivity, preserving every broader facet. Opening registration '
    'earns no mathematical or source-execution credit.')
c['opening_changes']['inputs'] = [
    'theory411-certified-elliptic-markings-index9-and-distinct-odd-index81',
    'actual-genus2-order9-torsion-and24-conic-function-producers',
    'joint-conic-etale-family-second-original-a-jets-and-same-W-overlaps',
    'current44-qualifications-complete-context-and-historical-owner-routing',
    'all647-discovery-groups132-sources-and-current-breadth-producers'
]
c['paper_mechanism_receiver_portfolio'].update(
    complete_discovery_obligations=pin('campaign-code/theory411/review-continuity/complete-discovery-handoff-v1.json'),
    complete_source_obligations=pin('campaign-code/theory411/review-continuity/source-followups-v1.json'),
    planned_implementation_targets=[
        'Actual curve norm/pullback, Prym polarization and genus2 torsion mechanisms on the marked odd/elliptic lattices.',
        'Etale conic deformation, divisor identities and effective reconstruction on the retained original family and full catalog.',
        'Same-W global Ext/Atiyah and octic Rees gluing with exact object and parameter guards.',
        'Q8/cup/support and Work2 active-set mechanisms, retained recorder lowering and cable-memory interfaces.',
        'Certified original-clock contour evaluation, state-preserving smoothing, noncommuting entropy and finite filtered specialization.',
        'CM theta/isogeny and moment/holonomy/building/solid mechanisms on their literal benchmark receivers.'
    ])
c['success_criteria'] = [s.replace('Theory412','Theory413') for s in c['success_criteria']]
assert sorted(n for ns in c['role_test_ordinals'].values() for n in ns)==list(range(1,90))
assert c['authorized_campaigns']==[410,411,412,413] and c['automatic_promotions']==0
out=R/D/'root/prospective-research-contract-v1.json'
raw=(json.dumps(c,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
assert not out.exists() or out.read_bytes()==raw
out.write_bytes(raw)
print(json.dumps(dict(path=str(out.relative_to(R)),bytes=len(raw),sha256=sha256(raw).hexdigest())))
