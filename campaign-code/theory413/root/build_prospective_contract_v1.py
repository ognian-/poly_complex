"""Root's prospective fourth campaign, selected from the closed Theory412 frontier."""
from pathlib import Path
from hashlib import sha256
import json

R=Path(__file__).resolve().parents[3]
D='campaign-code/theory413/'
def read(p): return json.loads((R/p).read_bytes())
def pin(p):
    b=(R/p).read_bytes()
    return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())

prior='campaign-code/theory412/root/prospective-research-contract-v1.json'
c=read(prior)
capture=read(D+'publication-engineering/predecessor-input-pins-v1.json')
scope=read(capture['roles']['complete_successor']['path'])
c.update(schema='Theory413ProspectiveResearchContract-v1',campaign=413,campaign_index=4,
    baseline=pin('theory413-baseline.json'),complete_scope=capture['roles']['complete_successor'],
    inherited_test_portfolio=capture['roles']['successor_portfolio'],previous_contract=pin(prior),
    role_test_ordinals={k:v['ordinal_list'] for k,v in scope['assignments'].items()},
    revision='Final authorized campaign selected from actual closed412 discoveries; complete commitments and consumers retained.')
c['mathematical_scope']='Advance every inherited test, literal binding, historical owner, watched peer, source and discovery consumer. Use the actual geometric dual kernel, mixed Eplus periods, all-order original-a conic continuation and36-divisor function constructor as supplied operands. Seek named gluing, explicit monodromy, broader effective equations and same-object global comparison, while advancing the complete in-house and benchmark frontier. The unopened414 successor must retain every unfinished facet.'
c['mathematical_priorities']=[
    'Translate the mixed adjoint mod2 kernel into actual Eplus/Eomega torsion coordinates with certified Abel-Jacobi conventions. Keep the nine-point3-primary kernel, order81 odd-Prym graph, mixed index36 and polarization types distinct. Seek canonical dual marking and quotient maps; an abstract group isomorphism does not supply them.',
    'Use all-order etale-local original-a conics and finite NS18 monodromy as completed inputs. Compute actual algebraic conjugate or loop permutations and integral NS18 matrices/cover; distinguish transcendental transport, special Picard jumps and relative18/special84/original134 comparisons. Extend the36-divisor principal-function compiler using actual additional sheets/components and prove their class and multiplicity.',
    'Advance the original Work2-to-geometric cochain/cup/de Rham comparison and point-set175 inverse/attaching diagonal. Continue next transverse Work2 walls and multiparameter fan, minimized homology energy and object-per-dimension Jacobian/Cayley-Menger relations; preserve integral lattices and retained alternatives.',
    'Compute global overlaps and local-to-global Ext/reduced obstruction for the same nonzero W, using its actual six local modules and extension jets. Advance original octic24 global labels/equations, CM11 degree1323 half-map/kernel/closed-center/detector, mixed nonproduct CM15 carriers and correct-type CM19 donors beyond the finite sieve.',
    'Advance Q8 total lifts and periodic orientation, signed higher resolution and cap support, actual building/quotient actions and categorical ambient/quilt/descent adapters. Reconstruct actual AS3 curve/crystal operands after exclusion of all six fixed abstract packages; retain smooth CM Frobenius-permuted Nygaard, negative-class PD, Witt/Galois and solid-limit distinctions.',
    'Advance finite source arithmetic toward uniform recorder composition and prove its actual transition costs; keep external schedulers and physical clocks separate. Use cable memory and changed DPP laws to test genuine retained-detail and non-atomic-to-atomic domain maps, with original initialized force and common clock remaining literal tasks.',
    'Advance the original regularized normalizer, quantitative k2 observer bounds and genuine Gamma/Fox-H periods; all-scale entropy, state-corrected smoothing and actual RDIC/Cantor-Haar/AF actions. Test newly watched cross-line inputs without transferring a changed receiver or finite entropy formula to an unrestricted original client.',
    'Run fresh blind four-client sentinels before conditioned exact-source, atlas-adapter and orthogonal-surprise roles; frozen question/proposal/probe/feedback and independent receiver-local review. Evaluate typed trajectories with equal checker budgets and honest ESS. New discoveries join the complete current scope and unopened414 successor.'
]
c['accepted_discussion_clarification']=dict(new_binding_count=0,
    completed_inputs=[capture['roles']['selected_records'],pin('theory412-synthesis-v1.md'),
        capture['roles']['qualifications'],pin('campaign-code/theory412/root/current-producer-precedence-v1.json'),
        pin('campaign-code/theory412/root/CM-textual-qualification-v1.json')],
    statement='All89 tests,2299 pending compound bindings,131 completed inputs,562 facets,63 parents,5353 contexts,601 variants,690 discovery groups/3559 consumers and135 source identities/599 consumers remain mandatory. Completed geometric kernels, mixed labels, all-order local conics,36-divisor functions, degree1323, all-six package exclusion,175-chain inverse and exact adder cost are inputs, not missing predicates. All45 current qualifications and historical owner/watched-peer joins persist. No local result closes a broader parent without its exact full completion test.')
