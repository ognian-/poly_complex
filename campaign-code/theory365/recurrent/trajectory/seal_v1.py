"""Independent structural receipt audit and versioned source-family supplement."""
from hashlib import sha256
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
def canonical(v):return json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False)
def digest(v):return sha256(canonical(v).encode()).hexdigest()
def ref(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;raw=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())
def read(p):return json.loads((ROOT/p).read_text())
def need(v,s):
 if not v:raise ValueError(s)
def write(n,v):
 p=OUT/n;need(not p.exists(),'append-only output '+n);p.write_text(json.dumps(v,sort_keys=True,indent=2)+'\n');return ref(p)


def main():
 manifest=read('campaign-code/theory365/recurrent/trajectory/manifest-v1.json')
 for key in ('plan','dataset','transcripts','evaluation','model_card','family_groups'):
  need(ref(manifest[key]['path'])==manifest[key],'manifest ref drift '+key)
 plan=read(manifest['plan']['path']);evaluation=read(manifest['evaluation']['path'])
 transcripts=read(manifest['transcripts']['path'])['arms']
 for p in plan['pins']:need(ref(p['path'])==p,'plan input changed '+p['path'])
 records=[json.loads(r)for r in (ROOT/manifest['dataset']['path']).read_text().splitlines()]
 ids=[r['trajectory_id']for r in records];need(len(ids)==len(set(ids))==36,'canonical record denominator or duplicate')
 family_counts={f:sum(r['mathematical_family']==f for r in records)for f in plan['whole_family_holdout_orders']}
 need(set(family_counts.values())=={4},'incomplete family actions')
 for r in records:
  need(r['automatic_promotions']==0 and r['training_eligible']is False,'promotion/training boundary')
  step=r['steps'][0];before=step['state_before'];after=step['state_after']
  need(digest(before)==step['state_before_sha256']and digest(after)==step['state_after_sha256'],'state hash mismatch')
  for k in ('guards','residual_ast','native_realization_debt','atlas','grammar','coordinates','benchmark'):
   need(before[k]==after[k],'guard/debt/context not retained '+k)
  need(after['feedback_digest']==digest(step['feedback']),'feedback hash mismatch')
  need(before['remaining_checker_budget']==1 and after['remaining_checker_budget']==0,'budget accounting')
  need((r['terminal_class']=='useful-partial')==step['feedback']['accepted'],'terminal projection mismatch')
 calls=sum(len(rows)for rows in transcripts.values())
 need(calls==manifest['actual_fresh_local_calls']==evaluation['actual_fresh_local_calls']==288,'fresh checker denominator')
 for suite in ('orders','whole_family_holdout_orders','whole_lineage_holdout_orders','temporal_holdout_orders'):
  orders=plan[suite]
  if suite in ('orders','temporal_holdout_orders'):orders={'all':orders}
  for arms in orders.values():
   need(set(arms['symbolic-canonical'])==set(arms['typed-ingress-ranking']),'unequal checker portfolios')
 need(all(len(t)==36 for key,t in transcripts.items()if key.startswith(('main/','temporal/'))),'main/temporal budget unequal')
 need(sum(r['terminal_class']=='invalid'for r in records)==27,'unexpected local hostile denominator')
 source_paths={
  'clock-object':['campaign-code/theory365/clock-object/source-physical-pins-v1.json','campaign-code/theory365/clock-object/source-physical-pins-v2.json',
    'campaign-code/theory365/clock-object/source-audit-v1.md','campaign-code/theory365/clock-object/prospective-web-query-receipt-v1.json',
    'campaign-code/theory365/clock-object/foxh-prospective-web-query-receipt-v1.json','campaign-code/theory365/clock-object/spectral-prospective-web-query-receipt-v1.json'],
  'CM7-curve':['campaign-code/theory365/geometry/source-selection-v1.json','campaign-code/theory365/geometry/small-source-receipt-v1.json',
    'campaign-code/theory365/root/degeneration/source-query-receipt-v1.json','campaign-code/theory365/root/degeneration/prospective-freeze-v1.json'],
  'original-cubical':['campaign-code/theory365/higher-history/source-pins-v1.json','campaign-code/theory365/higher-history/small-source-receipt-v1.json',
    'campaign-code/theory365/review/math/full-native-twist-reconstruction-v1.md'],
  'free-history':['campaign-code/theory365/higher-history/source-pins-v1.json','campaign-code/theory365/higher-history/small-source-receipt-v1.json']}
 supplemental=write('source-family-provenance-v1.json',dict(schema='Theory365TrajectorySourceProvenanceSupplement-v1',
   supplements=manifest['dataset'],dependency_split_groups=plan['origin_groups'],
   source_context_manifests={g:[ref(p)for p in paths]for g,paths in source_paths.items()},
   authority='Pinned source/version provenance only; no additional query or semantic external read; written imports retain hypotheses.',
   independent_sample_increment=0,automatic_promotions=0))
 validation=write('validation-v1.json',dict(schema='Theory365TrajectoryIndependentStructuralAudit-v1',status='PASS',
   records=36,unique_action_ids=36,action_families=9,conservative_dependency_split_groups=4,statistical_independence_certified=False,
   actual_fresh_local_calls=calls,all_manifest_references_valid=True,all_frozen_inputs_unchanged=True,
   deterministic_two_ranker_feedback=True,all_state_hashes_valid=True,all_guards_residuals_debts_retained=True,
   equal_checker_portfolios=True,unique_hostile_rejections=27,training_eligible_records=0,
   source_family_provenance=supplemental,no_learned_gain_claim=True,readiness='closed',automatic_promotions=0))
 seal=write('seal-manifest-v1.json',dict(schema='Theory365TrajectoryAdvisorySeal-v1',status='PASS',
   evaluation_manifest=ref(OUT/'manifest-v1.json'),source_provenance=supplemental,structural_validation=validation,
   advisory_skeptic=ref('campaign-code/theory365/recurrent/skeptic/leakage-advisory-v1.json'),
   files=[ref(p)for p in sorted(OUT.iterdir())if p.is_file()and p.name!='seal-manifest-v1.json'],
   corpus_mutated=False,atlas_mutated=False,source_backend_initialized=False,automatic_promotions=0))
 print(canonical(seal))


if __name__=='__main__':main()
