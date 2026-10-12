"""Advisory alternate engine source manifest; never installs or opens a campaign."""
import argparse,json
import transition_v1 as t

MANIFEST='campaign-code/theory390-394/engineering/engine-sources-v2.json'

def render(n):
    t.campaign(n);manifest=t.read(MANIFEST);outputs={}
    for row in manifest['sources']:
        ref=row['source'];t.need(t.pin(ref['path'])==ref,'Reviewed future engine source changed')
        raw=t.translate((t.ROOT/ref['path']).read_text(),n).encode()
        outputs[f'campaign-code/theory{n}/'+row['destination_role']]=raw
    return outputs

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--campaign',type=int,required=True);p.add_argument('--stage',action='store_true');a=p.parse_args()
    outputs=render(a.campaign);rows=[]
    for destination,raw in outputs.items():
        item=dict(destination=destination,bytes=len(raw),sha256=t.sha256(raw).hexdigest())
        if a.stage:item['preview']=t.store(f'proposed-engine-v2/theory{a.campaign}/'+destination,raw)
        rows.append(item)
    report=dict(schema='SequentialCampaignEnginePreview-v2',campaign=a.campaign,source_manifest=t.pin(MANIFEST),outputs=rows,authoritative_writes=0,captured_staging_overwritten=False,automatic_promotions=0)
    if a.stage:report['manifest']=t.store(f'proposed-engine-v2/theory{a.campaign}/manifest-v2.json',t.encode(report))
    print(json.dumps(report,indent=2,sort_keys=True))

if __name__=='__main__':main()
