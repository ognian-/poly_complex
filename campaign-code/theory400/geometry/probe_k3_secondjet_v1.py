from sage.all import *
from pathlib import Path
import json
R=PowerSeriesRing(QQ,'e',default_prec=4);e=R.gen();a=2+e;c=(1+(4*e+e*e)/3)**(QQ(1)/3);k=2*(1+a*a)/(a*a-1)
assert c[1]==QQ(4)/9 and c[2]==-QQ(7)/81 and k[2]==QQ(52)/27
straight=3*(1+QQ(4)/9*e)**3-(a*a-1);assert straight[2]==QQ(7)/9
out={'schema':'Theory400K3SecondJet-v1','actual_family':'a=2+epsilon, c(a)^3=a²−1, k(a)=2(a²+1)/(a²−1)','c_over_c0':str(c),'elliptic_k':str(k),'straight_tangent_cubic_relation_defect':str(straight),'meaning':'The actual jointalgebraicfamily extends tosecondorder withnonlinearcoefficients. Reusingonlythedualnumbertangentfailsby7epsilon²/9. Existenceannulsfullfamilyobstructionwithitssecondjetcorrection, not individualmixedAtiyahproducts or originalthreeCechdirections.','automatic_promotions':0}
Path('campaign-code/theory400/geometry/k3-second-jet-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual secondjet, straight tangent defect7/9')
