from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
K=QuadraticField(-1,'i');ii=K.gen();R=PolynomialRing(K,names=('t','z','X','Y'));t,z,X,Y=R.gens()
f=Y*Y-X**3-3*t*t*X+4*t**4*z
assert f(t,-z,-X,-ii*Y)==-f
assert (-ii)**2==-1
out=dict(schema='Theory431C49PhiTorsionLift-v1',status='PASS',
 source_phi='(v,w,h,s,p,z)->(-v,-w,i*h,s,p,-z)',
 family_isomorphism='E_t(z)->E_t(-z): (X,Y)->(-X,-iY)',square='(X,Y)->(X,-Y), the central h involution',
 exact_equation_identity=True,changed_receiver_application='The retained phi-plus D4/D5 quotient questions can now be posed on an explicit3torsion family and its base-changing lift; phi is not an automorphism over the fixed E3 base.',
 guards=['No characteristic0 D4/D5 elliptic splitting follows from this lift.','No classification of the enlarged order48/144 group, full98matrix or originalmark is asserted.','Old two-prime Frobenius factors remain candidates only.'],automatic_promotions=0)
(D/'c49-phi-torsion-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS')
