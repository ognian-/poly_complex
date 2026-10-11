"""Actual initialized source states, retained branch jets, affine EML obstruction."""
from pathlib import Path
from fractions import Fraction as Q
import runpy,json
T=runpy.run_path('campaign-code/theory379/integral-history/initialized_tag_v1.py')
D=Path(__file__).resolve().parent
P=[[0],[1]];triples=[]
for s in [16,20,24]:
 w=T['dec'](s,2);assert len(w)==4 and s%4==0
 out=T['step'](s,1,2,2,P);assert T['undo'](*out,2,2,P)==(s,1)
 triples.append(dict(word=w,initialized=[s,1],output=list(out)))
assert [x['output']for x in triples]==[[8,4],[9,4],[10,4]]
collision=[]
for w in [[0,0,0],[0,1,0]]:
 s=T['enc'](w,2);out=T['step'](s,1,2,2,[[0,0],[1,1]])
 collision.append(dict(word=w,initial=[s,1],output=list(out)))
assert collision[0]['output'][0]==collision[1]['output'][0] and collision[0]['output'][1]!=collision[1]['output'][1]
rows=[]
for m,v,n,p in [(2,2,4,0),(3,2,5,4)]:
 B=m**v;prod=[(i+1)%m for i in range(m)];prods=[[i,(i+1)%m]for i in range(m)];C=m**(n-v)*(T['enc'](prods[p%m],m)-1)
 # This chart is declared interpolation of the exact fixed-prefix fibre.
 s=Q(m**n+p)+Q(1,7);h=Q(1)+Q(2,11);out=((s-p)/B+C,B*h+p);back=(B*(out[0]-C)+p,(out[1]-p)/B);assert back==(s,h)
 rows.append(dict(alphabet=m,deletion=v,length=n,prefix=p,B=B,C=C,valid_rational_input=[str(s),str(h)],output=list(map(str,out)),inverse=list(map(str,back)),Jacobian=[[str(Q(1,B)),0],[0,B]],full_metric=[[str(Q(1,B*B)),0],[0,B*B]],Hessian_zero=True,third_derivative_zero=True,determinant=1,declared_fixed_prefix_affine_interpolation=True,agrees_original_on_marked_integer_fibre=True,all_real_floor_seam_extension=False))
out=dict(schema='Theory381InitializedTagAffineEncoderObstruction-v1',source='2609.10592v2 marker formula and admitted initialized-history extension',actual_initialized_triples=triples,actual_two_tail_state_collision=collision,all_real_affine_encoder_obstruction=dict(target='H_k(x,y)=(y,12k*y^2-x), real k nonzero',encoder='E(s,h)=A(s,h)+c, det A nonzero',first_difference_equation='a11=4*a21',second_difference_equation='0=24*k*(4*a21)^2',conclusion='a11=a21=0, contradicting det A nonzero',actual_three_points_suffice=True,nonlinear_encoders_excluded=False),branch_jet_controls=rows,original_physical_forcing_supplied=False,full_tail_smooth_conjugacy=False,automatic_promotions=0)
(D/'recorder-initialized-obstruction-v1.json').write_text(json.dumps(out,indent=2));print('initialized triples, collision, changed full branch jets checked')
