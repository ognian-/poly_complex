"""Trace-preserving renormalization of the actual noncommuting PF source adapter."""
from sage.all import *
from pathlib import Path
import json,importlib.util
from service_common_v1 import pin
sp=importlib.util.spec_from_file_location('nc','campaign-code/theory428/analytic/noncentral_entropy_v1.py');nc=importlib.util.module_from_spec(sp);sp.loader.exec_module(nc);R=RealBallField(192)
rows=[]
for i,j,e,t,p in [(0,40,QQ(1)/3,QQ(2),QQ(1)/2),(2,42,QQ(1)/4,QQ(3),QQ(1)/3)]:
 a=AA(nc.pi[i]);b=AA(nc.pi[j]);A=diagonal_matrix(AA,[a,b]);v=vector(AA,[AA(2).sqrt()/2]*2);w=A*v;B=w.column()*w.row();M=matrix(AA,[[a,e*(a*b).sqrt()],[e*(a*b).sqrt(),b]]);beta=B.trace();al=min(a,b);m=al*al*(1/a+1/b);assert M*B!=B*M
 rest=sum(R(nc.pi[k])**p for k in range(81)if k not in[i,j]);old=rest+sum(R(z)**p for z in M.eigenvalues());new=(rest+sum(R(z)**p for z in(M+t*B).eigenvalues()))/R(1+t*beta)**p;lower=(old+R(m+t*al*al)**p-R(m)**p)/R(1+t*beta)**p;assert(new-lower).lower()>0
 # Renormalization preserves trace but changes the PF head marginal.
 assert (M+t*B).trace()+1-M.trace()==1+t*beta
 rows.append(dict(pair=[i,j],trace_before='1',trace_after='1',power=str(p),step=str(t),old_trace_power=str(old),renormalized_trace_power=str(new),proved_renormalized_lower=str(lower),strict_gap=str(new-lower),head_marginal_changed=True,conditional_NPT_marginal_preserved=False))
out=dict(schema='Theory429RenormalizedActualPFTracePower-v1',status='PASS',source=pin('../poly-assist/sources/arxiv/2609.28447/source/sections/06_supporting_proofs.tex'),rows=rows,formula='For the full trace-one PF density rho with a noncommuting2x2 block M, rho_t=(rho+t*bb*)/(1+t*beta), beta=||b||². Tr(rho_t^p)>=[Tr(rho^p)+(m+t*alpha²)^p-m^p]/(1+t*beta)^p.',guard='Trace is now preserved, but the original conditional head/marginal and reference are not. This source bound is a Renyi/regularization operand, not an NPT quotient derivative or an entropy monotonicity theorem.',remaining='Impose actual conditional-marginal preservation or derive the correct relative-entropy denominator before using this mechanism in the NPT frontier.',automatic_promotions=0)
Path('campaign-code/theory429/analytic/trace-power-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS2trace-preserving noncommuting source instances')
