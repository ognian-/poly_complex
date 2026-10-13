"""Prepare additive selected-guard refresh; preserve all frozen v1 evidence."""
from common_v1 import *

names={
 'reviewed-donor-guard-decisions-v1.json':'reviewed-donor-guard-decisions-v2.json',
 'parent-substantive-passes-v2.json':'parent-substantive-passes-v3.json',
 'post-discovery-question-feedback-v1.json':'post-discovery-question-feedback-v2.json',
 'producer-probe-results-v1.json.gz':'producer-probe-results-v2.json.gz',
 'exact-shared-guard-groups-v1.json.gz':'exact-shared-guard-groups-v2.json.gz',
 'complete-binding-supplement-v1.json.gz':'complete-binding-supplement-v2.json.gz',
 'residual-decisions-advisory-v1.json':'residual-decisions-advisory-v2.json',
 'source-action-addenda-v1.json':'source-action-addenda-v2.json',
 'source-followups-v1.json':'source-followups-v2.json',
 'successor-test-portfolio-v1.json':'successor-test-portfolio-v2.json',
 'residual-handoff-advisory-v1.json':'residual-handoff-advisory-v2.json',
 'local-debt-lifecycle-advisory-v1.json':'local-debt-lifecycle-advisory-v2.json',
 'successor-preservation-v1.json':'successor-preservation-v2.json',
 'validation-v1.json':'validation-v2.json',
 'summary-v1.json':'summary-v2.json',
 'manifest-v1.json':'manifest-v2.json',
 'advisory-packet-v1.json':'advisory-packet-v2.json',
 'seal-v1.json':'seal-v2.json',
 'assemble_final_v1.py':'assemble_final_v2.py',
 'validate_final_v1.py':'validate_final_v2.py',
 'seal_final_v1.py':'seal_final_v2.py',
}
# Only generated-file names change. Frozen mathematical inputs and primary
# receiver packets keep their original exact pins. No experiment is replayed.
for old,new in list(names.items())[-3:]:
 text=(OUT/old).read_text()
 for a,b in names.items():text=text.replace(a,b)
 text='"""Additive qualification refresh; original frozen v1 files are preserved."""\n'+text
 target=OUT/new
 assert not target.exists()or target.read_text()==text
 target.write_text(text)
save('qualified-revision-plan-v2.json',dict(
 schema='Theory395ContinuityQualifiedRevisionPlan-v2',
 prior_advisory=pin(OUT/'advisory-packet-v1.json'),
 prior_seal=pin(OUT/'seal-v1.json'),
 reason='Root admission audit found a stale inherited right-orientation guard in selected5 while the current mathematical receiver uses the corrected left orientation. Await the completed root audit and refreshed selected input before assembly.',
 authoritative=False,old_files_preserved=True,mathematical_experiments_replayed=0,
 generated_filename_mapping=names,
 unchanged_mathematical_evidence='Question freeze, all literal predicates, manually written63 parent arguments, primary binding passes, AF/Rees/secondary-period proofs and exact computational receipts remain pinned as before.',
 automatic_promotions=0))
print('Prepared additive v2 assembly, validator and seal; awaiting final root selected input.')
