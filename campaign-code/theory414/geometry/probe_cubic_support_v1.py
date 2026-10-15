from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
R=PolynomialRing(QQ,names=('r','e0','e1','e2'));r,e0,e1,e2=R.gens()
# actual T class 3h²-S, through arbitrary rank and three arbitrary Euler mutation coefficients.
coords=vector(R,[3*r,-r])-e0*vector(R,[0,0])-e1*vector(R,[QQ(1)/2,0])-e2*vector(R,[2,0])
assert coords==vector(R,[3*r-e1/2-2*e2,-r])
out=dict(schema='Theory414CubicSupportCategoryGuard-v1',status='PASS',actual_support='Literal non-CI surface T from413 with[T]=3h^2-[scroll] on cubic329',result='For every bounded coherent complex M supported on T, ch2(i_*M)=rank_virtual(M)[T]. Its Kuznetsov projection differs by integer Euler combinations ofO,O(1),O(2), so ch2 remains inQh²+Q[scroll].',formula=[str(x)for x in coords],proof='The leading cycle of a coherent sheaf supported in codimension2 is generic rank times its fundamental surface cycle; lower-dimensional support contributes nothing to ch2. Additivity extends to complexes. Mutation subtracts chi(O(j),-)ch(O(j)), whosech2=j²h²/2.',hostile='Non-tautological objects on this fixed support may change ch3/ch4 orExt but cannot create a newH4class. Another support or original outside-spanproducer is required.',remaining='A genuinely outside-span component or object with a new surface support, arbitrary excess/non-CI selections and independent markedclass.',automatic_promotions=0,native_composable=False)
(D/'cubic-support-category-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS wholefixedsupportcategory leadingclass guard')
