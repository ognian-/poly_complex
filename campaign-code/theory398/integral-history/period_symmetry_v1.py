from sage.all import *
from itertools import product,combinations
from pathlib import Path
import json,sys
sys.path.insert(0,'apoly');import theory345_overlap as cells
D=Path(__file__).parent;r=json.load(open('campaign-code/theory397/root/work2-translation-metric-v1.json'));G=matrix(QQ,r['independent_weighted_chain_Gram']);M=matrix(QQ,json.load(open('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'))['full_marked_comparison']['columns']);N=M.matrix_from_columns(list(range(80))+list(range(81,85)));orig=list(product(range(3),repeat=4));axes=list(combinations(range(4),3));rows=[]
for axis in range(4):
 T=matrix.zero(QQ,324)
 for o in orig:
  t=tuple((x+int(i==axis))%3 for i,x in enumerate(o))
  for a in axes:T[cells._address(t,a),cells._address(o,a)]=1
 C=N.solve_right(T*N);assert N*C==T*N and C**3==1;H=G.inverse();formaction=C.inverse().transpose();df=formaction.transpose()*H*formaction-H
 rows.append({'axis':axis,'cycle_action':[[str(x)for x in row]for row in C.rows()],'period_energy_defect_rank':int(df.rank()),'invariant':df==0})
(D/'original-period-symmetry-obstruction-v1.json').write_text(json.dumps(dict(schema='Theory398OriginalPeriodSmoothSymmetry-v1',axis_tests=rows,smooth_density='OnoriginalT4withperiod3andtranslatedpuncturecentersa+{0,1,2}^4, rho(x)=(sum_i sin(pi(x_i-a_i))^2)^2. Thisisgloballysmooth,positiveonU,hasorder4zerosateverypuncture,andisinvariantunderall81integertranslations.',domain='TheangularleadingformsareinminimalweightedHodgecorebythealpha4logarithmiccutoff. ThedensityisnotradialbutitsleadingcoefficientisradialanditslogarithmicangularcorrectionisO(r); thisdoesnotchangethecapacitythreshold.',mass_guard='Ifbothmetricanddensityandthenormalizationoftherepresentativesareequivariant,theactual84periodmassmustbeinvariantunderthecorrespondingdualperiodaction. TheexactWork2periodenergyG^-1failsthefourthaxistest. Hencethisfull81translation-invariantsmoothreceivercannotrealizetheprescribedWork2energy; breakthattranslationorchangeenergyexplicitly. NoarbitrarysmoothGramrealizationisruledout.',Green_mass='ActualmassentriesaretheconvergentweightedL2integrals ofthefourconstantand80normalizedGreenresidueforms. Theirconvergenceandpositivityareproved; numericalvaluesarenotclaimed.',automatic_promotions=0),indent=2)+'\n');print('perioddefectranks',[x['period_energy_defect_rank']for x in rows],flush=True)
