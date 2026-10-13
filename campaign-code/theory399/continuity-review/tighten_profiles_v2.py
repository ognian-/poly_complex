from common_v1 import *
from semantic_probes_v1 import load_semantic_profiles
p=load_semantic_profiles(); wanted=read('campaign-code/theory399/continuity-opening/discovery-consumers-v1.json')
save('manual-semantic-profiles-v2.json',dict(schema='Theory399ManualDiscoveryMechanismProfiles-v2',profiles={d['id']:p[d['id']]for d in wanted['discoveries']},previous=pin(OUT/'manual-semantic-profiles-v1.json'),corrections=['The25/40 detector dimensions differ from rank5/8 rational Frobenius-fixed numerical duals.','Killed interval zeta carries the zeta_Riemann(2s) factor and is not exactly AF isospectral.'],independent_source_review=pin(OUT/'source-audit/advisory-v1.json'),automatic_promotions=0))
