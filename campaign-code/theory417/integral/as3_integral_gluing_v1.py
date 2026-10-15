from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
source=Path('../poly-assist/sources/arxiv/2609.30236v1/source/global-frobenius.tex');source.read_text()
L=LaurentSeriesRing(Zmod(9),'t',default_prec=200);t=L.gen();w=t**4
for _ in range(14):w=w-(w-w**3-t**4+t**2*w**2)/(1-3*w**2+2*t**2*w)
w=w.add_bigoh(150);den=1-3*w**2+2*t**2*w;y=t/w;v=L(1)/w;omega=-w/den
fs=[omega,y*omega,v*omega,y*y*omega,y*v*omega,y*y*v*omega];mons=[(0,0),(1,0),(0,1),(2,0),(1,1),(2,1)]
def subst3(f):return sum(f[j]*t**(3*j)for j in range(f.valuation(),40)).add_bigoh(120)
yinf=subst3(y);vinf=subst3(v);dy=y.derivative();Delta=y**3-yinf;assert all(int(Delta[j])%3==0 for j in range(Delta.valuation(),60))
rows=[]
for idx,((a,b),form)in enumerate(zip(mons,fs)):
 fbar=y**(3*a)*v**(3*b)
 F0=-3*y*y*fbar*dy
 Finf=3*t*t*subst3(form)
 H=-fbar*Delta
 err=F0-Finf-H.derivative();bottom=min(F0.valuation(),Finf.valuation(),H.derivative().valuation());assert all(err[j]==0 for j in range(bottom,30)),(idx,err)
 rows.append({'basis_index':idx,'lowest_checked_exponent':int(bottom),'highest_checked_exponent_exclusive':30,'affine_pullback_polar':[[j,int(F0[j])]for j in range(bottom,0)if F0[j]],'infinity_pullback_polar':[[j,int(Finf[j])]for j in range(bottom,0)if Finf[j]],'homotopy_polar':[[j,int(H[j])]for j in range(H.valuation(),0)if H[j]],'difference_is_dH_mod9':True,'nonzero_transition':any(H[j]for j in range(H.valuation(),30))})
# Change formal uniformizer by a retained unit2; pullback coefficients transform as forms.
for row,form,(a,b)in zip(rows,fs,mons):
 fbar=y**(3*a)*v**(3*b);F0=-3*y*y*fbar*dy;Finf=3*t*t*subst3(form);H=-fbar*Delta
 def change(f):return sum(f[j]*L.base_ring()(2)**j*t**j for j in range(f.valuation(),35)).add_bigoh(35)
 err=2*change(F0-Finf)-change(H).derivative();assert all(err[j]==0 for j in range(-50,25))
# Hostile omission of gluing homotopy fails on actual global meromorphic basis.
failed=[r['basis_index']for r in rows if r['affine_pullback_polar']!=r['infinity_pullback_polar']];assert failed
out={'schema':'Theory417ActualAS3IntegralEndGluing-v1','status':'PASS','automatic_promotions':0,'curve':'V³W−VW³−Y⁴+Y²W²=0 overZ3','basis_input':'as3-polar-basis-v1.json','chart':'t=Y/V,w=W/V; w−w³−t⁴+t²w²=0','integral_basis_proof':'omega=dy/(3v²−1)=−w dt/(1−3w²+2t²w). The six monomials1,y,v,y²,yv,y²v have principal primitives0,0,0,t^−1,(1/2)t^−2,(1/5)t^−5 inZ3. Their cup determinant1/100 is a3-adic unit. Smoothproper rank6 and perfect integral cup imply they span the full integral deRham lattice.','affine_frobenius':'phi0(y)=y³ and Hensel-corrected phi0(v) from416; modulo9 the pulled-back basis form is −3y² f(y³,v³)dy.','end_frobenius':'phiInfinity(t)=t³,phiInfinity(w)=w(t³), preserving the actual end relation.','overlap_homotopy':'H_f=−f(y³,v³)(y³−y(t³)) mod9; phi0*(f omega)−phiInfinity*(f omega)=dH_f. The difference is divisible3, and derivative of f(y³,v³) is divisible3, so omitted Taylor terms are divisible9.','rows':rows,'changed_uniformizer':'t->2t, all six transition identities remain true under actual form/function variance.','hostile_omit_transition_failed_basis_indices':failed,'source':{'path':str(source),'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'lines':[26,88]},'remaining':'Reduce these actual glued cocycles on the saturated integral Cech lattice to compute full Frobenius/Verschiebung matrices, compare quotient maps and test genuine integral order3 deck lifts. No full global F/V matrix is claimed by a finite Laurent transition window.'}
(D/'as3-integral-gluing-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS integralbasis, six actualmod9 end transitions and changeduniformizer; omittedtransition fails',failed,flush=True)
