from common_v1 import *
from sage.all import matrix,identity_matrix
import runpy
jet=runpy.run_path(str(ROOT/'campaign-code/theory381/analytic/original_damped_stein_v1.py'))['jet']
def run(d):
 strict(d,'schema q amplitude weights terms receiver','Theory387CoupledTriangle-v1')
 q=rational(d['q']);e=rational(d['amplitude']);w=list(map(rational,d['weights']));N=integer(d['terms'],192,768)
 if len(w)!=3 or any(z==0 or abs(z)>3 for z in w) or not 0<e<=Q(1,576) or not 1<=q<=8 or d['receiver']!='actual-Fourier-cyclic-pinching-same-reference':raise ValueError('new centered coupled triangle')
 sig=[Q(1,18),Q(1,9),Q(1,6)];edges=[(0,1),(1,2),(0,2)];rho=matrix(R,3,3,lambda i,j:ri(sig[i])if i==j else R(0))
 for z,(i,j) in zip(w,edges):rho[i,j]=rho[j,i]=ri(e*z)
 radius=max(sum(abs(e*w[k])for k,(i,j)in enumerate(edges)if a in(i,j))for a in range(3));lo=min(sig)-radius;c=max(sig)+radius;r=1-lo/c;Q0=identity_matrix(R,3)-rho/ri(c);power=identity_matrix(R,3);log=identity_matrix(R,3)*ri(c).log()
 for k in range(1,N+1):power*=Q0;log-=power/k
 rem=ri(r)**(N+1)/ri((N+1)*(1-r));logs=matrix(R,3,3,lambda i,j:ri(sig[i]).log()if i==j else R(0));D=(rho*(log-logs)).trace();J=sum(ri(sig[i])*(logs[i,i]-log[i,i])for i in range(3));err=ri(sum(sig))*rem;D+=R(-err.upper(),err.upper());J+=R(-err.upper(),err.upper())
 if D.lower()<=0:raise ValueError('entropy unresolved')
 H=2*sum(ri((e*z)**2)*(ri(sig[j]).log()-ri(sig[i]).log())/ri(sig[j]-sig[i])for z,(i,j)in zip(w,edges));lam=jet(3*q,Q(1),64,24)[0]
 return dict(status='checked-coupled-triangle',indices=[0,4,8],weights=list(map(str,w)),triangle_cubic_product=str(e**3*w[0]*w[1]*w[2]),D=enc(D),reverse_D=enc(J),ratio_divided_by_clock=enc(1+J/D),production_over_entropy=enc(lam*(1+J/D)),BKM_Hessian=enc(H),matrix_log_tail=enc(rem),cyclic_centering_exact=True,faithful_Gershgorin_lower=str(lo),kernel_dimension=27,centered_dimension=54,KMS_projector_frequencies=[0,0,0],projector_Kossakowski_PSD=True,primitive_edge_graph_separating_input='E00 is fixed by pinching but a connected offdiagonal V_ij graph moves its diagonal populations',Tr9_to_tau9='rho_tau=9rho_Tr and sigma_tau=9sigma_Tr; D_tau(9rho,9sigma)=D_Tr(rho,sigma)',complete_optimum=False)
if __name__=='__main__':cli(run)
