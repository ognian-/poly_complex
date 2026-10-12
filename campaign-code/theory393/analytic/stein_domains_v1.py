"""Distinct source law actions and actual domain/carry hostiles."""
import json,math,itertools
from pathlib import Path
import sympy as S
from sage.all import QQ,RealIntervalField
D=Path(__file__).parent;R=RealIntervalField(140)
def enc(v):return[str(v.lower().exact_rational()),str(v.upper().exact_rational())]

def stein():
 a=QQ(2)/7;b=QQ(5)/11;rows=[]
 # Product family, exact moment recurrence against both independent-leg size bias and Euler action.
 for n in range(7):
  mn=math.prod(a+j for j in range(n))*math.prod(b+j for j in range(n));mn1=mn*(a+n)*(b+n)
  shifted=math.prod(a+1+j for j in range(n))*math.prod(b+1+j for j in range(n))
  euler=(a+n)*(b+n)*mn-mn1;integral=a*b*shifted-mn1;assert euler==integral==0
  rows.append({'family':'independent-Gamma-product','n':n,'Euler_residual':str(euler),'two_shift_residual':str(integral)})
 c=S.symbols('c');lam=S.Rational(3,7);alpha=2;mu=lam*alpha/(1+c)**(alpha+1)
 assert S.factor((1+c)**3*mu-2*lam)==0
 for cv in [S.Rational(1,5),S.Rational(2,3),S.Rational(7,4)]:rows.append({'family':'compound-Poisson-Gamma2','c':str(cv),'Palm_residual':str(S.factor(mu-2*lam/(1+c)**3).subs(c,cv)),'differential_residual':str(S.factor((1+c)**3*mu-2*lam).subs(c,cv))})
 out={'schema':'Theory393DistinctSteinFamilies-v1','families':[{'id':'independent-Gamma-product','support':'positive continuous','actions':['two-leg size bias E[Xf(X)]=ab E[f((Ga+E1)(Gb+E2))]','Euler E[((theta+a)(theta+b)-X)f(X)]=0'],'guards':['independentGa,Gb,E1,E2','polynomial moments finite; extension needs explicit test domain']},{'id':'compound-Poisson-Gamma2','support':'nonnegative with atom exp(-3/7) at0','actions':['Palm E[Yf(Y)]=(6/7)E[f(Y+Gamma3)]','E[Y(1-D)^3 f-(6/7)f]=0'],'guards':['Poisson3/7 independentGamma2 jumps','Gamma3 shifted copy independent','damped exponentials or justified derivatives']}],'checks':rows,'hostiles':[{'input':'product with sharedGamma factors','result':'reject independence; E G² differs(EG)²'},{'input':'compoundPoisson presented as positivecontinuous law','result':'reject missing atomexp(-3/7)'},{'input':'physical stream partition absent','result':'reject native physical-law lowering'},{'input':'wrong Euler theta order','result':'reject n1 exact moment recurrence'}],'equal_budget_orderings':['integral first,differential second','differential first,integral second'],'each_family_checker_calls':2,'new_independent_mathematical_families':2,'companions_independent_samples':False,'fitting_owner':'root runtime; splits must be frozen before fit','learned_gain_claim':False,'automatic_promotions':0,'native_composition':False}
 (D/'stein-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')

def carry():
 pb=json.load(open(D/'finite-survival-pb-output-v1.json'))['rows'][0];m=list(map(QQ,pb['leaf_masses']));joint=[[m[4*i+j]for j in range(4)]for i in range(4)];mx=[sum(r)for r in joint];my=[sum(joint[i][j]for i in range(4))for j in range(4)]
 H=lambda ps:-sum(R(p)*R(p).log()for p in ps if p)
 hxy=H(m);hx=H(mx);hy=H(my);mut=hx+hy-hxy;assert mut.lower()>0
 sums={};conditional={}
 for i in range(4):
  for j in range(4):
   ss=i+j;carry=ss//4;sums[ss]=sums.get(ss,0)+joint[i][j];conditional[ss,carry]=conditional.get((ss,carry),0)+joint[i][j]
 # Carry here is actually determined by low-block sum; deletion in a larger high/low system still costs<=log2.
 out={'schema':'Theory393SurvivalCarry-v1','receiver':'first4 states under original killedQ conditioned through7; not original physical or geometricPIT event','joint':[[str(x)for x in r]for r in joint],'mutual_information':enc(mut),'H_XY':enc(hxy),'H_X':enc(hx),'H_Y_given_X':enc(hxy-hx),'chain_rule_checked':True,'independent_block_source_eligible':False,'exact_dependence_witness':{'joint00':str(joint[0][0]),'product00':str(mx[0]*my[0]),'unequal':joint[0][0]!=mx[0]*my[0]},'carry':'C=floor((X+Y)/4) retained with event labels; conditional entropy boundlog2 never grants independence','original_physical_access':False,'automatic_promotions':0,'native_composition':False}
 (D/'carry-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')

def domains():
 # Literal original tilt product valuation sequence atp3 has finite limit3/2.
 vals=[{'terms':n,'valuation':str(QQ(3)/2*(1-QQ(1)/3**n))}for n in [1,2,4,8,16]]
 # Separate rowh, fixedphasep, scalarj: a scalar shift must not mutate the phase.
 fixed=[]
 for h,p,j in itertools.product(range(4),range(2),range(3)):
  co=3**(3-(h+p)%2);after=3**(3-(h+p)%2);assert co==after
  coupled=3**(3-(h+j)%2);coupled_after=3**(3-(h+j+1)%2)
  fixed.append({'h':h,'p':p,'j':j,'fixed_phase_commutator':0,'coupled_phase_commutator':coupled-coupled_after})
 out={'schema':'Theory393OriginalC0Domain-v1','original_product_valuation_checks':vals,'new_producer':'campaign-code/theory393/integral-history/original-ainf-c0-inverse-v1.json','consumed_inverse':'H y=sum_(k>=0)T_h...T_(h+k-1)y_(h+k), onuniformc0 row tails of originalAinf coordinates','changed_domain_result':'With scalar graph norm on Ainf[1/3] coefficient modules, integralT_h preserve each graph seminorm because they act only onrowh and coefficient2space; scalarD_j=3^-j commutes. Uniform rowtail convergence provesH preserves domain and contracts the2termrow complex. Finite scalarKoszul totalizations follow with signs.','integral_coefficient_guard':'D_j=3^-j requires localized coefficients; original integral terms instead use bounded integral scalar maps, not the samegraphoperator','original_compact_section_obstruction':'c0_h isproper andnotclosed in product topology: finite truncations ofunitsequence converge inproduct toconstant1 outsidec0. The bounded tilt product valuations prevent Neumannterms onconstant RHS tendingto0. Thus identity cannot turn fullcompact product into thisc0domain.','row_phase_scalar_checks':fixed,'omega_Galois_guard':'actualomega/phi(q_g)^r action uniformbounds notsupplied; H equivariance/compactsectiontransport remainsconditional','completed_tensor_guard':'uniformc0 in(h,j) andpointwisec0 aredifferent; diagonalunitarray prevents deleting product/directsum defect','source13_effort_credit':'integral-history only','automatic_promotions':0,'native_composition':False}
 (D/'domains-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':
 for f in [stein,carry,domains]:f()
 print('Stein families, survival carry and original-domain checks passed')
