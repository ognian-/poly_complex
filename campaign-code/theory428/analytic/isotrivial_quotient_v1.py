from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;P=PolynomialRing(QQ,['x','s']);x,s=P.gens();K=P.fraction_field();p=x**8+s*x**4+1
# Clear the rho8 denominator, use rho8=s²/4-1, z8=p.
equation=(x**(-4)+s/2)**2-p/x**8-(s*s/4-1);assert equation==0
# d(z/(rho*x))/H divided by rho³x²/z7 is -1, using z7 dz/dx=(8x7+4s x3)/8.
ratio=((x*(8*x**7+4*s*x**3)/8-p)/(x*x))/(x**(-4)+s/2)/x**2;assert ratio==-1
kernel=[(i,j)for i in range(4)for j in range(8)if (j-2*i)%8==0];assert len(kernel)==4
out=dict(schema='Theory428ActualIsotrivialOcticQuotient-v1',status='PASS-EXACT-MAP-AND-FORM',source='C_s:z8=x8+s*x4+1, rho>0,s=2sqrt(1+rho8),eta4=-1',target='Fixed smooth projective normalization H2=Z8+1 of genus3',map={'Z':'z/(rho*x)','H':'(x^(-4)+s/2)/rho^4'},degree=4,deck_kernel=kernel,cleared_equation_residual=str(equation),differential_ratio=str(ratio),pullback='f_rho^*(-eta*dZ/H)=rho³*eta*x²*dx/z7, exactly the actual k0 scaled global holomorphic form.',projective_guard='The rational map between function fields is nonconstant and extends uniquely to a finite morphism between smooth projective curve normalizations. x=0 is handled by this extension, not excluded from the projective assertion.',cohomology='The actual finite map supplies a rational H1 pullback and trace with f_*f^*=4. An integral splitting is not inferred. The selected k0 flat period is explained by this actual isotrivial quotient.',cross_lane_question='Match this quotient and its deck characters against the ten all-base constant Hodge classes in the new octic orbit calculation; neither a dimension coincidence nor flat scalar periods alone gives that correspondence.',remaining='Original24/Pham integral comparison, full octic fourfold cycle/projector matching and separate Euler-cover comparison remain.',automatic_promotions=0,native_composable=False)
(D/'isotrivial-quotient-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS fixed genus3 quotient degree4; exact selected k0 differential')
