from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
# Exact finite graph-Cstar representation of the oriented actual chamber.
# Paths ending at sink2: empty2, edge12, edge02, edge01edge12.
paths=[(2,), (1,2),(0,2),(0,1,2)];vertices={v:diagonal_matrix(ZZ,[int(p[0]==v)for p in paths])for v in range(3)};edges=[(0,1),(0,2),(1,2)];S={}
for a,b in edges:
 M=matrix.zero(ZZ,4)
 for j,p in enumerate(paths):
  if p[0]==b:M[paths.index((a,)+p),j]=1
 S[a,b]=M;assert M.T*M==vertices[b]
for v in[0,1]:assert sum((S[e]*S[e].T for e in edges if e[0]==v),matrix.zero(ZZ,4))==vertices[v]
assert sum(vertices.values(),matrix.zero(ZZ,4))==identity_matrix(ZZ,4)
# Actual old chamber coefficientunipotent cannot be unitary forany positive definite metric.
h=matrix(ZZ,[[1,128,0],[0,1,0],[0,0,1]]);assert (h-identity_matrix(ZZ,3))**2==0 and h!=identity_matrix(ZZ,3)
# Graph of actual original Work2 is connected, hence Lindblad jumpcommutant isI81tensorM2.
L=matrix(QQ,json.load(open('campaign-code/theory398/root/marked-flux-metric-v1.json'))['boundary_capacitance']);graph=Graph([list(range(81)),[(i,j)for i in range(81)for j in range(i+1,81)if L[i,j]!=0]],format='vertices_and_edges');assert graph.is_connected();assert all(L[i,j]<=0 for i in range(81)for j in range(81)if i!=j)
# Actual Frobenius-polynomial rationalcrystalline idempotent.
P=PolynomialRing(QQ,'T');T=P.gen();p0=T*T+3;p1=T*T+3*T+3;minimal=p0*p1;E0=-(T*p1)/9;assert (E0*E0-E0)%minimal==0 and E0%p0==1 and E0%p1==0
assert lcm(c.denominator()for c in E0)==9
out={'schema':'Theory405ActualFiniteGraphGKSLAndCrystalAdapters-v1','building_graph':{'actual_chamber':'Theory404 latticesdiag(64,1,1),diag(64,1,2),diag(128,1,2), oriented0→1→2 plus0→2','path_basis':paths,'edge_partial_isometries':{str(e):[[int(a)for a in r]for r in M.rows()]for e,M in S.items()},'Cstar_algebra':'M4(C), explicitallpaths-to-sinkrepresentation; addingfullrank3coefficientendomorphismsgivesM12(C)','unital_M162_obstruction':'Aunital*-homomorphismM12→M162requires162=12m, impossible. Thisrulesoutthisliteral finitechamber coefficientalgebra embedding into thefixedrootM162receiver, not allbuilding/graph-Cstar comparisons.','coefficient_guard':'TheactualstabilizerI+128E12 is nontrivialunipotent, hence cannot beunitary foranypositivedefinitemetric. Originalintegrallatticeactionisnot aunitarygraph-Cstar coefficientaction.'},'GKSL':{'original_graph_vertices':81,'edges':graph.num_edges(),'connected':True,'fixed_algebra':'I81 tensor M2','proof':'For the symmetricoriginaljumpfamilyEij tensorI2, the tracialDirichletform is apositive sumofcommutatornorms. Its kernel is thecommutant of alljumps. ConnectededgesgenerateM81, so thecommutantisI81tensorM2.','actual_invariant_block_algebra':'Directsum over81vertices M2, acted onbytheoriginalclassicalmatrix on eachmatrixentry; this islargerthan thefixedalgebra andsuppliesanactualstatefulnoncommutative receiver.','source_embedding_guard':'The fixedM2 cannotfaithfullycontainM6; thisexcludesonly anembeddingclaimthat makesallsourceobservablesconserved. A nontriviallyevolvingM6 invariantembedding/PFreturnisstillopen.'},'actual_crystal':{'curve':'v³-v=y⁴-y² overF3','actual_characteristic_polynomial':'(T²+3)(T²+3T+3)²','Newton_slopes':['1/2']*6,'slope_proof':'EachquadraticNewtonpolygonjoins(0,1)to(2,0), withmiddlecoefficientzeroorvaluation1 abovetheline. Thusall6slopes1/2; a-number2 fromactualCartiermeanssupersingularbutnotsuperspecial.','canonical_rational_rank2_Frobenius_projector':str(E0),'canonical_rational_rank4_complement':str(1-E0),'minimal_polynomial':str(minimal),'idempotence_verified':True,'minimum_denominator_in_reduced_polynomial_representation':9,'proof':'TheactualJacobian isisogenous overF3 toits threequotientelliptics, soF issemisimple andannihilated byp0p1. The displayedBezoutprojectors actonitsactualrationalcrystallinecohomology.','integral_guard':'Denominator9 inthiscanonicalpolynomialformula doesnotproveallintegralprojectorimpossibility; itdoespreventcallingthis formula an integralprimitivebasis or the embeddedPhi/Psi matrices. Exactintegrallattice/Hodge/polarizationadaptersremain.'},'automatic_promotions':0}
(D/'finite-operator-crystal-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actualchamberM4/M12, unitaldimensionguard, originalGKSLfixedM2, actualrationalcrystalprojectors')
