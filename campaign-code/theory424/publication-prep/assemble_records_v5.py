"""Root-only publication after mathematical admission; never run on advisory drafts.

Input: root's exact-pinned record_assembly role (any exact root-selected positive integer version). Root supplies work groups,
mathematical family assignments and source/halo conclusions; this script only
preserves and publishes those decisions. See README.md beside this file.
"""
from pathlib import Path
from hashlib import sha256
import gzip,json
R=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
D='campaign-code/theory424/'
from campaign_context_v2 import load_baseline, load_capture
capture=load_capture()
from publication_io_v1 import read, pin, freeze, data, compact, canon, raw_bytes, exists, require_runner, stage_ledger
require_runner()
from input_versions_v1 import input_path
from root_contract_v1 import contract_input_path
from preflight_v3 import validate as publication_preflight, check_refs
from publication_io_v1 import require
publication_preflight('assemble')
a=read(input_path('reviewed_mathematics'));assert a['root_adjudicated']
s=read(input_path('record_assembly'));assert s['root_adjudicated'] and s['automatic_promotions']==0
records=read('atlas-deltas/theory424/reviewed-records-v1.json')['records'];byid={r['id']:r for r in records}
contract=read(D+'root/publication-contract-v1.json')
assert contract['root_adjudicated'] is True and contract['automatic_promotions']==0
assert len(records)==len(byid)==contract['record_count']
assert len(s['work_groups'])==contract['work_count']
reviews=a['reviews'];families=s['families'];assert set(families)==set(byid)
assigned=[rid for g in s['work_groups'] for rid in g['record_ids']]
assert sorted(assigned)==sorted(byid),'Each record must occur in exactly one work group'
assert len({g['number'] for g in s['work_groups']})==len(s['work_groups'])
assert all(type(g['number']) is int and g['number']>=contract.get('first_work_number',capture['first_work_number']) and g['record_ids'] for g in s['work_groups'])
assert sorted(g['number'] for g in s['work_groups'])==list(range(contract.get('first_work_number',capture['first_work_number']),contract.get('first_work_number',capture['first_work_number'])+contract['work_count'])),'New work numbers must be consecutive from the root-contract first_work_number captured from the clean predecessor'
source=s['source_context'];halo=dict(s['halo'])
# Explicit single-packet root role projected to the historical list field.
assert 'conditioned' not in halo and type(halo['conditioned_evidence']) is dict
halo['conditioned']=[halo['conditioned_evidence']]
effort_path=source['paper_execution_effort_receipt']
effort=read(effort_path)
assert effort['status']=='PASS' and effort['automatic_promotions']==0
from fractions import Fraction
assert Fraction(effort['protected_fraction'])==Fraction(str(effort['protected_implementation_units']))/Fraction(str(effort['total_substantive_units']))>=Fraction(1,4)
source=dict(source,paper_execution_effort_evidence=pin(effort_path))
assert source['literal_source_actions']==load_baseline()['counts']['source_actions']
assert set(halo['clients'])=={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'}
assert halo['hard_gates']==capture['hard_gates']
assert halo['hard_gates_closed']==0,'A new standing gate needs a separate explicit admission workflow'
# Root supplied claims and exact references are required, never generated from titles.
for ref in [*reviews,*a['lane_advisories'],*source['phase_evidence'],*halo['conditioned']]:
 assert pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')},ref
from publication_evidence_v2 import ADOPTION,load_adoption,trajectory_publication_view
evidence_adoption=load_adoption(read,pin)
require(contract['publication_evidence_adoption']==pin(ADOPTION),'Publication contract must select the exact root evidence adoption')
qualification_ref=evidence_adoption['roles']['evaluation']
trajectory,qualified_runtime,trajectory_checks=trajectory_publication_view(read,pin,evidence_adoption)
required_trajectory_keys={'training_effective_sample_size','canonical_mathematical_families','temporal_holdout','whole_lineage_holdout','policy_results','leakage_audit','useful_partial_constructions','bounded_no_path','comparison_limit'}
assert required_trajectory_keys<=trajectory.keys(),('Missing trajectory inputs',required_trajectory_keys-trajectory.keys())
assert trajectory['training_effective_sample_size']==0,'This assembly is evaluation-only'
assert isinstance(a['lane_advisories'],list) and all(isinstance(g['title'],str) and g['title'] for g in s['work_groups'])
from source_context_manifest_v1 import merge_source_context
from current_frontier_fields_v1 import current_frontier_fields
current_frontier=current_frontier_fields(capture,pin(input_path('successor_portfolio')),pin(input_path('selected_records')),read,pin)
assert all(source[k]==current_frontier[k] for k in source.keys()&current_frontier.keys()),'Root source fields differ from exact current frontier'
source=dict(source,**current_frontier)
freeze('theory424-source-context-manifest-v1.json',merge_source_context(source,dict(schema='Theory424SourceContext-v1',
 phase_separated_lane_advisories=a['lane_advisories'],fresh_reviews=reviews,
 mathematical_adjudication=contract['mathematical_adjudication'],mirrors_read_only=True,
 publication_authority='Source evidence, scoped proofs, checked instances and native composition remain distinct.',automatic_promotions=0)))
freeze('halo-deltas/theory424/manifest.json',dict(schema='Theory424RootBenchmarkHalo-v1',**halo,
 adjudicated_by='root',blind=read(D+'root/blind-publication-adjudication-v1.json')['packet'],blind_adjudication=pin(D+'root/blind-publication-adjudication-v1.json'),reviews=reviews,automatic_promotions=0))
works=[]
for g in s['work_groups']:
 n=g['number'];title=g['title'];rs=[byid[i] for i in g['record_ids']]
 ep=freeze(f'evidence/Theory424-work-{n}-v1.json',dict(schema='Theory424WorkEvidence-v1',work=n,title=title,
  records=[r['id'] for r in rs],statements=[r['statement'] for r in rs],remaining_operands=[r['remaining_operand'] for r in rs],
  admission=pin(contract_input_path('scoped_math_admission')),reviews=reviews,evidence=[p for r in rs for p in r['evidence']],
  all_broad_original_parents_pending=True,automatic_promotions=0))
 text=f'# Work {n}: {title}\n\nTheory424 root-adjudicated mathematical phase.\n\n'
 text+='\n\n'.join(r['statement'] for r in rs if r['record_kind']=='scoped-result')
 text+=f'\n\nThe [evidence record]({ep["path"]}) preserves full proofs, checks, qualifications, source imports and remaining operands. These local results leave broader original questions pending.\n'
 works.append(freeze(f'work-{n}.md',text.encode(),raw=True))
freeze('theory424-work-evidence-manifest-v1.json',dict(schema='AppendOnlyWorkEvidenceManifest-v1',parent=pin('theory423-work-evidence-manifest-v1.json'),works=works,publication=pin('theory424-scoped-math-publication-v1.json'),automatic_promotions=0))
rows=[dict(record_id=r['id'],mathematical_family=families[r['id']],authority=r['authority_class'],
 input=pin('atlas-deltas/theory424/reviewed-records-v1.json'),evidence=r['evidence'],evaluation_only=True,
 independent_training_episode=False,native_transition_inferred=False) for r in records]
payload=dict(schema='CanonicalTrajectoryReferences-v1',parent=read(capture['predecessor_pointer']['path'])['current_trajectory'],rows=rows,automatic_promotions=0)
ref=freeze(D+'trajectory/canonical-references-v1.json.gz',gzip.compress(json.dumps(payload,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode(),mtime=0),raw=True)
model=freeze(D+'trajectory/publication-model-card-v1.json',dict(schema='AtlasTrajectorySynthesisEvaluation-v1',
 current_evaluation=evidence_adoption['roles']['evaluation'],publication_qualification=qualification_ref,qualified_runtime_scope=qualified_runtime,reference_only_rows=len(rows),
 reference_mathematical_families=len(set(families.values())),admissible_training_ESS=trajectory['training_effective_sample_size'],
 evaluated_mathematical_families=trajectory['executed_mathematical_families'],canonical_mathematical_families=trajectory['canonical_mathematical_families'],evaluation_model_card=evidence_adoption['roles']['model_card'],publication_evidence_adoption=pin(ADOPTION),readiness_gate=False,training=False,learned_inference=False,RL=False,return_conditioning=False,
 temporal_holdouts=trajectory['temporal_holdout'],whole_lineage_holdouts=trajectory['whole_lineage_holdout'],
 equal_checker_budget=trajectory['policy_results'],leakage_audit=trajectory['leakage_audit'],
 useful_partials=trajectory['useful_partial_constructions'],bounded_no_path=trajectory['bounded_no_path'],
 comparison_limit=trajectory['comparison_limit'],ranking_gain_claimed=False,automatic_promotions=0))
freeze(D+'trajectory/publication-manifest-v1.json',dict(schema='Theory424TrajectoryEvaluationManifest-v1',parent=read(capture['predecessor_pointer']['path'])['current_trajectory'],
 dataset=ref,model_card=model,actual_evaluation=evidence_adoption['roles']['evaluation'],publication_qualification=qualification_ref,qualified_runtime_scope=qualified_runtime,
 ESS=trajectory['training_effective_sample_size'],readiness_gate=False,automatic_promotions=0,status='REFERENCE-AND-ACTUAL-TYPED-ENVIRONMENT-EVALUATION; NO-TRAINING'))
print(json.dumps(dict(status='ASSEMBLED',works=len(works),references=len(rows),families=len(set(families.values())),training_ESS=0)))
