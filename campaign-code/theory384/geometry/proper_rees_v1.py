"""Proper Weierstrass Rees model and its resolved marked response."""
import sys
from service_common_v1 import main
SCHEMA='Theory384ProperReesInput-v1'
def run(x):
 if set(x)!={'schema','a','b','resolution','full_boundary','claim_irreducible_resolved_fibre'}or x['schema']!=SCHEMA:raise ValueError('exact schema fields required')
 a,b=x['a'],x['b']
 if type(a)is not int or type(b)is not int or max(abs(a),abs(b))>100:raise ValueError('bounded integer Weierstrass coefficients required')
 if 4*a**3+27*b*b==0:raise ValueError('original elliptic curve must be smooth')
 if x['resolution']!='blowup-infinity-zero' or x['full_boundary']is not True or x['claim_irreducible_resolved_fibre']is not False:raise ValueError('declared blowup, full boundary and reducible resolved central fibre required')
 return dict(schema='Theory384ProperReesOutput-v1',status='checked',a=a,b=b,discriminant=-16*(4*a**3+27*b*b),proper_equation=f'Y^2 W=X^3+({a}) s^4 X W^2+({b}) s^6 W^3',ambient='P2 x P1_z x A1_s',flat_relative_Hilbert_polynomial='3n for cubic curve; product with P1',boundary_components=[dict(name='infinity section P',multiplicity=1),dict(name='z=0',multiplicity=1),dict(name='z=infinity',multiplicity=1)],resolved_domain='Bl_(P,0)(E x A1) x P1',central_components=[dict(name='strict E x P1',multiplicity=1,map_to_cusp='contract E to cusp, identity P1',response_to_E='identity E'),dict(name='exceptional P1 x P1',multiplicity=1,map_to_cusp='normalization in first factor',response_to_E='constant P')],central_intersection='one transverse P1',exceptional_affine_chart='[X:Y:W]=[r^2:r^3:1] and [v:1:v^3]',special_graph_cycle='[E x {cusp}]+[{P} x cusp cubic]',nearby_to_resolved_H1='identity rank2',resolved_to_cusp_H1='zero rank2 to0',central_cotangent_cusp_rank_drop=True,log_Kodaira_dimension_generic=1,marked_response_morphism_on_cusp=False,marked_response_morphism_on_resolution=True,central_model_integral=True,resolved_central_fibre_integral=False,written_geometric_proof_required=True,native_ports=0,automatic_promotions=0)
if __name__=='__main__':sys.exit(main(run))
