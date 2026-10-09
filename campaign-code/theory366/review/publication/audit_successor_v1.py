"""Independent conservation and actual-current-watch audit; no Source calls."""
from pathlib import Path
from collections import defaultdict
import argparse
import hashlib
import json

ROOT = Path(__file__).resolve().parents[4]
OWN = ROOT / 'campaign-code/theory366/review/publication'

def load(p):
    return json.loads((ROOT / p).read_text())

def digest(v):
    return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest()

def pin(p):
    b = (ROOT / p).read_bytes()
    return {'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}

def walk(v):
    if isinstance(v,dict):
        yield v
        for x in v.values():
            yield from walk(x)
    elif isinstance(v,list):
        for x in v:
            yield from walk(x)

def inventory(scope):
    variants = defaultdict(set)
    parents = defaultdict(set)
    operative = set()
    candidates = defaultdict(set)
    for q in scope['questions']:
        cid = q['commitment_id']
        for row in walk(q):
            if 'facet_id' in row:
                variants[row['facet_id']].add(digest(row))
                parents[row['facet_id']].add(cid)
        for row in q.get('current_facet_receiver_interpretations',[]):
            if not row.get('current_remaining_operand'):
                raise ValueError('Empty operative remaining operand: '+row['facet_id'])
            operative.add(row['facet_id'])
        for row in q.get('pending_candidate_extensions',[]):
            candidates[row['facet_id']].add(digest(row))
    return variants,parents,operative,candidates

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--successor',required=True)
    parser.add_argument('--postchange',required=True)
    parser.add_argument('--output',default='successor-audit-receipt-v1.json')
    args = parser.parse_args()
    opath = 'campaign-code/theory366/execution-scope-v1.json'
    opening = load(opath); future = load(args.successor); post = load(args.postchange)
    original = {q['commitment_id']:q for q in opening['questions']}
    successor = {q['commitment_id']:q for q in future['questions']}
    check_rows = []
    def check(label,passed,details=None):
        check_rows.append({'check':label,'passed':bool(passed),'details':details})
    check('All63 original full parents persist', set(original) <= set(successor) and len(original)==63)
    for cid,old in original.items():
        new = successor[cid]
        for key in ('question','completion_test','original_registered_next_action','original_registration_sequence'):
            if key in old:
                check(cid+': exact '+key,new.get(key)==old[key])
        for key in ('retained_facets','retained_guards','dependencies','source_ids','watch_inputs','watch_lines','source_context_refs','accepted_source_facets','accepted_actual_math_facets','accepted_cross_facets','current_facet_receiver_interpretations'):
            if key in old:
                check(cid+': all complete '+key+' records conserved',{digest(v) for v in old[key]} <= {digest(v) for v in new.get(key,[])})
        oldroutes = old.get('retained_pending_cross_line_routes',[])
        allnew = {digest(v) for v in walk(new)}
        check(cid+': old pending route bodies conserved',all(digest(v) in allnew for v in oldroutes))
        check(cid+': nonempty complete current missing input and action',bool(new.get('current_parent_remaining_operand')) and bool(new.get('next_action')))
    ov,op,oo,oc = inventory(opening); nv,np,no,nc = inventory(future)
    for fid,vs in ov.items():
        check(fid+': all historical complete variants and parent incidences preserved',vs <= nv[fid] and op[fid] <= np[fid])
    check('All106 old operative facets remain live',len(oo)==106 and oo <= no)
    check('All six full candidate packets survive',len(oc)==6 and all(v <= nc[k] for k,v in oc.items()))
    book = load('theory366-discovery-candidates-v1.json')
    for f in book['facets']+book['full_first_registered_variants']:
        fid = f['facet_id']
        check(fid+': exact complete new registration/adjudication survives',digest(f) in nv[fid] and set(f['parents']) <= np[fid])
    extra = load('theory366-facet-proposal-addendum-v2.json')['facets'][0]
    fid = extra['facet_id']
    check('The explicit complete general5 question and guards persist under all four parents',digest(extra) in nv[fid] and set(extra['parents']) <= np[fid])
    for cid in extra['parents']:
        latest = {x['facet_id']:x for x in successor[cid]['current_facet_receiver_interpretations']}
        check(cid+': operative general5 preserves accepted explicit question or full proposal', fid in latest and (extra['question'] in json.dumps(latest[fid],ensure_ascii=False) or digest(extra) in {digest(x) for x in walk(latest[fid])}))
    for key,prefix in [('current_cp_remaining_operands','CP'),('current_prym_remaining_operands','P')]:
        check(key+': all nine nonempty current operands persist',set(future[key])=={prefix+str(i) for i in range(1,10)} and all(future[key].values()))
    check('All five projector actions persist with current inputs',len(future['current_projector_action_remaining_operands'])==5 and all(future['current_projector_action_remaining_operands']))
    check('Zero integer automatic promotions throughout successor',all(type(v['automatic_promotions']) is int and v['automatic_promotions']==0 for v in walk(future) if 'automatic_promotions' in v))
    ledger_raw = (ROOT/'discovery-frontier/commitments-v1.jsonl').read_bytes()
    prefix = opening['opening_prefix']
    check('Original707 ledger prefix bytes remain immutable',hashlib.sha256(ledger_raw[:prefix['bytes']]).hexdigest()==prefix['sha256'])
    events = [json.loads(line) for line in ledger_raw.splitlines()]
    attempts = [e for e in events if e.get('event')=='attempt' and e.get('scope_id')==opening['scope_id']]
    check('All63 original questions have substantive root attempt events',set(original) <= {e.get('commitment_id') for e in attempts})
    last_change = max([e['sequence'] for e in events if e['sequence']>opening['opening_event_count'] and e.get('event')=='change']+[opening['opening_event_count']])
    check('Every parent has an attempt after the latest campaign change',all(any(e.get('commitment_id')==cid and e['sequence']>last_change for e in attempts) for cid in original),{'latest_campaign_change':last_change})
    check('Actual postchange public Source receipt closes successfully without uncaptured branches',post.get('status')=='PASS' and post.get('uncaptured_branches')==0 and post.get('fresh_root_query_calls')==post.get('request_count'))
    parents = {r['id'][7:]:r for r in post['requests'] if r['kind']=='parent'}
    check('Actual current watch rows cover all63 exact original questions',set(parents)==set(original) and all(parents[cid]['query']==original[cid]['question'] and parents[cid]['exact_context_verified']==1 and parents[cid]['source_query_branch_captured'] is True for cid in original))
    for cid,row in parents.items():
        raw = row['raw']; actual = pin(raw['path'])
        check(cid+': literal current branch file is frozen and exists',actual['sha256']==raw['sha256'] and ('bytes' not in raw or actual['bytes']==raw['bytes']))
    receipt = {'schema':'Theory366IndependentCompleteSuccessorAudit-v1','advisory_only':True,'automatic_promotions':0,'new_Source_instances':0,'input_pins':[pin(opath),pin(args.successor),pin(args.postchange),pin('theory366-discovery-candidates-v1.json'),pin('theory366-facet-proposal-addendum-v2.json')],'checks':check_rows,'passed':all(c['passed'] for c in check_rows),'counts':{'original_parents':len(original),'successor_parents':len(successor),'old_facet_ids':len(ov),'old_full_variants':sum(map(len,ov.values())),'new_facet_ids':len(nv),'new_full_variants':sum(map(len,nv.values())),'old_operative':len(oo),'new_operative':len(no),'candidate_packets':len(nc),'actual_current_parent_queries':len(parents),'ledger_attempts_this_scope':len(attempts)},'authority':'Record conservation and actual watch integrity. Receiver-local independent mathematical review is separately pinned; no completeness theorem or automatic promotion.'}
    out = OWN/args.output
    if out.exists():
        raise FileExistsError('Audit receipts are immutable: '+str(out))
    out.write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
    print(json.dumps({'passed':receipt['passed'],'checks':len(check_rows),'failed':[c['check'] for c in check_rows if not c['passed']],'counts':receipt['counts']}))

if __name__=='__main__':
    main()
