"""Append canonical relative-reference projections; arithmetic evidence is unchanged."""
from common_v1 import *

def main():
    T=ROOT/'campaign-code/theory416/trajectory'
    names=['native-api-review','proposed-records','runtime-literal-coverage','literal-variant-passes','source-consumer-passes',
        'discovery-consumer-passes','new-source-followups','consumer-handoff','review','search-feedback','advisory-packet','publication-role-map']
    paths=[D/(n+'-v1.json')for n in names]
    paths += [T/(n+'-v1.json')for n in ['evaluation','model-card','scope-qualification','publication-qualification']]
    paths += [T/'canonical-trajectories-v1.json.gz']
    index=read(T/'canonical-trajectories-v1.json.gz')
    for row in index['records']:
        paths += [(ROOT/p['path']).resolve()for p in row['policy_companions']]
    mapping={str(p.resolve().relative_to(ROOT)):str(p.resolve().relative_to(ROOT)).replace('-v1.json','-v2.json')for p in paths}
    done={};active=set()
    def rewrite(obj):
        if type(obj)is dict:
            if {'path','bytes','sha256'}<=obj.keys():
                path=(ROOT/obj['path']).resolve()
                if path.is_relative_to(ROOT):
                    rel=str(path.relative_to(ROOT))
                    if rel in mapping:
                        build(rel);new=pin(ROOT/mapping[rel])
                    else:new=pin(path)
                    # Assert the old reference actually addressed these bytes.
                    oldraw=path.read_bytes()
                    assert len(oldraw)==obj['bytes']and sha256(oldraw).hexdigest()==obj['sha256'],obj['path']
                    return dict(obj,**new)
            return {k:rewrite(v)for k,v in obj.items()}
        if type(obj)is list:return [rewrite(v)for v in obj]
        return obj
    def build(rel):
        if rel in done:return
        assert rel not in active,rel
        active.add(rel);old=read(rel);new=rewrite(old)
        new['metadata_projection']=dict(previous=pin(ROOT/rel),arithmetic_unchanged=True,
            purpose='Canonical repository-relative references without dot-dot; native aggregate count exposed for publication bridge.')
        if rel.endswith('/native-api-review-v1.json'):
            nr=read(D/'native-review-v2.json')
            out=read(D/'native/private-router-execution-v2.json.gz')
            new['actual_native_checker_calls']=sum(x['checker_calls']for x in nr['cases'])+out['result']['checker_calls']
            assert new['actual_native_checker_calls']==18
        put(str(ROOT/mapping[rel]),new);active.remove(rel);done[rel]=mapping[rel]
    for rel in mapping:build(rel)
    put('reference-projection-validation-v2.json',dict(schema='Theory416ReferenceProjectionValidation-v1',status='PASS',files=len(done),
        prior_evidence_unchanged=True,actual_execution_repeated=False,projection_map=done,automatic_promotions=0))
    print('Appended',len(done),'canonical reference projections; no arithmetic or actual execution rewritten')

if __name__=='__main__':main()
