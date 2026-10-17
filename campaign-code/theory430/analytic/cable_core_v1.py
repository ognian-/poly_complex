"""Nested edgewise affine form core and convergent retained cable resolvents."""
from sage.all import *
from pathlib import Path
import json
from service_common_v1 import run,rational,pin
inp=Path('campaign-code/theory414/analytic/cable-labels-output-v1.json');data=json.load(open(inp));ells=list(map(QQ,data['lengths']))
def local(ell,N):
 M=matrix(QQ,N+1);S=matrix(QQ,N+1);Vlo=matrix(QQ,N+1);Vhi=matrix(QQ,N+1);h=ell/N
 for j in range(N):
  mm=h/6*matrix(QQ,[[2,1],[1,2]]);ss=1/h*matrix(QQ,[[1,-1],[-1,1]]);l=j*h;r=(j+1)*h;wl=QQ(1)/4-1/(4*(1+l)**2);wr=QQ(1)/4-1/(4*(1+r)**2)
  for a in range(2):
   for b in range(2):M[j+a,j+b]+=mm[a,b];S[j+a,j+b]+=ss[a,b];Vlo[j+a,j+b]+=wl*mm[a,b];Vhi[j+a,j+b]+=wr*mm[a,b]
 return M,S,Vlo,Vhi
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','level','laplace_parameter','retained_vertex'}or z['schema']!='Theory430CableCoreRequest-v1'or z['receiver']!='actual324-full-cable-edgewise-H1-form-core':raise ValueError('exact fullcable form receiver required')
 n=z['level'];v=z['retained_vertex'];s=rational(z['laplace_parameter'],QQ,QQ(1)/2,4)
 if type(n)is not int or not 1<=n<=4 or type(v)is not int or not 0<=v<81:raise ValueError('level1..4 andactualvertexrequired')
 N=2**n;rows=[]
 for ell in sorted(set(ells)):
  M,S,L,U=local(ell,N);Mf,Sf,Lf,Uf=local(ell,2*N);P=matrix(QQ,2*N+1,N+1)
  for j in range(N+1):P[2*j,j]=1
  for j in range(N):P[2*j+1,j]=P[2*j+1,j+1]=QQ(1)/2
  assert P.transpose()*Mf*P==M and P.transpose()*Sf*P==S
  assert (P.transpose()*Lf*P-L).is_positive_semidefinite()and(U-P.transpose()*Uf*P).is_positive_semidefinite()
  eps=ell/(2*N);assert (eps*M-(U-L)).is_positive_semidefinite()
  assert (S+L+s*M).is_positive_definite()
  rows.append(dict(length=str(ell),old_dimension=N+1,new_dimension=2*N+1,exact_mass_and_stiffness_prolongation=True,potential_lower_monotone=True,potential_upper_monotone=True,potential_form_error_relative_L2=str(eps),resolvent_sandwich_operator_error_at_most=str(eps/(s*s))))
 D=matrix(QQ,81,324*(N+1),sparse=True);U=matrix(QQ,324*(N+1),324,sparse=True);B=matrix(QQ,81,324,sparse=True)
 for e,(i,j)in enumerate(zip(data['edge_starts'],data['edge_ends'])):
  D[i,e*(N+1)]=-1;D[j,e*(N+1)+N]=1;B[i,e]=-1;B[j,e]=1
  for k in range(N+1):U[e*(N+1)+k,e]=1
 assert D*U==B
 assert all(sum(1 for a in D.row(i)if a)!=0 for i in range(81))
 P=[e for e in range(324)if data['edge_starts'][e]==v]
 return dict(schema='Theory430CableCoreOutput-v1',status='PASS',request=z,full_space_dimension=324*(N+1),retained_edges=P,actual81_by324_incidence_recovered_exactly=True,constant_embedding_vertex_form_identity='U^T D^T D U=B^T B',local_exact_controls=rows,form='a(f)=sum_edges int(|fprime|²+W_e|f|²)+sum_vertices|sum_incident signed f_e(v)|²; domain directsum H1(0,ell_e),W=1/4-1/[4(1+x)²].',core_theorem='V_n=edgewise continuousP1 ondyadicmesh,withindependent endpoint valuesperedge. V_n nested andunion dense inthefullformnorm by1D H1interpolation/density andcontinuous endpointtrace. Thus Galerkinresolvents extended byL2projection converge stronglyto(Hplus+s)^-1 for every s>0.',retained_memory_theorem='For fixedL2orthogonal projectionP ontofourretainededgeconstants, P R_n(s) P -> P(Hplus+s)^-1P inoperatornorm becauseP hasfiniterank. ExactfiniteSchurelimination mustretainallQinitialdata; itconverges inthisLaplace-resolventsense. No time-domainkernelrate ornaivememoryless generator isasserted.',potential_bound='Wprime=1/[2(1+x)^3]<=1/2. Cellwise rationalleft/rightpotentialforms sandwich exactW anddiffer byatmost hmax/2 timesL2norm². Thisapproximationerror tendszero anddoesnot replace spatialGalerkinerror.',source=pin('../poly-assist/sources/arxiv/2609.28986v1/source/Kahler_RCD.tex'),source_mechanism='Rebuild source form-core/Gram-energy approximation strategy on literal compact cable; singularKahler/RCD hypothesesnot imported.',remaining='QuantitativefullGalerkin/time-domainmemoryerror, nonorthantcone, exactPF/Work2stateenergyintertwiner andphysicalclock remain.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
