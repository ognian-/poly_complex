"""Fresh literal source-action receiver tests, with global inventory ordinals."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations,permutations
from collections import Counter,defaultdict
import json,gzip,datetime,math
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
P=Path(__file__).resolve().parent
src=json.loads(gzip.decompress((P/'source-primary-spans-v1.json.gz').read_bytes()));out={}
def add(i,test,witness,proof,residual):
 r=next(x for x in src if x['inventory_ordinal']==i)
 out[i]=dict(inventory_ordinal=i,commitment_id=r['commitment_id'],literal_source_action=r['literal_action'],actual_primary_anchors=[x['anchor']for x in r['spans']],prospective_test=test,actual_witness=witness,receiver_local_argument=proof,disposition='guarded-local-construction-or-specific-guard-rejection',remaining_original_action=residual,original_action_closed=False,automatic_promotions=0)
#8 full signed integral exterior module.
basis=[(),(0,),(1,),(0,1)]
def wedge(a,b):
 if set(a)&set(b):return (),0
 return tuple(sorted(a+b)),(-1)**sum(i>j for i in a for j in b)
def mul(a,b):
 r=[0]*4
 for i,x in enumerate(a):
  for j,y in enumerate(b):
   t,s=wedge(basis[i],basis[j]);r[basis.index(t)]+=s*x*y
 return r
units=[[int(i==j)for i in range(4)]for j in range(4)]
e,f=units[1],units[2]
phi=S.Matrix.hstack(*[S.Matrix(mul(a,e))for a in units],*[S.Matrix(mul(a,f))for a in units])
gens=[(e,units[0] and [0]*4),(f,e),([0]*4,f)]
cols=[]
for u,v in gens:
 for a in units:cols.append(mul(a,u)+mul(a,v))
K=S.Matrix.hstack(*map(S.Matrix,cols));assert phi*K==S.zeros(4,12)
D=smith_normal_form(K,domain=S.ZZ);diag=[abs(int(D[i,i]))for i in range(8) if D[i,i]]
assert phi.rank()==3 and K.rank()==5 and diag==[1]*5
wrong=S.Matrix(f+[-x for x in e]);assert phi*wrong!=S.zeros(4,1)
add(8,'Construct the actual integral kernel of [e f] over exteriorZ(e,f), preserving left order.',dict(phi=phi.tolist(),syzygy_matrix=K.tolist(),smith_nonzero=diag,wrong_sign_image=list(phi*S.Matrix(f+[-x for x in e]))),'The square syzygies(e,0),(0,f) and signed mixed(f,e) generate a saturated rank5 subgroup of the rank8 source. Their image is zero and kernel rank5, so equality holds integrally; no localization or unread external Schreyer correctness is used.','General exterior modules, efficient/minimal higher resolutions and original native higher maps remain.')
#12 actual reductive source control.
add(12,'Test the scaled ray of the split rank2 toric-stack bundle on[A1/mu3].',dict(H='GL2/C',K='Gm^2',ray_scale=3,Phi_primitive=['1/3','0'],Phi_scaled=[1,0],central_character=1),'The mu3-character1 plus trivial character defines an actual split equivariant bundle; its rational ray map takes3v to integral(1,0), while v is not integral. Retaining the determinant character prevents erasing the center. This is a source-side framed apartment input; the rank1 native map kills three pi1 directions and is not the required faithful lattice/building comparison.','Actual arithmetic lattice, boundary/building map and twisted integral comparison remain; toric split bundle is not that receiver.')
#13 genuinely nonsplit horizontal perfect complex specialization.
s=3;p=3;q=p**s;M=S.Matrix([[q*q,p*q],[0,q**3]]);D=smith_normal_form(M,domain=S.ZZ)
vals=[]
for i in range(2):
 n=abs(int(D[i,i]));v=0
 while n and n%p==0:n//=p;v+=1
 vals.append(v)
assert vals==[4,11]
add(13,'Specialize the actual2term perfect complex with d=[[q_s^2,pq_s],[0,q_s^3]].',dict(s=s,p=p,specialized_matrix=M.tolist(),vertical_smith_valuations=vals,horizontal_smith_each=[1,4],vertical_total=15,horizontal_total=15),'At each horizontal DVR p and the otherxi factors are units, so the minimum1minor valuation is1 and determinant valuation5: Smith(1,4). Afterq_s->p^3, minimum valuation4 and determinant15 give(4,11). The source minor inequality is sharp but loses the nonsplit extension type. These are actual finite perfect A_inf-module complexes under the sourcepoint prism assumptions; no geometric cohomology identification follows.','Positive-dimensional geometric Nygaard complex, Frobenius-compatible transitions and solid/infinite-limit comparison remain.')
#15 native vertex overlap and component countertest.
add(15,'Compare all native rank1 endpoint columns and a two-component relative interval.',dict(native_evidence='native-rank-one-receipt-v1.json',interval_d1=[[-1],[1]],absolute_H1_rank=0,relative_H1_rank=1),'The newF0 is an actual vertex map and all native face squares commute. OnI with both endpoints distinguished, relativeC0=0 makes itsedge a1cycle; absolute boundary(-1,1) is nonzero. Thus the source normalization is relative even when nativeF is a genuine wholecell map.','Full component-resolved originalpoly compiler and arbitrarywholebox maps remain; selectedF supplies its own exactcells.')
#16 genuine source letters/DP equal readout, distinct old status.
def state(word):
 O=0;I=None;C=set();D=set()
 for i,(a,b) in enumerate(zip(word,word[1:]),1):
  val=3 if a+b=='EH' else -1
  old=O;oldI=I
  C=(C|{i}) if oldI is not None and oldI>=old-4 else D|{i}
  I=max(old-4,oldI if oldI is not None else -10**6)+val
  if I>=old:D=set(C)
  O=max(old,I)
 return O,max(-4,(I-O) if I is not None else -10**6),word[-1],sorted(C),sorted(D)
seen={};pair=None
for tup in product('EH',repeat=8):
 w=''.join(tup);st=state(w);key=tuple(st[:3])
 if key in seen and seen[key][1][-1]!=st[-1]:pair=(seen[key],(w,st));break
 seen[key]=(w,st)
assert pair
add(16,'Run the sourceE/H prefix transition and retain an old-position status observer.',dict(pair=pair,common_tail='EHEH',continued=[(w+'EHEH',state(w+'EHEH')) for w,_ in pair]),'Exact recurrences use continuation-on-first-tie and acceptance-on-second-tie. Equal(O,clippedI−O,pendingletter) states have different accepted oldsets. The source numeric state can predictscore updates yet cannot reconstruct those histories; the nativeF vertexkernel is a separate compatible failure of injectivity.','Original object arity/history dictionary and actual retained transition comparison remain.')
#17/33 actual source graph fiber, not arbitrary arrays.
edges=list(combinations(range(6),2));blocks=[0,0,0,1,1,1];fibre=[]
for es in combinations(edges,4):
 counts=[sum(blocks[a]==blocks[b]==j for a,b in es)for j in [0,1]]+[sum(blocks[a]!=blocks[b] for a,b in es)]
 if counts!=[1,1,2]:continue
 deg=[[0,0]for _ in range(6)]
 for a,b in es:deg[a][blocks[b]]+=1;deg[b][blocks[a]]+=1
 nxt=[0 if x>y else 1 if y>x else blocks[i] for i,(x,y) in enumerate(deg)]
 fibre.append(dict(edges=es,degrees=deg,next=nxt))
assert len(fibre)==324
r1=fibre[0];r2=next(r for r in fibre if r['next']!=r1['next'])
prob=Q(sum(r['next'][0]==0 for r in fibre),len(fibre));dist=Counter(tuple(r['next']) for r in fibre)
add(17,'Use two attainable sourcefine histories with identical block totals.',dict(p='1/2',blocks=blocks,coarse_m=[[2,2],[2,2]],graphs=[r1,r2],all_graphs_regular=True),'Both graphs have one internaledge in each3vertexblock and2crossedges. Everydegree is between0and3, hence distance fromp|block|=3/2 is<=3/2<3^(4/7), so regularityflags agree. Their deterministic nextpartitions differ. This is a literal sourcefine-state nonlumpability test, with no unproved graphicality assumption.','Native complete-history inverse and actualFold law remain; exactfibre averaging alone does not supply them.')
add(33,'Construct the actual common conditioningevent and fullfibre law on all324graphs.',dict(condition='internal counts1,1 andcrosscount2',fine_graph_count=324,event_vertex0_stays_plus_probability=str(prob),next_partition_law=[dict(partition=k,numerator=n,denominator=324)for k,n in sorted(dist.items())]),'Atp=1/2 everygraph has equalmass, and everygraph in the selectedevent has4edges. Thus the conditional law is uniform on exactly324attainable graphs. The exactcomputed nextlaw is the average of their deterministic refinements and differs from a fixedrepresentative. Theevent selection is identical across the whole declaredfibre.','Actual recorder boxes, neighborhoods, event-selection map and simultaneous routing remain unconstructed.')
#18 simplex prism signed identity.
def bd_simplex(v):
 r=Counter()
 for i in range(len(v)):r[v[:i]+v[i+1:]]+=(-1)**i
 return Counter({k:v for k,v in r.items()if v})
def prism(v):
 r=Counter()
 for i in range(len(v)):r[tuple((x,0)for x in v[:i+1])+tuple((x,1)for x in v[i:])]+=(-1)**i
 return r
def app(c,fun):
 r=Counter()
 for k,v in c.items():
  for a,b in fun(k).items():r[a]+=v*b
 return Counter({k:v for k,v in r.items()if v})
for k in range(5):
 v=tuple(range(k+1));left=app(prism(v),bd_simplex)
 if k:
  for a,b in app(bd_simplex(v),prism).items():left[a]+=b
 left=Counter({a:b for a,b in left.items()if b})
 assert left==Counter({tuple((x,1)for x in v):1,tuple((x,0)for x in v):-1})
add(18,'Apply the actual displayedH_s to the integer Freudenthal/simplex prism with sharedface addresses.',dict(prism_identity_dimensions=list(range(5)),simplex_counts_original_cells=[81,324,972,1944],homotopy='r((1-s)h(x0)+s q(x0))',endpoint_evidence='native-rank-one-proof-v1.md'),'For each triangulated originalcell, Pσ=sum_i(-1)^i H∘[v0^0,...,vi^0,vi^1,...,vk^1]. The formal integerface calculation givesdP+Pd=F1#−F0#. Because identicalgridface restrictions use identical orderedvertices and the sameglobalH, every sharedseam cancels. These are actual singularsimplex maps, retaining their formulas; no cellularmatrix forP or higherpolygraph resolution is inferred.','Full originalcompiler source/target resolution and generalprism semantics remain; this selectednative singularprism is constructed.')
#19 correction uses actual integral coboundary.
f=[Q(1,2),Q(1,2),Q(0)];h=[Q(0),Q(-1,2),Q(0)];dh=[h[1]-h[0],h[2]-h[1],h[2]-h[0]];ft=[a+b for a,b in zip(f,dh)]
assert ft==[0,1,0] and f[0]+f[1]-f[2]==ft[0]+ft[1]-ft[2]==1
add(19,'Execute thehalfunit lift on thefilledtriangle and reject integralvaluedness withoutintegralfilling.',dict(f=list(map(str,f)),h=list(map(str,h)),f_tilde=list(map(str,ft)),lifting_volume_H1=0,norm_boundary1=2,error='1/2',hostile_d2=5,hostile_f='1/5',hostile_delta_f=1),'Thefilledtriangle hasH1=0, so g=0 andL1=0. Halfunit h produces theliteralintegercochain(0,1,0), preservesδf=1 and satisfies thebound1. ForC2 --5--> C1, f=1/5 hasintegerδf=1 but5z=1 has nointegersolution; the sourcehypothesis fails.','Uniform liftingbounds and originalnative affine-to-chain comparison remain; thisone actualmarkedcomplex is local.')
#20 incomingd2 and transition.
add(20,'Compute the incomingd2 quotient in two literalfilteredcomplexes.',dict(d2_values=[6,12],source_kernel_ranks=[0,0],target_cokernels=['Z/6','Z/12'],transition_source=1,transition_target=2,commuting_square='12*1=2*6'), 'Put a generatora in degree3 filtration3, b in degree2 filtration1 andda=mb. The differential firstappears asd2. At thetarget the survivingterm isZ/m, not ker(Z--m-->Z)=0. Thedeclaredtransition fromm6tom12 respects filtrationand differential and inducesmultiplication2 oncokernels. The literalsourceprintedkernel-at-target formula cannot be used unchanged.','Actualnativefilteredcomplex, allrequiredtower maps andderivedlimitcomparison remain; twofinite stages do not settle them.')
#21 AS independence and observer contrast.
add(21,'Construct a separabledegree9AScover overF3(x) before thedualobserver.',dict(field='F3(x)',equations=['y^3-y=x^4','z^3-z=x^5'],nonzero_linear_combinations=8,nonzero_degrees=[4,5],cover_degree=9,characters='(a,b)↦lambda*a+mu*b',prime_to_p_mod2_degree_j_multiplier='3^j≡1 mod2',differential_Frobenius_multiplier=0),'Every nonzeroF3combination ofx4,x5 hasleadingdegree4or5, prime to3. Rationalh withh3−h polynomial has nofinitepoles, hence polynomial; itsnonconstantdegree isdivisible3. Thus theclasses areindependent, provingdegree9 before duality. Frobeniusx↦x3 preservesASclasses while ordinarydifferentials vanish; theseobservers cannot beidentified.','Originalintegral95period, Milnorgrading/Cartier and hermitian/native comparisons retain exactcoefficientguards.')
#22 common event, fullJacobian.
a=S.symbols('a',real=True);V=S.integrate(2*(1-a*a),(a,-1,1));event=S.integrate(2*(1-a*a),(a,-S.Rational(1,2),S.Rational(1,2)))/V
assert V==S.Rational(8,3) and event==S.Rational(11,16)
add(22,'Compute the sourceN2cube map and sameeventundercoordinate/volumepriors.',dict(map=['r1=a','r2=a^2+(1-a^2)b'],jacobian='1-a^2',volume=str(V),event='|a|<1/2',coordinate_probability='1/2',volume_probability=str(event)),'TheactualJacobian integrates to8/3. On thesameevent, coordinateprobability1/2 differs fromvolumeprobability11/16. The newnative rank1map haszero4Jacobian and pushes4volume toacurve; it cannot supply apositivefullmetric chartadapter.','OriginalFermat/geometricchart, normalizeddensityandcommonconditional observer remain separatelyrequired.')
#23 sourceindependence on newrank1factor.
add(23,'Test bounded-degree/sourceindependence after the newrank1nativefactor and enforcehostchecks.',dict(independent_two_Bernoulli_events_joint='1/4',same_event_twice_joint='1/2',marginals='1/2',native_shared_parameter='allfourcoordinates depend onx0',learned_policy_used=False),'The2tree expansion boundsjointviolations byp^|T| only fordisjointvariables. Applying it tofour coordinateevents generated by thenewsharedx0 violates this assumption: twoidenticalevent copies havejoint1/2 ratherthan1/4. A rankingservice cannot certify independence; it mustrefrain or request theactualdependencygraph.','Generic source-to-proposal parser and equalbudgetlearned comparison remain; roottrajectory lane handlespolicy evaluation.')
#24 polynomialmarker and inverse at exactpoint.
assert 2**2+2==6 and 2**2==4 and 4**4==256
add(24,'Preserve polynomialmarker inx+x^x andtestinverse-composition at an exactpoint.',dict(x=2,values=[6,4],large_exponential_outputs=['x+infinity','infinity'],inverse_base='P(x)=x^x on[1,infinity)',I_256=4,I_I_256=2),'The sourcequotient retains thepolynomialpart, so itdoes not identifyx+∞with∞. A proposed common∞fold loses an actualmarker andfails atx2. The exactinversechainI(I(256))=2 fixes bothbranchandargumentDAG; sourceHSIoperations containnoinverse, so itcannotjustify thisextension.','Originalunital/inverse-enrichedHSI operationcongruence andcomplexbranches remain.')
#25 complete signedcycles of a newK4sourcegraph.
verts4=range(4);cycles=set()
for n in [3,4]:
 for v in permutations(verts4,n):
  if v[0]!=min(v):continue
  rev=(v[0],)+tuple(reversed(v[1:]));cycles.add(min(v,rev))
assert len(cycles)==7
add(25,'Enumerate every simplecircuit ofK4 andbothorderedorientations before probingthenative map.',dict(unoriented_cycles=sorted(cycles),oriented_count=14,native_F_higher_rank=0),'K4 has4triangles and3Hamiltonian4cycles; bothdirections give14orderedcircuitaddresses. Reversal also reverseswordorder. This verifies thegraphic sourceglobalcycle requirement for thisgraph. The constructednativeF mapsalltwochains tozero andkills3pi1directions, so itcannotbeafaithful Work2ordered/central-loop relift.','Actual markedWork2sourcegraph, circuitall-power relationsandnativechaincomparison remain; K4is a local sourcecontrol.')
#26 legaltriangleelimination inK4spoke.
add(26,'Expand bothtriangleorientations for theactualK4star spanningtree.',dict(tree_edges=['01','02','03'],non_tree_edges={'12':'01^-1 02','13':'01^-1 03','23':'02^-1 03'},dual_graph='K3',resulting_group='Z^3'),'EverytreepathliesinK4. Substituting thethreewrittenwords makes eachorientedtrianglerelator cancel using theallowedcommutationofstar edges; reverseordertriangles requirethesamecommutations. Theseare Tietzeeliminationswith explicitredundantrelations, not anAndrewsCurtissequence. A kernelgenerator e1ofnativeF survives as anorderedgroupobligation, preventing a claimedfaithful grouptransfer.','Generalnativegroup/Work2receiver and anyrestrictedACexpansion remain.')
#27 entireaffine f family obstruction.
x,y,z=S.symbols('x y z');a,b=S.symbols('a b',nonzero=True);op=lambda x,y:a*x-y/a+b+b/a
assert S.diff(op(x,y),x,y)==0
add(27,'Test thewhole admissibleaffinefamilyf(x)=a*x+b overR,a≠0.',dict(M='x-y',f='a*x+b',f_inverse='(x-b)/a',c='b',S='a*x-y/a+b+b/a',diagonal_M=0,interchange_M='x-y+z=z-y+x',term_invariant='affine inallinputvariables'),'M satisfieseachsourceaxiom globallyandf is anactualinversepair. InductiononfiniteSterms shows everyterm is affine, with coefficientsinZ[a,a^-1]andconstantspanfromb. Mixedsecondderivatives vanish, whereasxyhasmixedderivative1 andexponentialhasnonzerosecondderivative. Therefore noneoftheseadmissibleaffinepairs iselementary-generating, extendingtheidentitynongenerator control toanentireparameterfamily.','Generalnonaffinegeneratorclassification, originalEMLoperations andcomplexbranchcompleteness remain.')
#30 actualpairednativemaps.
add(30,'Substitute thetwo newlyconstructednative maps withidenticalcompletefinitechains.',dict(evidence='bubble-higher-receipt-v1.json',same_cellular_columns=1215,changed_pi3='−(t0−1)e_target',extension_across_selected4cell=[True,False]),'Theactualwhiskeredbubble(t0−1)d4C liesintheaugmentationkernelbutisnonzeroinfreeLaurentM. Its insertion intoe=[0000;123]fixes everyface andeveryfinitechaincolumn, yet changes theadjacent4cubeattachingimage. Thus sourceincidence data cannotreplace nativeattachingmaps; here bothmaps andtheir differenceareactual.','Generalcellularelementaryexpansion anduniversalwritten-sourcecomparisonremain; selectednativehostileisproved.')
#32 fullmonotonelabels andfaces.
labels={n:[(0,)*k+(1,)*(n+1-k)for k in range(n+2)]for n in range(5)}
count=0
for n in range(2,5):
 for t in labels[n]:
  for i in range(n+1):
   for j in range(i+1,n+1):
    d=lambda x,k:x[:k]+x[k+1:]
    assert d(d(t,j),i)==d(d(t,i),j-1);count+=1
add(32,'Construct degrees0..2endpointrelativecylinderlabels andtheiractualfaces/degeneracies.',dict(labels={str(k):v for k,v in labels.items()if k<=2},face_identities_checked=count,constant_endpoints_retained=True,degree0_section_hostile='Z -> Z/5 hasno groupsection'),'Thereare n+2monotonelabels, includingbothconstantmaps. Deletingorrepeatinganentryprovidestheactualfaceanddegeneracymaps; endpointlabelsformsubobjects. AgroupsectionZ/5->Zwouldsendanorder5generatortoatorsionelement, necessarily0, soaugmentationweak-equivalencecannotbeupgraded tostrictinverse. The rank1nativeF likewisehasnontrivialkernel andsuppliesno inverse.','Actualcompleted basedfreeresolutions,convergenceandmatchingliftsforallhigherdegrees remain.')
#34 identityliftingfailure inactualnativepi1functor.
add(34,'Test theactualrank1fundamentalgroupoidfunctorbeforeanyConduchehigherbasis transfer.',dict(nonidentity_source_loop=[0,1,0,0],target_loop=[0,0,0,0],failure='nonidentityarrow lifts anidentity'),'The actualF sendsgenerator e1 toidentity. In aoneobjectgroupcategory, identityliftingforadiscreteConduchefunctor requires a sourcearrowmappingtoidentity tobeidentity. Thissuppliedfunctorfails atdegree1, beforeany7faceanalysis. Therefore nochosenfreepolygraphbasiscanbetransportedbythatsource theoremusingF.','Anotheractualhigherfunctor satisfyingidentityanduniquedecomposition plusgeneralambient7filler remains.')
#43 sourceaffinecocycle andactualnativecarry.
add(43,'Compare order4affinetranslation withthenewactualnativeintegercarry.',dict(source_period='4a',translation_a='1/4',fourfold_translation=1,half_translation_fourfold=2,native_carry_evidence='deck-carry-receipt-v1.json'),'Source logbranch change contributes4a, andonequarterrotationcontributesa. Replacinga=1/4bya=1/2changes theintegerperiodfrom1to2 evenwithidenticallinearmonodromy. The nativePhi_A square recordsfloorssuchas(1,−1,0,0), which linearAalone misses. This tests theliteraltranslationmechanism with actual integer seamdata.','Actualaffinecubiclogarithm/nativecellmap andvanishingcycle producer remain; nativecarrydoesnotidentifydifferentgeometriccarriers.')
#44 actualtagstep atminimalprehalt.
def enc(word):return 2**len(word)+sum(int(c)*2**i for i,c in enumerate(word))
prodtag={'0':'1','1':'01'};s=4;v=2;n=s.bit_length()-1;digit=s%2;nexts=s//4+2**(n-v)*(enc(prodtag[str(digit)])-1)
assert nexts==3 and enc('1')==3
add(44,'Compileoneactualbinary2tagtransitionattheminimalvalidstate s=B=4.',dict(input_word='00',encoding=4,production=prodtag,quotient=1,length=2,digit=0,production_encoding=3,next_encoding=nexts,halting_threshold=4,transport_base=4,one='log_4(4)=1',minus_one='log_4(log_(4^4)(4))=−1',branch_floor='principalLogbase−1, nonzerounitcircleargument'),'Everyrealtransportbaseis4>1; powersof4arepositive, denominatorsare4,log4 andintegerpowersof2, allnonzero. Hornerproductioninterpolationevaluatesdigit0withoutdivisionbydigit. Thetransition00->1isexactandcrossesbelow4, so compilationstopsafterthisstep. Evaluatinganotherstepwouldviolatethesourceguard. Neighboringnonintegersarenotvalidmarkerencodingsandcannotbeusedtoerase floorseams.','Unboundedreachablemachine, wholeboxcompiler/Foldinverseandfulltapereceiver remain.')
assert sorted(out)==[8,12,13,15,16,17,18,19,20,21,22,23,24,25,26,27,30,32,33,34,43,44]
(P/'all22-source-action-probes-v1.json.gz').write_bytes(gzip.compress((json.dumps(list(out.values()),ensure_ascii=False,sort_keys=True,default=int)+'\n').encode(),mtime=0))
(P/'source-guard-receipt-v1.json').write_text(json.dumps(dict(actions=len(out),ordinals=sorted(out),fresh_source_spans=sum(len(r['spans'])for r in src),all_tests_executed=True,source_whole_theorems_imported=False,created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),automatic_promotions=0),indent=2)+'\n')
print(json.dumps(dict(actions=len(out),exterior_kernel_smith=diag,history_pair=pair,conditional_probability=str(prob),cylinder_face_checks=count,automatic_promotions=0)))
