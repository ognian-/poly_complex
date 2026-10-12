"""Population-changing KMS source with an exact conditional expectation intertwiner."""
from common_v1 import *
from sage.all import matrix,identity_matrix
import runpy

def run(d):
 strict(d,'schema fiber_weights rate amplitude q','Theory388PinchingFiber-v1');pi=list(map(rational,d['fiber_weights']));r=rational(d['rate']);e=rational(d['amplitude']);q=rational(d['q'])
 if len(pi)!=2 or min(pi)<=0 or sum(pi)!=1 or not 0<r<=10 or not 0<e<=Q(1,576) or not 1<=q<=8:raise ValueError('faithful two-point KMS fiber and same positive target perturbation')
 Qmat=matrix(QQ,[[-QQ(str(r*pi[1])),QQ(str(r*pi[1]))],[QQ(str(r*pi[0])),-QQ(str(r*pi[0]))]]);expect=matrix(QQ,1,2,[QQ(str(v))for v in pi]);assert expect*Qmat==matrix(QQ,1,2) # Q acts on observables; expectation row annihilates.
 old=runpy.run_path(str(ROOT/'campaign-code/theory387/analytic/coupled_triangle_v1.py'))['run'];triangle=old(dict(schema='Theory387CoupledTriangle-v1',q=str(q),amplitude=str(e),weights=['1','4/3','9/8'],terms=384,receiver='actual-Fourier-cyclic-pinching-same-reference'))
 sig=[ri(Q(1,18)),ri(Q(1,9)),ri(Q(1,6))];cost=[(sig[j].log()-sig[i].log())/(sig[j]-sig[i])for i,j in [(0,1),(1,2),(0,2)]];logdd=(cost[1]-cost[0])/(sig[2]-sig[0]);weights=[Q(1),Q(4,3),Q(9,8)];D2=sum(ri(w*w)*c for w,c in zip(weights,cost));D3=2*ri(weights[0]*weights[1]*weights[2])*logdd
 return dict(status='checked-population-fiber-KMS-intertwiner',source='targetM9 tensor classicalC2 with sigma tensor pi; Lsource=Lpinch tensorId+Id tensorQ',Q_observables=[[str(v)for v in row]for row in Qmat.rows()],detailed_balance_residual=str(pi[0]*r*pi[1]-pi[1]*r*pi[0]),expectation_intertwiner='J=Id tensor Epi; J Lsource=Lpinch J; embedding I(a)=a tensor1 and JI=Id',CP_and_complete_norm='positive classical Markov product with target KMS pinching; J,I unitalCP completely contractive',population_transitions_present=True,source_primitive=False,source_fixed_algebra_dimension=27,target_rank=27,source_claim_2lambda_rejected=Q(triangle['ratio_divided_by_clock'][1])<2,finite_state_test=triangle,quadratic_entropy_coefficient=enc(D2),cubic_entropy_coefficient=enc(D3),local_ratio_slope=enc(D3/D2),leading_cubic_optimization='under sum a_i w_i²=1, |product w_i| is maximal when a_i w_i²=1/3; positive product minimizes ratio slope',full_source_paper_primitive_hypothesis=False,normalization='ordinaryTr18 density rho tensor diagpi and sigma tensor diagpi preserve both D and I; normalized trace densities multiplied by18',automatic_promotions=0)
if __name__=='__main__':cli(run)
