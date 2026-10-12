from pathlib import Path
import json,gzip
from sage.all import matrix,vector,QQ,ZZ,PolynomialRing
D=Path(__file__).resolve().parent
x=json.load(open('campaign-code/theory387/root/native-cell-metric-v1.json'));boundary=matrix(QQ,x['signed_boundary']);labels=x['cell_labels'];I0=[i for i,a in enumerate(labels)if a[0]==0];I1=[i for i,a in enumerate(labels)if a[0]==1];I2=[i for i,a in enumerate(labels)if a[0]==2]
B1=boundary.matrix_from_rows_and_columns(I0,I1);B2=boundary.matrix_from_rows_and_columns(I1,I2)
h=vector(QQ,[QQ(3*i+2)/13 for i in range(len(I0))]);fi=vector(ZZ,[(-1)**i*(i%4)for i in range(len(I1))]);f=fi+B1.transpose()*h
lift=vector(QQ,[-q+(q+QQ(1)/2).floor()for q in h]);assert max(abs(q)for q in lift)<=QQ(1)/2
ft=f+B1.transpose()*lift;assert all(q in ZZ for q in ft)and B2.transpose()*ft==B2.transpose()*f
bound=max(sum(abs(q)for q in B1.column(j))for j in range(B1.ncols()))/2;assert max(abs(q)for q in ft-f)<=bound
# Actual CW <u|u^3>: rational f(u)=1/3 has integral delta1 but no integer filling.
hostile={'d2':[[3]],'f':['1/3'],'delta_f':[1],'integral_image':'3Z','admissible':False,'reason':'Integral-valued coboundary is not an integral coboundary.'}
# New three-edge interval and two endpoint components, literal relative chain.
di=matrix(ZZ,[[-1,0,0],[1,-1,0],[0,1,-1],[0,0,1]]);relative=di.matrix_from_rows([1,2]);assert relative.right_kernel_matrix().nrows()==1
# Clique presentation on the actual five-vertex graph: tree 0i collapses, four chords.
g=json.load(gzip.open(D/'building-history-nerve-v1.json.gz','rt'));cs=g['circuits'];edges=cs['edges'];chords=cs['four_free_chords'];tree=set(cs['tree']);relations=[]
for c in cs['oriented_simple_circuits']:
 if len(c['vertices'])==3:
  rel=[(a,s)for a,s in c['word']if a not in tree];relations.append({'vertices':c['vertices'],'oriented_chord_word':rel})
# Triangles through0 kill each chord. Tietze elimination substitutes that generator=1;
# the residual triangle123 then reduces to the empty word, both orientations.
kill={}
for r in relations:
 if 0 in r['vertices']:
  assert len(r['oriented_chord_word'])==1
  a,s=r['oriented_chord_word'][0];kill[a]=dict(triangle=r['vertices'],sign=s)
assert set(kill)==set(chords)
assert all(all(a in kill for a,s in r['oriented_chord_word'])for r in relations)
# The graph map to four original X3 loops deliberately does not extend across these2cells.
obstruction=[]
for r in relations:
 image=[sum(s for a,s in r['oriented_chord_word']if a==chord)for chord in chords]
 if any(image):obstruction.append(dict(triangle=r['vertices'],four_period_boundary=image))
assert len(obstruction)==len(relations)
# Polynomial marker x+E vs E in a declared N[x,E] sublanguage; integer powers retainit.
P=PolynomialRing(ZZ,2,names=('x','E'));xx,E=P.gens();left=xx+E;right=E
marker_checks=[]
for n in range(1,6):
 for op in ('power','multiply','add'):
  f0,f1=(left**n,right**n)if op=='power'else((left*(xx+n),right*(xx+n))if op=='multiply'else(left+xx**n,right+xx**n))
  a,b=f0(E=0),f1(E=0);marker_checks.append(dict(op=op,n=n,markers=[str(a),str(b)],different=a!=b));assert a!=b
out=dict(schema='Theory387RemainingLiteralSourceProbes-v1',source19_integral_correction={'receiver':'Actual addressed root Work2 cube, degree1 cochains','f':list(map(str,f)),'integral_filling_input':list(map(str,fi)),'half_unit_lift':list(map(str,lift)),'corrected_integer_cochain':list(map(str,ft)),'same_coboundary':True,'lifting_volume_H1':0,'norm_bound':str(bound),'actual_error':str(max(abs(q)for q in ft-f)),'hostile':hostile},source15_endpoint_components={'boundary':[list(r)for r in di],'relative_boundary':[list(r)for r in relative],'relative_H1_rank':1,'absolute_interval_H1':0,'relative_generator':[1,1,1],'guard':'Collapsing both endpoint components to one point differs from taking their separate component quotients.'},source26_clique_Tietze={'both_orientations':relations,'legal_defining_generator_eliminations':kill,'remaining_relations_after_substitution':'empty','fundamental_group':'trivial','graph_to_original_X3_extension_obstructions':obstruction,'guard':'The chosen graph map to four primitive originalX3 loops is real, but it cannot extend to this clique nerve because every displayed triangular image has a nonzero original period. Retaining free history does not erase the obstruction.'},source24_marker={'E_interpretation':'formal x^x marker on x>0; N[x,E] is only the declared arithmetic sublanguage','checks':marker_checks,'composition_inverse_guard':'No inverse/composition closure inferred; an admitted arbitrary-power identity requires its full argument DAG and principal branch. The separate admissible scalar M=x-y example obstructs universal macrochain claims.'},automatic_promotions=0)
(D/'remaining-source-probes-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('actual cube integral correction; both endpoint control; 10 oriented triangle extension obstructions; 15 marker checks')
