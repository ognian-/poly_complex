from sage.all import *
from pathlib import Path
from random import Random
import json
D=Path(__file__).parent
# Sourcealternatingcocycle H_B hascentralcommutator2omega, unlikeourstandardHeisenberg.
def Bmul(a,b):
 k,x,y=a;l,u,v=b;return(k+l+x*v-y*u,x+u,y+v)
def Hmul(a,b):
 x,y,z=a;u,v,w=b;return(x+u,y+v,z+w+x*v)
def embed(a):
 k,x,y=a;return(x,2*y,k+x*y)
def partial(a):
 k,x,y=a
 if (k+x*y)%2:raise ValueError('parityneededforunchangedhomologymarking')
 return(x,y,(k+x*y)//2)
rng=Random(419);checks=0
for _ in range(1000):
 a=tuple(rng.randrange(-9,10)for j in range(3));b=tuple(rng.randrange(-9,10)for j in range(3));assert embed(Bmul(a,b))==Hmul(embed(a),embed(b));checks+=1
 if (a[0]+a[1]*a[2])%2==0 and(b[0]+b[1]*b[2])%2==0:assert partial(Bmul(a,b))==Hmul(partial(a),partial(b))
# Sourcegenerators centralu=(1,0,0),a=(0,1,0),b=(0,0,1); preservedH1butcentralidentity wouldcontradictcommutators2vs1.
try:partial((1,0,0));raise AssertionError('parityhostilepassed')
except ValueError:pass
out=dict(schema='Theory419BlanchetHeisenbergParityAdapter-v1',status='PASS-EXACT-ADAPTER',automatic_promotions=0,source='2401.04477v3 section1 equation2 andProposition1, sourceintersectioncocycle(k,x)(l,y)=(k+l+omega(x,y),x+y)',actual_receiver='OuractualintegerHeisenberg(x,y,z)(u,v,w)=(x+u,y+v,z+w+xv), withretainedcentralgenerator andorderedH1basis.',uniform_embedding='(k,x,y)->(x,2y,k+xy); actualhomomorphismofindex2image y_even, preservingcentralgeneratorbutdoublingsecondH1mark.',alternative_parity_map='Onindex2subgroupk+xy even, (k,x,y)->(x,y,(k+xy)/2) ishomomorphismontoourHeisenberg; halvescentralmarkandrequiresparity.',proof='Expandproducts: (x+u)(y+v)+[k+l+xv-yu]=(k+xy)+(l+uv)+2xv. Thisgivesbothidentities. Centralcommutatoris2omegaatsource, omegaattarget; preservingbothfullH1andcentralgenerator is impossible.',checks=checks,parity_hostile_rejected=True,root_NS_application='RootactualNSribbonH1intersectiongivesamuchhigher-rankHeisenbergextension. Beforetransportonechosenunimodularsymplecticpair, retainthiscentralnormalizationanditsparity/index2choice. SourceBMconfigurationcomparisonisnotordinarygraphhomotopyanddoesnotbyitselfconstructoriginalV/K/Lmaps.',remaining='PickactualNSmarkedpairfromrootcellularcup, constructitsconfigurationlocal-systemrepresentation andtethers; comparewithoriginalHeisenbergchainmap,84/175marksandfullsurfaceaction.')
(D/'blanchet-parity-adapter-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS sourceHeisenbergfactor2guard, index2embeddingandparitymap')
