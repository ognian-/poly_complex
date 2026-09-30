"""Read-only owned-cache inventory after actual current CLI validation."""
from theory257_adjudication import install,json_data
from theory323_cache import ManagedAtlasCache,DEFAULT_CACHE_ROOT
manager=ManagedAtlasCache()
with manager._locked():
    entries,total=manager._inventory()
    rows=[{'manifest_digest':p.name,'logical_bytes':manager._entry(p)} for p in entries]
assert total<=manager.max_bytes and len(entries)<=manager.max_snapshots
install('theory326-cache-final.json',json_data({'schema':'Theory326CacheFinal-v1',
 'root':str(DEFAULT_CACHE_ROOT),'logical_bytes':total,'max_bytes':manager.max_bytes,
 'snapshots':rows,'snapshot_count':len(rows),'max_snapshots':manager.max_snapshots,
 'under_tmp':False,'canonical_files_deleted':False,'this_inventory_deletes_nothing':True,
 'authority':'read-only validated ownership inventory; normal bounded manager may evict disposable old entries',
 'automatic_promotions':0}))
print('PASS bounded cache',total,len(entries))
