from pathlib import Path
import json,subprocess,copy,importlib.util
from sage.all import QQ,matrix
from law_tools_v1 import R,B,enc,law
D=Path(__file__).parent
p={'schema':'Theory395BetaRatioRequest-v1','a':'2/7','b':'5/11','power':7,'primitives':['A','B'],'numerator':'A','denominator':['A','B'],'total':['A','B']}
rows=[]
for name,patch in [('positive',{}),('changed',{'a':'7/9','b':'11/13','power':12}),('hostile-dependency',{'total':['A','C']}),('hostile-boundary',{'power':-1}),('hostile-shape',{'a':'0'}),('hostile-bool',{'power':True})]:
 q=copy.deepcopy(p);q.update(patch);fp=D/('beta-'+name+'-input-v1.json');fp.write_text(json.dumps(q,indent=2)+'\n');run=subprocess.run(['python3',str(D/'beta_ratio_service_v1.py'),'--input',str(fp)],capture_output=True,text=True);out=json.loads(run.stdout);assert run.returncode==(0 if name in ['positive','changed'] else 2);rows.append({'name':name,'exit':run.returncode,'output':out});(D/('beta-'+name+'-output-v1.json')).write_text(run.stdout)
(D/'beta-validation-v1.json').write_text(json.dumps({'schema':'Theory395BetaValidation-v1','rows':rows,'all_pass':True},indent=2)+'\n')
cs=[QQ(1)/2,QQ(3)/4,QQ(5)/6,QQ(7)/8];ks=[law(c)[1]for c in cs]
G=matrix(R,4,4,lambda i,j:(lambda L,k,s:L*(k*k+s-(ks[i]+ks[j])*k+ks[i]*ks[j]))(*law(cs[i]+cs[j])))
assert all(G[:n,:n].det().lower()>0 for n in range(1,5))
(D/'infinite-damped-output-v1.json').write_text(json.dumps({'schema':'Theory395InfiniteDampedStein-v1','tests':[14,49],'family':'c_n=1/2+1/(n+2), n>=0; feature h_n(x)=2^(-n/2)exp(-c_n x)(x-kappa(c_n)). Include any separately listed positive c as a finite direct summand.','actual_law':'Original time-five Thorin law, mass5/2 and infinite undamped first moment retained.','uniform_bound':'c_n>=1/2 gives |x exp(-c_n x)|<=2/e and kappa(c_n)<=5, hence |h_n(x)|<=2^(-n/2)(2/e+5).','kernel':'K(x,y)=sum_n h_n(x)h_n(y) converges uniformly, is bounded positive definite, and mean feature is zero by actual damped identity. The Gram operator on l2 is trace class with trace<2(2/e+5)^2.','infinite_rank':'Distinct c_n exponentials times nonzero affine factors are linearly independent on(0,infinity); actual law has positive density. Every finite principal Gram is positive, so infinite feature rank.','source_guard':'Execute damping first; use s/(1+c s)<=1/c and finite Thorin mass for each shifted integral. The source theorem extra integral s nu(ds)<infinity is not imported. Uniform damping allows dominated l2 sums.','fresh_finite_damping':list(map(str,cs)),'Gram_principal_determinants':[enc(G[:n,:n].det())for n in range(1,5)],'independent_copy_Gram':'Zero centered mean products remains distinct from this same-copy positive Gram.','undamped_limit':'Not covered, c>=1/2 is essential. No original native Gamma stream map.','automatic_promotions':0,'native_composition':False},indent=2)+'\n')
# New near-pole probes on the actual strict prior service, not unchanged replay.
pth=Path('campaign-code/theory394/analytic/trace_service_v1.py');spec=importlib.util.spec_from_file_location('priortrace',pth);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
rows=[]
c0=R(B.euler_constant()+B(QQ(3)/4).log()/2)
for b,d,t0 in [(2,1,QQ(1)/2),(4,3,QQ(1))]:
 res=QQ(d)/b*(-c0*t0).exp()/R(4).log()
 for delta in [QQ(1)/256,-QQ(1)/1024]:
  val=mod.trace(t0+delta,0,b,45);regularized=delta*R(*map(QQ,val['real_interval']));rows.append({'b':b,'delta':str(delta),'trace':val,'scaled_trace':enc(regularized),'exact_residue_interval':enc(res),'scaled_difference':enc(regularized-res)})
(D/'near-pole-output-v1.json').write_text(json.dumps({'schema':'Theory395NearPoleTrace-v1','tests':[64],'rows':rows,'residue_formula':'(d/b) exp(-c0 t0)/log4 at t0=log(b)/log4; only n0 triangular pole term is singular there, all other terms locally analytic by previous normal convergence.','budget_extension':False,'formula_global':True,'original_state_identification':False,'automatic_promotions':0,'native_composition':False},indent=2)+'\n');print('beta exact6, infinite Gram4, nearpoles4')
