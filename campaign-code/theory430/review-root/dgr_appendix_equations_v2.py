"""New literal execution of Appendix C at a=0; visual source transcription."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
src=D/'dgr_sections_review_v1.py';raw=src.read_bytes();exec(compile(raw.decode().split('rows=[]')[0],str(src),'exec'))
def equations(z,h,g):
 z0,z1,z2,z3,z4,z5=z
 c1=486*g*z0*z2**2-(324*h**2+162*g)*z1**2*z3-162*h*z2**2*z3+972*g*z0*z1*z4+1458*h*z0*z4**2+81*z3*z4**2+972*h*z1*z2*z5-486*z2*z4*z5
 c2=486*g*z1**3+216*g*z0**2*z3-72*h*z0*z3**2-4*z3**3+1458*h*z1**2*z4-729*z2**2*z4-729*z1*z4**2+324*z0*z5**2
 c3=972*h*g*z0*z1**2-486*g*z0*z2**2+162*g*z1**2*z3-972*g*z0*z1*z4+324*h*z1*z3*z4-81*z3*z4**2+486*z2*z4*z5
 c4=144*g**2*z0**3+162*g*z1*z2**2-48*h*g*z0**2*z3+(16*h**2+8*g)*z0*z3**2-(324*h**2+162*g)*z1**2*z4+162*h*z2**2*z4+162*h*z1*z4**2-81*z4**3-72*h*z0*z5**2-12*z3*z5**2
 f1=486*h*g*z1*z2**2*z4+(432*h**2*g+144*g**2)*z0**2*z3*z4-(144*h**3+48*h*g)*z0*z3**2*z4-(16*h**2+8*g)*z3**3*z4+(2916*h**3+2430*h*g)*z1**2*z4**2-(1458*h**2+972*g)*z2**2*z4**2-(1458*h**2+1944*g)*z1*z4**3-729*h*z4**4-216*g**2*z0**2*z2*z5+144*h*g*z0*z2*z3*z5+12*g*z2*z3**2*z5-432*h*g*z0*z1*z5**2-72*g*z1*z3*z5**2+(648*h**2+648*g)*z0*z4*z5**2-108*h*z3*z4*z5**2
 f2=36*g*z0**2*z2*z3-24*h*z0*z2*z3**2-2*z2*z3**3+486*h*z1**2*z2*z4-243*z2**3*z4-486*z1*z2*z4**2+108*g*z0**2*z1*z5+6*z1*z3**2*z5+36*z0*z3*z4*z5+108*z0*z2*z5**2
 f3=-(8748*h**2*g+4374*g**2)*z1**3*z3+8748*h*g*z1*z2**2*z3-1944*g**2*z0**2*z3**2+(1296*h**3+1512*h*g)*z0*z3**3+36*g*z3**4-(78732*h**2*g-13122*g**2)*z0*z1**2*z4+39366*h*g*z0*z2**2*z4-(26244*h**3+21870*h*g)*z1**2*z3*z4+(13122*h**2+4374*g)*z2**2*z3*z4+78732*h*g*z0*z1*z4**2+(13122*h**2+10935*g)*z1*z3*z4**2+19683*g*z0*z4**3-6561*h*z3*z4**3+26244*h*g*z1**2*z2*z5+13122*g*z1*z2*z4*z5-17496*h*g*z0**2*z5**2-(5832*h**2+2916*g)*z0*z3*z5**2-972*h*z3**2*z5**2
 f4=243*g*z2**4+(216*h**2*g+144*g**2)*z0**2*z1*z3-24*h*g*z0*z1*z3**2+4*h**2*z1*z3**3-1296*g**2*z0**3*z4-972*h*g*z1**3*z4-972*g*z1*z2**2*z4-216*h*g*z0**2*z3*z4+144*h**2*z0*z3**2*z4+8*h*z3**3*z4+(-1458*h**2+972*g)*z1**2*z4**2+1458*h*z2**2*z4**2+1458*h*z1*z4**3-324*h*g*z0**2*z2*z5+72*g*z0*z2*z3*z5-6*h*z2*z3**2*z5-108*g*z0*z1*z5**2+36*h*z1*z3*z5**2-324*h*z0*z4*z5**2+18*z3*z4*z5**2-108*z2*z5**3
 f5=162*g*z1*z2**3+48*h*g*z0**2*z2*z3+(16*h**2+16*g)*z0*z2*z3**2+(-324*h**2+162*g)*z1**2*z2*z4+162*h*z2**3*z4+810*h*z1*z2*z4**2-243*z2*z4**3-288*h*g*z0**2*z1*z5-48*g*z0*z1*z3*z5+216*g*z0**2*z4*z5-96*h*z0*z3*z4*z5-4*z3**2*z4*z5-72*h*z0*z2*z5**2-12*z2*z3*z5**2
 f6=1458*h*g*z1**2*z2**2-972*g*z2**4-(432*h**2*g+576*g**2)*z0**2*z1*z3+(144*h**3+240*h*g)*z0*z1*z3**2-16*h**2*z1*z3**3+5184*g**2*z0**3*z4+(-2916*h**3+2430*h*g)*z1**3*z4+(1458*h**2+3888*g)*z1*z2**2*z4-216*h*g*z0**2*z3*z4-288*h**2*z0*z3**2*z4-20*h*z3**3*z4+(7290*h**2-3888*g)*z1**2*z4**2-2916*h*z2**2*z4**2-6561*h*z1*z4**3-288*g*z0*z2*z3*z5+24*h*z2*z3**2*z5+(-648*h**2+432*g)*z0*z1*z5**2-252*h*z1*z3*z5**2+1296*h*z0*z4*z5**2-72*z3*z4*z5**2+432*z2*z5**3
 return [c1,c2,c3,c4,f1,f2,f3,f4,f5,f6]
# Direct identities on the source polynomial map, no target ideal assumed.
identities=equations(ph,H,G);rows=[]
for i,f in enumerate(identities):
 rows.append(dict(index=i+1,degree=3 if i<4 else 4,substitution_zero=(f==0),remainder=str(f)))
 print(i+1,'zero',f==0,flush=True)
assert all(z['substitution_zero']for z in rows),'A printed equation/transcription fails; preserve the literal remainder'
S=PolynomialRing(QQ,names=('z0','z1','z2','z3','z4','z5'),order='degrevlex');z=S.gens();fibers=[]
for h,g in [(1,1),(2,5)]:
 eq=equations(z,h,g);assert all(f.is_homogeneous()for f in eq)
 J=S.ideal(eq);dim=J.dimension();hs=J.hilbert_series();hp=J.hilbert_polynomial();degree=2*hp[2]
 print('fiber',h,g,'dim',dim,'degree',degree,'HP',hp,flush=True)
 assert dim==3 and degree==12 and hp==6*hp.parent().gen()**2
 # The given homogeneous ideal, not only the parameterized affine image.
 sat=J.saturation(S.ideal(z[0]))[0];saturated_z0=(sat==J)
 print('sat z0',saturated_z0,flush=True)
 fibers.append(dict(H=h,G=g,homogeneous_generators=[str(f)for f in eq],affine_cone_dimension=int(dim),projective_dimension=int(dim)-1,degree=int(degree),hilbert_series=str(hs),hilbert_polynomial=str(hp),saturated_by_z0=saturated_z0,groebner_basis=[str(f)for f in J.groebner_basis()]))
out=dict(schema='Theory430DGRAppendixCExecution-v1',status='PASS',source='Semmel-vanStraten authorPDF printed2990-2991 AppendixC; exactly a=0 specialization, independently visually transcribed.',source_definition_pin=dict(path=str(src.relative_to(D.parents[2])),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),universal_equation_checks=rows,fibers=fibers,guards=['All10printed equations vanish identically after z=phi,h=H,g=G at a=0; this is stronger than numerical point sampling.','The two specified homogeneous ideals have the stated dimension/degree/Hilbert data. Smoothness, primality, source-image equality and original integralmarking are separate unless explicitly proved below.','No a-nonzero deformation or fullparameter ideal assertion.'],automatic_promotions=0)
(D/'dgr-appendix-execution-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS10universal identities and2actualideals',flush=True)
