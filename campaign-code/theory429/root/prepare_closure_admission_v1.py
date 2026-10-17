"""Root-authored final closure decision; requires actual public execution."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;P=D.parent/'publication-engineering'
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def main():
 a=json.load(open(P/'closure-admission-template-v1.json'));c=json.load(open(D/'prospective-contract-v1.json'))
 h={k:c[k] for k in ['paper_to_execution_allocation','campaign_success_criteria','campaign_hostile_controls','campaign_nonclaims']}
 h['goal_continuation']=dict(campaign=430,campaign_index=3,completed_campaigns=[428,429],goal_campaigns=list(range(428,434)),goal_complete=False,remaining_after_campaign=[431,432,433,'Independent aggregate428–433 review','Complete unopened434 successor','Final clean HEAD=upstream=live remote'])
 h['campaign_success_criteria']=[
  'Give every inherited receiver, source, discovery and discussion consumer a substantive current-producer/guard pass, preserving original predicates and completed local operands.',
  'Develop the full36 octic inverse/cup lattice, four remaining CM equations, actual original Q8-to-C15 elliptic maps, cellular/MHS comparison and global same-object deformation alongside the complete frontier.',
  'Run fresh blind and conditioned four-client halo, exact-source/adapter/surprise readers and verifier-constrained trajectories.',
  'Reserve at least25percent actual substantive effort for paper-to-execution; maintain separate written, callable and native authority.',
  'Publish reviewed searchable mathematics, exact public checks, complete unopened431 handoff, coherent commits and regular pushes.']
 h['campaign_hostile_controls'] += ['Completed local discoveries silently reset to pending or replayed without changed input.','Rational H3 mixed-Hodge section confused with integral Q8-module splitting.','CM-minus3 elliptic-factor route promoted to primitive C15 fourfold transfer.','Thirty-six equation-bearing octic word producers confused with a full marked inverse or integral saturation.','Wrong theta determinant36 matrix reused in place of corrected determinant72 marking.']
 a.update(root_adjudicated=True,adjudicated_by='root',implementation=pin(P/'close_segmented_v1.py'),actual_effort_reconciled=True,continuity_assembly=pin(P/'assembled-v1/assembly-report.json'),selected_records=pin(P/'root-inputs-v3/selected-records-input.json'),publication=pin('theory429-scoped-math-publication-v1.json'),public_execution_review=pin(D/'public-execution-complete-v1.json'),effort=pin(D/'effort-final-v1.json'),new_configuration=pin('theory429-search-current-v2.json'),new_manual=pin('theory429-search-manual-v2.md'),root_publication_admission=pin(D/'publication-admission-v2.json'),root_continuity_admission=pin(D/'continuity-admission-v1.json'),current_completed_scoped_operands=pin(P/'root-inputs-v3/completed-scoped-operands.json'),change_reason='Reviewed429 octic inverse equations, original quaternion polarizations and order-three MHS obstruction, C49 smaller envelope and complete cross-line/source results change watched producers. Two exact local discoveries complete; all63 original broad parents and2272 literal predicates remain pending.',prospective_search=[pin(D/'prospective-contract-v1.json'),pin(D/'prospective-questions-v1.json'),pin(D/'search/prospective-invocations-v1.json')],source_mechanisms=[pin('theory429-source-context-manifest-v1.json'),pin(P/'source-inputs-v1/source-application-updates.json')],successor_headers=h,successor_primary_frontier=(D/'successor-input-v1.md').read_text())
 a['successor_addenda'].append(pin(D/'discovery-lifecycle-successor-addendum-v1.json'))
 p=D/'closure-admission-v1.json';assert not p.exists();p.write_text(json.dumps(a,indent=2)+'\n');print(json.dumps(pin(p),indent=2))
if __name__=='__main__':main()
