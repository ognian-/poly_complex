from sage.all import *
from pathlib import Path
import importlib.util,json
D=Path(__file__).parent;spec=importlib.util.spec_from_file_location('gem423','campaign-code/theory423/analytic/gem_rational_v1.py');g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
def extend(old,new):
 if old['alpha']!=new['alpha']or old['selection_shape']!=new['selection_shape']or old['global_error']!=new['global_error']:raise ValueError('retained law and globalerror mustmatch')
 if new['attempt']!=old['attempt']+1:raise ValueError('consecutive schedule required')
 if len(new['prefixes'])<len(old['prefixes']):raise ValueError('streams cannotbe forgotten')
 for j,((ko,bo),(kn,bn))in enumerate(zip(old['prefixes'],new['prefixes'])):
  if bn<bo or kn//2**(bn-bo)!=ko:raise ValueError('oldprefix changed atstream '+str(j))
 return True
req=[];outputs=[]
for j,bits in [(1,24),(2,32)]:
 alpha=QQ(5)/2;a=QQ(2);n,*_=g.schedule(alpha,j,QQ(1)/1000)
 vals=[QQ(1)/2,QQ(1)/16]+sum(([QQ(1)/2,QQ(7)/8]for _ in range(n)),[])
 prefixes=[[int(v*2**bits),bits]for v in vals]
 z=dict(schema='Theory423GEMIntervalRequest-v1',receiver='original-Gamma-GEM-external-iid',alpha=str(alpha),selection_shape=str(a),attempt=j,global_error='1/1000',prefixes=prefixes)
 req.append(z);outputs.append(g.evaluate(z))
assert extend(*req)
host=dict(req[1]);host['prefixes']=[x[:]for x in host['prefixes']];host['prefixes'][0][0]+=2**16
try:extend(req[0],host);raise AssertionError('stale prefix accepted')
except ValueError as e:rejected=str(e)
# The old triangular recorder schedule is an input. New check binds two attempts to one retained cylinder.
out=dict(schema='Theory424RetainedGEMHistory-v1',status='PASS-EXACT-NESTED-PREFIX-HISTORY',requests=req,outputs=outputs,prefix_extension_verified=True,hostile=rejected,law='Theinitialiid productmeasureonallstreams isunchanged. Nestedprefixes areonecylinderrefinement, notfreshindependentattempts. Unionboundonscheduledunconditionaltailerrorsneedsnoindependenceacrossattempts.',new_receiver='Actualrationalalpha5/2 andintegerselectionshape2, attempts1and2with24then32bits, compatible retainedstreamhistories.',completed_input='Theory423GEMserviceandhistoricaltriangularoneclockrecordercostareinputs,notnewphysicalclockconstruction.',remaining='Physicaliidtape/clockproducer,actual12initializedrecorderports,nativeASTloweringandcontinuousdensityobservercomparisonremain. ACCEPTexact;REJECTonlyunconditionalglobalerror;REFINEretained.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'gem-retained-history-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS retainedGEM',[(o['attempt'],o['GEM_terms'],o['decision'])for o in outputs])