c['hostile_controls']=[
    'The two-primary kernel must be named in the declared elliptic coordinates; Smith invariants and plausible half-periods alone do not establish its geometric marking. Check every claimed kernel point and at least one nonkernel.',
    'Nine,81 and36 refer to different geometric maps or lattice images. Preserve norm/pullback variance, polarizations, original P versus Eplus, and the stated coefficient place.',
    'All-order original-a local continuation is proved input. Finite NS monodromy is not trivial monodromy or an explicit global algebraic cover. Finite jets cannot replace the current completed theorem or prove every special-fiber statement.',
    'A factor cutting both sheets introduces both divisor components. No extension beyond36 divisors or all312 product relations without actual component multiplicities and class identities.',
    'Local same-W Ext and Atiyah data do not determine global Ext by support dimension. All transition and obstruction data must belong to the same nonzero object.',
    'All six specified AS3 packages are impossible under the proved polarized deck condition; the actual curve still exists and arbitrary crystals were not exhausted. Smooth CM Frobenius-permuted lines do not assert ordinarity.',
    'The unipotent local-system formula with gcd g>0 is different at the zero vector. Geometric A1 counts are not closed-field centers; balanced CM15 vanishing is not a theorem about every other carrier.',
    'A chain inverse is not a point-set wedge inverse, raw chain energy is not the minimized homology metric, finite signed strands are not global acyclicity, and quotient-row cocycles need their total-complex corrections.',
    'Unbounded source-table correctness,4096-bit public bounds, literal recorder cost, external host scheduling and physical common-clock realization are separate claims. Cubic ansatz exclusion does not exclude all physical dynamics.',
    'Non-atomic cut smoothing does not transfer to atomic vertex masses without a map. Generator cb tail8*2^-N and semigroup tail8*t*2^-N differ. Relative-entropy contraction alone does not prove every infinite production identity or a uniform Gross constant.',
    'Bounded numerical services may refuse admissible parameters for work or positivity. A local k2 Jacobian does not inherit a k1 radius. Watatani index5 for the stated expectation is not a Jones subfactor index.',
    'Preserve every inherited literal/source/discovery consumer and current watched donor; joins and administrative propagation receive zero independent mathematical or paper-execution credit. No learned/native promotion from rank or proximity.'
]
c['nonclaims']=[
    'No general Hodge theorem, arbitrary exact reconstruction from approximate periods, global family comparison or same-object semiregularity without the actual hypotheses and maps.',
    'No implicit extension from the proved fixed subcatalog, finite source receiver, bounded arithmetic ansatz, smooth crystal, local stalk or changed operator to its larger original client.',
    'No automatic promotion, new native action or formal authority from a written contract, standalone checker, model confidence or administrative receipt. No learning gain without equal-budget held-out evidence.',
    'The authorized batch ends with413. Preserve414 as a complete unopened scope; do not execute an unrequested fifth campaign.'
]
c['planned_effort']=dict(unit='estimated substantive research/implementation work unit; concurrent agents counted separately',
    total_substantive_units=440,protected_implementation_units=154,protected_fraction='7/20',minimum_fraction='1/4',
    roles={'analytic':dict(substantive=100,protected=42),'geometry':dict(substantive=100,protected=42),
        'integral-history':dict(substantive=100,protected=42),'root-comparisons':dict(substantive=70,protected=28),
        'runtime':dict(substantive=30,protected=0),'independent-research-review':dict(substantive=40,protected=0)},
    reconcile_at_closure=True,new_blocker_does_not_consume_remaining_budget=True,
    excluded=['administration','reading-only','unchanged replay','duplicate consumer propagation'])
