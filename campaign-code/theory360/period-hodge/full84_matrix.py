from sage.all import *
from itertools import product
import json
import theory348_integral as n
import theory359_periods as prior
import theory358_periods as old
import theory360_period_hodge as new
K=new.field();z=K.gen();labels=n.top_labels()
frozen=json.load(open('campaign-code/theory359/periods/actual-full-period-matrix.json'));compat=json.load(open('campaign-code/theory360/period-hodge/inherited44-compatibility.json'));analytic=json.load(open('campaign-code/theory360/period-hodge/analytic-period-probe.json'));sel=json.load(open('campaign-code/theory360/period-hodge/projective-permutation-probe.json'))['selected_new_independent_producers']
covered=set()
for I,h in frozen['old_forms']:
 if h:
  c=[0]*5;k,ell=[i for i in range(5)if i not in I];c[k]=-h;c[ell]=h;covered.add(tuple(x%3 for x in c[1:]))
for pair,f in frozen['new_forms']:
 c=tuple(f*int(i not in pair)%3 for i in range(5));covered.add(c[1:])
assert len(covered)==40
missing=[r for r in analytic['rows']if tuple(r['character'])not in covered];assert len(missing)==40
columns=[old.top_coordinates(I,k)for I in old.TRIPLES for k in range(3)]+[prior.elliptic_tube_coordinates(*t)for t in prior.family()]+[n.top_coordinates(new.native_chain(tuple(q['permutation']),tuple(q['sheet'])))for q in sel]
C=matrix(ZZ,[[col.get(l,0)for col in columns]for l in labels]);P=matrix(K,84,len(columns))
for e in frozen['entries']:P[e['row'],e['column']]=sum(K(str(c))*z**i for i,c in enumerate(e['coefficients']))
for r,row in enumerate(compat['new_entries']):
 for j,e in enumerate(row):P[r,120+j]=sum(K(str(c))*z**i for i,c in enumerate(e))
for j,row in enumerate(missing):
 a=row['homogeneous_exponents'];char=row['character']
 for col,cc in enumerate(columns):
  total=K(0)
  for v in range(81):
   if v==n.DEFAULT_ROOT:continue
   total+=cc.get(('boundary',v),0)*z**sum(a[i]*(n.VERTICES[v][i-1]+1)for i in range(1,5))
  P[44+j,col]=total
assert P.rank()==84 and not P*C.right_kernel_matrix().transpose()
generic=sum(all(c!=0 for c in r['character'])for r in missing);surface=len(missing)-generic
# Quotient by the primitive inherited lattice retains the original resonant overlap accounting.
out={'schema':'Theory360CompleteActualRegularPeriodMatrix-v1','shape':list(P.dimensions()),'native_class_matrix_rank':int(C.rank()),'regular_period_matrix_rank':int(P.rank()),'all_native_relations_annihilated':True,'relations':int(C.ncols()-C.rank()),'old44_rows_preserved':True,'missing40_residue_rows':missing,'generic_rows':generic,'new_surface_rows':surface,'six_resonant_generic_overlap_count':sum(all(x!=0 for x in r['character'])and r['homogeneous_exponents'][0]%3==0 for r in missing),'coefficient_field':'Q(zeta3) after each written nonzero analytic Gamma row normalization','matrix':[[[str(e[i])for i in range(2)]for e in row]for row in P.rows()],'native_columns':[list(map(int,C.column(j)))for j in range(C.ncols())],'full_integral_basis':False,'full_integral_weight_deck_split':False,'automatic_promotions':0}
open('campaign-code/theory360/period-hodge/full84-actual-period-matrix.json','w').write(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k not in('matrix','native_columns','missing40_residue_rows')},indent=2))
