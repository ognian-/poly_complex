"""Receiver-local identity boundary for the inherited Lucas DAG verifier.

The historical arithmetic verifier assumes dictionary keys agree with packet N.
This adapter establishes that assumption, validates integer/factor syntax, and
uses a fresh private cache. It does not acquire factors or prove a general
complexity bound. Historical source code and successful finite packets stay put.
"""
from copy import deepcopy
from theory193_recursive_lucas import recursive_verify


def verify_named(root, packets, *, node_budget=10000):
    if type(root) is not int or root < 2 or not isinstance(packets,dict):
        return {'accepted':False,'reason':'invalid-root-or-packet-family'}
    if type(node_budget) is not int or node_budget<1:
        return {'accepted':False,'reason':'invalid-budget'}
    pending=[root];seen=set();normalized={}
    while pending:
        n=pending.pop()
        if n==2 or n in seen: continue
        if len(seen)>=node_budget: return {'accepted':False,'reason':'budget-stop','checked_nodes':len(seen)}
        seen.add(n)
        if n not in packets: return {'accepted':False,'reason':'missing-factor-certificate','node':n}
        packet=packets[n]
        if not isinstance(packet,dict): return {'accepted':False,'reason':'invalid-packet','node':n}
        if any(type(packet.get(k)) is not int for k in ['N','P','Q','D']):
            return {'accepted':False,'reason':'noninteger-arithmetic-field','node':n}
        if packet['N'] != n: return {'accepted':False,'reason':'root-packet-identity-mismatch','node':n,'packet_N':packet['N']}
        factors=packet.get('factorization_N_plus_1')
        if not isinstance(factors,list) or not factors:
            return {'accepted':False,'reason':'missing-complete-factorization','node':n}
        for factor in factors:
            if (not isinstance(factor,dict) or type(factor.get('prime')) is not int
                or type(factor.get('exponent')) is not int or factor['exponent']<1
                or not 2<=factor['prime']<n):
                return {'accepted':False,'reason':'invalid-or-nondescending-factor','node':n}
            pending.append(factor['prime'])
        normalized[n]=deepcopy(packet)
    stats={'visits':0,'cache_hits':0,'matrix_multiplications':0,'gcd_calls':0}
    accepted=recursive_verify(root,normalized,cache={},visiting=set(),stats=stats)
    return {'accepted':accepted,'reason':'named-recursive-arithmetic-gates' if accepted else 'arithmetic-gate-failure',
            'root':root,'checked_nodes':len(seen),'stats':stats,
            'factor_acquisition':'supplied, not solved','authority':'bounded named certificate validation',
            'automatic_promotions':0}
