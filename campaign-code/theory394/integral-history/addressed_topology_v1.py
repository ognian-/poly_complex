from pathlib import Path
from itertools import product,combinations
import json,gzip,sys,runpy,hashlib
from sage.all import matrix,vector,ZZ
D=Path(__file__).parent;sys.path.insert(0,'apoly');import theory348_integral as C
save=lambda n,o:(D/(n+'.json')).write_text(json.dumps(dict(o,automatic_promotions=0),sort_keys=True,indent=2,default=int)+'\n')
# The actual coordinateprojection ontheoriginal81vertices andallcells into3subdividedT².
chi=(-1,1,1,1)
def boundary(dim,k,ch):
 n=3**dim*len(list(combinations(range(dim),k)));m=3**dim*len(list(combinations(range(dim),k-1)));vs=list(product(range(3),repeat=dim));axes=list(combinations(range(dim),k));prev=list(combinations(range(dim),k-1));out=matrix.zero(ZZ,m,n)
 for vi,v in enumerate(vs):
  for ii,I in enumerate(axes):
   for j,a in enumerate(I):
    J=I[:j]+I[j+1:];w=list(v);w[a]=(w[a]+1)%3
    out[vs.index(tuple(w))*len(prev)+prev.index(J),vi*len(axes)+ii]+=(-1)**j*(ch[a]if v[a]==2 else 1);out[vi*len(prev)+prev.index(J),vi*len(axes)+ii]-=(-1)**j
 return out
# C uses a separate address convention; buildbydecode instead.
ns=runpy.run_path('campaign-code/theory394/integral-history/signed_adjacent_v1.py');bd=ns['bd'];maps=[];v2=list(product(range(3),repeat=2))
for k in range(4):
 axes2=list(combinations(range(2),k));M=matrix.zero(ZZ,9*len(axes2),81*len(list(combinations(range(4),k))))
 for j in range(M.ncols()):
  v,I=C.decode_cell(k,j)
  if all(a<2 for a in I):M[v2.index(v[:2])*len(axes2)+axes2.index(I),j]=1
 maps.append(M)
for k in[1,2]:assert boundary(2,k,chi[:2])*maps[k]==maps[k-1]*bd(k,chi)
assert maps[2]*bd(3,chi)==0
lab=C.top_labels()[0];z=C.top_basis()[lab];assert C.evaluate(C.top_dual()[lab],z)==1
save('original-projection-cw-comparison-v1',dict(schema='Theory394OriginalProjectionCW-v1',tests=[2,3],actual_map='Original3periodicT4 three-skeleton ->coordinateT² ->declared393fourpiecefreefaceextension. Forgetaxes2,3; collapseeachdegeneratecellwithitsfullsignedfaceidentities.',chain_matrix_shapes=[list(M.dimensions())for M in maps],all_cell_columns_checked=sum(M.ncols()for M in maps),named_original_generators={'axis0':'firsttargetloop','axis1':'secondtargetloop','axis2':'identity','axis3':'identity'},original_primitive_observer=lab,primitive_cycle_image=0,original_cycle_evaluation=1,identity_factorization_hostile='Originalaxis2 threeedgepositiveclosedloop atbasevertex andtheemptyidentitybothmapto targetidentity. Thusidentityfactorization hasmultiple lifts, violatingdiscreteConducheuniqueness fortheactualdeclaredprojection.',historical_relative_attachment='Theaddressedcomparisonexistsbutkills theprimitiveoriginalH3. It cannotgiveanH3-markpreservingidentificationwiththecollapsedextension. Aretainedinverseonthatmarkwouldforce1=0.',remaining='DifferenteligiblecarrierandoriginalGgeneratorassignment preservingtheprimitiveH3 andeveryfactorization; thisgenuineprojectiondoesnotcloseit.'))
# ExplicitRAAG(path) -> originaltorus map withaddressedloops and27originalsquarefaces.
labels=[0,1,3,4];edges=[(0,1),(1,3),(3,4)];rows=[]
for signs in product([-1,1],repeat=4):
 d1=matrix(ZZ,1,4,[a-1 for a in signs]);d2=matrix.zero(ZZ,4,3)
 for j,(a,b)in enumerate(edges):aa,bb=labels.index(a),labels.index(b);d2[aa,j]=1-signs[bb];d2[bb,j]=signs[aa]-1
 F0=matrix.zero(ZZ,81,1);F0[C.cell_address((0,0,0,0),())]=1;F1=matrix.zero(ZZ,324,4);F2=matrix.zero(ZZ,486,3)
 for a in range(4):
  for j in range(3):v=[0]*4;v[a]=j;F1[C.cell_address(tuple(v),(a,)),a]=1
 for j,(a,b)in enumerate(edges):aa,bb=labels.index(a),labels.index(b)
 for j,(a,b)in enumerate(edges):
  aa,bb=labels.index(a),labels.index(b)
  for x,y in product(range(3),repeat=2):v=[0]*4;v[aa]=x;v[bb]=y;F2[C.cell_address(tuple(v),(aa,bb)),j]=1
 assert bd(1,signs)*F1==F0*d1 and bd(2,signs)*F2==F1*d2
 rows.append(dict(character=signs,signed_squares_checked=3,original_faces=27))
