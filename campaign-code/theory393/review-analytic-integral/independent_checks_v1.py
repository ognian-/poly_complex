"""Independent exact reconstruction; reads sealed packets and writes only here."""
import sys,json,gzip,hashlib,itertools
from pathlib import Path
from math import factorial
from sage.all import QQ,ZZ,matrix,vector,PolynomialRing,ceil,floor
sys.dont_write_bytecode=True
ROOT=Path.cwd(); D=Path(__file__).parent; I=ROOT/'campaign-code/theory393/integral-history'; N=ROOT/'campaign-code/theory393/analytic'
def read(p):
    return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
checks={}; pins=[]
for lane in [I,N]:
    seal=read(lane/'seal-v1.json'); count=0
    for f in seal['files']:
        p=Path(f['path']); p=p if p.is_absolute() else ROOT/p
        assert p.stat().st_size==f['bytes'] and hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256'],p
        count+=1
    pins.append(dict(path=str((lane/'seal-v1.json').relative_to(ROOT)),sha256=hashlib.sha256((lane/'seal-v1.json').read_bytes()).hexdigest(),files_verified=count))
sys.path.insert(0,str(ROOT/'apoly')); import theory348_integral as C
cycles=[C.boundary(4,{j:1},C.COMPLETED) for j in range(81)]+[C.coordinate_inclusion(3,{a:1}) for a in C.AXIS_SETS[3]]
A=matrix(QQ,85,324,lambda i,j:cycles[i].get(j,0)); w=vector(QQ,[1+QQ(j%3)/5 for j in range(324)])
labels=C.top_labels(C.DEFAULT_ROOT); section=C.top_dual(C.DEFAULT_ROOT)
harm=C.add(*[({C.cell_address(v,a):q/27 for v in C.VERTICES},1) for a,q in zip(C.AXIS_SETS[3],[QQ(1)/9,-QQ(1)/10,QQ(1)/11,-QQ(1)/12])])
def periods(t):
    a=QQ(113)/250+QQ(t)/100000;b=(83-48*a)/131
    f=C.add((harm,1),(section['boundary',0],-a),(section['boundary',1],-b),(section['boundary',40],a),(section['boundary',41],b))
    return vector(QQ,[C.evaluate(f,z) for z in cycles])
iv=read(I/'work2-global-interval-v1.json.gz'); wall=QQ(3200)/9
radii=[lambda t: QQ(t)/2620000+QQ(363)/6550,lambda t:QQ(137)/2450-QQ(t)/980000]
assert radii[0](wall)==radii[1](wall)==QQ(1)/18
norms=[sum(abs(A[i,j])*w[j] for j in range(324)) for i in range(85)]
ends=[periods(355),periods(1157)]
boxes=[list(range(ceil(min(ends[0][i],ends[1][i])-norms[i]/18),floor(max(ends[0][i],ends[1][i])+norms[i]/18)+1))for i in range(85)]
assert boxes==iv['integer_boxes']
allJ={tuple(js) for js in itertools.product(*boxes) if sum(js[:81])==0}
assert len(allJ)==243 and allJ=={tuple(r['integer_periods']) for r in iv['all_sector_lower_bound_cover']}
ys=[vector(QQ,y) for y in iv['dual_vectors']]
for y in ys: assert sum(abs(z)*w[j] for j,z in enumerate(y*A))<=1
cover_intervals=0
for row in iv['all_sector_lower_bound_cover']:
    J=vector(QQ,row['integer_periods'])
    for si,key,lo,hi in [(0,'old_segment_duals',QQ(355),wall),(1,'new_segment_duals',wall,QQ(1157))]:
        position=lo
        for l,h,k,_ in row[key]:
            l,h=QQ(l),QQ(h);assert lo<=l<=position<=h<=hi
            for t in [l,h]: assert ys[k]*(periods(t)-J)>=radii[si](t)
            position=h;cover_intervals+=1
        assert position==hi
names=['work2-primary-wall-355-v1.json.gz','work2-primary-wall-3200_9-v1.json.gz','work2-primary-wall-356-v1.json.gz','work2-primary-t1156-v1.json.gz','work2-primary-t1157-v1.json.gz']
minsets=[]; primary_count=0
for name,t in zip(names,[355,wall,356,1156,1157]):
    r=read(I/name); assert vector(QQ,r['periods'])==periods(t)
    mins={}
    for row in r['solved_sectors']:
        J=vector(QQ,row['integer_periods']); x=vector(QQ,324,dict((int(j),QQ(v))for j,v in row['primal'])); y=vector(QQ,row['dual']);radius=QQ(row['radius'])
        assert A*x==periods(t)-J and max(abs(x[j])/w[j] for j in range(324))==radius
        assert sum(abs(v)*w[j]for j,v in enumerate(y*A))<=1 and y*(periods(t)-J)==radius
        if radius==QQ(r['feasible_radius']):mins[tuple(J)]=x
        primary_count+=1
    minsets.append(mins)
