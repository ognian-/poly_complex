"""Metadata-only conservative ancestry quotient and explicit current admission boundary."""
from common417_v1 import *
import copy,datetime

def main():
 previous=pin(D/'../trajectory/evaluation-v1.json');ev=read(previous['path']);ev.update(canonical_mathematical_families=3,executed_mathematical_families=3,operational_targets=6,metadata_projection=dict(previous=previous,arithmetic_unchanged=True,execution_repeated=False,purpose='Conservative current-ancestry quotient: six operational targets have three mathematical ancestry groups; no statistical independence claimed.'))
 oldcanon=read(D/'../trajectory/canonical-trajectories-v1.json.gz');canon=copy.deepcopy(oldcanon);canon['previous']=pin(D/'../trajectory/canonical-trajectories-v1.json.gz');canon['canonical_mathematical_families']=3;canon['statistical_independence_claim']=False
 for row in canon['rows']:row['mathematical_family']=row['coarse_ancestry']
 ev['canonical_trajectories']=put('../trajectory/canonical-trajectories-v2.json.gz',canon);evref=put('../trajectory/evaluation-v2.json',ev)
 card=read(D/'../trajectory/model-card-v1.json');card.update(evaluation=evref,canonical_mathematical_families=3,previous=pin(D/'../trajectory/model-card-v1.json'));put('../trajectory/model-card-v2.json',card)
 scope=read(D/'../trajectory/scope-qualification-v1.json');scope.update(evaluation=evref,canonical_mathematical_families=3,previous=pin(D/'../trajectory/scope-qualification-v1.json'));put('../trajectory/scope-qualification-v2.json',scope)
 qual=read(D/'../trajectory/publication-qualification-v1.json');qual.update(raw_evaluation=evref,scope_qualification=pin(D/'../trajectory/scope-qualification-v2.json'),canonical_mathematical_families=3,previous=pin(D/'../trajectory/publication-qualification-v1.json'));put('../trajectory/publication-qualification-v2.json',qual)
 reg=read(D/'proposed-service-registry-v1.json');reg['previous_candidate']=pin(D/'proposed-service-registry-v1.json');reg['current_candidate_declaration'].update(status='CANDIDATE_ROOT_ADMISSION_PENDING',current_service_count=281,inherited_exact_prefix=276,new_candidates=5,historical_top_level_fields=['review_fixture_only','public_admission_performed','runtime_review_only','current_admission_status','current_authority_decision'],current_authority='Self-tested candidate; current public admission must be supplied by root receipt, separately from the untouched historical top-level fields.')
 regref=put('proposed-service-registry-v2.json',reg)
 review=read(D/'review-v1.json');review.update(previous=pin(D/'review-v1.json'),proposed_service_registry=regref,runtime_results=evref,portable_native_contracts=pin(D/'native-technique-contracts-v1.json'),portable_contract_review=pin(D/'portable-contract-review-v1.json'));put('review-v2.json',review)
 role=read(D/'publication-role-map-v2.json');role.update(previous=pin(D/'publication-role-map-v2.json'),metadata_projection_only=True)
 for key,path in dict(runtime='review-v2.json',evaluation='../trajectory/evaluation-v2.json',qualification='../trajectory/publication-qualification-v2.json',scope='../trajectory/scope-qualification-v2.json',model_card='../trajectory/model-card-v2.json',canonical='../trajectory/canonical-trajectories-v2.json.gz').items():role['roles'][key]=pin(D/path)
 advice=read(D/'advisory-packet-v1.json');advice.update(previous=pin(D/'advisory-packet-v1.json'),roles=role['roles'],final_role_map_independent_review_required=True,canonical_mathematical_families=3,operational_targets=6,source_consumers=6,metadata_projection_only=True)
 role['advisory']=put('advisory-packet-v2.json',advice);put('publication-role-map-v3.json',role)
 # Seal all current candidate artifacts. Old failure/draft logs remain recoverable but are not promoted into claims.
 selected=[p for p in D.rglob('*')if p.is_file() and '__pycache__'not in p.parts and p.suffix!='.pyc' and 'seal'not in p.name]+[p for p in (D/'../trajectory').rglob('*')if p.is_file()and'__pycache__'not in p.parts and p.suffix!='.pyc']
 refs=[pin(p.resolve())for p in sorted(selected)]
 for ref in refs:checked(ref)
 put('packet-seal-v1.json',dict(schema='Theory417RuntimeCandidateSeal-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='PASS-SEALED',operative_roles=pin(D/'publication-role-map-v3.json'),artifacts=refs,artifact_count=len(refs),root_adjudicated=False,public_admission_performed=False,independent_review_required=True,automatic_promotions=0))
 print('PASS sealed operative role mapv3, advisoryv2, evaluationv2, registryv2;3ancestryfamilies/6operationaltargets')
if __name__=='__main__':main()
