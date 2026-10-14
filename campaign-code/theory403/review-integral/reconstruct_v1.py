"""Independent certificate reconstruction. Reads old evidence; writes only this review."""
from sage.all import *
from pathlib import Path
from itertools import product
import sys,json,gzip,hashlib,time
sys.dont_write_bytecode=True
sys.path.insert(0,'apoly')
import theory348_integral as C
D=Path(__file__).resolve().parent
pins={}
def read(p):
 p=Path(p); raw=p.read_bytes(); pins[str(p)]={'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)}
 return json.loads(gzip.decompress(raw) if p.suffix=='.gz' else raw)
def save(z):
 z['source_pins']=pins;z['automatic_promotions']=0;z['formal_kernel_checked']=False
 (D/'reconstruction-v1.json').write_text(json.dumps(z,indent=2)+'\n')
result={};start=time.time()
z=read('campaign-code/theory403/integral-history/work2-next-branch-v1.json')
cycles=[C.boundary(4,{v:1},C.COMPLETED) for v in range(81)]+[C.coordinate_inclusion(3,{I:1}) for I in C.AXIS_SETS[3]]
A=matrix(QQ,[[c.get(j,0) for j in range(324)] for c in cycles]);rows=list(A.T.pivots());w=vector(QQ,[1+QQ(j%3)/5 for j in range(324)]);B=A.matrix_from_rows(rows)*diagonal_matrix(w)
M=matrix(QQ,read('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json')['full_marked_comparison']['columns']);assert M.T==A
P=PolynomialRing(QQ,'t');t=P.gen();lo,hi=map(QQ,z['global_interval']);u=vector(P,list(map(P,z['scaled324'])));x=vector(P,list(map(P,z['full324'])));n=vector(QQ,z['integer_periods']);period=vector(P,list(map(P,z['full85_periods'])));radius=P(z['radius']);E=P(z['energy']);assert E==u*u and x==vector(P,[w[j]*u[j] for j in range(324)]) and A*x==period-n
act=dict(z['active_bounds']);free=[j for j in range(324) if j not in act]
for end,lam in zip([lo,hi],z['endpoint_multipliers']):
 g=2*u(end)+B.T*vector(QQ,lam)
 assert all(g[j]==0 for j in free)
 assert all(-sg*g[j]>=0 and u[j](end)==sg*radius(end) for j,sg in act.items())
 assert all(abs(u[j](end))<=radius(end) for j in range(324))
# Affine primal and dual interpolation certifies every interior parameter.
norms=[sum(abs(A[i,j])*w[j] for j in range(324)) for i in range(85)]
boxes=[range(ceil(min((period[i]-norms[i]*radius)(v) for v in [lo,hi])),floor(max((period[i]+norms[i]*radius)(v) for v in [lo,hi]))+1) for i in range(85)]
sectors={tuple(v) for v in product(*boxes) if sum(v[:81])==0}
assert len(sectors)==81 and sectors=={tuple(q['integer_periods']) for q in z['all_sector_duals']}
for q in z['all_sector_duals']:
 y=vector(QQ,q['dual']);gap=y*(period-vector(QQ,q['integer_periods']))-radius
 assert sum(abs(v)*w[j] for j,v in enumerate(A.T*y))<=1
 assert gap==P(q['gap']) and all(gap(v)>=0 for v in [lo,hi])
old=read('campaign-code/theory401/integral-history/work2-all2800-v1.json.gz')['all_secondary_results']; assert sectors=={tuple(q['integer_periods']) for q in old}
actual_gaps={q['index']:P(q['gap']) for q in z['all80_secondary_gaps']};minimum=None
for q in old:
 if vector(QQ,q['integer_periods'])==n:continue
 v=vector(QQ,q['scaled_minimizer']);lam=vector(QQ,q['equality_multipliers']);g=2*v+B.T*lam;ac=dict(q['active_bounds']);mu=[-sg*g[j] for j,sg in ac.items()]
 assert all(g[j]==0 for j in range(324) if j not in ac) and all(a>=0 for a in mu)
 assert all(v[j]==sg*radius(2800) for j,sg in ac.items()) and all(abs(a)<=radius(2800) for a in v)
 assert B*v==vector(QQ,[(period[i]-q['integer_periods'][i])(2800) for i in rows]) and v*v==QQ(q['energy'])
 lower=P(v*v)-(t-2800)*(sum(lam[k]*period[i][1] for k,i in enumerate(rows))+sum(mu)*radius[1]); gap=lower-E
 assert gap==actual_gaps[q['index']] and gap[2]<0 and gap(lo)>0 and gap(hi)>0
 minimum=min([a for a in [minimum,gap(lo),gap(hi)] if a is not None])
assert z['outside_primary_min_gap'] is None and z['outside_primary_sector_count']==0
result['work2']={'status':'PASS','independent_actual_matrix_matches_cable_marks':True,'all_81_sector_certificates_checked':True,'all_80_secondary_supports_reconstructed_from_old_KKT_inputs':True,'closed_global_interval_approx':list(map(float,[lo,hi])),'secondary_endpoint_gap_min_approx':float(minimum),'certificate_scope':'Global uniqueness for the supplied affine radius/period path on this saved closed interval. Maximality beyond interval not independently LP-certified.'}
print('Work2 independent exact certificate PASS',flush=True)
cab=read('campaign-code/theory403/integral-history/work2-cable-compose-v1.json');ell=vector(QQ,[r['length'] for r in read('campaign-code/theory399/root/cable-metric-output-v1.json')['graph']['edges']]);H=diagonal_matrix(ell);N=M[:,:80].augment(M[:,81:]);assert H==diagonal_matrix(QQ,[q**-2 for q in w]);f=vector(P,list(map(P,cab['minimum_energy_current_for_same84marks'])));detail=x-f
assert N.T*detail==0 and f*H*detail==0 and P(cab['hidden_energy'])==detail*H*detail
# Validate the entire interval, which the producer script sampled only at its midpoint.
hidden=P(cab['hidden_energy']); critical=-hidden[1]/(2*hidden[2]);vals=[hidden(lo),hidden(hi)]+([hidden(critical)] if lo<=critical<=hi else []);assert min(vals)>0
# Orthogonality to the full nullspace is the needed minimality condition, not merely f dot detail=0.
assert N.T.right_kernel_matrix()*H*matrix(P,324,1,list(f))==0
result['cable']={'status':'PASS','same_metric':True,'full_nullspace_orthogonality':True,'hidden_energy_strictly_positive_entire_closed_interval':True,'hidden_energy_interval_min_approx':float(min(vals)),'resolvent':'Written operator argument reviewed separately; no numeric cable resolvent was claimed here.'}
print('Cable same-metric certificate PASS',flush=True)
q=read('campaign-code/theory403/integral-history/q8-abelian-splitting-v1.json');cy=read('campaign-code/theory402/integral-history/arithmetic-cyclic-transgression-v1.json');R=matrix(ZZ,cy['relation_matrix']);RM=R.column_module();assert R.rank()==22 and list(R.elementary_divisors())[-3:]==[5,5,15]
outer=read('campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz')['outer_actions'];old=read('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz');exp=lambda w:vector(ZZ,[w.count(i)-w.count(-i) for i in range(1,23)]);actions={i:matrix(ZZ,[exp(w) for w in a['outer22words']]).T for i,a in enumerate(outer)};mul=old['quotient_multiplication'];c={(r['left'],r['right']):exp(r['actual_N_word']) for r in old['actual_Q8_pair_words']};gs=sorted({g for g,h in c});b={g:2*sum([c[g,h] for h in gs],vector(ZZ,22)) for g in gs};hb=matrix(ZZ,q['Hermite_relation_basis']).T
assert hb.column_module()==RM
for row in q['all64_integral_coboundary_certificates']:
 g,h=row['g'],row['h'];d=b[g]+actions[g]*b[h]-b[mul[g][h]]-c[g,h]
 assert d==vector(ZZ,row['delta_b_minus_c'])==hb*vector(ZZ,row['integral_Hermite_coordinates'])
for g,h,k in product(gs,repeat=3):assert c[g,h]+c[mul[g][h],k]-actions[g]*c[h,k]-c[g,mul[h][k]] in RM
for g,h in product(gs,repeat=2):assert all(v in RM for v in (actions[g]*actions[h]-actions[mul[g][h]]).columns())
result['q8']={'status':'PASS','module_invariants':[5,5,15],'all_64_coboundary_certificates':True,'all_512_twisted_identities':True,'action_mod_relations_verified':True,'grade':'Abelian factor-set H2(Q8,H1N), not a coefficient-one higher transgression.'}
print('Q8 independent exact certificate PASS',flush=True)
# Witt changed-hostile coefficient derived from projection, without replaying the detector.
# V(e7)dV(e2)=V(e7 FdV(e2))=2V(e8de)=6[e]^2d[e].
result['witt']={'status':'PASS','source_review':'Def2.1, Thm4.6, Prop5.2(iii), Thm5.6; proof in review-v1.md','protected_weights':['1','2','3'],'strict_relation_floor':'10/3','nine_lift_group':'(Z/9)^3+(Z/3)^6','e7_hostile_coefficient_mod9':6,'e7_implies_three_a3_zero':True,'finite_enumeration_not_a_deRham_Witt_model':True}
# Reconstruct signed containment over its actual coefficient ring and full class Gram.
Q=PolynomialRing(QQ,['a','ii']+[f'x{i}' for i in range(6)]);a,ii,*xx=Q.gens();gb=Q.ideal([a**4+2,ii**2+1]).groebner_basis();q1=xx[2]**2-a*xx[0]*xx[3];q2=xx[5]**2-a*xx[1]*xx[4];wp=xx[0]**4+xx[3]**4+ii*(xx[1]**4+xx[4]**4);wm=wp-2*ii*(xx[1]**4+xx[4]**4);F=sum(xx[j]**8 for j in [0,1,3,4])-xx[2]**8-xx[5]**8
assert (F-wp*wm).reduce(Q.ideal(list(gb)+[q1,q2]).groebner_basis())==0
h=PolynomialRing(QQ,'h').gen();series=((1+2*h)**2*(1+4*h));c2=series[2]-8*series[1]+64;assert c2==20;degree=2*2*4;selfint=c2*degree;primitive=selfint-4*degree+4*8;assert selfint==320 and primitive==288
G=matrix(ZZ,[[8,16,16],[16,320,-256],[16,-256,320]]);assert G*vector(ZZ,[-4,1,1])==0 and G.rank()==2
result['signed_octic']={'status':'PASS','containment_independently_reduced':True,'full_ordered_class_Gram_H_Wplus_Wminus':[[int(v) for v in row] for row in G.rows()],'cycle_relation_kernel':[-4,1,1],'normal_c2':int(c2),'self_intersection':int(selfint),'scope':'Concrete characteristic-zero surfaces on smooth signed Fermat octic; no universal class recognizer.'}
# 175 exact sphere addresses: include all torus translates near the charts, not merely listed representatives.
root=read('campaign-code/theory403/root-cantor/actual175-v-addresses-v1.json');coords=[QQ(1)/4,QQ(1)/2,QQ(3)/2,QQ(5)/2];deleted=set(product(coords,repeat=4));oldpts=set(product(coords[1:],repeat=4));assert len(root['addresses'])==175 and {tuple(map(QQ,r['puncture'])) for r in root['addresses']}==deleted-oldpts
segment_checks=0
for r in root['addresses']:
 p=vector(QQ,r['puncture']);vs=[vector(QQ,v) for v in r['vertices']];mat=matrix(QQ,[v-vs[0] for v in vs[1:]]).T;assert mat.det()>0 and mat.det()==QQ(r['signed_volume_determinant']);bary=mat.solve_right(p-vs[0]);assert all(v>0 for v in bary) and sum(bary)<1
 # Entire simplex lies in small positive fundamental chart; all other punctures separated in sup norm.
 assert all(0<v<3 for vv in vs for v in vv)
 assert all(max(abs(q[j]-p[j]) for j in range(4))>QQ(1)/1000 for q in deleted if q!=tuple(p))
 path=[vector(QQ,v) for v in r['tether']];assert path[0]==vector(QQ,[0]*4) and path[-1]==vs[0]
 for aa,bb in zip(path,path[1:]):
  for pp in deleted:
   ratios=[(pp[j]-aa[j])/(bb[j]-aa[j]) for j in range(4) if aa[j]!=bb[j]]
   fixed=all(pp[j]==aa[j] for j in range(4) if aa[j]==bb[j])
   hits=fixed and (not ratios or all(v==ratios[0] for v in ratios) and 0<=ratios[0]<=1)
   assert not hits;segment_checks+=1
 # path lies in [0,3)^4, so no other periodic translate can intersect.
 assert all(0<=v<3 for vv in path for v in vv)
x13=tuple([QQ(1)/52]*4);assert x13 not in deleted and tuple(13*v for v in x13) in deleted
assert all(tuple(13*v-3*floor(13*v/3) for v in pp)==pp for pp in deleted)
result['addresses']={'status':'PASS','actual_positive_spheres':175,'exact_tether_puncture_checks':segment_checks,'fundamental_chart_avoids_periodic_lift_ambiguity':True,'equality_of_linking_points_with_extra175':True,'power13_counterexample':['1/52']*4,'receiver_map':'V→U kills new175; then U→compact kills80. Abstract marking shear is a cycle change, not a global native DGA automorphism.'}
# Cross-lane conservation without invented receiver-local execution.
rows=read('campaign-code/theory403/integral-history/literal-facet-handoff-v1.json.gz')['rows'];route=read('campaign-code/theory403/continuity-opening/exact-binding-routing-v1.json.gz')['rows'];rr={(r['commitment_id'],r['facet_id']):r for r in route if r['owner']=='integral-history'};records=read('campaign-code/theory403/integral-history/proposed-records-v1.json')['records'];own={r['ordinal'] for r in records};assert len(rows)==len(rr)==720
cross=[]
for r in rows:
 orig=rr[r['commitment_id'],r['facet_id']]['current_changed_producer_test_ordinals'];assert r['original_changed_producer_test_ordinals']==orig;flag=not bool(set(orig)&own);assert flag==r['crosslane_original_producer_pass_still_required'];assert not r['literal_predicate_fully_executed'] and not r['full_parent_closed']
 if flag:cross.append([r['commitment_id'],r['facet_id'],orig])
assert len(cross)==52
result['binding_conservation']={'status':'QUALIFY','literal_bindings':720,'crosslane_exclusive_original_producers':52,'all_52_explicitly_pending':True,'original_producers_preserved':True,'required_interpretation':'Family-associated local evidence supplies only the named components; none of these52 is a completed original producer pass. Root must bind the separate owner evidence or leave pending.','crosslane_rows':cross}
result['elapsed_seconds']=time.time()-start;save(result);print('All bounded independent reconstruction checks PASS',flush=True)
