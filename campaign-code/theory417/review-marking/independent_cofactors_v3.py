from sage.all import *
from pathlib import Path
import json,time,hashlib
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;tstart=time.time();PREC=3072
CI=ComplexIntervalField(PREC);Q=PolynomialRing(QQ,'w');w=Q.gen();X=PolynomialRing(QQ,'x');x=X.gen()
cp='campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json';fp='campaign-code/theory417/root/marking/cofactor-complete-v2.json';sp='campaign-code/theory417/root/marking/complete-relation-selection-v1.json';hp='campaign-code/theory417/root/marking/principal174-compilation-v1.json'
cat=json.loads((ROOT/cp).read_text())['generators'];cof=json.loads((ROOT/fp).read_text());sel=json.loads((ROOT/sp).read_text());principal=json.loads((ROOT/hp).read_text());A=matrix(ZZ,principal['NS_class_matrix']);h=(A[96]+A[174])/2;degrees=sel['degrees'];za=QQbar.zeta(12)
# Retained field bridges are checked as exact inverse polynomial identities,
# without rebuilding producer's relative-field/absolute-field machinery.
bridges={};bindings=[]
for model,idx in [(0,116),(1,162)]:
 cf=cat[idx]['coefficient_field'];poly=cf.get('absolute_polynomial',cf.get('base_polynomial'));K=NumberField(X(poly),'k');k=K.gen();gg=K(sage_eval(cf.get('g_in_k',cf.get('g_in_base')),locals={'k':k}));zz=K(sage_eval(cf.get('z12_in_k',cf.get('z12_in_base')),locals={'k':k}));assert zz**4-zz**2+1==0
 gp=Q(cat[0 if model==0 else 48]['coefficient_field']['g_polynomial']);assert gp(gg)==0
 expr=next(r['k_expression_in_g_z12']for r in cof['places']if r['model']==model and 'k_expression_in_g_z12'in r)
 assert K(sage_eval(expr,locals={'g':gg,'gg':gg,'G':gg,'z12':zz}))==k
 bridges[model]=expr;bindings.append(dict(model=model,absolute_degree=int(K.degree()),inverse_g_z12_bridge_exact=True))
# Interval-separated real clusters, with exact conjugacy identifying equal real parts.
# This preserves exact lexicographic ordering without costly algebraic-real comparisons.
ordering=[]
def ordered_roots(model):
 rr=Q(cat[0 if model==0 else 48]['coefficient_field']['g_polynomial']).roots(QQbar,multiplicities=False)
 rr.sort(key=lambda a:float(CI(a).real().center()));clusters=[]
 for a in rr:
  if clusters and CI(a).real().overlaps(CI(clusters[-1][0]).real()):clusters[-1].append(a)
  else:clusters.append([a])
 out=[]
 for group in clusters:
  if len(group)>2:assert all(a==-a.conjugate() for a in group)
  elif len(group)==2:assert group[0]==group[1].conjugate()
  group.sort(key=lambda a:float(CI(a).imag().center()))
  assert all(CI(a).imag().upper()<CI(b).imag().lower() for a,b in zip(group,group[1:]))
  out+=group
 for left,right in zip(clusters,clusters[1:]):assert CI(left[0]).real().upper()<CI(right[0]).real().lower()
 ordering.append(dict(model=model,cluster_sizes=list(map(len,clusters)),exact_conjugate_ties=True,interval_separation_certified=True))
 return out
roots={model:ordered_roots(model)for model in [0,1]}
print('Exact inverse field bridges and certified root ordering PASS',time.time()-tstart,flush=True)
R=PolynomialRing(CI,['t','u','z','V'],order='lex');t,u,z,V=R.gens();curves={};rows_cache={};normalizers=[]
def curve(i):
 if i in curves:return curves[i]
 if i>=174:
  assert 174<=i<=179;q,B=curve(i-78);curves[i]=(q,{e:-a for e,a in B.items()});return curves[i]
 cf=cat[i]['coefficient_field'];env=dict(t=t,u=u,z=z,V=V,i=CI(za**3),ii=CI(za**3),zeta3=CI(za**4),zz3=CI(za**4),rt2=CI(AA(2).sqrt()),r=CI(AA(3)**(QQ(1)/3)),cube_root_3=CI(AA(3)**(QQ(1)/3)))
 if i<96:
  model=0 if i<48 else 1;g=roots[model][cf['g_root_index']];c=(-sage_eval(cf['c_equation'],locals={'g':g,'c':QQbar(0)}))if model==0 else (g*g)**(QQ(1)/3);env.update(g=CI(g),c=CI(c))
 elif 'absolute_polynomial'in cf:
  g=CI(roots[0][cf['embedding']['g_root_index']]);env['k']=sage_eval(bridges[0],locals={'gg':g,'G':g,'g':g,'z12':CI(za)})
 elif 'base_polynomial'in cf:
  g=CI(roots[1][0]);env['k']=sage_eval(bridges[1],locals={'gg':g,'G':g,'g':g,'z12':CI(za)})
 q=R(sage_eval(cat[i]['ideal_generators'][0],locals=env));v=R(sage_eval(cat[i]['ideal_generators'][1],locals=env));normalizer=v.monomial_coefficient(V);assert not normalizer.contains_zero();B=-v(V=0)/normalizer
 assert all(e[3]==0 for e in q.exponents()+B.exponents());qd={tuple(map(int,e[:3])):a for e,a in q.dict().items()};bd={tuple(map(int,e[:3])):a for e,a in B.dict().items()};assert all(not a.contains_zero()for a in qd.values());normalizers.append(dict(index=i,normalized_nonzero_V_coefficient=True));curves[i]=(qd,bd);return curves[i]
