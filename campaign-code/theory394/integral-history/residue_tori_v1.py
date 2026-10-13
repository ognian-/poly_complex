from pathlib import Path
import json
from sage.all import matrix,ZZ
D=Path(__file__).parent
# Four actual component maps T³_i -> rose4 x T² via oriented punctureloop a_i and b,c.
f0=matrix(ZZ,1,4,[1]*4);f1=matrix.zero(ZZ,6,12);f2=matrix.zero(ZZ,9,12);f3=matrix.identity(ZZ,4)
for i in range(4):
 f1[i,3*i]=1;f1[4,3*i+1]=1;f1[5,3*i+2]=1
 f2[i,3*i]=1;f2[4+i,3*i+1]=1;f2[8,3*i+2]=1
B1=matrix.zero(ZZ,5,6);B1[0,0]=B1[0,1]=1;B1[1,2]=B1[2,3]=B1[3,4]=B1[4,5]=1
B2=matrix.zero(ZZ,7,9)
for offset,target in[(0,0),(4,3)]:
 B2[target,offset]=B2[target,offset+1]=1;B2[target+1,offset+2]=B2[target+2,offset+3]=1
B2[6,8]=1;B3=matrix(ZZ,[[1,1,0,0],[0,0,1,0],[0,0,0,1]])
fs=[f0,f1,f2,f3];gs=[f0,B1*f1,B2*f2,B3*f3];rows=[]
for name,maps,tar in[('beforecollision',fs,[1,6,9,4]),('aftercollision',gs,[1,5,7,3])]:
 ranks=[M.rank()for M in maps];source=[4,12,12,4];hom={}
 for k in range(5):hom['H'+str(k)]=(tar[k]-ranks[k]if k<4 else 0)+(source[k-1]-ranks[k-1]if k>0 else 0)
 for M in maps:assert all(abs(a)==1 for a in M.smith_form()[0].diagonal()if a)
 rows.append(dict(name=name,maps=[list(map(lambda r:list(map(int,r)),M.rows()))for M in maps],cone_free_homology=hom,all_nonzero_Smith_factors=1))
out=dict(schema='Theory394ActualTorusResidueCofiber-v1',tests=[39,7],source='Disjointunionof4 actualT³ maps: puncturecircle i timesunitcircles ofGm². This explicitlyreplaces theprevioussourceoriginal324cellchainreceiver.',target='Y_t=(P1 minus{0,t,2,3,infinity})xGm², collisiontargetY0 witha0,a1merged.',rows=rows,geometric_realization='Eachmap iscontinuous byliteralpunctureloopandunitcirclecoordinates. Collision map ofpuncturedcurvedeformationretractmergesthefirst2loops, identityonT². Thusactualtopologicalmappingcones, notmerelyderivedchainmaps.',original_affine_obstruction='Allfour targetH3dualclasses aredecomposable a_i* cup b* cup c*. On theoriginalsame-openaffine/logcarrier whose rationalH1dimensionis2, everytriplecupofdegree1classesvanishes. Henceanyactualcontinuouspullbackoftheseclasses iszero; nonzero84perioddetection throughthisTate/residuefamilyneedsachangedsourceoradditionalnondecomposableclasses. ThisdoesnotassertallH3oftheoriginalcarrieriszero.',MHS_guard='ThealgebraicYt hasitsownTateweight6H3. NoMHSmapfromoriginalaffinecarrierorfourbranch/95markidentificationisprovided.',remaining='Actualoriginalgradedmultiplicativecomparison including12windinggenerators,5sectioncharges and95marks; derivednonmultiplicativechainmapremainsseparate.',automatic_promotions=0)
(D/'actual-torus-residue-cofiber-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2,default=int)+'\n');print([(r['name'],r['cone_free_homology'])for r in rows])
