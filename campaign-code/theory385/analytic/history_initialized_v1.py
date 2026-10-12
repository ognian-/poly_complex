"""Disintegration on the actual initialized atomic transcript and declared uniform extension."""
from common_v1 import *
import hashlib
ROOT=Path(__file__).resolve().parents[3]
SOURCE=ROOT/'campaign-code/theory385/integral-history/law-positive-output-v1.json'
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','eta','u','prefix_step','randomness_premise'} or d['schema']!='Theory385InitializedHistory-v1':raise ValueError('schema')
 eta=rational(d['eta']);u=rational(d['u']);step=integer(d['prefix_step'],0,12)
 if not 0<u<eta<1 or d['randomness_premise']!='actual-initialized-law-tensor-independent-uniform-external-premise':raise ValueError('common event/independent extension')
 raw=SOURCE.read_bytes();src=json.loads(raw)
 if src.get('status')!='checked' or src.get('stationary') is not False or len(src.get('runs',[]))!=2:raise ValueError('actual initialized producer')
 runs=src['runs'];mass=[rational(r['mass']) for r in runs]
 if sum(mass)!=1 or any(len(r['states'])<=step for r in runs):raise ValueError('producer masses/transcripts')
 y=-(ri(u)/ri(eta)).log();jac=ri(eta)*(-y).exp();f=(-y).exp();target=(2*y-1)*f
 return dict(status='checked-initialized-common-event',producer_pin=dict(path=str(SOURCE.relative_to(ROOT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),retained_transcripts=[dict(initial=r['initial'],mass=r['mass'],state=r['states'][step]) for r in runs],event_mass=str(eta),conditional_history_masses=list(map(str,mass)),Gamma1_observable=enc(y),inverse_Jacobian=enc(jac),conditional_density='sum_h p_h delta_transcript(h) tensor exp(-y)dy',normal_CP_state_map='pullback F*(f)(h,U)=f(-log(U/eta)) on selected extended product probability algebra; normal unital *-homomorphism',source_recorded_transition_action_on_test=0,original_Gamma_generator_on_exp_minus_y=enc(target),generator_square_intertwines=False,source_Cantor_or_stationary_law_inferred=False,original_RDIC_metric_core_map=False)
if __name__=='__main__':cli(run)
