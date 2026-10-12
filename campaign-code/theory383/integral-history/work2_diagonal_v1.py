"""Original remaining negative diagonal sector wall and changed anisotropic probe."""
from pathlib import Path
from fractions import Fraction as Q
import runpy,json,gzip
M=runpy.run_path('campaign-code/theory373/integral-history/work2_generic_v1.py');C,P,sections,cycles=(M[k]for k in('C','P','sections','cycles'));D=Path(__file__).resolve().parent
harm=C.add(*[({C.cell_address(v,I):q/27 for v in C.VERTICES},1)for I,q in zip(C.AXIS_SETS[3],[Q(1,9),Q(-1,10),Q(1,11),Q(-1,12)])])
def cochain(t):return C.add((harm,1),(sections['boundary',0],-t),(sections['boundary',1],-t),(sections['boundary',40],t),(sections['boundary',41],t))
sector0=[0]*85;sector1=[0]*85;sector1[0]=-1;sector1[41]=1;sector1[81:]=[-1]*4
rows=[]
for t,n in[(Q(1,4),sector0),(Q(7,15),sector0),(Q(7,15),sector1),(Q(1,2),sector1)]:
 f=cochain(t);p=[Q(C.evaluate(f,z))-v for z,v in zip(cycles,n)];r=M['exact_sector'](p,[Q(1)]*324,True);j=M['integer_section'](n);h=P.arithmetic_dual_contraction(3,C.add((f,1),(j,-1),(r['primal'],-1)));assert P.arithmetic_delta(2,h)==C.add((f,1),(j,-1),(r['primal'],-1));expect=t/7 if n==sector0 else(1-t)/8;assert r['radius']==expect,(t,r['radius'],expect)
 rows.append(dict(t=str(t),radius=str(r['radius']),integer_periods=n,J=M['enc'](j),primitive=M['enc'](h),residual=M['enc'](r['primal']),dual=[str(v)for v in r['dual']]));print('diagonal',t,r['radius'],n==sector0,flush=True)
# Changed anisotropic weights with a declared norm; preserve exact full witness, not a global claim.
an=[];weights=[Q(1)+Q(i%3,4)for i in range(324)]
for t in[Q(2,5),Q(7,15),Q(49,100)]:
 rs=[]
 for n in[sector0,sector1]:
  f=cochain(t);p=[Q(C.evaluate(f,z))-v for z,v in zip(cycles,n)];r=M['exact_sector'](p,weights,True);rs.append(dict(integer_periods=n,radius=str(r['radius']),residual=M['enc'](r['primal']),dual=[str(v)for v in r['dual']]))
 an.append(dict(t=str(t),two_declared_sectors=rs));print('anisotropic',t,[r['radius']for r in rs],flush=True)
out=dict(schema='Theory383Work2NegativeDiagonal-v1',original_negative_diagonal='a=b=-t,1/4<=t<=1/2',exact_global_formula='min(t/7,(1-t)/8)',integer_sector_wall='t=7/15',vertex_certificates=rows,global_lower_proof='If every puncture integer correction is0, adjacent two-star cycle norm14 has residual period2t, so R>=t/7. Otherwise some star has |period-integer|>=1-t, and its norm8 gives R>=(1-t)/8. Thus all sectors bounded below by min; exact same-sector interpolation gives both upper pieces.',compact_integer_coordinates_free_in_lower=True,anisotropic_weights=[str(w)for w in weights],anisotropic_probes=an,anisotropic_full_global_classification=False,full_negative_half_square=False,all_original_equations_verified=True,automatic_promotions=0)
(D/'work2-diagonal-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,sort_keys=True).encode(),mtime=0))
