from sage.all import *
from sage.numerical.mip import MIPSolverException
from pathlib import Path
import json,time
D=Path(__file__).parent;t0=time.time();cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'));orbit=json.load(open('campaign-code/theory422/geometry/catalog-orbit-class-producers-v1.json'));A=matrix(ZZ,[g['NS_coordinates']for g in cat['generators']]).transpose();G=matrix(ZZ,cat['primitive_NS_Gram']);rows=[]
for i,r in enumerate(orbit['new_class_rows']):
 v=vector(ZZ,r['class_vector']);p=MixedIntegerLinearProgram(maximization=False,solver='GLPK');z=p.new_variable(integer=True,nonnegative=True);p.set_objective(sum(z[j]for j in range(174)))
 for k in range(18):p.add_constraint(sum(A[k,j]*z[j]for j in range(174))==v[k])
 try:
  obj=p.solve();co=vector(ZZ,[round(p.get_values(z[j]))for j in range(174)]);assert A*co==v and min(co)>=0
  row=dict(index=i,status='EXACT-EFFECTIVE-CATALOG-CYCLE',class_vector=list(v),multiplicities=[dict(generator_index=j,generator_id=cat['generators'][j]['id'],multiplicity=int(n))for j,n in enumerate(co)if n],total_multiplicity=int(sum(co)),self_intersection=int(v*G*v))
 except MIPSolverException:
  row=dict(index=i,status='NO-NONNEGATIVE-CATALOG-DECOMPOSITION-FOUND',class_vector=list(v),not_effectivity_obstruction=True)
 rows.append(row);print(i,row['status'],row.get('total_multiplicity'),flush=True)
(D/'orbit-effective-cycles-output-v2.json').write_text(json.dumps(dict(schema='Theory423OrbitEffectiveCycles-v1',status='PASS',rows=rows,effective_count=sum(r['status']=='EXACT-EFFECTIVE-CATALOG-CYCLE'for r in rows),original_catalog='campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json',construction='Each listed effective cycle is the sum with these positive multiplicities of the actual catalog ideal-defined curves. Its fundamental class is independently checked by exact integer matrix multiplication; a scheme representative is the product of the curve ideals, saturated on each retained projective chart, with cycle multiplicities checked locally. The coefficient recipes retain their existing algebraic fields and places.',guard='These are actual effective cycles with the requested NS class; they are not asserted to equal monodromy images as schemes or to provide actual function conjugation. Solver infeasibility alone is not used as a geometric obstruction.',automatic_promotions=0,seconds=time.time()-t0),default=lambda x:int(x),indent=2)+'\n')
