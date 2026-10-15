"""Independent opening counts derived from the actual final binding partition."""
def need(ok,msg):
 if not ok:raise ValueError(msg)
def pairs(rows,label):
 need(type(rows)is list,label+' must be a list')
 need(all(type(p)is list and len(p)==2 and all(type(x)is str and x for x in p) for p in rows),label+' malformed pair')
 result={tuple(p) for p in rows};need(len(result)==len(rows),label+' duplicate');return result
def derive(contexts,view):
 need(type(contexts)is list and contexts,'Historical contexts required')
 historical=pairs(view['all_historical_pairs'],'historical')
 pending=pairs(view['operative_pairs'],'pending')
 completed=pairs(view['completed_local_pairs'],'completed')
 need(not pending&completed and historical==pending|completed,'Pending/completed partition differs')
 occurrences=[(r['commitment_id'],r['facet_id']) for r in contexts]
 need(set(occurrences)==historical,'Context binding set differs')
 return dict(historical_bindings=len(historical),pending_bindings=len(pending),completed_bindings=len(completed),
 pending_facets=len({p[1] for p in pending}),historical_contexts=len(contexts),
 active_contexts=sum(p in pending for p in occurrences),completed_contexts=sum(p in completed for p in occurrences))
