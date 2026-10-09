"""Exact modal identities for a declared Grushin Friedrichs operator."""
import sympy as sp
from theory257_adjudication import ROOT,install,json_data,file_sha

def modal(n,k):
    if type(n) is not int or n==0 or type(k) is not int or k<0:
        raise ValueError('nonzero integer Fourier mode and nonnegative Hermite index')
    x=sp.Symbol('x',real=True);m=abs(n)
    f=sp.hermite(k,sp.sqrt(m)*x)*sp.exp(-m*x*x/2)
    eigen=m*(2*k+1)
    assert sp.simplify(-sp.diff(f,x,2)+m*m*x*x*f-eigen*f)==0
    return {'fourier_mode':n,'Hermite_index':k,'eigenvalue':eigen,'Hermite_polynomial':str(sp.hermite(k,sp.sqrt(m)*x))}

def certificate():
    modes=[modal(n,k) for n in (-3,-2,-1,1,2,3) for k in range(5)]
    eig=[]
    for lam in range(1,17):
        pairs=[(n,(lam//n-1)//2) for n in range(1,lam+1) if lam%n==0 and (lam//n)%2]
        eig.append({'eigenvalue':lam,'multiplicity':2*len(pairs),'positive_modes':pairs})
    return {'schema':'Theory315GrushinSpectral-v1','modes':modes,'initial_mean_zero_spectrum':eig,
      'operator':'L_epsilon=-d_x^2-(x^2+epsilon^2)d_y^2 on R x (R/2piZ)',
      'measure':'dx dy/(2pi)','domain':'Friedrichs extension of closure of form ||d_x f||²+||x d_y f||²+epsilon²||d_y f||² on C_c-infinity',
      'mode_zero':'free real-line Laplacian, continuous spectrum [0,infinity), unchanged by epsilon',
      'mean_zero_modes':'orthogonal Fourier modes n!=0; Hermite eigenvalue |n|(2k+1)+epsilon²n²',
      'mean_zero_heat_trace':'2 sum_(n>=1) exp(-s*n-s*epsilon²*n²)/(1-exp(-2*s*n))',
      'norm_resolvent_bound':'||(L_epsilon+1)^-1-(L_0+1)^-1|| <= epsilon²',
      'guards':['full-cylinder heat trace infinite; do not omit n=0 silently','fixed measure and periodic y, no compact x boundary','linear operator limit, not Ricci convergence or Hodge producer'],
      'automatic_promotions':0}

if __name__=='__main__':
    out=certificate();out['producer']={'path':'apoly/theory315_filtered.py','sha256':file_sha(ROOT/'apoly/theory315_filtered.py')}
    install('theory315-filtered.json',json_data(out));print('PASS30 exact Grushin modal equations and declared operator domains')
