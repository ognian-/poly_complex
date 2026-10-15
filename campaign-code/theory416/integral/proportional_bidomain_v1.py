from sage.all import *
from pathlib import Path
import json,sys
D=Path(__file__).parent;sys.path.insert(0,'apoly');import theory345_overlap as C
# Product vertex ordering is explicitly related to the actual cubical labels.
verts=[C.decode_cell(0,j)[0]for j in range(81)];idx={tuple(v):j for j,v in enumerate(verts)};a=[QQ(1),QQ(1)/4,QQ(1),QQ(1)/4];Li=matrix(QQ,81)
for j,v in enumerate(verts):
 for k in range(4):
  for sg in[-1,1]:z=list(v);z[k]=(z[k]+sg)%3;i=idx[tuple(z)];Li[j,j]+=a[k];Li[j,i]-=a[k]
Pi=matrix(QQ,81,81,[QQ(1)/81]*81**2);Le=Li;B=Li*(Li+Le+Pi).inverse()*Le;assert B==Li/2 and B*vector(QQ,[1]*81)==0
# tau=8log2 gives exp(-3 a_j tau/2)=2^(-12a_j).
q=[QQ(2)**(-12*z)for z in a];T=matrix(QQ,81,lambda i,j:prod((QQ(1)/3+q[k]*(QQ(2)/3 if verts[i][k]==verts[j][k]else-QQ(1)/3))for k in range(4)));assert T.T==T and T*vector(QQ,[1]*81)==vector(QQ,[1]*81)and min(T.list())>0
m=QQ(2)**(-20);Ch=matrix(QQ,81,lambda i,j:T[i,i]if i==j else m);assert Ch.is_positive_definite()
# Restriction to diagonal density matrices is exactly the classical process; tensor2 retains trace.
p=vector(QQ,[QQ(2)/81 if i<40 else QQ(1)/81 for i in range(81)]);p=p/sum(p);outp=T*p;assert sum(outp)==1 and min(outp)>0
F=matrix(QQ,81,lambda i,j:QQ(1)if (i,j)==(0,1)else 0);assert F.trace()==0
out={'schema':'Theory416ProportionalActualBidomainQuantumLift-v1','status':'PASS','automatic_promotions':0,'actual_vertex_coordinates':verts,'axis_resistances':[1,4,1,4],'intracellular_and_extracellular_conductance':list(map(str,a)),'bidomain_identity':'Li=Le =>B=Li/2; actualsame81graph with anisotropicinversemetric diag(1,4,1,4)/9 and specifiedtau_complex=2i.','Markov_generator_minusB':list(map(list,(-B).rows())),'quantum_generator':'L(A)=sum_(i!=j) qij (Eji A Eij -1/2(Ejj A+A Ejj)), qij=-Bij>=0. Diagonal is -B and off-diagonal matrix units decay at rate sum a_j=5/2.','retained_state':'normalizedtrace onM81; embedding classicalf->diag(f), andM81->M162 byA->A tensorI2; bothunital andstatepreserving. This is a named finite-matrix receiver, not a PF/H physical comparison.','sample_clock':'tau=8log2, explicit mathematical clock; originalphysicalclock not identified','sample_kernel81':list(map(list,T.rows())),'offdiagonal_coherence_factor':str(m),'Choi_small_block81':list(map(list,Ch.rows())),'Choi_certificate':'Other Choi entries are nonnegative diagonal Kij fori!=j. The |ii>block is(Kii-m)I+mJ withKii>m>0. Thus exactsample mapisCPTP andunital; generator argument establishes alltime semigroup.','positive_changed_density':list(map(str,p)),'output_density':list(map(str,outp)),'hostile':'Keeping extracellularuniform while usingthese anisotropicintracellularconductances violates the completedaxisratio criterion; thatchangedoperator has no alltime coordinateMarkov/UCP diagonalrestriction. OriginalnoncommutingB remainsdistinct.','remaining':'OriginalWork2complexperiod,requestedPF/Hstate,physicalclock,arbitrarynonaxisfamilies,andmark-preservingfull-domaincablecomparison. No automaticnative service.'}
(D/'proportional-bidomain-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print('PASS actualanisotropicproportionalbidomain exact81sample quantumChoi stateM162')
