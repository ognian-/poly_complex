"""Cheap independent arithmetic sentinels; auxiliary controls, never new client proofs."""
from fractions import Fraction as Q
from pathlib import Path
import json
OUT=Path('/tmp/theory382-blind')
# Cochain binomial coordinates cannot be inferred from residues modulo 2.
x,y=0,2
hodge={'client':'classical-hodge','kind':'coefficient-information-loss','coordinate_residues_mod2':[x%2,y%2],'binomial_residues_mod2':[(x*(x-1)//2)%2,(y*(y-1)//2)%2],'pass':x%2==y%2 and (x*(x-1)//2)%2!=(y*(y-1)//2)%2,'bound':'Degree-two integer-valued binomial on these two coordinates only; auxiliary to the declared CM11 cochain guard, no new geometric comparison.'}
# Same positive diagonal response does not determine a positive response matrix.
a=[[Q(1),Q(0)],[Q(0),Q(1)]];b=[[Q(1),Q(1,2)],[Q(1,2),Q(1)]]
det=lambda m:m[0][0]*m[1][1]-m[0][1]*m[1][0]
kahler={'client':'categorical-kahler','kind':'diagonal-does-not-determine-offdiagonal','matrices':[[[str(v) for v in row] for row in m] for m in [a,b]],'determinants':[str(det(a)),str(det(b))],'pass':a[0][0]==b[0][0] and a[1][1]==b[1][1] and a!=b and det(a)>0 and det(b)>0,'bound':'Auxiliary rational 2x2 positive response matrices; does not identify either matrix with the original geometric response.'}
# Outside H, conjugation by diag(2,1,1) loses integrality.
h=[[Q(1),Q(1),Q(0)],[Q(0),Q(1),Q(0)],[Q(0),Q(0),Q(1)]]
g=[Q(2),Q(1),Q(1)];c=[[h[i][j]*g[j]/g[i] for j in range(3)] for i in range(3)]
lie={'client':'discrete-lie','kind':'subgroup-integrality-guard','h':[[str(v) for v in row] for row in h],'g_inverse_h_g':[[str(v) for v in row] for row in c],'pass':c[0][1]==Q(1,2),'bound':'One exact unipotent SL3(Z) element outside the allowed index-seven subgroup; no statement against the admitted spherical-building map on H.'}
# A compatible family is a joint constraint, not independent nonemptiness.
even=[z for z in range(4) if z%2==0];odd=[z for z in range(4) if z%2==1]
cond={'client':'condensed-perfectoid','kind':'individual-solubility-is-not-joint-solubility','even_mod4':even,'odd_mod4':odd,'common_mod4':sorted(set(even)&set(odd)),'pass':bool(even) and bool(odd) and not (set(even)&set(odd)),'bound':'Auxiliary simultaneous affine congruence control. Not a geometric Nygaard tower and not a replacement for the published nested-lattice obstruction.'}
p={'schema':'Theory382BlindAuxiliaryGuardProbes-v1','authority':'exact-arithmetic auxiliary hostile controls','automatic_promotions':0,'client_claims_proved':0,'probes':[hodge,kahler,lie,cond]}
assert all(x['pass'] for x in p['probes'])
(OUT/'guard-probes-v1.json').write_text(json.dumps(p,indent=2,sort_keys=True)+'\n')
print(json.dumps({'probes':len(p['probes']),'all_passed':True,'original_client_claims_proved':0}))