assert [len(z) for z in minsets]==[105,186,81,81,81]
assert set(minsets[0])|set(minsets[2])==set(minsets[1]) and not set(minsets[0])&set(minsets[2])
assert set(minsets[2])==set(minsets[3])==set(minsets[4])
# Exact endpoint primal interpolation proves all t in each segment.
for family,L,H,lo,hi,r in [(minsets[0],minsets[0],minsets[1],QQ(355),wall,radii[0]),(minsets[2],minsets[1],minsets[4],wall,QQ(1157),radii[1])]:
    for J in family:
        for x,t in [(L[J],lo),(H[J],hi)]: assert A*x==periods(t)-vector(QQ,J) and all(abs(x[j])<=w[j]*r(t) for j in range(324))
rows=list(A.transpose().pivots()); B=A.matrix_from_rows(rows)*matrix.diagonal(w); qp=read(I/'work2-pivot-samples-v1.json.gz'); kkt_count=0
for r in qp['points']:
    for q in r['sector_metrics']:
        u=vector(QQ,q['scaled_minimizer']); lam=vector(QQ,q['equality_multipliers']); J=vector(QQ,q['integer_periods']); R=QQ(r['radius']['feasible_radius']); grad=2*u+B.transpose()*lam
        assert A*vector(QQ,[w[j]*u[j]for j in range(324)])==periods(r['t'])-J
        assert max(abs(x)for x in u)<=R and u*u==QQ(q['energy'])
        active=dict(q['active_bounds'])
        for j in range(324):
            if j in active: assert u[j]==active[j]*R and active[j]*grad[j]<=0
            else: assert grad[j]==0
        kkt_count+=1
checks['work2']=dict(weight='w_j=1+(j mod3)/5; radius max|x_j|/w_j',candidates=len(allJ),dual_cover_intervals=cover_intervals,primary_primal_dual_certificates=primary_count,secondary_KKT=kkt_count,sample_minimizer_counts=[len(x)for x in minsets],all85periods=True,interior_sector_completeness=False)
s=read(I/'nonnull-schreyer-source-v1.json');T=matrix(ZZ,s['d4']);d5=matrix(ZZ,s['d5']);lam=vector(ZZ,s['primitive_functional']);c=vector(ZZ,s['integral_source_cycle']);old=read(ROOT/'campaign-code/theory389/integral-history/schreyer-degree4-overlap-v1.json')
assert T==matrix(ZZ,old['linear_old_syzygies_coordinates_in_K4']) and T*d5==0 and lam*T==0 and lam*c==1
assert matrix(ZZ,old['A4'])*matrix(ZZ,old['K4']).transpose()*c==0
S=T.smith_form()[0]; assert T.rank()==14 and [abs(x)for x in S.diagonal()if abs(x)>1]==[2,10,20]
z=dict(s['target_cycle']);p=dict(s['target_observer']);assert not C.boundary(3,z) and C.evaluate(p,z)==1
checks['nonnull_syzygy']=dict(Smith_torsion=[2,10,20],free_rank=1,observer_pairing=1,source='shifted degree4 quotient presentation; no whole exterior-resolution comparison')
W=read(I/'full-witt2-complex-v1.json');dm=matrix(ZZ,W['differential_matrix']);mods=[a for m in W['form_additive_moduli']for a in[m,m]];S=dm.augment(matrix.diagonal(ZZ,mods)).smith_form()[0]
assert [abs(x)for x in S.diagonal()if abs(x)>1]==W['H1_additive_smith']
checks['witt_H1']=dict(additive_Smith=W['H1_additive_smith'],authority='independent quotient Smith calculation; universal presentation justified in review derivation')
lap=read(I/'conditional-path-laplacian-v1.json'); checks['conditional_laplacian']={}
for key in ['two_colour_depth4','four_colour_one_full_cycle']:
    m=matrix(QQ,lap[key]['Laplacian']);assert m==m.transpose() and m*vector(QQ,[1]*m.nrows())==0
    assert m.rank()==m.nrows()-1
    checks['conditional_laplacian'][key]=dict(dimension=m.nrows(),eigenvalues=[[str(a),int(b)]for a,b in m.eigenvalues().counting().items()] if False else str(m.charpoly().factor()))
# Independent algebraic receiver checks for actual arithmetic action and tail M81.
ar=read(I/'arithmetic-heisenberg-relations-v1.json');g,h,k=[matrix(ZZ,z)for z in ar['generators']];assert g*h*g.inverse()*h.inverse()==k and g*k==k*g and h*k==k*h
chains=[]
for degree in range(3):
    mats=[]
    for gen in ar['chain_actions']:
        o=gen[degree];m=matrix(ZZ,int(o['shape'][0]),int(o['shape'][1]),{(int(i),int(j)):v for i,j,v in o['entries']})
        mats.append(m)
    a,b,c=mats;assert a*b==c*b*a and a*c==c*a and b*c==c*b;chains.append(degree)
