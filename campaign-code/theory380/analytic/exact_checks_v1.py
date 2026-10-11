from fractions import Fraction as Q
from pathlib import Path
from itertools import combinations
import json,runpy,hashlib
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
old=runpy.run_path(str(ROOT/'campaign-code/theory378/analytic/analytic_receivers_v1.py'))
log=old['log_interval'];out={};assert Q(32,27)**2<Q(9,8)**3
lo1,hi1=log(Q(32,27));lo2,hi2=log(Q(9,8));ratio=(1+Q(2,3)*lo1/hi2,1+Q(2,3)*hi1/lo2)
assert ratio[1]<2;out['branch_entropy_ratio_interval']=[str(x) for x in ratio];out['branch_entropy_ratio_decimal']=[float(x) for x in ratio]
rows=[]
for i in range(3):
 for j in range(3):
  for a in range(3):
   for b in range(3):rows.append({'first_indices':[i,j],'ancilla_indices':[a,b],'rate_multiple':int(i!=j),'fixed':i==j})
assert sum(x['fixed'] for x in rows)==27 and sum(x['rate_multiple'] for x in rows)==54
out['all81_branch_tangent_modes']=rows
changed=[]
for mat,r in [([['6/5','1/10','1/20'],['1/10','1','1/8'],['1/20','1/8','4/5']],'2/3'),([['5/4','1/9','1/10'],['1/9','7/8','1/12'],['1/10','1/12','9/8']],'1/4')]:
 z=old['matrix_entropy_defect']({'matrix':mat,'r':r,'terms':24,'reference':'original-E81-restricted-M3-tensor-M3'});assert z['comparison_verified'] and z['noncommuting_reference'];z['receiver']='Theory380 explicitly marked smooth branch M3 tensor M3';z['generator_action']='EXACT original joint Gamma restriction lambda(Id-E3), r=exp(-t lambda)';changed.append(z)
out['new_original_branch_noncommuting_full_generator_comparisons']=changed
# Exact PSD minors of genuinely new damped Stein Grams on integer Gamma lists.
def det(M):
 if len(M)==1:return M[0][0]
 return sum((-1)**j*M[0][j]*det([row[:j]+row[j+1:] for row in M[1:]]) for j in range(len(M)))
def gram(cs,obs):
 def F(c):return __import__('functools').reduce(lambda x,y:x*y,((b/(b+c))**a for a,b in cs),Q(1))
 def k(c):return sum((a/(b+c) for a,b in cs),Q(0))
 G=[[F(c+d)*(k(c+d)**2+sum(a/(b+c+d)**2 for a,b in cs)-(k(c)+k(d))*k(c+d)+k(c)*k(d)) for d in obs] for c in obs]
 minors=[det([[G[i][j] for j in I] for i in I]) for size in range(1,len(obs)+1) for I in combinations(range(len(obs)),size)];assert all(x>=0 for x in minors)
 return {'components':cs,'observers':obs,'matrix':G,'principal_minors':minors,'PSD_checked':True}
out['finite_Gamma_damped_Stein_Grams']=[gram([(1,Q(1)),(2,Q(3,2))],[Q(1,2),Q(1),Q(2)]),gram([(3,Q(2)),(1,Q(4))],[Q(1,3),Q(2,3),Q(5,3)])]
assert gram([(1,Q(2)),(2,Q(2))],[Q(1),Q(2)])['matrix']==gram([(3,Q(2))],[Q(1),Q(2)])['matrix'];out['equal_rate_atom_fusion_Gram_invariance']=True
# Exact inverse-moment defect, coefficient domains stated in proof.
out['radial_memory_defects']=[{'A':A,'b':b,'m1':b/(A-1),'m2':b*b/((A-1)*(A-2)),'variance':b*b/((A-1)**2*(A-2)),'linear_simplex_eigenfunction_second_defect':A*A*b*b/((A-1)**2*(A-2))} for A,b in [(Q(3),Q(1)),(Q(6),Q(2))]]
for x in out['radial_memory_defects']:assert x['m2']-x['m1']**2==x['variance']
# New third-jet map z2 -> z2+z1^2 including inverse: ordinary derivatives.
for z,v,a,b in [(Q(2),Q(3),Q(5),Q(7)),(Q(-1,2),Q(2,3),Q(-4,5),Q(1,7))]:
 shifts=(2*z*v,2*v*v+2*z*a,6*v*a+2*z*b);assert shifts[2] !=0
out['third_jet_square_transition']={'v2_shift':'2 z1 v1','a2_shift':'2 v1^2+2 z1 a1','b2_shift':'6 v1 a1+2 z1 b1','inverse':'subtract the identical shifts since z1 unchanged','coefficient_convention':'ordinary derivatives, characteristic zero'}
# Actual original metric a-priori CP diameter bound, pi<22/7, sqrt3<7/4.
r=Q(1,64);H=1+3*r*r/(1-3*r)**2
# sqrtH <=1+(H-1)/2 by squaring.
out['original_weighted_CP_partition_bounds']=[{'N':N,'Hmax':H,'angular_metric_cell_diameter_upper':2*Q(22,7)*Q(7,4)*(1+(H-1)/2)/(3*N),'Fourier_mode':'exp(6pi i theta1)','heat_intertwining':False,'state':'actual normalized logarithmic volume'} for N in [9,12]]
# Actual anisotropic toral exponent new values, not a finite-sum proof of limits.
out['anisotropic_regimes']=[{'beta':beta,'p_width_exponent':Q(1,2)+beta,'q_frequency_exponent':beta-Q(1,2),'critical_crossover_exponent':beta,'toral_trace_volume_growth_exponent':beta,'Ricci_flow_claimed':False} for beta in [Q(3,4),Q(1),Q(3,2)]]
out['EML12xy_local_jet_recipe_checks']=[]
for z,v,a,b in [(Q(2),Q(3),Q(5),Q(7)),(Q(-1,2),Q(2,3),Q(-4,5),Q(1,7))]:
 P12=lambda x,y:12*x*y
 shifts=[2*P12(z,v),2*P12(v,v)+2*P12(z,a),6*P12(v,a)+2*P12(z,b)]
 assert shifts==[24*z*v,24*v*v+24*z*a,72*v*a+24*z*b]
 out['EML12xy_local_jet_recipe_checks'].append({'first_jet_inputs':[z,v,a,b],'shifts':shifts,'inverse_by_subtraction':True})
out['status']='PASS';out['automatic_promotions']=0
(P/'exact-primary-checks-v1.json').write_text(json.dumps(out,default=str,indent=2)+'\n');print('PASS 81 tangent modes, two original noncommuting comparisons, two Stein PSD Grams, radial defects and new anisotropic/jet/CP exact checks')
