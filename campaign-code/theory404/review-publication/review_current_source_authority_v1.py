#!/usr/bin/env python3
"""Check current source counts and declared effort without reinterpreting history."""
from review_final_continuity_v1 import D,read,pin,write
from fractions import Fraction
import json
def main():
 path='theory404-source-context-manifest-v1.json';source=read(path);decisions=read(D+'root/publication-decisions-v1.json');context=decisions['source_context'];effort=read(source['paper_execution_effort_evidence'])
 for k,v in context.items():assert source[k]==v
 assert source['literal_source_actions']==46 and source['additional_source_followups']==57 and source['source_consumer_pairs']==330
 assert len(source['new_supplemental_sources'])==7 and source['mirrors_read_only']is True
 for ref in source['fresh_reviews']+source['phase_evidence']:assert pin(ref['path'])==ref
 num=sum(r['protected']for r in effort['rows']);den=sum(r['total']for r in effort['rows']);ratio=Fraction(num,den)
 assert ratio==Fraction(effort['protected_fraction'])==Fraction(123,428)and ratio>=Fraction(1,4)
 assert effort['native_new_constructors']==0 and effort['separately_callable_checkers']==4 and effort['written_results_remain_separate']
 config=read('theory404-search-current-v1.json');assert config['source_context_manifest']=='theory368-source-context-manifest-v1.json'
 qualification=read(D+'root/count-semantics-qualification-v1.json');assert qualification['source_consumer_count_semantics']
 out=dict(schema='Theory404IndependentCurrentSourceAuthorityReview-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,current_source_manifest=pin(path),root_source_authority=pin(D+'root/publication-decisions-v1.json'),count_qualification=pin(D+'root/count-semantics-qualification-v1.json'),literal_sources=46,supplemental_sources=57,inherited_supplemental_prefix=50,new_source_families=7,source_consumer_pairs=330,inherited_consumer_pairs=290,new_consumer_pairs=40,paper_execution_estimate=str(ratio),meets_declared_one_quarter_budget=True,
  effort_qualification='The123/428 fraction is a retrospective normalized substantive-effort estimate, not telemetry or independent sample count. Reading, administrative serialization, duplicate producer/consumer credit and unchanged replay are excluded.',
  implementation_authority=dict(written_results_distinct=True,separately_callable_checkers=4,new_native_constructors=0,automatic_promotions=0),
  historical_configuration_field=dict(path='theory404-search-current-v1.json',field='source_context_manifest',value=config['source_context_manifest'],scope='Retained historical Source backend field, also present in the predecessor config. Current campaign source authority is the separately pinned Theory404 manifest and root decisions, not this legacy pointer.'),
  limitation='Checks published source authority, current counts, evidence pins and declared allocation arithmetic. It does not turn source reads into independent mathematical verification or native executability.')
 write(D+'review-publication/current-source-authority-review-v1.json',out);print(json.dumps(dict(status='PASS-ADVISORY',source_consumers=330,effort=str(ratio))))
if __name__=='__main__':main()
