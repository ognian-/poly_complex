from pathlib import Path
import sys,json
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).parent
labels=C.top_labels();M=[[C.evaluate(C.top_dual()[l],C.top_basis()[k])for k in labels]for l in labels];assert M==[[int(i==j)for j in range(84)]for i in range(84)]
def mul(g,h):a,b,c=g;x,y,z=h;return(a+x,b+y,c+z+a*y)
def inv(g):a,b,c=g;return(-a,-b,-c+a*b)
def word(w):
 gs={'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)};g=(0,0,0)
 for x,sg in w:g=mul(g,gs[x]if sg==1 else inv(gs[x]))
 return g
rels=[[('X',1),('Y',1),('X',-1),('Y',-1),('Z',-1)],[('X',1),('Z',1),('X',-1),('Z',-1)],[('Y',1),('Z',1),('Y',-1),('Z',-1)]];assert all(word(w)==(0,0,0)for w in rels)
oldcomm=word(rels[0][:-1]);assert oldcomm==(0,0,1)
out=dict(schema='Theory396CentralRelatorOriginalCycleCorrespondence-v1',tests=[37,38,39],changed_source='Y=disjointunion of80orientedHeisenbergnilmanifoldsN_v and4orientedcoordinate3tori',actual_central_relators=rels,old_missing_relator_charge=oldcomm,actual_3cell='N is themappingtorus oftheorientation-preservingtorusautomorphism(y,z)->(y,z+y). Itsfundamentalprismisacube withoppositefacesgluedbytheactualunipotentmonodromy;determinant1preservesitsoriented3cycle. This suppliesactualcentralrelator2cellsandtheir3cell, ratherthanpretendingtheabelianoriginalsquarehasalift.',map='For eachv!=79 collapseN_v outsidetheinterior ofanorientedembedded3ball toabasepoint, obtaininganactualdegreeone mapN_v->S3. MapS3 bytheorientedboundaryofthesmall4cube aroundoriginalpuncturev andthenradiallyintoX. Forfourtoruscomponentsusetheoriginalcoordinateinclusions.',full_mark_matrix=M,top_pushforward='H3(Y,Z)=Z84 -> H3(X,Z)=Z84 is thedisplayedidentity inoriginalmarks.',variance_guard='ThisisanactualmapY->X withnonabeliansource; theprovedobstructionwasforX->N. Thereisnoinversemap, gradedhomotopyequivalence orcanonicalselection. H0(Y)=Z84, H1(Y)=Z172 andH2(Y)=Z172, so thefullgraded95ranks1,4,6,84 arenotidentified.',secondary_guard='EachN hasitsactualnonzeroMassey-volumedetector, butpullingbackoriginalH1 alongthecollapsecomponentgives0. Thus thedetectorisnotapullbackof anoriginalH1Masseyproduct. Itisaparticulargeometricrepresentativeofeachoriginalprimitivecyclewithcorrectmapvariance.',hostile='IfoneomitscentralZtheoriginalcommutatorstillcarriescharge1andcannotfill. Reversingthefirstrelatororientationreversescentralcharge. Callingthe84componentmapa95gradedisomorphismfailsalreadyH0.',automatic_promotions=0)
(D/'nonabelian-relative-correspondence-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
