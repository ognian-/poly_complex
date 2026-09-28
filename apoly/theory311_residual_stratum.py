"""A larger, still bounded, exact test of three new norm-eight candidates."""
import json
from sage.all import ZZ,matrix,vector
from theory257_adjudication import ROOT,install,json_data
from theory308_integral import receiver
from theory304_lattice import unpack_matrix
from theory307_integral import rational_ldl,exact_coset_enumeration
d=receiver();Q=d['Q'];p=json.loads((ROOT/'theory310-residual.json').read_text())
U=matrix(ZZ,unpack_matrix(p['minimum_six']['LLL_unimodular_change']));G=U.transpose()*Q*U;ld=rational_ldl(G)
rows=[]
for c in json.loads((ROOT/'theory311-residual-exploration.json').read_text())['candidates']:
    if c['norm']!=8:continue
    w=vector(ZZ,c['witness']);parity=[int(x)%2 for x in U.inverse()*w]
    e=exact_coset_enumeration(G,parity,6,node_limit=500000,decomposition=ld)
    rows.append({'LLL_row':c['LLL_row'],'full_parity_hex':c['full_parity_hex'],'enumeration':e})
    print('next stratum',c['LLL_row'],e['complete'],e['nodes'],len(e['vectors_twice']),flush=True)
install('theory311-residual-stratum-exploration.json',json_data({'rows':rows,'automatic_promotions':0,
 'scope':'exact bound6 on three selected norm8 candidates, at most500000 nodes each; incomplete is not exclusion'}))
