"""Read-only final owned-cache census, not a deletion or eviction pass."""
import os
from theory323_cache import ManagedAtlasCache
from theory257_adjudication import install,json_data
c=ManagedAtlasCache()
with c._locked():entries,size=c._inventory()
assert size<=c.max_bytes and len(entries)<=c.max_snapshots
s=os.statvfs('/tmp')
install('theory324-cache-final.json',json_data({'schema':'Theory324CacheFinal-v1',
 'root':str(c.root),'logical_bytes':size,'snapshots':len(entries),
 'max_bytes':c.max_bytes,'max_snapshots':c.max_snapshots,
 'snapshot_digests':[p.name for p in entries],
 'tmp_used_bytes':(s.f_blocks-s.f_bfree)*s.f_frsize,
 'tmp_available_bytes':s.f_bavail*s.f_frsize,'deleted_by_this_inspection':[],
 'bounded_current_chart_and_source':True,'automatic_promotions':0}))
