"""Reconstruct valuation/coset conditions from actual public output only."""
from runtime_common_v1 import *
from fractions import Fraction as Q

def polynomial(rows):
    result={Q(e):c for e,c in rows}
    assert len(result)==len(rows) and all(type(c) is int and c in (1,2) for c in result.values())
    return result

def difference_valuation(a,b):
    difference={e:(a.get(e,0)-b.get(e,0))%3 for e in set(a)|set(b)}
    return min((e for e,c in difference.items() if c),default=None)

def belongs(center,other,beta):
    v=difference_valuation(center,other)
    return v is None or v>=beta

checks=[]
for role in ('positive','changed'):
    for policy in ('typed-schema-then-id','lexical-overlap-then-id'):
        path=HERE/'public-installation'/('t385-cm-solid-prefix--'+role+'--'+policy+'-stdout.json')
        envelope=read(path);assert envelope['status']=='checked'
        output=envelope['output'];request=output['request'];r,j,n=(request[k] for k in ('r','row','depth'))
        alpha=Q(12*r-3-6*j,8);assert Q(output['alpha'])==alpha
        assert len(output['steps'])==n and output['checks']==n*(n+1)
        assert not output['infinite_nonvanishing_certified'] and not output['actual_C3_enumeration_executed']
        accepted=[];excluded=[];last={}
        for index,row in enumerate(output['steps']):
            low,high=Q(row['previous_threshold']),Q(row['new_threshold']); center=polynomial(row['center']);bad=polynomial(row['excluded'])
            assert row['stage']==index and low<high<alpha
            assert belongs(last,center,low) and not belongs(center,bad,high)
            assert all(belongs(center,x,b) for x,b in accepted)
            assert all(not belongs(center,x,b) for x,b in excluded)
            accepted.append((center,high));excluded.append((bad,high));last=center
        checks.append(dict(case=role,policy=policy,output=pin(path),stages=n,nested_cosets_verified=True,all_declared_exclusions_retained=True))
write(HERE/'returned-prefix-checks-v1.json',dict(schema='Theory385PublicReturnedPrefixReconstruction-v1',status='PASS',checks=checks,
    authority='Fresh exact reconstruction on the returned finite characteristic-three monomial values',
    infinite_nonvanishing_or_actual_C3_enumeration_certified=False,additional_checker_invocations=0,automatic_promotions=0))
print(json.dumps(dict(status='PASS',actual_returned_prefixes=len(checks))))
