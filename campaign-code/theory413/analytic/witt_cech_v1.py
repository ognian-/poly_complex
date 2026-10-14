"""Actual finite Witt Cech cochain with its necessary nonlinear carry."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent;P=PolynomialRing(QQ,['t','d1','d2']);t,d1,d2=P.gens()
def difference(a,b,L):
 w=[]
 for n in range(L):
  v=(b**(3**n)-a**(3**n)-sum(3**j*w[j]**(3**(n-j))for j in range(n)))/3**n
  assert all(c.denominator()==1 for c in v.coefficients());w.append(v)
 return w
def ghost(w,n):return sum(3**j*w[j]**(3**(n-j))for j in range(n+1))
L=4;w01=difference(t,t+d1,L);w12=difference(t+d1,t+d2,L);w02=difference(t,t+d2,L)
for n in range(L):assert ghost(w01,n)+ghost(w12,n)==ghost(w02,n)
# Actual characteristic3 receiver, n=1,2,3: d_i^(3^n)=0. Prove transport by ring maps,
# and check normalized images and Frobenius transitions on universal coordinates.
Fp=PolynomialRing(GF(3),['t','d1','d2']);ft,fd1,fd2=Fp.gens();rows=[]
for n in [1,2,3]:
 B=Fp.quotient([fd1**(3**n),fd2**(3**n)],names=['T','D1','D2']);T,D1,D2=B.gens()
 coords=[B(Fp(w))for w in w01];assert coords[0]==D1
 assert coords[1]==T*T*D1+T*D1*D1
 assert all(B(Fp(w)(ft,0,fd2))==0 for w in w01)
 naive= B(fd1**2*fd2-fd1*fd2**2);assert naive!=0
 for w in w01:assert B(Fp(w)(ft**3,fd1**3,fd2**3))==B(Fp(w))**3
 rows.append(dict(root_level=n,root_degree=3**n,Witt_length=L,coordinates=list(map(str,coords)),naive_Teichmuller_cocycle_defect=str(naive),nonzero_naive_defect=True,Frobenius_transition_exact=True))
out=dict(schema='Theory413WittCechCarry-v1',status='PASS',receiver='Actual regular baseF3[x], rootcoverx=t^(3^n), B1=F3[t,d]/d^(3^n), B2=F3[t,d1,d2]/(d1^(3^n),d2^(3^n)); degreezeroWittcochains, notordinarypositiveWittforms.',universal_coordinate_polynomials=list(map(str,w01)),all_length_formula='w0=b-a; wn=(b^(3^n)-a^(3^n)-sum_(j<n)3^j wj^(3^(n-j)))/3^n, the integral universal Witt difference [b]-[a].',checks=rows,degree1_cocycle='w(t0,t1)+w(t1,t2)=w(t0,t2) in Witt additivegroup. It is the actual coboundary of[t], so no new nontrivialCechclass isclaimed.',filtered_compatibility='Natural ringmaps preserve Witt addition,F,V and truncation; V-adicfiltration is preserved. Coordinatecube Frobenius/roottransitions checked. Diagonal mapd->0 tosingularF3[t]/t^(10*3^n) sendsallcoordinateszero and[t]toactual[t].',hostile='Naive[d] omits secondcoordinate t²d+td²; its nonzero second-coordinate Cechdefect d1²d2−d1d2² persists atallcheckedlevels.',remaining='Comparison with derivedPD/Nygaard filteredtotalization, originalpositive-degreeordinarydeRhamWittforms, actualAS3integralFrobeniuspolarization,Galois and solidcompletedtensorlimits remain. This map does not make originalnonreducedAregular.',automatic_promotions=0,native_composable=False)
(D/'witt-cech-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS Witt4 actualCechcarry',len(str(w01[-1])))
