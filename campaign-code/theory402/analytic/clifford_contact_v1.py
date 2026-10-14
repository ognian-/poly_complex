"""Source Clifford factorization on the actual noncommuting Heisenberg frame."""
from sage.all import QQ,PolynomialRing,matrix,QuadraticField,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;K=QuadraticField(-1,'ii');ii=K.gen();R=RealIntervalField(220)
s=[matrix(K,[[0,1],[1,0]]),matrix(K,[[0,-ii],[ii,0]]),matrix(K,[[1,0],[0,-1]])];I=matrix.identity(K,2)
assert all(s[a]*s[b]+s[b]*s[a]==(2*I if a==b else 0*I)for a in range(3)for b in range(3))
# Pj=-iXj, [X,Y]=Z, hence[Px,Py]=-iPz.
central_correction=s[0]*s[1]*(-ii);assert central_correction==s[2]
rows=[]
enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
for n in [1,2,3]:
 for k in [0,1,3]:
  z=2*R.pi()*n;scalar=z*z+2*R.pi()*abs(n)*(2*k+1);lows=scalar-z;high=scalar+z
  assert lows.lower()>0
  t=QQ(1)/20;ratio=(R(t)*z).cosh();assert ratio.lower()>1
  rows.append({'central_charge':n,'Landau_level':k,'scalar_eigenvalue':enc(scalar),'Clifford_square_branches':[enc(lows),enc(high)],'spin_averaged_heat_over_scalar_at_time1over20':enc(ratio)})
out={'schema':'Theory402HeisenbergCliffordCentralDefect-v1','source':'2610.01132 canonicalnoncommutativetorus CliffordD^2=sumdelta_j^2 reliesoncommutingderivations; actualHeisenbergcommutator reinserted',
 'receiver':'StandardpositivecompactHeisenberg, selfadjointP=-i(X,Y,Z),[X,Y]=Z; spinorswithdeclaredPauli2fiber',
 'identity':'D0=σ1Px+σ2Py+σ3Pz givesD0^2=(Px^2+Py^2+Pz^2)I+σ3Pz oncommonsmoothcore; closuremustuseactualspinordomain.',
 'heat_defect':'Onfixedcentraln, normalizedspintraceexp(-tD0^2)=cosh(2pi n t)*exp(-tAscalar). Nochargeindependentscalarclock removesallcorrections.',
 'changed_checks':rows,'connection_guard':'ThisD0 is thedeclaredleftinvariantCliffordoperator. GeometricspinLeviCivitaDirac mayinclude zerothorderconnectionterm and hasitsownsquare; thatterm is notsilentlyomitted from an originalgeometricclaim.',
 'original_adapter_guard':'NooriginalH/E81/RDICstateorCliffordrepresentation map follows. The canonicalcommutingtorus source cannotbe imported by matchingthreegeneratornames.',
 'automatic_promotions':0,'native_ports':0}
(D/'clifford-contact-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('HeisenbergClifford centraldefect verified',len(rows))
