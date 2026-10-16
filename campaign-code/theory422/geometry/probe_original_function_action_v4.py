from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;p=json.load(open('campaign-code/theory417/root/marking/principal174-compilation-v1.json'));q=json.load(open('campaign-code/theory416/root/marking/monodromy-group-probe-v1.json'));C=matrix(QQ,p['NS_class_matrix']);print('C',C.dimensions(),flush=True);rows=[]
# Thebasiscomparisonitselfisguarded: original NS18 rowaddresses mustmatch.
if C.nrows()!=18:C=C.transpose()
assert C.nrows()==18 and C.ncols()==192
lookup={tuple(c):i for i,c in enumerate(C.columns())};assert len(lookup)==192
for r in q['generators']:
 M=matrix(QQ,r['NS18']);hits=[];miss=[]
 for i,c in enumerate(C.columns()):
  v=M.transpose()*c
  if tuple(v) in lookup:hits.append((i,lookup[tuple(v)]))
  else:miss.append(dict(original_index=i,image_class=list(map(str,v))))
 rows.append(dict(center=r.get('center'),closed_count=len(hits),outside_catalog_count=len(miss),hits=hits,first_outside=miss[:3]))
from collections import deque
Mats=[matrix(ZZ,r['NS18']).transpose()for r in q['generators']];seen={tuple(c)for c in C.columns()};pending=deque([vector(ZZ,c)for c in seen]);orbit_words={tuple(c):[]for c in C.columns()}
while pending:
 c=pending.popleft()
 for j,M in enumerate(Mats):
  v=M*c;key=tuple(v)
  if key not in seen:seen.add(key);pending.append(v);orbit_words[key]=orbit_words[tuple(c)]+[j]
assert len(seen)<=144*192
new=sorted(seen-set(lookup));newrows=[dict(class_vector=list(map(int,v)),generator_word=orbit_words[v])for v in new]
(D/'catalog-orbit-class-producers-v1.json').write_text(json.dumps(dict(original_count=192,orbit_count=len(seen),new_class_count=len(new),new_class_rows=newrows,actual_equation_producers_supplied=False,automatic_promotions=0),indent=2)+'\n')
out=dict(schema='Theory422OriginalFunctionActionAttempt-v3',status='EXACT-CLASS-ACTION-PROBE',receiver='Original192divisorcatalog/full174principalrelations, original312productwitnesses, fullNS144 action',same_NS18_basis_guard='VerifiedoriginalprimitiveNS18rowconventionfrom415ns_gluing_probe: M G Mtranspose=G androwsactbyrightM. ThereforecolumnstoredclassusesMtranspose. WrongcolumnM earlierprobeisforensiconly.',dimensions=list(C.dimensions()),generator_rows=rows,full144_class_orbit_size=len(seen),new_class_producer_count=len(new),catalog_closed_under_full144=False,source_catalog='campaign-code/theory417/root/marking/principal174-compilation-v1.json',source_action='campaign-code/theory416/root/marking/monodromy-group-probe-v1.json',producer_attempt='TriedtobindfullNS18generatoraction toactual192divisorcatalog beforeusingits174functions. NSclasses donotautomaticallysupply actionsontheactualrationalfunctionnumerators,denominatorsandretainedalgebraicplaces.',function_descent_reduction='ForpropergeometricallyintegralK3 overaGaloiscoefficientfieldL/K, aninvariantprincipaldivisorD=divf yieldsconstantcocycleg(f)/f∈L*. Hilbert90 permits scalarrescalingtoadescendingfunction. Actualcocycles requireactualfieldactions; invariantNSclasses alone onlygivealgebraicequivalence,notinvariantdivisors.',norm_alternative='Ifall144 actualfunctionconjugatesaresupplied, theirproductdescendsandhasorbit-sumdivisor. Thisconstructsaveragedrelations,notindividual174divisorsororiginal312markedrelations.',missing_producer='A compatiblefull144 actionontheactualcatalogcurves/equations, coefficientplaces,and174rationalfunctionrecipes (or enlargedcatalogwhenimageleavesit); thenconstantcocyclesandcompactdivisorchecks. New49NSforms do notsupplythese data.',hostiles=['Substitute an arbitraryNS18 basiswithouttransport: numericalclasscomparisoninvalid.','EvenwhenDclassisfixed,divisorDneednotbefixed.','Orbitnorm changesmarkedrelation; cannotclaimitclosesoriginal174/312descent.'],remaining='Full144 actualfunctionaction andcompactboundaryChowcomposition,original18/84/134period/cochainmarking,Picard0/Brauer.',automatic_promotions=0)
(D/'original-function-action-output-v3.json').write_text(json.dumps(out,indent=2)+'\n');print([(r['closed_count'],r['outside_catalog_count'])for r in rows])
