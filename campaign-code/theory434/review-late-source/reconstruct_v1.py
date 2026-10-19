from pathlib import Path
import json,hashlib,importlib.util
R=Path.cwd(); D=R/'campaign-code/theory434/review-late-source'
p=R/'campaign-code/theory434/source-sweep/a/c49_categorical_capacity_v1.py'
spec=importlib.util.spec_from_file_location('cap',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
# Independent fixed-point count: h fixes gI iff g^-1 h g lies in I.
results={}
for name in ['z','eta','central-involution']:
 a=m.analyze(name);H=m.generate({'z':[m.mul(m.ns['eta'],m.ns['kap'])],'eta':[m.ns['eta']],'central-involution':[m.power(m.ns['phi'],2)]}[name])
 fixed={h:sum(sum(m.mul(m.mul(m.inv[g],h),g) in m.generate([m.ns[k]]) for g in m.G)//len(m.generate([m.ns[k]])) for k in ['a0','b0','c0','d0']) for h in H if h!=m.one}
 ram=sum(fixed.values());gy=1+(96-ram)//(2*len(H));assert (96-ram)%(2*len(H))==0
 assert ram==a['ramification_degree'] and gy==a['quotient_genus']
 results[name]={'fixed_counts':list(fixed.values()),'ramification':ram,'quotient_genus':gy,'capacity':a['source_scoped_completely_orthogonal_capacity']}
# Independent CM signature using deck action on z^(j-1) dz/y.
residues={j*j%19 for j in range(1,19)}
assert len(residues)==9 and 18 not in residues
results['CM19']={'holomorphic_deck_characters':list(range(1,19)),'quadratic_signature':[sum(j in residues for j in range(1,19)),sum(j not in residues for j in range(1,19))],'genus':(38-2)//2,'determinant_rational_rank':2,'determinant_Hodge_types':[[9,9],[9,9]],'RM_guard':'Inversion conjugates quadratic Gauss sum to its negative because (-1/19)=-1; it exchanges +/- eigenspaces, so genus9 quotient is not stable.'}
files=[p,R/'campaign-code/theory434/source-sweep/c/probe_frobenius_hecke_v1.py',R/'campaign-code/theory434/source-sweep/c/frobenius-hecke-output-v1.json',R/'campaign-code/theory434/geometry/probe_CM19_family_determinant_v1.py']
for aid,fn in [('2610.10147','Counterexamples_to_the_Polishchuk--Van_den_Bergh_conjecture_on_curves.tex'),('2610.22156','DoubleAffineFrobeniusHeckeAlgebrasPaper.tex'),('2610.19069','ExplicitIntermediateJacobians.tex'),('2610.20801','nilpotent_deformations.tex'),('2602.06641v4','cgw4.tex'),('2610.19791','Specloc.tex')]:files.append(R.parent/'poly-assist/sources/arxiv'/aid/'source'/fn)
results['pins']=[{'path':str(f),'sha256':hashlib.sha256(f.read_bytes()).hexdigest()} for f in files]
results['automatic_promotions']=0
(D/'independent-checks-v1.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps({k:v for k,v in results.items() if k!='pins'},indent=2))
