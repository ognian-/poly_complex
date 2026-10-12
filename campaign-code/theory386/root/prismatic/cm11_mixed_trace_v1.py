"""Address-wise trace proof for the actual CM Frobenius permutation shape."""
import json

addresses=list(range(1,11))
rows=[]
for direction in [1,-1]:
    base=3 if direction==1 else pow(3,-1,11)
    for j in range(1,6):
        permutation={a:(a*pow(base,j,11))%11 for a in addresses}
        fixed=[a for a in addresses if permutation[a]==a]
        assert len(set(permutation.values()))==10
        assert (not fixed) if j<5 else fixed==addresses
        rows.append(dict(conjugation_direction=direction,power=j,
                         permutation=permutation,fixed_addresses=fixed,
                         arbitrary_diagonal_weighted_trace_zero=j<5))
print(json.dumps(dict(schema='Theory386CM11MixedTrace-v1',status='PASS',automatic_promotions=0,
    rows=rows,actual_divisor_pairing=[1,0,0,0,0],
    scope='Actual semilinear CM embedding permutation plus separately proved Rosati intersection identity; individual Frobenius scalar entries not supplied.',
    power5_zero_trace_rejected=True,full_integral_NS_basis_at_all_primes_inferred=False),indent=2))
