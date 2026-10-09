"""Publish an honest validated, uncommitted recovery state after all actual lanes."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import argparse
import json
import subprocess

R=Path(__file__).resolve().parents[2]
L='campaign-code/theory361/lane-prep/runs/active-complete-v2/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 q=R/p;b=q.read_bytes();return dict(path=p,sha256=sha256(b).hexdigest(),bytes=len(b))
def write(p,x):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists(),p
 q.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')

parser=argparse.ArgumentParser()
parser.add_argument('--runtime-review',required=True)
parser.add_argument('--manual-receipt',required=True)
parser.add_argument('--closure-review',required=True)
parser.add_argument('--git-receipt',required=True)
args=parser.parse_args()
assert read(L+'completion.json')['status']=='PASS'
assert read(L+'completion.json')['lane']=='all'
assert read('campaign-code/theory361/lane-prep/runs/continuity-v1/completion.json')['status']=='PASS'
runtime=read(args.runtime_review);assert runtime['all_passed'] is True
assert runtime['checks'] and all(v is True for v in runtime['checks'].values())
manual=read(args.manual_receipt);assert manual['status']=='PASS'
closure=read(args.closure_review);assert closure['status']=='PASS'
git=read(args.git_receipt);assert git['exit_code']==128 and git['git_metadata_read_only']
assert (R/'search-current.json').read_bytes()==(R/'theory361-search-current-v3.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory361-search-manual-v3.md').read_bytes()
main=read('theory361-publication.json');compact=read('theory361-compact-publication.json')
counts={key:main['new_counts'][key]+compact['new_counts'][key]for key in main['new_counts']}
assert counts==dict(nodes=110,edges=362,higher_cells=0,proof_routes=100,residual_signatures=100)
global_counts=compact['global_counts']
assert global_counts==dict(nodes=29453,edges=32706,higher_cells=5897,proof_routes=170422,residual_signatures=6365)
successor=read('planning/after-theory361/scope-v1.json')
assert len(successor['questions'])==63 and successor['new_discoveries']['candidate_primary_attachments']==7
assert successor['new_discoveries']['candidate_guard_only_attachments']==2
assert read('theory361-projector-candidate-followup.json')['query_executed']
assert read('theory361-policy-lane.json')['independent_training_effective_sample_size']==0
paths=subprocess.check_output(['git','ls-files','--others','--exclude-standard','-z'],cwd=R).split(b'\0')
sizes=sorted([(p.decode(),(R/p.decode()).stat().st_size)for p in paths if p and (R/p.decode()).is_file()],key=lambda x:x[1],reverse=True)
assert not [x for x in sizes if x[1]>=100_000_000]
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
assert head=='168edd72170b1c96ea4aa3baf31794751c181648'
validation=dict(schema='Theory361RootFinalValidatedRecovery-v1',status='PASS',
 mathematical_and_search_scope_executed=True,campaign_closed=False,campaign_phase_synthesis_commits_complete=False,
 goal_complete=False,requested_campaigns=4,fully_closed_campaigns=0,
 observed_head=head,opening_commit_already_present=True,git_blocker=pin(args.git_receipt),
 all_full_questions=63,full_parent_closures=0,new_root_source_mathematical_facets=33,parent_incidences=146,
 candidate_extensions=6,candidate_primary_attachments=62,candidate_guard_only_attachments=2,
 prym_pending_questions=5,prym_parent_attachments=55,
 prym_packet_external_source_indexed=False,
 candidate_mathematical_promotions=0,combined_admitted_new_counts=counts,
 main_phase_counts=main['new_counts'],compact_phase_counts=compact['new_counts'],
 admitted_global_counts=global_counts,grammar_added=45,coordinate_added=12,works_added=38,
 current_native_ports_added=8,current_supplied_profiles=11,current_registry_rows=80,
 current_native_rules=420,current_native_interfaces=432,source_ids=86,physical_primary_paths=67,
 selected_source_passages=154,fresh_selected_spans=59,source_parent_associations=472,
 portable_contracts=22,generic_proposal_contracts=56,automatic_promotions=0,
 source_versions='Exact V3 physical/span provenance and additive historical corrections; read-only mirrors, no corpus downloads or rewrites.',
 selective_lean=dict(receipt=pin('campaign-code/theory361/root-review-ready-v1.json'),kernels=4,
  unchanged_compiler_receipt_reused=True,deeper_analytic_geometric_claim_formally_verified=False),
 recurrent_lanes=dict(blind_four_clients='ran before expected conclusions/corpus',corpus='fresh source/adapter/surprise readers ran',
  mathematical_skeptics='fresh independent receiver/source/exact checks ran',conditioned_halo='all four ran;15 hard gates/four global targets unchanged;zero typed deep triggers',
  trajectory='actual canonical companion export, exact hostiles and189 equal-budget deterministic episodes ran;6 conservative families,independent ESS0',
  learned_training='intentional no-op: no independent training labels, readiness closed',
  temporal_whole_lineage_scoring='unscored with no fitted model or independent labels; no gain claim',
  selective_lean='four stable kernels compiled; no repeated unchanged formal run',
  clean_commit_and_next_opening='deferred only because .git metadata is read-only'),
 actual_receipts=[pin(p)for p in [L+'completion.json',L+'original-questions-receipt.json',L+'postchange-facet-probes.json',
  L+'profiles-receipt.json',L+'current-metadata-receipt.json','theory361-policy-lane.json','halo-deltas/theory361/manifest.json',
  'campaign-code/theory361/lane-prep/runs/continuity-v1/completion.json',args.runtime_review,args.manual_receipt,args.closure_review,
  'theory361-projector-candidate-followup.json','theory361-search-current-v3.json','theory361-search-manual-v3.md',
  'theory361-prym-conic-successor-candidates.json','campaign-code/theory361/prym-current-queries/receipt.json',
  'theory361-runtime-dependencies.json','theory361-source-context-manifest-v3.json',
  'theory361-commitment-adjudication-v3.json','planning/after-theory361/scope-v1.json']],
 github_size_check=dict(limit_bytes_exclusive=100_000_000,untracked_files=len(sizes),files_at_or_above_limit=0,largest=sizes[:5]),
 authority='Root receiver-local admissions remain scoped to their written proofs/imports and exact computational/formal boundaries. Candidate view is visibility, not execution authority; no benchmark transfer or whole-parent closure.',
 successor_requirement='Commit validated mathematical phase, search integration and synthesis coherently; pin clean resulting361 baseline before fresh blind362. All63 full questions/33 facets and complete newcandidate remain compulsory.')
write('theory361-final-validation.json',validation)

synthesis='''# Theory361: actual geometric maps and cross-line receivers

The searchable admitted atlas now includes an actual resolved generically degree-nine map from a blowup of E³ to the compact Fermat cubic, and 30 resolved elliptic cones with algebraic correspondences H¹(E)(−1) → H³(X). Ordered curve blowups resolve the seams; the chosen CM marking remains over K, while an alternative map is defined over Q. The cone pairing has coefficient −2 and proves three-saturation only inside each individual rational span. Neither those individual tests nor degree nine determines the full compact Smith image. Integral markings, relative positions, the known index243 compact producer defect and affine boundary/MHS repairs are explicit missing operands.

The full Y³ graph family was reconstructed: 120000 closed placements give 43831 distinct columns but retain the index729 producer lattice, with Smith1^79,3^4,9. This is a full-family result, not an unrestricted no-path claim. Ordinary integral complements form a retained2540-parameter fibre; deck-equivariant rational projectors require denominator27. The distinct3^73 equivariant pure-weight defect survives. Primitive cycles and actual comparison maps must consume these inputs rather than replay the family as unexplored debt.

Work2 gains sharp uniform two-star formulas across positive and opposite-sign regions, and a changed common-sink mixed cone with T/8 bound. Sink mismatch and unrestricted global facets remain open. The actual Heisenberg receiver supplies an all-degree Ore/PBW integral comparison, primitive second commutator and a genuine infinite based cover; its contractible-universal-cover nilmanifold is a separate completion. An even-degree exterior calculation retains integral2-torsion and differs from its mod2 kernel. These are guarded group/higher inputs, not building or prismatic adapters.

On the actual torus/deck carrier, the crossed von Neumann algebra is an81-by81 measurable matrix algebra over a diffuse base. Its Borel matrix units fail the geometric heat-domain guard. The joint clock retains nonscalar fixed points, and the primitive complete-entropy premise fails. The original Gamma clock instead gains a certified probability cell from64 moments and outward quadrature, approximately[0.129993,0.958285], without replacing its law by atoms or removing its infinite first moment. Algebraic EML germs are stable under explicitly certified noncritical inverse charts; arbitrary charts and transcendental generators remain open. An exact Schwartz witness refutes the printed pointwise Gamma-Stein claim under its displayed premises, separately from expectation identities.

Fresh literature investigations and exact hostile source controls cover every full parent and preserve all coefficient, variance, field, sign, realization and categorical guards. A new rational Chow-projector/scoped X^r×E^s Hodge packet is preserved in an explicitly selectable candidate view. Its written argument and independent review are advisory: no theorem, constructor, integral inverse or standing Hodge adapter was promoted. All CP1–CP9, all five next actions, all three prospective queries and seven primary plus two unchanged guard-only parent receipts enter the complete successor.

Operand-focused search also reopened the historical Prym record. A fresh actual Fermat conic projection has a discriminant of two lines plus a smooth cubic, seven nodes, and normalized covers of genera1,1,4. The two line covers are explicitly Q-isomorphic to the original E and reuse existing cone families. The genus4 anti-part has rank6. A newly consulted Nagel–Saito conic-bundle source supports a conditional powers-of-two incidence route to compact free-Betti Z_(3) generation; actual normalization/operator/source audits and GL10/affine comparisons remain pending. All five guarded questions, everyP1–P9 test and55attachments across11parents are conserved. The new packet and external0806.1507v2 source are not themselves in the frozen current atlas/corpus; their typed source/index integration is explicit successor debt. No3-local generation or broader Hodge claim is promoted.

The append-only admitted publication adds110nodes,362relations,100proof routes,100residuals,45grammar declarations,12coordinates and38work records. Main-phase and compact-phase counts are separate; inherited top-level main-phase metadata does not report their combined sum. The optional question view adds1candidate node,7guarded edges and1open residual, with zero proof routes/native additions. Current admitted global counts are29453nodes,32706relations,5897higher cells,170422routes and6365residuals. V3 source context retains86identities on67physical primary paths and154selected passages; corpus mirrors remain read-only.

Current configuration and manual V3 route the actual Theory361 backend. All11 supplied profiles construct with exactly one checker, all seven unchanged documented recipes execute, and all63 literal original questions plus33new facets/146attachments receive actual postchange current-backend passes. V3 only clarifies observed request/authority bounds; backend/data/recipe commands remain identical to validatedV2, with incrementalcurrent loading/query checks. Original request failures are retained, explicit bounded structured-facet requests were actually executed, and successful phases are assembled without replay. Source initialization uses an explicit owned cache and exact eager source/backend pin guards. Additional advisory corpus guards and original-slot no-physical-rehash reports are distinguished from native pins. Runtime inputs and historical documentary records have distinct strict pin boundaries; historical draft hash corrections are additive and do not become current theorem premises. Search and agreement never promote mathematics.

Fresh blind and conditioned sentinels ran for all four clients. All15standing gates and four global targets retain their original guards/residuals; no typed trigger justified a deep attack. Fresh source/adapter/surprise, mathematical and software skeptics ran. The trajectory lane exports actual canonical constructions and compares deterministic ranking at equal budgets over189companion episodes; six conservative mathematical families have independent training ESS0. Training and temporal/whole-lineage scoring are explicit no-ops under a closed readiness gate. Four selective Lean kernels compiled, with no deeper analytic or geometric formal claim. automatic_promotions=0.

[Final validation](theory361-final-validation.json) and [complete successor](planning/after-theory361/scope-v1.json) preserve every63original question, literal completion test, registered and predecessor action, old/new facet, source provenance, dependency, guard and watch. Coverage/conservation checks pass; all parents remain partial. Local constructions shrink local debt and become inputs to new marked, affine, analytic, global-filling, full-history and categorical maps. The rational-projector candidate and allfive Prym/conic questions remain persistent: six candidate extensions with62primary plus two guard-only attachments, separate from the33admitted/source facets.

This is a validated recovery state, not a committed campaign closure. Git cannot create .git/index.lock because repository metadata is read-only. The opening361commit exists, but mathematical/search/synthesis commits are still required. Theory362–364 have not opened. The four-campaign goal remains active and incomplete. Once Git access is restored, commit coherent validated phases, pin a clean361baseline, then run fresh362blind/source/math lanes from the entire successor; later campaigns must extend their immediate predecessors adaptively.
'''
sp=R/'theory361-synthesis.md';assert not sp.exists();sp.write_text(synthesis)
roadmap=R/'global-relation-complex-roadmap.md';old=roadmap.read_bytes()
assert b'## Theory361:' not in old
addition='''
## Theory361: resolved compact geometry and actual cross-line domains

The admitted frontier has an actual resolved degree9 CM elliptic-cube map and30elliptic-cone correspondences, a full graph-family index729 obstruction with retained ordinary/equivariant choices, changed sharp Work2 parameter cones, an all-degree integral Heisenberg receiver, an actual diffuse crossed algebra with a geometric-domain obstruction, a certified original-clock cell and an operation-stable guarded algebraic EML class. Primitive compact/affine markings, full mixed fillings, faithful analytic domains, complete histories and all standing-target/categorical maps remain explicit obligations.

The current typed search/manual V3 has8newports/11actualsuppliedprofiles/80literalbindings. The append-only admitted delta is110nodes,362relations,100routes/residuals,45grammar,12coordinates and38works. All63original questions and33newfacets/146attachments have actual substantive/postchange passes. The rational-projector/X-E-product Hodge candidate preserves CP1–CP9, five actions and all three queries across7primary/2guard-only parents. A fresh historical Prym/conic reopening preserves five questions/P1–P9 across11parents, including a conditional powers-of-two/free-Betti3-local route; its external source/packet are queued rather than falsely reported as indexed. All four benchmark clients remain guarded and unchanged; the fresh corpus/halo/skeptic/trajectory/selectiveLean lanes ran with no learned training, no automatic promotion and no deep formal claim.

See [the synthesis](theory361-synthesis.md), [actual final validation](theory361-final-validation.json), and [complete successor](planning/after-theory361/scope-v1.json). This is a validated uncommitted recovery state: read-only.git prevents required phase/synthesis commits and the clean362baseline. Theory362–364 are not opened; the four-campaign goal is incomplete. Future scope consumes all preserved questions/facets and integrates local results as inputs rather than forgetting or replaying them as debt.
'''
roadmap.write_bytes(old+addition.encode())
write('theory361-roadmap-append-receipt.json',dict(schema='Theory361RoadmapAppend-v1',
 historical_prefix_bytes=len(old),historical_prefix_sha256=sha256(old).hexdigest(),
 current=pin('global-relation-complex-roadmap.md'),synthesis=pin('theory361-synthesis.md'),automatic_promotions=0))
chain=deepcopy(read('planning/four-campaigns-theory361-364/manifest-v1.json'))
chain['schema']='FourConsecutiveDiscoveryCampaigns-v2'
chain['previous']=pin('planning/four-campaigns-theory361-364/manifest-v1.json')
chain['campaigns'][0].update(status='mathematical/search/coverage work validated; phase/synthesis commits blocked',
 observed_opening_commit=head,validation=pin('theory361-final-validation.json'),synthesis=pin('theory361-synthesis.md'),
 complete_successor=pin('planning/after-theory361/scope-v1.json'),fully_closed=False)
for row in chain['campaigns'][1:]:row.update(status='not opened; requires preceding clean committed baseline',fully_closed=False)
chain.update(goal_status='active and incomplete',fully_closed_campaigns=0,requested_campaigns=4,
 execution_blocker=pin(args.git_receipt),continuation='Restore actual .git write access, commit validated361phases, pin cleanbaseline and start fresh362blind pass; no alternate.git workaround.')
write('planning/four-campaigns-theory361-364/manifest-v2.json',chain)
print('PASS validated361recovery/synthesis/fullsuccessor;0fullyclosedof4;Gitblocked;goalactive')
