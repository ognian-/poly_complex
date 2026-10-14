"""Exact reconstruction on a fixed geometric rational marking; no period recognition."""
import json,sys,re
from pathlib import Path
from fractions import Fraction as Q
P=Path(__file__).parent
SCHEMA='Theory403MarkedHodgeInput-v1'
MARK='rho18-S-times-Eplus-Eomega-Ctransport-rational-v1'
S=[[0,-1,0,0],[1,-1,0,0],[0,0,0,-1],[0,0,1,-1]]
def rat(x):
 if isinstance(x,bool) or not isinstance(x,(str,int)):raise ValueError('exact rationals only')
 s=str(x)
 if len(s)>160 or not re.fullmatch(r'-?[0-9]+(?:/[1-9][0-9]*)?',s):raise ValueError('invalid exact rational')
 return Q(s)
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','marking','coordinates'}:raise ValueError('exact keys required')
 if d['schema']!=SCHEMA or d['marking']!=MARK:raise ValueError('different geometric receiver or unprovided marking')
 if not isinstance(d['coordinates'],list) or len(d['coordinates'])!=134:raise ValueError('full134 rational coordinates required')
 v=list(map(rat,d['coordinates']));M=[v[118+4*i:122+4*i]for i in range(4)]
 # C identifies the source rationalT marking withW. Itsadjoint is12C^-1.
 u=6*sum(M[i][i]for i in range(4));Sinv=[[sum(S[i][k]*S[k][j]for k in range(4))for j in range(4)]for i in range(4)]
 vv=6*sum(Sinv[i][j]*M[j][i]for i in range(4)for j in range(4));a=(2*u+vv)/36;b=(u+2*vv)/36
 residual=v[38:118]+[M[i][j]-a*(i==j)-b*S[i][j]for i in range(4)for j in range(4)]
 if any(residual):return {'status':'rejected','reason':'Full marked class lies outside the complete 40-dimensional rational Hodge portfolio','residual':list(map(str,residual)),'automatic_promotions':0}
 basis=v[:38]+[a,b];raw=list(basis);q=a+b;raw[0]-=8*q;raw[1]-=3*q
 # h=L0+ + L0- are first2 invariantdivisors.
 for i in [0,1]:raw[2+2*i]-=3*q;raw[3+2*i]-=4*q
 pending=[i for i in range(22,38)if raw[i]]
 out={'status':'checked','schema':'Theory403MarkedHodgeOutput-v1','marking':MARK,'coordinates_authority':'Input coordinates must already be exact in the declared geometric rational marking; no original Pham or period comparison is computed.','C_sigma_coefficients':[str(a),str(b)],'complete40_basis_coefficients':list(map(str,basis)),'raw_projective_cycle_coefficients':list(map(str,raw)),'full_marked_residual_zero':True,'projective_ideal_output_complete':not pending,'pending_anti_divisor_product_indices':pending,'cycle_recipes':[{'index':i,'coefficient':str(c),'recipe':('pointS_times_A'if i==0 else'S_times_pointA'if i==1 else'W0'if i==38 else'sigma_W0'if i==39 else f'D{(i-2)//2}_times_F{(i-2)%2+1}')}for i,c in enumerate(raw)if c],'equation_portfolio':'equation-portfolio-v1.json','Hodge_membership_scope':'Exact 40-space criterion only for an already certified literal geometric rational marking','original_Betti_input_adapter':False,'integral_generation':False,'novel_general_algebraicity_claim':False,'automatic_promotions':0}
 return out
if __name__=='__main__':
 try:print(json.dumps(run(json.load(sys.stdin)),sort_keys=True))
 except (ValueError,TypeError,ZeroDivisionError) as e:print(json.dumps({'status':'rejected','reason':str(e),'automatic_promotions':0}));sys.exit(0)
