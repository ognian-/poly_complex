"""Fresh public caller and independent radial quadrature."""
from sage.all import *
from pathlib import Path
import json,subprocess,time,sys,mpmath as mp
D=Path(__file__).parent;A=D.parent/'analytic'
entry=A/'octic_transport_v1.py'
runner=[sys.executable,'-B',str(entry.resolve())]
base={'schema':'Theory425OcticTransportRequest-v1','receiver':'actual-octic-selected-x2-form-two-sheet-cycle','rho':'2','base_rho':'1/8','k':1}
cases=[]
for name,update in [('high-rho-k0',{'k':0}),('high-rho-k1',{}),('reverse-high-rho-k2',{'rho':'1/8','base_rho':'2','k':2}),('changed-both',{'rho':'7/5','base_rho':'9/7','k':2}),('identity-high-rho',{'base_rho':'2'})]:cases.append((name,json.dumps(base|update),True))
for name,update in [('negative',{'rho':'-1'}),('noncanonical',{'rho':'2/2'}),('denominator257',{'rho':'256/257'}),('above',{'rho':'513/256'}),('boolean-k',{'k':True}),('floating-k',{'k':1.0}),('bad-receiver',{'receiver':'full-Gauss-Manin'}),('extra',{'full_period_matrix':True}),('nonfinite',{'k':float('nan')})]:cases.append((name,json.dumps(base|update),False))
cases.extend([('duplicate','{"rho":"1",'+json.dumps(base)[1:],False),('array','[]',False),('oversized',' '*4097+json.dumps(base),False)])
mp.mp.dps=100;R=RealBallField(192);results=[]
for name,raw,valid in cases:
 path=D/('public-'+name+'-request-v1.json');path.write_text(raw+'\n')
 start=time.monotonic();p=subprocess.run(runner+[str(path.resolve())],text=True,capture_output=True,timeout=180)
 (D/('public-'+name+'-output-v1.json')).write_text(p.stdout)
 (D/('public-'+name+'-stderr-v1.txt')).write_text(p.stderr)
 data=json.loads(p.stdout);assert (data['status']=='PASS')==valid,(name,p.returncode,p.stdout,p.stderr)
 row={'case':name,'expected_valid':valid,'exit':p.returncode,'seconds':time.monotonic()-start}
 if valid:
  assert p.returncode==0
  req=json.loads(raw);rho=mp.mpf(str(QQ(req['rho']).numerator()))/int(QQ(req['rho']).denominator());k=req['k'];a=mp.sqrt(1+rho**8);b=rho**4
  # u=sin(w^4)^(1/4), theta=w^4: removes both original endpoint singularities.
  def radial(w):
   if not w:return (a-b)**(-mp.mpf(1)/4)/2+(a+b)**(-mp.mpf(1)/4)/2 if k==0 else mp.mpf(0)
   theta=w**4;h=mp.cos(theta)
   mm=((a-b*h)**(-mp.mpf(1)/4)+(a+b*h)**(-mp.mpf(1)/4))/2
   return w**3*mp.sin(theta)**(mp.mpf(k+1)/4-1)*mm
  independent=mp.quad(radial,[0,mp.mpf('0.1'),mp.mpf('0.5'),(mp.pi/2)**mp.mpf('.25')])
  ball=R(data['radial_period_integral']);assert ball.lower()<=R(str(independent)).center()<=ball.upper(),name
  row.update(independent_radial=mp.nstr(independent,70),inside_author_certified_ball=True,commutator=data['haar_commutator_L2_squared'],period_change=data['period_change_from_limit'])
 else:assert p.returncode==2
 results.append(row);print(name,'PASS',row['seconds'],flush=True)
out={'schema':'Theory425IndependentOcticPublicReview-v1','automatic_promotions':0,'cases':results,'public_wrapper_registered':False,'bounded_domain_only':True,'independent_quadrature_authority':'high-precision corroboration inside author certified intervals; independent formula derivation in review','full_Gauss_Manin_claim':False}
(D/'public-and-period-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