c['paper_mechanism_receiver_portfolio'].update(
    complete_discovery_obligations=pin('campaign-code/theory412/review-continuity/complete-discovery-handoff-v1.json'),
    complete_source_obligations=pin('campaign-code/theory412/review-continuity/source-followups-v1.json'),
    planned_implementation_targets=[
        'Dual isogeny/Abel-Jacobi mechanisms for explicit mixed torsion and marked quotient maps.',
        'Finite polarized monodromy and exact divisor elimination on the original family and expanded function catalog.',
        'Same-W descent/Ext and original octic Rees/normal-cone global constructions.',
        'Work2 active-set and variational metric, point-set/chain comparison, Q8 and signed integral mechanisms.',
        'Literal source arithmetic composition, retained cable memory and initialized physical/domain comparisons.',
        'Certified small-u/observer methods, all-scale quantum entropy and actual smooth/crystalline/filtered adapters.'
    ])
c['opening_reason']='Open authorized final campaign413 from actually closed/pushed412 with complete current consumers and45 qualifications. Advance concrete remaining operands from the preceding discoveries, retaining all broader facets. Opening registration earns no mathematical or source-execution credit.'
c['opening_changes']['inputs']=[
    'theory412-geometric-nine-point-dual-kernel-order81-graph-mixed-index36-Eplus2',
    'all-order-original-a-conics-finite-NS18-monodromy-36divisor22function-constructor',
    'same-W-local-extensions-CM11-degree1323-AS3-six-package-exclusion',
    'Work2-new-wall-minimized-homology-metric-175chain-inverse-source-adder-cost',
    'all690-discoveries135-sources-complete-context-and-current-qualification-routing'
]
c['success_criteria']=[
    'Substantive receiver-local pass of all89 tests and every exact literal/source/discovery/watched consumer, using changed constructions or precise prospective missing-producer probes rather than unchanged replay.',
    'Root-adjudicated results with proportionate exact/source/independent/hostile checks, full derivations and complete residual handoff; no promotion quota.',
    'At least25% actual substantive paper-to-execution effort, all four benchmark clients, surprise/historical reopening and constrained trajectory evaluation.',
    'Actual documented current search/manual/service tests and official commitment closure/coverage PASS. Every unfinished commitment and new accepted relation enters the complete unopened414 scope.',
    'Coherent commits and regular pushes, every artifact below100MB and clean HEAD/upstream/live-remote equality. Complete the enclosing goal only after413 closure and a separate aggregate review of all four actual campaigns.'
]
assert sum(x['substantive'] for x in c['planned_effort']['roles'].values())==440
assert sum(x['protected'] for x in c['planned_effort']['roles'].values())==154
assert sorted(n for ns in c['role_test_ordinals'].values()for n in ns)==list(range(1,90))
assert c['authorized_campaigns']==[410,411,412,413] and c['automatic_promotions']==0
out=R/D/'root/prospective-research-contract-v1.json'
b=(json.dumps(c,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
assert not out.exists()or out.read_bytes()==b
out.write_bytes(b)
print(json.dumps(pin(str(out.relative_to(R)))))
