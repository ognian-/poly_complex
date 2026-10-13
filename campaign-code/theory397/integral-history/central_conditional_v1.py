from pathlib import Path
import json,subprocess
D=Path(__file__).parent;r=json.load(open(D/'central-separator-v1.json'));old=json.load(open('campaign-code/theory396/integral-history/central-count-blocks-v1.json'))['rows'][1];S=r['separator'];rows=[]
for label,values in [('zero',[0]*len(S)),('one',[1]*len(S)),('alternating',[i%2 for i in range(len(S))]),('address_mod3',[int(i%3==0)for i in S])]:
 cs=old['constraints']+[[1<<i,0,v,v]for i,v in zip(S,values)];s='61 '+str(len(cs))+'\n'+'\n'.join(' '.join(map(str,c))for c in cs)+'\n';p=D/('central-'+label+'-input-v1.txt');p.write_text(s)
 run=subprocess.run(['/tmp/theory397-block-counter'],input=s,capture_output=True,text=True,timeout=45);assert run.returncode==0;count=int(run.stdout.split()[0]);rows.append(dict(label=label,separator_values=values,exact_conditional_count=count,counter_receipt=run.stdout.strip(),input_path=str(p)))
print('separatorcounts',[(r['label'],r['exact_conditional_count'])for r in rows],flush=True)
(D/'central-separator-conditional-v1.json').write_text(json.dumps(dict(schema='Theory397CentralSeparatorConditionalCounts-v1',rows=rows,disjoint_slice_lower_bound=sum(r['exact_conditional_count']for r in rows),remaining='Other separator assignments still needexactenumeration; thispositiveboundedpartialdoesnotgivecentralN_totalorfreeorbitcount.',automatic_promotions=0),indent=2)+'\n')
