import sympy as S
from itertools import product
from pathlib import Path
import json
D=Path(__file__).parent;x=S.symbols('x0:4',real=True);s,e=S.symbols('s e',real=True);F=S.Matrix([x[0]+s*e*S.sin(6*S.pi*x[2]),x[1]+s*e*S.sin(6*S.pi*x[3]),x[2],x[3]]);J=F.jacobian(x);G=S.simplify(J.T*J);assert S.simplify(J.det())==1
I=S.Matrix([x[0]-s*e*S.sin(6*S.pi*x[2]),x[1]-s*e*S.sin(6*S.pi*x[3]),x[2],x[3]]);assert all(S.simplify(z)==0 for z in F.subs(dict(zip(x,I)),simultaneous=True)-S.Matrix(x))
for p in product([S.Rational(1,6),S.Rational(1,2),S.Rational(5,6)],repeat=4):assert all(S.simplify(z)==0 for z in F.subs(dict(zip(x,p)))-S.Matrix(p))
for k in range(4):
 sh=dict(zip(x,[z+int(i==k)for i,z in enumerate(x)]));assert all(S.simplify(z)==0 for z in F.subs(sh,simultaneous=True)-F-S.eye(4)[:,k])
# Nonlinear path carrying actual accelerationandjerk correction.
t=S.symbols('t',real=True);curve=S.Matrix([t,t*t,t/7,t/11]);fc=F.subs(dict(zip(x,curve)),simultaneous=True);vel=curve.diff(t);acc=curve.diff(t,2);jerk=curve.diff(t,3);Jc=J.subs(dict(zip(x,curve)),simultaneous=True)
second=S.simplify(fc.diff(t,2)-Jc*acc);third=S.simplify(fc.diff(t,3)-Jc*jerk);assert second!=S.zeros(4,1)and third!=S.zeros(4,1)
# Pullback connection Christoffel = J^-1 HessF, valid globallyinthefixedlattice.
conn=[]
for a in range(4):
 for b in range(4):
  for c in range(4):
   val=S.simplify(sum(J.inv()[a,l]*S.diff(F[l],x[b],x[c])for l in range(4)))
   if val!=0:conn.append({'a':a,'b':b,'c':c,'value':str(val)})
u=S.diff(F,s);lap=S.Matrix([sum(S.diff(z,xx,2)for xx in x)for z in u]);assert S.simplify(lap+36*S.pi**2*u)==S.zeros(4,1);assert S.simplify(u.jacobian(x)*u)==S.zeros(4,1)
out={'schema':'Theory402FixedOpenGlobalNonlinearIsotopy-v1','receiver':'Actual fixedT4minus81 originalpunctures, smoothrealunderlyingE²open','family':[str(z)for z in F],'inverse':[str(z)for z in I],'all81punctures_fixed_for_all_s':True,'allfour_period_seams_equivariant':True,'full_metric_tensor':[[str(z)for z in r]for r in G.tolist()],'Jacobian_determinant':1,'metric_comparison':'For|s|<=1, A=6pi|epsilon|, (1+A)^-2 I<=G<=(1+A)^2 I. Thus fixedcompact/Sobolevseamtransport has boundedJandinverse atallorders forfixedepsilon.','nonzero_acceleration_correction':[str(z)for z in second],'nonzero_jerk_correction':[str(z)for z in third],'pulledback_flat_Christoffel':conn,'force_realization':'Foru=(epsilon sin6pix2,epsilon sin6pix3,0,0), divergenceu=0, (u.grad)u=0, Deltau=-36pi²u. The constructedNavierStokesforce withconstantpressureis36nu pi²u. It is not an arbitraryprescribedsourceforce.','topological_mark_transport':'Thisis a genuinefixedopenisotopy relativeall81punctures; itsfull84markedH3 actionisidentity. The integralalgebraicshearwithnonzeroresidueextensionisadistinctmappingclass.','guards':['Smoothrealgloballyseamcompatible andnonlinear, notalgebraicorholomorphic.','No actualnativecell/recorderstate ororiginalprescribedforcesolution isinferred; thoseoperands require aphysicalcomparison.','Fulltensor isretained; determinant1 alone doesnotyieldisometry.'],'automatic_promotions':0};(D/'global-nonlinear-shear-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('DONEgloballyseamcompatible nonlinearfixedopenisotopy, fullmetricandthirdjets')
