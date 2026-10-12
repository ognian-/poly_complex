from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[3];E=R/'campaign-code/theory390-394/engineering'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
old=json.loads((E/'engine-sources-v1.json').read_text());sources=[dict(source=x,source_campaign=390,destination_role=x['path'].split('/theory390/')[1])for x in old['sources']if '/publication-prep/'in x['path']]
sources.append(dict(source=pin(R/'campaign-code/theory391/closure-prep/finish_campaign_v4.py'),source_campaign=391,destination_role='closure-prep/finish_campaign_v4.py'))
(E/'engine-sources-v3.json').write_text(json.dumps(dict(schema='SequentialCampaignEngineSources-v3',automatic_promotions=0,historical_data_substitution=False,sources=sources),indent=2,sort_keys=True)+'\n')
s=(E/'transition_v1.py').read_text()
a=s.index('def translate(');b=s.index('\ndef state_gate',a)
s=s[:a]+'''def translate(source,n,source_campaign=390):
    """Simultaneous campaign-token translation; source bases are explicit."""
    campaign(n);need(type(source_campaign)is int and source_campaign in(390,391),'Unsupported engine source base')
    mapping={source_campaign-1:n-1,source_campaign:n,source_campaign+1:n+1};result=[]
    numbers={str(k)for k in mapping};pattern='|'.join(map(str,sorted(mapping)))
    for token in tokenize.generate_tokens(io.StringIO(source).readline):
        text=token.string
        if token.type==tokenize.NUMBER and text in numbers:text=str(mapping[int(text)])
        elif token.type in(tokenize.STRING,tokenize.COMMENT):
            text=re.sub(r'(?i)(theory)('+pattern+r')(?![0-9])',lambda m:m[1]+str(mapping[int(m[2])]),text)
            text=re.sub(r'\\bt'+str(source_campaign)+r'(?=[-_])','t'+str(n),text)
        result.append(token._replace(string=text))
    output=tokenize.untokenize(result);ast.parse(output)
    for runtime in re.findall(r'apoly/[A-Za-z0-9_]+\\.py',source):
        need(output.count(runtime)==source.count(runtime),'Historical runtime identity changed: '+runtime)
    return output

def engine(n):
    inventory=read(str((OUT/'engine-sources-v3.json').relative_to(ROOT)));result={}
    for row in inventory['sources']:
        item=row['source'];need(pin(item['path'])==item,'Pinned engine source changed')
        role=row['destination_role'];need(role in ENGINE_FILES,'Unknown engine role')
        destination=f'campaign-code/theory{n}/'+role
        need(destination not in result,'Duplicate engine role')
        result[destination]=translate((ROOT/item['path']).read_text(),n,row['source_campaign']).encode()
    need(len(result)==len(ENGINE_FILES),'Incomplete engine role inventory')
    return result

def predecessor_verifier(n,pointer):
    receipt=read(pointer['actual_clean_closure']);validation=read(receipt['validation'])
    implementation=validation['closure_implementation'];need(pin(implementation['path'])==implementation,'Predecessor closure implementation changed')
    need(re.fullmatch(r'campaign-code/theory'+str(n-1)+r'/closure-prep/finish_campaign_v[0-9]+\\.py',implementation['path']) is not None,'Unexpected predecessor verifier location')
    return implementation['path']
''' + s[b:]
s=s.replace("'closure-prep/finish_campaign_v3.py'","'closure-prep/finish_campaign_v4.py'")
s=s.replace("    verifier=f'campaign-code/theory{n-1}/closure-prep/finish_campaign_v3.py'", "    pointer=read('research-frontier-current.json');verifier=predecessor_verifier(n,pointer)")
# Separate append-only stores from v1 captures/staging so earlier exact evidence survives.
s=s.replace("f'staging/theory{n}/'", "f'staging-v2/theory{n}/'").replace("f'captures/theory{n}/", "f'captures-v2/theory{n}/").replace("f'opening/theory{n}/", "f'opening-v2/theory{n}/")
(E/'transition_v2.py').write_text(s)
print('Prepared versioned transition and mixed-source engine inventory for independent review.')