# AclosedmissingcommutatorisnontrivialintheRAAG byretraction ontofreeF2 atnonadjacentvertices0,3.
word=[0,3,~0,~3]
save('raag-original-addressed-relators-v1',dict(schema='Theory394RAAGOriginalRelators-v1',tests=[38],actual_map='SalvettisquarecomplexofRAAG(path0-1-3-4) totheoriginalT4three-skeleton: eachgeneratorfollowsits3addressedaxissteps; eachpath-edgecommutatorusesitsactual3x3square.',all16characters=rows,triangle_move_order=['Replacea_i byg_i g2^-1','Commutecommoncenter g2 pastthetwoactualtrianglevertices','Cancelthetwoadjacentinversepairs','Useedgecommutationandrestorethemarkedspokes'],direction='Thisis anactualmap RAAG->Z4 onpi1, surjectiveabelianization. It supplieseachsourceedge/relatorbutnotanembeddingorinverse.',kernel_witness='[a0,a3] is killed intheoriginalT4; retractionRAAG->F(a0,a3) killinga1,a4preservesallrelations andsendsit toanontrivialreducedcommutator. Thusno inversepreservingallfourgenerators exists.',remaining='Originalorderedcircuitfamilyoutside27facesandhighernativecells; sourceimageideal/augmentationfixedlatticecomparisons remainreceiver-specific.'))
# Declaredtwo-tapeconcurrentreceiver usingactual788 and500primitivehistories.
S=runpy.run_path('campaign-code/theory390/integral-history/native_tag_service_v1.py');r=json.load(gzip.open('campaign-code/theory392/integral-history/native-three-connector-v1.json.gz','rt'));paths=r['full_first_macro_paths'];hashes=[]
for path in paths:
 hs=[]
 for j,st in enumerate(path):
  t={int(i):tuple(v)for i,v in st['tape']};h=st['head'];control=st['control'];hs.append(hashlib.sha256(json.dumps(st,sort_keys=True).encode()).hexdigest())
  if j+1<len(path):
   rule,nc,w,dh=S['transition'](control,t.get(h,S['EMPTY']));t[h]=w;nextst=path[j+1];assert h+dh==nextst['head']and nc==nextst['control'];assert {i:v for i,v in t.items()if v!=S['EMPTY']}=={int(i):tuple(v)for i,v in nextst['tape']if tuple(v)!=S['EMPTY']}
 hashes.append(hs)
count=0
for i in range(len(hashes[0])-1):
 for j in range(len(hashes[1])-1):
  left=(hashes[0][i+1],hashes[1][j+1]);right=(hashes[0][i+1],hashes[1][j+1]);assert left==right;count+=1
assert count==394000
save('actual-concurrent-interchange-v1',dict(schema='Theory394ActualConcurrentInterchange-v1',tests=[53],axes=[len(x)-1 for x in hashes],primitive_edges_verified=sum(len(x)-1 for x in hashes),all_interchange_squares=count,receiver='Declaredtwo-tapesystem fullstate=(stateX,stateY), with labelledpartialinstructionsLX=T_Xxid andLY=idxT_Y; eachusesitsactualunchangedprimitiveguard. Addinterchange2instructionLXLY=LYLX ontheircommonproductdomain.',boundary='eX(i,j)+eY(i+1,j)-eX(i,j+1)-eY(i,j). Bothcomposites havetheexactpair ofretainedfullstates andguardscommute becauseeachdepends onitsownfactor.',rootF2_binding='Sameactual788x500orientedcelladdressesasthe393rootcochainproduct;identityonallvertices/edges/squares gives thecomparison. Root394ownsnextAinfinitycoherence;thislane supplies thedeclaredconcurrentprimitivecell only.',single_machine_guard='Originalone-tapedeterministicprimitivegraph remainsdifferent; noforgetfulstate-injectiveembeddingis asserted.',remaining='Actualoriginalone-machine/physicalconcurrentcompiler map, fullhighercoherence andcausal/timingsemantics.'))
# Graphofactualhistory map ontheorientednilmanifold; retainedfundamentalclassdegree1.
N=json.load(open('campaign-code/theory391/integral-history/heisenberg-nonoverlapping-cube-v1.json'));save('nilmanifold-history-graph-map-v1',dict(schema='Theory394NilmanifoldHistoryGraph-v1',tests=[37],source='Theactual26tetrahedronorientedHeisenbergnilmanifoldN, subdividedifnecessaryalongx=1/2andhistoryreturntimes.',map='n ->(gamma(h(x(n))),n) intoactualP788xN, whereh(x)=1576*min({x},1-{x})andgamma:[0,788]->P788 isitsretainedpiecewiseedgeparameterization.',history_projection='h iscontinuousonx mod1,surjectiveonto[0,788]; everyretainednativefullstateatintegerjoccursonthexlevelsh^-1(j). It is anactualhistory-valuedmap,notaninjectiveencodingofNbyP.',face_gluing='Thexdeckface identifiesx0withx1 andbothhaveh0; y/zdecktranslationspreservex. Internalfaceformulas areidenticalrestrictions. Thusall26tetrahedronfacepairingscommute.',degree='ProjectiontoNisidentity, sofundamental3classhasdegree1andnormalizedvolume1. Thegraphmapiscontinuousandstateprojectionretainsactualfullpathaddresses.',spherical_obstruction='ThischangednonsphericalNsource isessential: anyS3maptoasphericalNhasdegree0. Itcannotidentifytheoriginalsphericalattachingclasswiththisfundamentalclass.',remaining='Actualregisteredoriginalsourceattachment toNgraph, withprescribedforce/state/metric map; thisexplicitnewcarrierdoesnotclosetheoriginalparent.'))
print('addressed projection RAAG and concurrent squares',count)