def exps(d):return [(a,b,d-a-b)for a in range(d+1)for b in range(d-a+1)]
def restrictions(i,sgn,d):
 key=(i,sgn,d)
 if key in rows_cache:return rows_cache[key]
 q,B=curve(i);lead=max(q,key=lambda e:(e[1],e[0],e[2]));lc=q[lead];tail={e:a for e,a in q.items()if e!=lead}
 # Iterative multivariate division, no recursive producer reduction code.
 def reduce(poly):
  p=dict(poly);out={}
  while p:
   e=max(p,key=lambda e:(e[1],e[0],e[2]));a=p.pop(e)
   if all(e[j]>=lead[j]for j in range(3)):
    delta=tuple(e[j]-lead[j]for j in range(3))
    for v,b in tail.items():
     ee=tuple(delta[j]+v[j]for j in range(3));p[ee]=p.get(ee,CI(0))-a*b/lc
   else:out[e]=out.get(e,CI(0))+a
  return out
 cols=[reduce({e:CI(1)})for e in exps(d)]
 for e in exps(d-3):cols.append(reduce({tuple(e[j]+v[j]for j in range(3)):sgn*a for v,a in B.items()}))
 rows_cache[key]=cols;return cols
certs=[]
for number,c in enumerate(cof['certificates']):
 rel=sel['selected'][number];v=vector(ZZ,rel['vector']);assert v*A==0
 support=[A[sp['catalog_index']] if sp['sheet_sign']==1 else degrees[sp['catalog_index']]*h-A[sp['catalog_index']]for sp in rel['effective_support']];assert len(set(map(tuple,support)))==len(support);assert sum(support)==rel['weighted_section_degree']*h
 d=c['weighted_degree'];refs=list(reversed(c['cofactor_matrix_row_references']));powers=list(reversed(c['exact_row_scaling_powers2']));colnums=list(reversed(c['certified_minor_columns']));N=[]
 for ref,power in zip(refs,powers):
  cols=restrictions(ref['catalog_index'],ref['sheet_sign'],d);e=tuple(ref['monomial']);N.append([cols[j].get(e,CI(0))/(QQ(2)**power)for j in colnums])
 # Changed row/column ordering and last certified nonzero pivot, avoiding producer QR.
 determinant=CI(1);n=len(N)
 for j in range(n):
  eligible=[r for r in range(j,n)if not N[r][j].contains_zero()];assert eligible,(number,j)
  p=eligible[-1]
  if p!=j:N[p],N[j]=N[j],N[p];determinant=-determinant
  pivot=N[j][j];determinant*=pivot
  for r in range(j+1,n):
   ratio=N[r][j]/pivot
   for s in range(j+1,n):N[r][s]-=ratio*N[j][s]
 assert not determinant.contains_zero()
 certs.append(dict(relation_number=number,degree=d,minor_size=n,zero_excluded=True,determinant_interval=str(determinant)))
 if number%10==0 or number==59:print('Independent cofactor',number,'PASS',time.time()-tstart,flush=True)
out=dict(schema='Theory417IndependentCofactorReview-v1',automatic_promotions=0,precision_bits=PREC,all60_nonzero=True,methods=['Exact inverse g/z12 field bridge identities','Certified interval ordering of all roots with exact conjugate ties instead of producer isolation boxes','Independent iterative polynomial division and equation normalization','Reversed saved rows/columns; last certified nonzero interval pivot; no QR'],field_bindings=bindings,root_ordering=ordering,curve_normalizations=normalizers,all_effective_support_classes_distinct=True,all_NS_relation_degree_identities=True,certificates=certs,elapsed_seconds=time.time()-tstart,inputs=[dict(path=p,sha256=hashlib.sha256((ROOT/p).read_bytes()).hexdigest(),bytes=(ROOT/p).stat().st_size)for p in [cp,fp,sp,hp]])
(D/'independent-cofactor-receipt-v3.json').write_text(json.dumps(out,indent=2)+'\n');print('ALL60 PASS',time.time()-tstart)
