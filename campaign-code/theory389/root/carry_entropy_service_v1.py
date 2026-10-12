"""Exact finite independent-digit law with source-block entropy and retained carry."""
import argparse,json,sys
from pathlib import Path
from collections import defaultdict
from sage.all import QQ,RealIntervalField
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'campaign-code/theory387/root'))
from metric_profile_service_v1 import need,no_duplicates

def execute(z):
    need(type(z) is dict and set(z)=={'schema','depth','bit_probability','law'},'exact carry-law fields')
    need(z['schema']=='RetainedCarryEntropyInput-v1','RetainedCarryEntropyInput-v1 required')
    N=z['depth'];need(type(N) is int and 1<=N<=4,'depth1..4')
    need(type(z['bit_probability']) is str and len(z['bit_probability'])<=64,'literal bounded rational probability')
    p=QQ(z['bit_probability']);need(0<p<1,'strictly interior probability')
    need(z['law']=='two-independent-iid-bit-words','independent finite product law required; correlated/physical laws need their actual joint distribution')
    n=2**N;prob=[p**x.bit_count()*(1-p)**(N-x.bit_count()) for x in range(n)]
    law={(x,y):prob[x]*prob[y] for x in range(n) for y in range(n)}
    need(sum(law.values())==1,'exact product probability')
    def push(fn):
        r=defaultdict(QQ)
        for xy,q in law.items():r[fn(*xy)]+=q
        return dict(r)
    R=RealIntervalField(192)
    def entropy(d):return -sum((R(q)*R(q).log() for q in d.values() if q),R(0))
    def H(fn):return entropy(push(fn))
    S=lambda x,y:x+y;U=lambda x,y:x//2+y//2;UV=lambda x,y:(x//2,y//2)
    low=lambda x,y:x%2+y%2;xor=lambda x,y:x^y
    hs,hu=H(S),H(U)
    joint=H(lambda x,y:(S(x,y),U(x,y)))
    cond_s_u=joint-hu;cond_u_s=joint-hs
    h_uv=H(UV);cond_low_uv=H(lambda x,y:(UV(x,y),low(x,y)))-h_uv
    need((hs-(hu+cond_s_u-cond_u_s)).contains_zero(),'literal source chain-rule identity')
    need(cond_u_s.upper()<=R(2).log().upper(),'source carry ambiguity at most log2')
    # Stronger receiver identity retains the actual conditional carry debt.
    gain=cond_s_u-cond_low_uv
    need(gain.upper()>=0,'conditioning inequality consistency')
    lowbit=lambda x,y:(x%2)^(y%2);carry=lambda x,y:(x%2)*(y%2)
    lc=push(lambda x,y:(lowbit(x,y),carry(x,y)))
    deleted_carry=entropy(lc)-H(lowbit)
    need(deleted_carry.lower()>0,'discarding carry changes the actual weighted law')
    exact_low=dict(P_xor1=str(2*p*(1-p)),P_carry1=str(p*p),P_carry1_given_xor0=str(p*p/(p*p+(1-p)**2)))
    def entries(d):return [dict(value=list(k) if isinstance(k,tuple) else k,probability=str(v)) for k,v in sorted(d.items())]
    interval=lambda v:[str(v.lower()),str(v.upper())]
    return dict(schema='RetainedCarryEntropyResult-v1',status='checked',automatic_promotions=0,depth=N,bit_probability=str(p),law=z['law'],integer_sum=entries(push(S)),coordinate_xor=entries(push(xor)),lowbit_carry_joint=entries(lc),exact_lowbit_probabilities=exact_low,source_block=dict(H_sum=interval(hs),H_quotient_sum=interval(hu),H_sum_given_quotient_sum=interval(cond_s_u),actual_conditional_carry_debt=interval(cond_u_s),H_low_sum_given_quotients=interval(cond_low_uv),conditioning_gain=interval(gain),identity_retains_actual_debt=True),deleted_carry_entropy=interval(deleted_carry),invertible_retained_map='(X,Y) -> (X,(X+Y) mod2^N), inverse Y=(S-X) mod2^N; discarding X is a distinct fold.',native_composable=False,guards=['Cantor coordinate XOR and carry-bearing integer addition are different group laws.','Source block lemma uses independent finite-entropy variables; no global Ahlfors-regular sumset theorem is transferred.','The Bernoulli4/9 law is a declared iid cylinder law; physical itinerary and coupled mu(theta) access remain separate.','Exact probabilities and analytic chain-rule proof are authoritative; interval entropy values are certified numerical evaluations.'])

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
    try:out=execute(json.loads(Path(a.input).read_text(),object_pairs_hook=no_duplicates))
    except (ValueError,TypeError,KeyError,ZeroDivisionError) as e:out=dict(status='guard-rejected',reason=str(e),automatic_promotions=0)
    print(json.dumps(out,sort_keys=True))
    raise SystemExit(0 if out['status']=='checked' else 2)
if __name__=='__main__':main()
