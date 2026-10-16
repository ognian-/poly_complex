from pathlib import Path
import json
D=Path(__file__).parent;x=json.load(open('campaign-code/theory420/integral-history/fair-recorder-v1.json'));table={(s,a):(q,b,m)for s,a,q,b,m in x['table']};rows=[]
for K in [1,2,4,7,10]:
 N=K*(K+1)//2;tape={-1:'P',0:'L',**{j+1:str((j*j+7*j+3)%2)for j in range(N)}};q='start';h=0;steps=0;heads=0
 while q not in ['halt','error']:
  q,b,m=table[q,tape.get(h,'_')];tape[h]=b;h+=m;steps+=1;heads+=h
 assert q=='halt';pred=N*N+6*N+2+K*(K+1)*(K-1)//3+2*K;assert steps==pred
 C=sum([steps*steps,13*steps,-2*heads]);assert steps*steps+(11-2*N)*steps<=C<=steps*steps+(13+2*K)*steps
 if K==7:assert C==1165162
 rows.append(dict(phases=K,bits=N,source_steps=steps,recorder_steps_from_source_lemma=C))
(D/'recorder-independent-v1.json').write_text(json.dumps(dict(schema='Theory421IndependentRecorderCost-v1',status='PASS',rows=rows,source='Exact finite recorder transition count2(r0+j-hprime)+4, r0=5. Table simulated independently; no large recorder replay.',automatic_promotions=0),indent=2)+'\n');print('PASS independent table cost and source lemma')
