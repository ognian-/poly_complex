from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json
D=Path(__file__).parent;s=Path(D/'shared_stream_scheduler_v2.py').read_text();ns={'__file__':str(D/'biased_selector_v1.py')};exec(s[:s.index('for i,j,k,b in product')],ns);execute=ns['execute'];old=ns['old'];rows=[]
for i,j,k in product(range(6),range(6),range(9)):
 word=old['rows'][i]['word']+old['rows'][j]['word']+format(k,'04b');z=execute(word,2);assert z['status']=='accepted'and z['full_inverse'];b=int(k<4);index=(6*i+j)*9+k;rows.append(dict(graphs=[i,j],selector=k,bit=b,word=word,h_interval=[str(2*Q(index,324)-1),str(2*Q(index+1,324)-1)],conditional_mass='1/324',native=z))
for i,j in product(range(6),repeat=2):assert sum(r['bit']for r in rows if r['graphs']==[i,j])==4
out=dict(schema='Theory396NativeExactBiasedSelector-v1',tests=[6,40],changed_input='Afterthefirsttwo6arygraphdigits, residualR=36H-floor36H remainsuniform. Encodek=floor9R in4binarybits appendedtothe34bitgraphword; emitbit1iffk<4.',rows=rows,all36conditional_bit_laws='P(bit1|firstgraph,secondgraph)=4/9 exactly; perpair9equalatoms, total324states.',same_stream='The selectoruses theunspentpartoftheoriginaluniformhstream; nosourceindependenceisassumedbeyondtheexactbasepartition. Itisindependentofthefirsttwo6arydigits byproductLebesguemeasure.',actual_native='All324changed38bitinputs execute2actualmacroswithfullinverse, retainingtheentireselectorandbothgraphwords. Thebitisafiniteoutputobserver oftheinitializedstate.',guard='Thisrepairsonefiniteconditional4/9bitproducer. Itdoesnotproduceindependentbitsforeverfromafinitestateorintertwineaprescribedphysicalflowclock. Appendingmselectorsrequiresgrowingretainedstate; thenonatomicGamma/statecorebarriers remain.',automatic_promotions=0)
(D/'native-biased-selector-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('324nativebiasedselectorinputs;36exact4/9conditionalfibrechecks')
