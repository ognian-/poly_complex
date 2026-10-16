"""Actual projective Haar translate densities and normality-loss rates."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
D=Path(__file__).resolve().parent
def law(n):
 if type(n)is not int or not 0<=n<=64:raise ValueError('integer n in0..64, noBoolean')
 if n==0:atoms=[(F(1),F(1),'all')]
 else:atoms=[(F(6,7),F(1,2**n),'k<=0')]+[(F(3,7*4**k),F(2)**(-n+3*k),f'k={k}')for k in range(1,n)]+[(F(4,7*4**n),F(4**n),f'k>={n}')]
 assert sum(m for m,r,k in atoms)==1 and sum(m*r for m,r,k in atoms)==1
 second=sum(m*r*r for m,r,k in atoms);assert second==(3*F(4)**n+2*F(4)**(-n))/5
 ent=sum(m*r*((-n if k=='k<=0'else 2*n if k.startswith('k>=')else -n+3*int(k[2:]))if k!='all'else 0)for m,r,k in atoms);assert ent==2*n-F(18,7)*(1-F(1,2**n))
 return dict(n=n,density_atoms=[dict(shell=k,reference_mass=str(m),density=str(r),pushed_mass=str(m*r))for m,r,k in atoms],L2_squared=str(second),relative_entropy_log2_coefficient=str(ent),normal_at_each_finite_n=True)
if len(sys.argv)==2:
 try:
  p=Path(sys.argv[1]);b=p.read_bytes()
  if len(b)>1024:raise ValueError('1024bytecap')
  def pairs(xs):
   out={}
   for k,v in xs:
    if k in out:raise ValueError('duplicate key')
    out[k]=v
   return out
  req=json.loads(b,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
  if type(req)is not dict or set(req)!={'schema','receiver','n'}or req['schema']!='Theory426ProjectiveDensityRequest-v1'or req['receiver']!='P2-Q2-Haar-diag22-1':raise ValueError('exactschemaandreceiver')
  out=dict(status='PASS',result=law(req['n']),automatic_promotions=0)
 except (ValueError,KeyError,TypeError,OSError)as e:out=dict(status='REFUSED',reason=str(e),automatic_promotions=0)
 print(json.dumps(out));raise SystemExit
rows=[law(n)for n in [0,1,2,3,5,9,16]]
out=dict(schema='Theory426OriginalBoundaryDensityRates-v1',status='PASS',receiver='mu_n=(diag(2^n,2^n,1))_*mu0 on actualP2(Q2), normalized PGL3(Z2)-invariant projective Haar probability',density_formula='On primitive homogeneous v with max|v_i|2=1, r_n(v)=2^(2n)/max(2^n|x|2,2^n|y|2,|z|2)^3. On k=min(v2x,v2y)-v2z, r_n=2^-n for k<=0 and2^(-n+3min(k,n)) for k>=1.',proof='In a projective affine chart the PGL3(Z2)-invariant measure has density proportional to max(1,|u|2,|v|2)^-3 du dv. Change variables by the literal diagonal map, including its Haar Jacobian2^-2n, gives the ratio. The seven reduction classes give mu0(k<=0)=6/7 andmu0(k=j)=3/(7*4^j)forj>=1. Sum the resulting geometric series.',L2_general='(3*4^n+2*4^-n)/5',relative_entropy_general='[2n-(18/7)(1-2^-n)]log2',uniform_integrability_failure='mu0(B_n)=4/(7*4^n)->0 whilemu_n(B_n)=4/7 for every n>=1. Thus densities are not uniformly integrable. Tightness is automatic oncompactP2 and doesnotrepairnormalityloss.',changed_instances=rows,source_guard='2610.01460 amenable AF action is a different receiver. These normality rates sharpen the actual originalboundary test; noamenabilityorPFclocktransferisimported.',remaining='A normal originalfullbuilding/PF/state comparison would require a different uniformlyintegrable invariantfamily; uniqueness of the old singularinvariantstate rules outthisspecificnormalinvariantlimit.',automatic_promotions=0)
(D/'building-density-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(rows),'densityrates')
