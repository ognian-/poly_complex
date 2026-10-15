from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;old=json.load(open('campaign-code/theory417/analytic/observer-uniform-bound-output-v2.json'));N=QQ(old['preconditioner_norm_upper']);H=QQ(old['rounded_bound']);K=16*N*H;radius=1/(2*K);q=K*radius;image=radius*(1-q);oldimage=QQ(old['certified_observation_preconditioned_radius']);assert image>oldimage
rows=[]
for tol in [QQ(1)/10**12,QQ(1)/10**15,QQ(1)/10**20]:
 eta=tol*(1-q)/(2*N);bound=N*eta/(1-q);assert bound==tol/2
 rows.append({'parameter_error_target':str(tol),'observation_infty_error':str(eta),'noise_contribution_bound':str(bound),'remaining_budget':'the other half is reserved for computed residual, Jacobian enclosure and center uncertainty'})
out={'schema':'Theory418OriginalObserverNoiseBudget-v1','status':'PASS','actual_receiver':old['actual_receiver'],'uniform_hessian_input':old['uniform_Hessian_entry_bound'],'optimized_parameter_radius':str(radius),'contraction':str(q),'maximal_preconditioned_observation_radius_from_this_envelope':str(image),'previous_observation_radius':str(oldimage),'gain_factor':str(image/oldimage),'proof':'WithK=16NH, certifiedimage radiusr(1-Kr) ismaximized atr=1/(2K). Choosingq=1/2 yields inverseLipschitz atmost2N. For observationnoiseeta and a certifiediterationresidualzeta, parametererror<=N*eta/(1-q)+zeta/(1-q).','noise_budgets':rows,'hostile':'Requestedaccuracy below2N timesunresolvedobservationerror cannot be certifiedby this bound; arbitrarycomputed digitsdo not removeinputuncertainty.','remaining':['global81chart image selection','actualdensityFisher/RKHS comparison','period/rank24inverse is a different receiver and lacksitsactualP'],'automatic_promotions':0,'native_composable':False}
(D/'observer-noise-budget-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS optimizedactualobserver image and precisionnoisebudget')
