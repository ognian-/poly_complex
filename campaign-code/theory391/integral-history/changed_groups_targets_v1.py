from pathlib import Path
from itertools import product
from fractions import Fraction as Q
import json,sys
from sage.all import matrix,vector,ZZ,QQ,GF
D=Path(__file__).parent
def save(n,o):(D/(n+'.json')).write_text(json.dumps(dict(o,automatic_promotions=0),sort_keys=True,indent=2,default=int)+'\n')
chars=[]
for a,b,c in[(-1,1,1),(1,-1,-1),(-1,-1,1)]:
 d1=matrix(ZZ,1,3,[a-1,b-1,c-1]);d2=matrix(ZZ,3,2,[[1-b,1-c],[a-1,0],[0,a-1]]);assert d1*d2==0;K=d1.right_kernel_matrix();T=matrix(ZZ,[K.row_module().coordinate_vector(v)for v in d2.columns()]).transpose();sn=T.smith_form()[0];chars.append(dict(character=[a,b,c],d1=list(map(list,d1.rows())),d2=list(map(list,d2.rows())),H0_torsion=2,H1_free=K.nrows()-T.rank(),H1_torsion=[abs(int(z))for z in sn.diagonal()if abs(z)>1],H2_free=d2.ncols()-d2.rank()))
save('new-clique-intersection-resolution-v1',dict(schema='Theory391CliqueIntersection-v1',tests=[38],flag_complex='Two triangles012 and123 gluedalong actualedge12; maximalcliqueintersection is theedge, not only avertex.',RAAG='A=Z² timesF2, generators1,2central and0,3free; allheight1.',BB_kernel='Kernelheight is Z timesF2 generateda=g1g2^-1,b=g0g2^-1,c=g3g2^-1. This is the actualclique-spannerpresentation, with[a,b]=[a,c]=1.',resolution='Universalcover ofS1 timesrose2 isR timesCayleytree. CellularZGresolution hasranks1,3,2; d1=(a-1,b-1,c-1), d2columns(1-b,a-1,0),(1-c,0,a-1). Contractibility proves exactness beforecoefficient specialization.',characters=chars,retained_reflection='Reflection0<->3 fixes vertices1,2 and sharededge. Thus invariantintegral0chains nowhave augmentation1 via eitherfixedvertex, unlike theoldreflectionpath2Z obstruction. The two fixedvertices give two retainedchoices, related by thecommonedge; canonicality doesnotfollow.',source_supplement_guard='The finitegroup character-acyclicity source cannot be inferred forZ timesF2: character(1,-1,-1) hasnonzero rationalH1,H2, whereas charactersnontrivialoncentralZ are acyclic overQ but retain2torsionoverZ.'))
sys.path.insert(0,'apoly');import theory348_integral as C
labels=C.top_labels();cycles=C.top_basis();duals=C.top_dual();chosen=labels[:4];P=matrix(ZZ,4,324,{(j,i):a for j,l in enumerate(chosen)for i,a in duals[l].items()});B=matrix(ZZ,324,486,{(j,i):a for j in range(324)for i,a in C.boundary(3,{j:1}).items()});# The chain map's target differentialzero needs sourceclosedcochains; targetmap applied boundary2 hasdifferent variance, so check againstactualtop cycles separately.
E=matrix(ZZ,[[sum(a*duals[l].get(i,0)for i,a in cycles[k].items())for k in chosen]for l in chosen]);assert E==1
save('fourth-marked-residue-v1',dict(schema='Theory391FourthLogResidue-v1',tests=[39],target='Double suspension ofP1 minus{0,1,2,3,infinity}, homotopyequivalent towedge4S3.',source='Actualoriginal1215cellX3 with324topcells and84markedclasses.',chosen_marks=chosen,cell_degrees=[[[int(i),int(a)]for i,a in sorted(duals[l].items())]for l in chosen],mark_evaluation=list(map(list,E.rows())),kernel_rank=80,actual_map='Collapse theoriginal2skeleton, producingwedge324S3, and usefour integraldegree pinchmaps on eachoriented3cell. This gives anactualcontinuousmarkedmap, with anexplicit fourthresiduegenerator; no literalalgebraicmap isbeing asserted.',algebraic_receiver_probe='The separate smoothaffineY=(P1 minusfivepoints) timesGm² hasH3=Z(-3)^4, weight6. It supplies actualdegree3 logarithmicforms (dz/(z-a)) wedge du/u wedge dv/v for a=0,1,2,3, but a map froma pureweight3 properH3 source would be zero bystrictness ofweights. The originalpolyX3 currentlyhas no suppliedalgebraicMHSmarking, so this tests anobstructioncondition ratherthan assigning itweight3.',source31_residual='An actualfiltered algebraic chainmap with sourceweight and boundaryspecialization data isstillneeded; thetopologicalpinchmap alonecannot discharge thatpredicate. Full84/95 faithfulnessstillopen.'))
# Literal fullSL2(F2) barhomology, not another triangularsubgroup control.
G=[tuple(v)for v in product(range(2),repeat=4)if(v[0]*v[3]-v[1]*v[2])%2==1];one=(1,0,0,1);H=[g for g in G if g!=one];ix={g:i for i,g in enumerate(H)}
def mul(g,h):return((g[0]*h[0]+g[1]*h[2])%2,(g[0]*h[1]+g[1]*h[3])%2,(g[2]*h[0]+g[3]*h[2])%2,(g[2]*h[1]+g[3]*h[3])%2)
bs={n:list(product(H,repeat=n))for n in[1,2,3]};ds={}
for n in[2,3]:
 idx={w:i for i,w in enumerate(bs[n-1])};M=matrix.zero(ZZ,len(bs[n-1]),len(bs[n]))
 for j,w in enumerate(bs[n]):
  terms=[(w[1:],1),(w[:-1],(-1)**n)]+[(w[:i-1]+(mul(w[i-1],w[i]),)+w[i+1:],(-1)**i)for i in range(1,n)]
  for a,sg in terms:
   if one not in a:M[idx[a],j]+=sg
 ds[n]=M
assert ds[2]*ds[3]==0;K=ds[2].right_kernel_matrix();T=matrix(ZZ,[K.row_module().coordinate_vector(v)for v in ds[3].columns()]).transpose();diag=[abs(int(z))for z in T.smith_form()[0].diagonal()if z];mod2dim=ds[2].ncols()-ds[2].change_ring(GF(2)).rank()-ds[3].change_ring(GF(2)).rank()
save('literal-SL2F2-bar-v1',dict(schema='Theory391LiteralSL2F2-v1',source_actions=[20],group_elements=G,normalized_bar_dimensions=[5,25,125],d2=list(map(list,ds[2].rows())),d3=list(map(list,ds[3].rows())),H2_integral_free=K.nrows()-T.rank(),H2_integral_torsion=[z for z in diag if z>1],H2_mod2_dimension=mod2dim,derivation='FullsixelementSL2(F2) normalizedbarcomplex, includingall incomingdegree3boundaries. Smithquotient computesactualH2integral; separate mod2ranks detectTorfromabelianizationC2.',remaining='This executesfullfinitegroupbarinput andincomingd3. It doesnot supply the sourcepaper filteredSL2 complex or a higherpageincomingd2 for the originalinfinitegroup.'))
print('cliquechars',[(r['H1_free'],r['H1_torsion'],r['H2_free'])for r in chars],'fourthmark',chosen[-1],'SL2F2H2',K.nrows()-T.rank(),[z for z in diag if z>1],mod2dim)
