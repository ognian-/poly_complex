"""Independent prospective runtime review; no admission or authoritative writes."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from collections import Counter
import copy, json, subprocess, sys

R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
sys.path.insert(0, str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified

def pin(p):
    p = Path(p)
    if not p.is_absolute(): p = R/p
    b = p.read_bytes()
    return dict(path=str(p.relative_to(R)), bytes=len(b), sha256=sha256(b).hexdigest())

def save(n, x):
    p = D/n; p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists(): raise ValueError('Frozen output exists: '+str(p))
    p.write_text(json.dumps(x, indent=2, sort_keys=True)+'\n')
    return pin(p)

def load():
    cp = R/'campaign-code/theory398/root/candidate-service-contracts-v1.json'
    rows = json.loads(cp.read_text())['services']
    cap = json.loads((R/'campaign-code/theory398/prep/predecessor-capture-v1.json').read_text())
    config = json.loads(core.read_pin(cap['current_search']))
    core.read_pin(cap['current_manual'])
    inherited = json.loads(core.read_pin(cap['checked_service_prefix']))
    assert config['checked_source_services']['manifest'] == cap['checked_service_prefix']
    assert len(inherited['services']) == 198 and len(rows) == 2
    assert not {r['id'] for r in rows} & {r['id'] for r in inherited['services']}
    return cp, rows, cap, config, inherited

def freeze():
    cp, rows, cap, cfg, old = load()
    refs = [pin(cp), cap['current_search'], cap['current_manual'], cap['checked_service_prefix'],
            pin('theory398-baseline.json'), pin(__file__), pin('apoly/checked_source_service.py'),
            pin('apoly/checked_source_service_qualified.py')]
    for row in rows:
        refs += [row['implementation'], *row['dependencies'], *row['evidence'],
                 *[row[k+'_example'] for k in ('positive','changed','hostile')]]
    for p in refs: core.read_pin(p)
    save('input-pins-v1.json', dict(schema='Theory398RuntimeFrozenInputs-v1',
        baseline_commit=cap['repository_commit'], pins=list({p['path']:p for p in refs}.values()),
        before_current_runtime_probes=True, automatic_promotions=0))
    cases=[]
    def add(name, row, z, expected='checked'):
        cases.append(dict(id=name, service=row['id'], input=save('inputs/'+name+'.json',z), expected=expected))
    bases={r['id']:json.loads(core.read_pin(r['positive_example'])) for r in rows}
    for row in rows:
        short='linking' if 'linking' in row['id'] else 'thorin'
        for kind in ('positive','changed','hostile'):
            add(short+'-'+kind,row,json.loads(core.read_pin(row[kind+'_example'])),'guard-rejected' if kind=='hostile' else 'checked')
        z=bases[row['id']]
        for field,value,label in [('schema','WrongSchema','wrong-schema'),('extra',0,'extra-field')]:
            x=copy.deepcopy(z); x[field]=value
            add(short+'-'+label,row,x,'preflight-rejected' if field=='schema' else 'guard-rejected')
        x=copy.deepcopy(z); x.pop(next(k for k in x if k!='schema'))
        add(short+'-missing-field',row,x,'guard-rejected')
    row=rows[0]; z=bases[row['id']]
    for field,value,label in [('word',[True,0,0,3],'bool-letter'),('word',[3,0,0],'short-word'),
            ('word',[3,0,0,4],'out-of-range-letter'),('word','3000','string-word'),
            ('coefficients','Q','integral-with-rational-request'),('coefficients','F5','finite-field'),
            ('splitting','canonical','unsupplied-splitting')]:
        x=copy.deepcopy(z);x[field]=value;add('linking-'+label,row,x,'guard-rejected')
    for word,mode in [([3,1,2,0],'integral398'),([0,1,3,2],'integral398'),([1,3,2,3],'retained-rational397')]:
        x=dict(z,word=word,splitting=mode,coefficients='Z' if mode=='integral398' else 'Q')
        add('linking-independent-'+''.join(map(str,word)),row,x)
    row=rows[1];z=bases[row['id']]
    cert=json.loads(core.read_pin(row['dependencies'][2]))
    for p1,p2,label in [(cert['p1'][0],cert['p2'][0],'lower-corner'),
                        (cert['p1'][1],cert['p2'][1],'upper-corner'),
                        (cert['parameter_cells'][27]['p1'][1],cert['parameter_cells'][27]['p2'][1],'interior-grid-boundary')]:
        add('thorin-'+label,row,dict(z,p1=p1,p2=p2))
    for field,value,label in [('receiver','different-time-or-shape','wrong-receiver'),
                ('p1',str(F(cert['p1'][0])-F(1,10**70)),'below-domain'),
                ('p2',str(F(cert['p2'][1])+F(1,10**70)),'above-domain'),
                ('p1','2/6','unreduced'),('p1','1/0','zero-denominator'),
                ('p1',True,'boolean'),('p1',0.1,'floating'),('p2','1'*161,'rational-length')]:
        add('thorin-'+label,row,dict(z,**{field:value}),'guard-rejected')
    raws={'duplicate':b'{"schema":"x","schema":"x"}', 'nonfinite':b'{"x":NaN}',
          'truncated':b'{"schema":', 'deep':b'['*1000+b'0'+b']'*1000,
          'utf8':b'\xff', 'oversize':b' '*2049+b'{}'}
    rawrefs=[]
    for label,raw in raws.items():
        p=D/'inputs'/('raw-'+label+'.json');p.write_bytes(raw)
        rawrefs.append(dict(id=label,input=pin(p)))
    save('frozen-cases-v1.json',dict(schema='Theory398ProspectiveRuntimeCases-v1',
        contracts=pin(cp), cases=cases, raw_parser_controls=rawrefs,
        implementation=pin(__file__), automatic_promotions=0,
        authority='Advisory execution via actual public core.execute; root admission is neither forged nor inferred.'))
    print('FROZEN',len(cases),'cases and',len(rawrefs),'raw controls per service')

def run():
    cp,rows,cap,cfg,old=load(); by={r['id']:r for r in rows}
    suite=json.loads((D/'frozen-cases-v1.json').read_text())
    assert suite['contracts']==pin(cp)
    refs=json.loads((D/'input-pins-v1.json').read_text())['pins']
    for p in refs:core.read_pin(p)
    results=[]
    for c in suite['cases']:
        try:
            value,code=core.execute(by[c['service']],qualified.strict_input(core.read_pin(c['input'])))
        except (ValueError,TypeError,RecursionError) as e:
            value=dict(status='preflight-rejected',reason=str(e));code=2
        result=save('outputs/'+c['id']+'.json',dict(result=value,exit_code=code))
        assert value['status']==c['expected'],(c['id'],value)
        if value['status']=='checked' and 'thorin' in c['id']:
            out=value['output'];sem=out['regular_value_semantics']
            assert sem['request_identified_as_original_law_fibre'] is False
            assert sem['original_law_fibre_exists_in_family'] is True
            assert out['seventh_residue_disjoint'] is True
            assert 'requested rational regular p1' in out['matched']
        results.append(dict(id=c['id'],service=c['service'],status=value['status'],output=result))
        print(c['id'],value['status'],flush=True)
    parsers=[]
    for row in rows:
        for c in suite['raw_parser_controls']:
            raw=core.read_pin(c['input'])
            try:
                if len(raw)>row['max_input_bytes']:raise ValueError('Input byte budget')
                qualified.strict_input(raw)
            except (ValueError,UnicodeError,RecursionError) as e: reason=str(e)
            else:raise AssertionError('Parser hostile accepted')
            cmd=[sys.executable,row['implementation']['path'],'--input',c['input']['path']]
            p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=30)
            out=json.loads(p.stdout)
            assert p.returncode==2 and out['status']=='guard-rejected' and not p.stderr,(cmd,p.stdout,p.stderr)
            parsers.append(dict(service=row['id'],case=c['id'],input=c['input'],command=cmd,
                public_preflight_rejection=reason,direct_output=out,exit_code=p.returncode))
    dependencies=[]
    for row in rows:
        for ref in [row['implementation'],*row['dependencies']]:
            for field,value in [('sha256','0'*64),('bytes',ref['bytes']+1),('path','../outside-repository')]:
                bad=dict(ref,**{field:value})
                try:core.read_pin(bad)
                except (ValueError,OSError) as e:reason=str(e)
                else:raise AssertionError('Changed dependency accepted')
                dependencies.append(dict(service=row['id'],original=ref,changed_field=field,rejection=reason))
    publics=[]
    for row in rows:
        cmd=[sys.executable,'apoly/checked_source_service_qualified.py','--config',cap['current_search']['path'],
             'execute',row['id'],'--input',row['positive_example']['path']]
        p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=60)
        out=json.loads(p.stderr)
        assert p.returncode==2 and out['reason']=='Unknown exact checked-service identity',(p.stdout,p.stderr)
        publics.append(dict(command=cmd,exit_code=p.returncode,output=out))
    proposal=copy.deepcopy(old)
    for k in ('candidate_registry','current_authority_decision'):proposal.pop(k,None)
    proposal.update(services=[*old['services'],*rows],previous_registry=cap['checked_service_prefix'],
        inherited_services=198,new_services=2,root_admission_pending=True,root_adjudicated=False,
        runtime_review_only=True,current_admission_status='CANDIDATE-RUNTIME-REVIEW-ONLY',automatic_promotions=0)
    assert proposal['services'][:198]==old['services']
    reg=save('proposed-service-registry-v1.json',proposal)
    for p in refs:core.read_pin(p)
    save('runtime-results-v1.json',dict(schema='Theory398ProspectiveRuntimeResults-v1',status='PASS',
        contracts=pin(cp),suite=pin(D/'frozen-cases-v1.json'),proposed_service_registry=reg,
        cases=results,case_count=len(results),status_counts=dict(Counter(x['status'] for x in results)),
        raw_parser_controls=parsers,dependency_controls=dependencies,public_unadmitted_controls=publics,
        inherited_rows_preserved_exactly=198,automatic_promotions=0,public_admission_performed=False,
        registry_mutated=False,semantic_qualification='Requested rational fibre is not asserted to be the exact original-law fibre.'))
    print('PASS',len(results),'runtime cases;',len(parsers),'parser;',len(dependencies),'dependency;2 unadmitted')

if __name__=='__main__': {'freeze':freeze,'run':run}[sys.argv[1]]()