checks['arithmetic']=dict(generator_commutator=True,chain_degrees=chains)
pf=read(ROOT/'campaign-code/theory393/root/experiments/phase-af-quasibasis-v1.json');af=read(N/'af-m81-output-v1.json');qs=set()
for a,r in zip(pf['three_step_blocks'],af['rows']):
    b=matrix(ZZ,a['three_step_adjacency']);v=b**5;assert b*b==6*b and v==6**4*b and all(x>0 and x%81==0 for x in v.list())
    assert v==matrix(ZZ,r['fifteen_step_multiplicities']);qs.update(int(x/81)for x in v.list())
checks['PF_tail_M81']=dict(blocks=9,complement_multiplicities=sorted(qs),proof='u_ab=E_ab tensorI_q on actual tail spaces; PF tail density independent of a; grade expectation identity on u_ab',generator_invariance=False)
P=PolynomialRing(QQ,['w','s','t']);ww,ss,tt=P.gens();F=P.fraction_field();cs=[QQ(1)/3,QQ(2)/3,QQ(4)/3];kap=[F(ww*ss/(1+c*ss)+(1-ww)*tt/(1+c*tt))for c in cs]
jac=matrix(F,[[v.derivative(a)for a in[ww,ss,tt]]for v in kap]).det();expected=F(-QQ(2)/9*ww*(1-ww)*(tt-ss)**4)
for c in cs:expected/=F((1+c*ss)**2*(1+c*tt)**2)
assert jac==expected
o=read(N/'objective-output-v1.json'); from sage.all import RealIntervalField
RI=RealIntervalField(180);mean=[RI(QQ(l),QQ(h))for l,h in o['refined_original_means']];MM=matrix(RI,[[1,-m*c,c-m*c*c]for c,m in zip(cs,mean)]);rhs=vector(RI,mean)
den=MM.det();MP=matrix(MM);MP.set_column(2,rhs);pp=MP.det()/den;assert pp.upper()<0
checks['ordered_objective']=dict(Jacobian_identity=True,stationarity_requires_interpolation=True,interpolating_support_product=str(pp),global_minimum=False)
eta=QQ(3)/4;H=matrix(QQ,3,3,lambda i,j:1 if i==j else -eta)/27;assert vector(QQ,[1]*3)*H*vector(QQ,[1]*3)==-QQ(1)/18
E=read(N/'entangled-output-v1.json');assert QQ(E['total_ratio'][0])>QQ(19865032)/10000000
checks['entangled']=dict(PSD_factor=str(1-eta**2),NPT_witness='-1/18 after positive diagonal congruence',ratio_lower=str(QQ(E['total_ratio'][0])),improves_previous=False)
k=10;b=2;rem=QQ(2)**18*factorial(22)*(QQ(8)/3)**11*b**k*QQ(16)**(25-110);pol=QQ(2)**8*factorial(20)*(QQ(8)/3)**10*(b*QQ(1024)/16**k)**k*2;bound=QQ(2)**8*(2*rem+2*pol)
assert bound==QQ(read(N/'global-tail-check-v1.json')['exact_total_bound']) and bound<QQ(6)/10**60
checks['global_trace_tail']=dict(exact_bound=str(bound),less_than_6e_minus60=True,finite_quadrature_certified=False)
oldh=read(ROOT/'campaign-code/theory392/integral-history/heisenberg-D4-common-refinement-v1.json.gz');newh=read(I/'heisenberg-central-correction-v1.json.gz');edges=0;volume=QQ(0)
for old,new in zip(oldh['pieces'],newh['pieces']):
    vertices=[vector(QQ,v) for v in old['vertices']];i,j,k=old['translate'];cor=[QQ(k)+QQ(i)*(v[1]-j)for v in vertices]
    assert cor==[QQ(v)for v in new['central_primitive_correction']]
    integrals=[]
    for a,b in old['edges']:
        x,y=vertices[a],vertices[b];integrals.append(y[2]-x[2]-(x[0]+y[0])*(y[1]-x[1])/2)
    assert integrals==[QQ(v)for v in new['central_edge_integrals']]
    edges+=len(integrals);volume+=QQ(old['volume'])
assert edges==73744 and volume==256
checks['Heisenberg_central']=dict(pieces=len(newh['pieces']),edges=edges,volume=str(volume),integral_bar_vs_rational_edge_values_distinct=True)
out=dict(schema='Theory393IndependentAnalyticIntegralReviewChecks-v1',automatic_promotions=0,input_seals=pins,checks=checks,all_assertions_passed=True)
(D/'independent-exact-reconstruction-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
print(json.dumps(out,indent=2,default=str))
