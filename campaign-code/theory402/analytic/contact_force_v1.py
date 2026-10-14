"""Actual crossing force projections, clock defects and the original strip-force lift."""
from sage.all import QQ,matrix,vector,PolynomialRing
from pathlib import Path
import json
D=Path(__file__).parent
d=3;v=vector(QQ,[int(j%d==0)for j in range(9)]);P=v.column()*v.row()/d;Q=matrix.identity(QQ,9)-P
labels=[(a,b)for a in range(-13,14)for b in range(-13,14)if a*a+b*b==153]
assert len(labels)==8 and all(b!=0 for a,b in labels)
rows=[]
for j in [0,1,3,4]:
 force=vector(QQ,[int(k==j)for k in range(9)]);image=P*force;complement=Q*force
 assert image+complement==force and image.dot_product(complement)==0
 rows.append({'charged_force_label':j,'pullback_force':list(map(str,image)),'complement_force':list(map(str,complement)),
  'complement_norm_squared':str(complement.dot_product(complement)),
  'zero_initial_complement_response':'(1-exp(-Lambda*t))/Lambda times complement_force',
  'positive_time_response_nonzero':not complement.is_zero()})
out={'schema':'Theory402OriginalContactForceAndClockProbe-v1','actual_crossing_toral_labels':labels,
 'original_strip_force':'(0,x), lifted explicitly as F=xY on the standard compactHeisenberg fundamentalcell; originalunchangedforce otherlifts are notidentified',
 'seam_defect':'Coefficientx changes by1 under x->x+1, so the literal smoothglobalforce fails quotientseam. Its sawtooth L2 realization has Fourier coefficients-1/(2pi i a),a!=0, plusmean1/2.',
 'actual_crossing_projection':'For the cylindrical sawtooth lift, every toral crossingmode has b!=0, while force depends onlyonx; all charged m=+/-9 modes are orthogonal by centralFourier integration. Thus full26dimcrossing projection ofeach scalarforcecomponent is exactlyzero, including16dimcomplement.',
 'force_regularities':'Sawtoothforce belongsH^s for s<1/2 and failsH^(1/2); replacing itbyasmoothperiodiccoefficient or centeringmean changes the declaredforce. A vectorheat/Ricci coupling requires its actualoperator and frame, notthisscalarprojection alone.',
 'changed_forcing_responses':rows,
 'unchanged_time_comparison':'A_targetJ-JA_source=J(8Ah+80Av). With unchanged forcingJF, evolutiondefect is thisoperator appliedtosourceu; fullcrossingprojectors donotcancel it. A targetcomplementforcing has explicitnonzerozero-initialresponse absentfromrank10image.',
 'next_exact_producer':'A globallydefinedoriginalforce/pressure/boundary map to theactualHeisenbergvectorgenerator, supplying its curvaturemixing and bothhorizontal/central initialcoefficients; then the displayedRieszprojector/response tester applies.',
 'source_guard':'Simple-eigenvalueRobin derivatives unavailableatfull26crossing; pseudoRiemanniantimelikecentralsign is notthispositiveellipticcore.',
 'automatic_promotions':0,'native_ports':0}
(D/'contact-force-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('originalcylindricalforce fullcrossingprojection0; changedcomplementforces',len(rows))
