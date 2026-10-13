"""Pinned literal time-five Thorin transform for new optimization and feature families."""
from sage.all import QQ,RealBallField,ComplexBallField,RealIntervalField
B=RealBallField(220);C=ComplexBallField(220);R=RealIntervalField(190);cache={}
def enc(v):v=R(v);return[str(v.lower().exact_rational()),str(v.upper().exact_rational())]
def law(c):
 c=QQ(c)
 if c in cache:return cache[c]
 cut=240;rat=QQ(3)*c/4;tol=B(2)**-190
 integ=lambda f:C.integral(f,0,cut,abs_tol=tol,rel_tol=tol).real()
 rr=integ(lambda x,analytic:(-x).exp()*(1+QQ(4)/(3*c)*x*x).log(analytic=analytic)/2).add_error(B(QQ(2)/(3*c)*(cut*cut+2*cut+2))*(-B(cut)).exp())
 psi=5*(B.euler_constant()+B(QQ(3)/4).log()/2+B(c).log()/2+rr)
 k=integ(lambda x,analytic:QQ(15)/8*(-x).exp()/(x*x+rat)).add_error(B(QQ(15)/8)/rat*(-B(cut)).exp())
 sec=integ(lambda x,analytic:QQ(45)/32*(-x).exp()/(x*x+rat)**2).add_error(B(QQ(45)/32)/rat**2*(-B(cut)).exp())
 cache[c]=(R((-psi).exp()),R(k),R(sec));return cache[c]
