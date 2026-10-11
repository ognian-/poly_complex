"""Numeric congruence bound for symplectic matrices; actual splitting remains a guard."""
from sage.all import *
import json,gzip,pathlib,hashlib
P=pathlib.Path(__file__).resolve().parent
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
assert (P/'before-constructor-seal-v1.json').is_file()
oldp=pathlib.Path('campaign-code/theory374/geometry/CM15-common-arithmetic-Schwartz-v1.json.gz');old=json.loads(gzip.decompress(oldp.read_bytes()))
E=CyclotomicField(15,'z');z=E.gen();t=z+1/z;delta=z-1/z;D=4-t*t
fb=[t**i for i in range(4)];basis=fb+[delta*x for x in fb];B=matrix(QQ,8,8,lambda r,c:basis[c].list()[r]);BI=B.inverse()
T=matrix(QQ,old['F_trace_Gram']);A=t+1;bb=2*t-1;cc=2*t-3;hv=[E(2),E(2),3-2*t];hs=[-A*bb*cc,-A*bb]
C=matrix(QQ,48)
for i in range(3):
 for j in range(2):
  n=i*2+j;K=hv[i]*hs[j]
  for e in range(8):
   ab=BI*vector(QQ,(z**e).list());q=ab[:4];bv=sum(ab[4+k]*t**k for k in range(4));pv=-2*D*K*bv;p=BI*vector(QQ,pv.list());assert all(v==0 for v in p[4:]);r=T*vector(QQ,p[:4])
   for k in range(4):C[4*n+k,8*n+e]=r[k];C[24+4*n+k,8*n+e]=q[k]
assert C.det()!=0;CI=C.inverse();dc=int(lcm(x.denominator()for x in C.list()));di=int(lcm(x.denominator()for x in CI.list()));bounds=[]
for sw in old['switches']:
 S=matrix(QQ,sw['transport_matrix']);d=int(lcm(x.denominator()for x in S.list()));assert d==sw['matrix_denominator'];ds=d*d;bounds.append(dict(switch=sw['switch'],denominator=d,inverse_denominator_bound=d,conjugation_denominator_bound=ds,position_momentum_mixing=sw['position_momentum_mixing']))
ambient=8*int(lcm([b['conjugation_denominator_bound']for b in bounds]));native=ambient*dc*di
out=dict(schema='Theory375CM15NumericalSymplecticLevelGuard-v1',before_constructor=pin(P/'before-constructor-seal-v1.json'),necessary_old_input=pin(oldp),reference_chart=dict(matrix=[[str(x)for x in r]for r in C.rows()],inverse_denominator=di,denominator=dc,nonzero_determinant=str(C.det()),basis='OE^6 power coordinates -> ordered(r24,q24); source rank3 V tensor multiplicity rank2 W, no W-to-V embedding.'),both_switch_bounds=bounds,sufficient_ambient_matrix_congruence=ambient,sufficient_OE_matrix_congruence=native,source_principal3_deepening=3*native,statement='If gamma-I is divisible by Nnative on OE^3, then C(gamma tensor I_W)C^-1-I has ambient divisibility Nambient; both S_i^-1 rho(gamma) S_i are integral and in the standard theta-level8 subgroup at2. Odd-place integral symplectic actions admit the standard unramified Schwartz stabilizer.',proof='rho-I=C(gamma-I)C^-1 has denominator dividing dc*di. Conjugation by S_i adds divisor d_i^2 since inverse of symplectic S_i is J^-1 S_i^T J. Nambient=8*lcm(d1^2,d2^2); divisibility gives entrywise level8 after either conjugation. Standard upper/lower chirps, Fourier and integral linear generators fix 1_Zhat24 under chosen theta lifts.',actual_Weil_level_constructed=False,missing_phase_producer=dict(exact_input='Explicit comparison of the actual SU(V) unitary splitting at every nonsplit/bad finite place with the chosen standard theta lift on the above numerical congruence subgroup.',missing='The source smooth-action proof establishes existence, without an effective conductor or local scalar formula for this exact nonsplit actual V/Schwartz chart. Base symplectic congruence does not identify the two central metaplectic lifts.',falsifier='Two lifts above the identity act by +1 and -1 on the same nonzero Schwartz input. Matrix congruence alone cannot decide point stabilizer.',reopening='Compute the local Kudla splitting cocycle/character on exact generators and prove it trivial on the numeric subgroup; otherwise deepen by its explicitly computed conductor.'),split_place_result='At split places the source actual SL3 action is inverse substitution, ratio character trivial by perfectness; this supplies no automatic nonsplit or2-adic scalar conclusion.',actual_same_surface_rational_H1_maps=False,ordered_nonzero_surface_period=False,all12_CM15_exceptional_and_index5_cycles_pending=True,actual_rank3_V_not_multiplicity_W=True,automatic_promotions=0,nativeports=0)
(P/'CM15-numerical-matrix-level-and-phase-guard-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS-MATRIX-BOUND-ONLY',ambient=ambient,OE_level=native,chart_denominators=[dc,di],actual_Weil_level=False)))
