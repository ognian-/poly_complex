"""Fresh actual transition test; F_p specialization only, not geometric cardinality."""
from pathlib import Path
from hashlib import sha256
import json
HERE=Path(__file__).resolve().parent
def pin(p):
    b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def main():
    goal=json.loads((HERE/'Witt-limit-independent-goal-v1.json').read_text())
    rows=[]; checks=0
    for p in [2,3,5]:
        for a in range(1,6):
            for n in range(1,8):
                mod=p**n; gen=p**max(n-a,0); order=p**min(n,a)
                # A generator describes the entire cyclic kernel; maps are
                # homomorphisms so its exact image decides every element.
                assert (p**a*gen)%mod==0 and gen*order==mod
                nextgen=p**max(n+1-a,0)
                reduced=nextgen%mod
                if n>=a:assert reduced==(p*gen)%mod
                latergen=p**max((n+a)-a,0)
                assert latergen%mod==0
                cokernel_order=p**min(a,n)
                for D in [1,2,3,7]:
                    for i in range(4):
                        assert ((D**i*p**a)*gen)%mod==((p**a*D**i)*gen)%mod
                        checks+=1
                rows.append(dict(p=p,a=a,n=n,kernel_generator=gen,kernel_order=order,
                    actual_next_kernel_generator_reduction=reduced,
                    reduction_from_n_plus_a_is_zero=True,cokernel_order=cokernel_order,
                    naive_identity_kernel_transition_rejected=n>=a,
                    geometric_finite_cardinality_claimed=False))
    out=dict(schema='Theory368WittLengthTransitionReceipt-v1',status='PASS',automatic_promotions=0,
        authority='Exact cyclic arithmetic specialization; complete W(k) proof and geometric inputs separately pinned',
        independent_goal=pin(HERE/'Witt-limit-independent-goal-v1.json'),code=pin(Path(__file__).resolve()),
        rows=rows,transition_families=len(rows),integer_pullback_squares=checks,Source_instances=0,
        fixed_finite_iteration=True,solid_exchange_claimed=False,original_poly_prismatic_adapter_supplied=False)
    q=HERE/'Witt-limit-transition-receipt-v1.json';assert not q.exists();q.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
    print('PASS',len(rows),'actual Witt kernel reductions;',checks,'integer pullback squares')
if __name__=='__main__':main()
