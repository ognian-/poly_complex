import pathlib,json,itertools,math,hashlib
P=pathlib.Path(__file__).parent
def pin(p):
 b=pathlib.Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
units=[u for u in range(1,15) if math.gcd(u,15)==1];labels=[1,7,10,12]
supports=[sorted((u*a)%15 for a in labels) for u in units];assert len({tuple(s) for s in supports})==8
def sign(perm):return (-1)**sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
def trace_root(e):
 d=math.gcd(e,15)
 return {1:1,3:-2,5:-4,15:8}[d]
rows=[]
for js in itertools.combinations(range(14),4):
 c=sum(sign(perm)*trace_root(sum(labels[i]*js[perm[i]] for i in range(4))) for perm in itertools.permutations(range(4)))
 if c:rows.append(dict(dual_cycle_indices=list(js),Galois_trace_coefficient=c))
g=math.gcd(*(abs(r['Galois_trace_coefficient']) for r in rows));assert rows and g>0
for r in rows:r['primitive_coefficient']=r['Galois_trace_coefficient']//g
assert math.gcd(*(abs(r['primitive_coefficient']) for r in rows))==1
out=dict(schema='Theory370Composite15ExplicitRationalHodgeTarget-v1',status='PASS',preprobe=pin(P/'composite15-rational-question-v1.json'),literal_carrier='smooth projective normalization C15: y²=x15−1, A15=Jac(C15), genus7',integral_marking='fourteen adjacent-branch cycles delta_j, j=0,...,13; unimodular A14 skewJ; delta14=−sum(delta0,...,delta13)',eigenclasses='e_a(delta_j)=zeta15^(a*j)',original_K15_wedge_labels=labels,Galois_units=units,eight_distinct_eigen_supports=supports,trace_formula='sum_(u in (Z/15)*)(e_u wedge e_(7u) wedge e_(10u) wedge e_(12u)); order retained, not reordered without sign',integral_trace_gcd=g,full_coefficient_count=1001,nonzero_coefficient_count=len(rows),primitive_integral_Hodge_vector=rows,zero_coefficient_rule='Every four-element subset not listed has coefficient0',degree2_divisor_supports=[[j,15-j] for j in range(1,8)],outside_divisor_generated_supports=True,actual_algebraic_cycle_supplied=False,automatic_promotions=0)
(P/'composite15-rational-Hodge-target-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS',tracegcd=g,nonzero=len(rows),first=rows[0],supports=supports)))
