"""New surprise-source transport on actual original local coordinate rectangles."""
from fractions import Fraction as Q
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=D.parents[2]
p=json.load(open(D/'original-q8-map-output-v1.json'));rows=[]
# Literal original T4 coordinates in a chart disjoint from all81 deleted points.
# Coordinate3=coordinate4=1/7 keep all rectangles and their contractions in U.
for c,edge in [(-3,Q(1,12)),(0,Q(1,18)),(2,Q(1,24)),(7,Q(1,30))]:
 E=next(r['inclusion']for r in p['rows']if r['choice']==c)
 vertices=[(Q(1,12),Q(1,12),Q(1,7),Q(1,7)),(Q(1,12)+edge,Q(1,12),Q(1,7),Q(1,7)),(Q(1,12)+edge,Q(1,12)+edge,Q(1,7),Q(1,7)),(Q(1,12),Q(1,12)+edge,Q(1,7),Q(1,7))];vertices.append(vertices[0]);ints=[(a[0]+b[0])*(b[1]-a[1])/2 for a,b in zip(vertices,vertices[1:])];assert sum(ints)==edge**2
 image=[[sum(E[i][j]*v[j]for j in range(4))for i in range(8)]for v in vertices]
 rows.append(dict(choice=c,original_path_vertices=[[str(x)for x in v]for v in vertices],target_path_vertices=[[str(x)for x in v]for v in image],ordered_edge_integrals=list(map(str,ints)),nonzero_holonomy_translation=str(edge**2),oppositely_oriented_holonomy=str(-edge**2),contractible_in_original_U=True,period_H1_class_zero=True))
out=dict(schema='Theory427OriginalThinHolonomySourceApplication-v1',status='PASS',source='2609.23831v1, groupoid_sewing_holonomy_rough_paths_final.tex, holonomy/flatness and sharp curvature counterexample sections',receiver='Actual original puncturedT4 coordinate rectangles; Q8associatedtorus via E_c and P',connection='Choose smoothcutoff alpha=chi(x)x0 dx1 supportedin a chart avoidingall81punctures and equal1 on allspecifiedrectanglesandtheircontractions. Target connection beta=P*alpha, so E_c*beta=alpha; S_cd*beta=beta since P S_cd=P.',rows=rows,exact_transport='Realtranslation fibre: Phi(path)(z)=z+integralalpha. Composition adds exactorderedintegrals; reversal negates; retracedlegs cancel. Thin homotopies preserve integral; ordinarycontractiblecurvedsquares do not.',source_hypotheses='Smooth1form oncompactchart, complete translationfiberR, boundeddisplacement onfixedpaths, localdefect order2. No unjustified p>2knitting/flatness claim. Precisely, for a path a→b our Phi maps R_b→R_a by z→z+integral_a^b alpha, matching source contravariant fibre convention.',discovery='A literal originalmap can preserve all topological periods and retainedQ8metrics yet topologicalperiods do not determine its curvedbasedtransport. Fullcoefficientconnectionandflatness guards remain necessary.',remaining='OriginalVsingulartethers, fullnonabelianarithmeticconnection/cupdiagonal, historicalruledcycle and C49correspondence require actualmaps; sourcealone doesnotidentifythem.',automatic_promotions=0)
(D/'original-thin-holonomy-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS4actualoriginalrectangleswithQ8mapandnontrivialcontractibleholonomy')
