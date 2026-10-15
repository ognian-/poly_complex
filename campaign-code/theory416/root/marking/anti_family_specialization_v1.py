"""Check every retained anti-conic against the new geometric cover."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
catp='campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'
cs=json.load(open(catp))['generators'][:96]
C=PolynomialRing(QQ,['g','c','ii','rt2','zz3']);g,c,ii,rt2,zz3=C.gens();FC=C.fraction_field()
S=PolynomialRing(C,['t','u','z','V']);t,u,z,V=S.gens()
Q=PolynomialRing(QQ,'w');w=Q.gen();BIF=ComplexIntervalField(512)
boxes={
 (0,0):(-62,-61,None,None),(0,1):('-.864','-.862',None,None),
 (0,2):('-.461','-.459','-.142','-.141'),(0,3):('-.461','-.459','.141','.142'),
 (1,0):('-2.236','-2.235','-.171','-.169'),(1,1):('-2.236','-2.235','.169','.171'),
 (1,2):('-.607','-.605','-.607','-.605'),(1,4):('-.225','-.224','-.225','-.224')}
roots={};ideals={};out=[]
for index,entry in enumerate(cs):
 f=entry['coefficient_field'];model=0 if index<48 else 1;key=(model,f['g_root_index'])
 gp=Q(sage_eval(f['g_polynomial'],locals={'w':w}))
 if model not in ideals:
  crel=sage_eval(f['c_equation'],locals={'g':g,'c':c}) if model==0 else c**3-g*g
  ideals[model]=C.ideal([gp(g),crel,ii*ii+1,rt2*rt2-2,zz3*zz3+zz3+1])
 if key not in roots:
  lo,hi,ilo,ihi=boxes[key]
  ga=QQbar(AA.polynomial_root(gp,RIF(lo,hi))) if ilo is None else QQbar.polynomial_root(gp,CIF(RIF(lo,hi),RIF(ilo,ihi)))
  ca=-sage_eval(f['c_equation'],locals={'g':ga,'c':QQbar(0)}) if model==0 else (ga*ga)**(QQ(1)/3)
  roots[key]=[BIF(a) for a in [ga,ca,QQbar(I),QQbar(2).sqrt(),QQbar.zeta(3)]]
 env=dict(g=g,c=c,ii=ii,rt2=rt2,zz3=zz3,t=t,u=u,z=z,V=V)
 q,vmB=[S(sage_eval(a,locals=env)) for a in entry['ideal_generators']]
 B=V-vmB;ac=FC(q.monomial_coefficient(t*t));bc=FC(q.monomial_coefficient(t*z));cc=FC(q.monomial_coefficient(z*z))
 dc,ec,fc,gc=[FC(B.monomial_coefficient(m)) for m in [t**3,t*t*z,t*z*z,z**3]]
 rr=4*dc/gc;bb=bc*rr/cc;ee=ec*rr*rr/gc;lam=rr*rr+1/(rr*rr)
 checks={'r4':rr**4-4,'A_leading':ac*rr*rr-cc,'B_leading':dc*rr**3-gc,
  'B_palindrome':fc*rr-gc*ee,'c3_g2':cc**3-gc*gc,
  'quartic':bb**4-8*bb**3+(6*lam+12)*bb*bb-(8*lam+16)*bb-3*lam*lam+4*lam+20,
  'e_formula':2*(lam-2)*ee-(bb**3-6*bb*bb+(6+3*lam)*bb-8),
  'scale':gc*gc*(2*ee-3*bb)-rr**5}
 for name,a in checks.items():
  assert ideals[model].reduce(a.numerator())==0,(index,name)
  assert ideals[model].reduce(a.denominator())!=0,(index,name,'denominator')
 vals=roots[key]
 def evaluate(a):return BIF(a.numerator()(*vals))/BIF(a.denominator()(*vals))
 parameters=[evaluate(a) for a in [rr,bb,cc,gc]]
 out.append(dict(catalog_index=index,model=model,root_index=key[1],exact_parameters={name:str(a) for name,a in zip(['r','b','c','g'],[rr,bb,cc,gc])},intervals=list(map(str,parameters)),centers=[[str(a.real().center()),str(a.imag().center())] for a in parameters],checks=list(checks)))
 if index%12==11:print('checked',index+1,flush=True)
def pin(p):
 p=Path(p);a=p.read_bytes();return dict(path=str(p),bytes=len(a),sha256=sha256(a).hexdigest())
o=dict(schema='Theory416ActualAntiFamilySpecialization-v1',status='PASS',automatic_promotions=0,pins=[pin(catp),pin(__file__),pin(D/'anti-conic-family-v2.json')],parameters=out,all96_actual_equations_match=True,precision_bits=512,guard='Parameter identities exact modulo source coefficient relations; interval centers are proposals only for continuation, not a path certificate.')
(D/'anti-family-specialization-v1.json').write_text(json.dumps(o,indent=2)+'\n')
print('PASS96 actual family specializations',flush=True)
