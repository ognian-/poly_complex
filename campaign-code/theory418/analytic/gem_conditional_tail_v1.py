from sage.all import *
from pathlib import Path
import importlib.util,json
D=Path(__file__).parent;spec=importlib.util.spec_from_file_location('pref','campaign-code/theory417/analytic/gamma_gem_prefix_v2.py');pref=importlib.util.module_from_spec(spec);spec.loader.exec_module(pref);R=pref.R

def evaluate(z,eps):
 out=pref.evaluate(z);eps=QQ(eps);alpha=QQ(z['u'])/2;p=QQ(1)/4
 if eps<=0:raise ValueError('positive absolute tail tolerance required')
 Ghi=QQ(out['gamma_quantile_interval'][1]);stick=R(QQ(out['residual_stick_interval'][0])).union(R(QQ(out['residual_stick_interval'][1])));Zlo,Zhi=map(QQ,out['finite_Zn_interval']);C=R(alpha+1).gamma()*R(p).gamma()/R(alpha+p).gamma()*R(QQ(3)/4)**p*R(1-2*p).gamma();prob=C*(R(Ghi)*stick/eps)**p
 S,slo,shi=pref.uniform(z['prefixes']['selection']);a=QQ(z['selection_shape']);pl=pref.cdf(a,Zlo);ph=pref.cdf(a,Zhi+eps)
 decision='ALMOST_SURE_ACCEPT'if shi<pl.lower()else'REJECT_EXCEPT_TAIL_EVENT'if slo>ph.upper()else'UNRESOLVED'
 return {'prefix_request':z,'finite_prefix_output':out,'tail_tolerance':str(eps),'conditional_failure_bound':str(prob),'conditional_failure_upper':str(prob.upper()),'moment_constant':str(C),'decision':decision,'upper_selected_probability_with_tail':str(ph),'conditional_premise':'Unrevealed future V/X streams remain independent with original laws, conditional on exactlythese namedfiniteprefixes; revealedprefixes alone do not prove independence.'}
def bits(v,N=32):return format(floor(QQ(v)*2**N),f'0{N}b')
rows=[]
for n in [3,5,8]:
 names={'G':bits(QQ(1)/10),'selection':bits(QQ(999999)/1000000)}
 for i in range(n):names[f'V{i}']=bits(QQ(1)/2**20);names[f'X{i}']=bits(QQ(1)/100)
 z={'schema':'Theory417GammaGEMPrefixRequest-v1','receiver':'original-continuous-Gamma-GEM-with-external-iid-premise','u':'3','selection_shape':'3/2','terms':n,'prefixes':names};row=evaluate(z,QQ(1)/1000);rows.append(row);assert row['decision']=='REJECT_EXCEPT_TAIL_EVENT';print('PASS conditionaltail',n,row['conditional_failure_bound'],flush=True)
assert R(rows[2]['conditional_failure_bound']).upper()<QQ(1)/10**6
out={'schema':'Theory418ActualGammaGEMConditionalTail-v1','status':'PASS','cases':rows,'proof':'After n terms, Z-Zn=G Rn Mprime, where future GEMmean Mprime has samealpha and independentfuturemarks. For0<p<1/2, subadditivity gives E Mprime^p<=Gamma(alpha+1)Gamma(p)/Gamma(alpha+p)*(3/4)^p Gamma(1-2p). Condition on namedprefixes and apply Markov withGupper,Rnupper. GammaCDF monotonicity transfers the highprobabilitytail enclosure to selection.','hostile':'A residualstickalone without markmoment or undeclaredfutureiid cannot produce this guarantee; absolute deterministictail bound remainsunavailable.','remaining':['nativepredictablemulti-stream sourcecontract','almostsureinfinitecomputable-real limit','singlephysicalclock','uniformcostoverallprefixes'],'source_mechanism':'Gamma/GEM sizebiased stickmoment and conditionalfractionalMarkov, adapted to actual nonintegeralpha prefixes','automatic_promotions':0,'native_composable':False}
(D/'gem-conditional-tail-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
