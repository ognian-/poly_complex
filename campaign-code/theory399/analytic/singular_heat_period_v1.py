"""An eligible noncompact heat carrier and a closed geometric Gamma period."""
from pathlib import Path
from sage.all import QQ,RealIntervalField
import json,hashlib,math
D=Path(__file__).parent;R=RealIntervalField(220);enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
old=json.load(open('campaign-code/theory398/analytic/contact-beta-output-v1.json'));period=R(*map(QQ,old['K3_period']['product_enclosure']));real=6*period;imag=2*R(3).sqrt()*period
checks=[]
for scale in [QQ(4),QQ(26)/5,QQ(46)/5,QQ(26)/5*6-QQ(6)/5]:
 length=R.pi()/R(scale).sqrt()
 eigen=[(R.pi()*j/length)**2 for j in range(1,5)]
 assert all(x.overlaps(R(j*j*scale))for j,x in enumerate(eigen,1))
 checks.append({'base_eigenvalue':str(scale),'interval_length':enc(length),'first_four_eigenvalues':[enc(x)for x in eigen]})
out={'schema':'Theory399SingularHeatAndClosedK3Period-v1','tests':[64,52,59],
 'geometric_receiver':'For every positive eigenvalueLambda and integer multiplicitym of the actual shiftedAFHilbert operator, take m disjointopenintervals oflengthpi/sqrtLambda with Dirichlet endpoints. Their countable disjointunion is a noncompact one-dimensionalmetricgraph with killedheat andinfinite total length.',
 'spectrum':'Each interval contributes j²Lambda forj>=1. Therefore zeta_cable(s)=zeta_Riemann(2s)*zeta_AF(s) forRe(s)>2 by absoluteconvergence. It is a changed spectrum, not isospectrality.',
 'logperiodic':'The actual leading verticalpole lattice atRe(s)=2 persists becausezeta_Riemann(2s) has nozeros forRe(2s)>1. Hence a genuine noncompact geometricheat carrier can retain logperiodic leading behavior. Smoothclosed ellipticWeyl obstruction doesnot apply.',
 'trace_guard':'Dirichletheat is positive/subMarkov but notconservative. Changing eachinterval toNeumann introduces infinitelymanyzero modes and infiniteHilberttrace at everyt>0. Probabilityweighting intervalmeasures givesunitarily equivalentL2Laplace spectra, so it doesnot erasezero-mode divergence.',
 'new_spectral_checks':checks,
 'closed_cycle':{'C':'z^6=P5(t), gamma_C:t0->1 onpositivez; bothendpoints z=0 arefixedby sigma_C:z->zeta6z. delta_C=(1-sigma_C)gamma_C isintegralclosed.', 'D':'v²=1-r^6, gamma_D:r-1->1 onpositivev; bothendpoints arehyperellipticbranchpoints. delta_D=(1-tau_v)gamma_D isintegralclosed.', 'map':'Actual polynomialcover(t,z;r,v)->(t,u=zr,w=z³v) to the literalK3. Theproduct compactcycle meets no infinitybasepoint, so its pushforward isintegral.', 'period_factor':'4(1-zeta6^-2)=(6+2i sqrt3) times the retainedpositivebranch product.', 'real_interval':enc(real),'imaginary_interval':enc(imag),'quotient_guard':'The simultaneous involution quotient hasdegree2; pushingtheintegralcycle forward remainsintegral. Do notdivide it by2 withouta primitivityproof.', 'Hodge_guard':'Thiscycle hasnonzero holomorphic2formperiod. It is notitself an algebraic(1,1)cycle. Thealgebraic productcorrespondence and its2/3normalization are separate geometricproducer operands.'},
 'authority':'Written spectral/directsum proof and certified period from the actual closed deckcycles; no probabilitylaw, PFstate, physicalclock, prescribedHodgeclass or nativecompiler identification.',
 'automatic_promotions':0,'native_composition':False}
(D/'singular-heat-period-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('closedcomplexperiod',real,imag)
