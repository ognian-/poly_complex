"""Connected conservative singular receiver retaining AF modes with an explicit trace change."""
from pathlib import Path
from fractions import Fraction as Q
import json
D=Path(__file__).parent
rows=[]
for groups in [[(1,2),(4,3)],[(1,2),(9,5),(25,8)],[(4,3),(16,6),(64,12),(256,24)]]:
 out=[]
 for j,(lam,mult)in enumerate(groups,1):
  out.append({'lambda':str(lam),'original_multiplicity':mult,'edges':mult+1,'length':'pi/(2sqrt('+str(lam)+'))','total_speed_mass':str(Q(1,2**j)),'per_edge_speed_weight':'2sqrt('+str(lam)+')/('+str(2**j*(mult+1))+'pi)','antisymmetric_dimension':mult,'odd_harmonic_eigenvalues':[str(lam*(2*k+1)**2)for k in range(4)]})
 rows.append({'groups':out,'common_hub':True,'Neumann_outer_ends':True,'weighted_Kirchhoff_hub':True,'zero_mode_count':1,'positive_original_modes_retained':True,'additional_odd_harmonics_and_radial_modes':True})
out={'schema':'Theory400ConnectedConservativeStar-v1','tests':[64,52,34,62],'changed_finite_receivers':rows,
 'infinite_receiver':'For eachpositiveAFlevelLambda_j withmultiplicitym_j, take m_j+1 legs oflengthL_j=pi/(2sqrtLambda_j), joinallatonehub anduseNeumannouterends. Assigngroup speedmass2^-j, so per-leg weightw_j=2^-j/((m_j+1)L_j) multiplies bothenergyandL2speed. Stateisthe resultingprobabilitymeasure.',
 'closed_form':'Q=sum_j,l w_j integral|fprime|² onfunctionswithfiniteenergyandsamehubtrace; eachlegH1. A fixedleg controls thecommontrace in formnorm, so thedomain isclosed. Constantsaretheonlyzeromodes sinceQ=0forces eachlegconstant andhubidentificationequatesthem. Compactness followsL_j->0 andsummablespeedtails by|f(x)-f(0)|²<=x integral|fprime|².',
 'spectrum':'The sum-zero amplitudes among m_j+1 equallegs form m_j-dimensionalreducingsectorwithDirichlethub/Neumannend eigenvalues(2k+1)²Lambda_j. Itsfirstmodeisexactlythe originalpositivelevel withmultiplicitym_j. Symmetricradialsectorscouplethroughthehub andsupplyextramodes; fulltraceisnotoriginal.',
 'trace_lower_bound':'Tr exp(-tA)>=1+sum_j m_j sum_(k>=0) exp(-t(2k+1)²Lambda_j). Inparticular thechangedtrace exceeds1+originalpositiveheat byatleastsum_j m_j exp(-9tLambda_j). No zero-modeorprobabilityweightremoves thatdefect.',
 'finite_secular':'Awayfromcos(kL_j)=0, symmetricradial eigenvalues obeysum_j(m_j+1)w_j tan(kL_j)=0. Polesrequireseparate amplitudeconstraints; neverdividebycosataneigenvalue.',
 'authority':'Written singularweightedmetricgraphconstruction withfiniteexactlabels; rootirregularAFtheoremremainsexternaloperand. Not an isospectral nativePF ororiginalphysical map.',
 'remaining':'Actualoriginalstate/GNSmarkedcoreintertwiner; fullradialtrace,zetaandgeometricregularityofthischangedconnectedreceiver.',
 'automatic_promotions':0,'native_ports':0}
(D/'connected-star-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(len(rows),'connected finite families; changed trace strictly positive')
