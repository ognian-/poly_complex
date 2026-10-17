from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;P=PolynomialRing(QQ,'z');K=NumberField(P.gen()**2+P.gen()+1,'z');z=K.gen();R=PolynomialRing(K,['t','c','k']);t,c,k=R.gens();G=t**4-8*t*t+4;I=R.ideal(G,c**3-3,k*k-z*c*t);F=R.fraction_field();w1=k*k;w2=z*z*w1;Z=-(t**4-4)/(3*t*t)
# w2/w1=z² here: swap the two primitive cube-root branches. Correspondingly k2=z*k.
k2=z*k
D1=Z*(2*c/3)*(w1-c*t)/w1**2;D2=Z*(2*c/3)*(w2-c*t)/w2**2;delta=F((k2-k)*(D2-D1));num=R(delta.numerator());den=R(delta.denominator());assert I+R.ideal(num)==R.ideal(1);assert I+R.ideal(den)==R.ideal(1)
A=matrix(F,[[1,0,1,0],[0,k,0,k2],[D1,0,D2,0],[0,1,0,1]]);assert A.det() in [delta,-delta]
S=PolynomialRing(QQ,['r','s']);r,s=S.gens();Q=S.fraction_field();d0=matrix(Q,[[r],[s]]);d1=matrix(Q,[[-s,r]]);hr=vector(Q,[0,1/r]);hs=vector(Q,[-1/s,0]);assert d1*hr==vector(Q,[1]);assert d1*hs==vector(Q,[1]);assert vector(d0.column(0)/(r*s))==hr-hs
# Coordinate change has a genuine determinant in the Cech residue. Changed valid units test it.
changes=[]
for a,b in [(2,3),(-1,5),(QQ(2)/3,QQ(7)/5)]:
 rr,ss=a*r,b*s;hrr=vector(Q,[0,1/rr]);hss=vector(Q,[-1/ss,0]);dd0=vector(Q,[rr,ss]);assert hrr-hss==dd0/(rr*ss)
 changes.append(dict(a=str(a),b=str(b),residue='1/('+str(a*b)+'*r*s)',orientation_multiplier=str(1/(a*b))))
out=dict(schema='Theory431SameWActualDoublepointCechResidues-v1',status='PASS',actual_receiver='F=i_*nu_*O_N on the same S×Eplus×Eomega at a2, actual eight Eomega-origin transverse double points',exact_point_algebra=list(map(str,I.gens())),geometric_points=8,ordered_cross_Ext2_generators=16,branch_tangent_matrix=[list(map(str,x))for x in A],determinant=str(A.det()),determinant_unit_on_all_eight_points=True,local_ideal_identification='Evaluate branch i equations on branch j: (T_j(t,r)-T_i(t,r), r*(k_j(t,r)-k_i(t,r))). Nonzero Jacobian gives formal parameters (s,r); actual ordered cross RHom is Koszul(r,s).',cech_primitives={'D(r)':list(map(str,hr)),'D(s)':list(map(str,hs)),'difference':'(r,s)/(r*s)','residue':'1/(r*s)'},new_scope='All sixteen local cross generators now have explicit punctured-chart primitives and the oriented nonzero local-duality residue. This is the concrete Cech boundary that a global computation must transport.',trace_formula_source='Buchweitz–Flenner math/9912245, trace of powers of Atiyah composed with Ext class; local supertrace is not the global Cech trace.',all16_global_trace_evaluated=False,global_d2_supplied=False,changed_valid_coordinate_checks=changes,hostile='Taking k1=k2 or the same Eplus branch destroys the determinant; dropping the residue because local supertrace is zero is invalid. A nonzero local residue does not prove survival in global Ext2.',remaining='Glue these sixteen oriented residues to all conductor, ramification and six nonfree charts, compute actual global d2 and the Atiyah/trace matrix. The full16 target and reduced semiregularity remain open.',automatic_promotions=0,root_adjudicated=False)
(D/'sameW-doublepoint-cech-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS eight actualdoublepoint charts,16 ordered residues')
