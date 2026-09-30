"""Read-only cache inventory; no canonical data or cache is deleted here."""
from theory257_adjudication import install,json_data
from theory323_cache import ManagedAtlasCache,DEFAULT_CACHE_ROOT
def build():
 manager=ManagedAtlasCache()
 with manager._locked():
  entries,total=manager._inventory()
  rows=[{'manifest_digest':p.name,'logical_bytes':manager._entry(p)} for p in entries]
 assert total<=manager.max_bytes and len(entries)<=manager.max_snapshots
 assert not str(DEFAULT_CACHE_ROOT).startswith('/tmp')
 install('theory328-cache-final.json',json_data({'schema':'Theory328CacheFinal-v1',
  'root':str(DEFAULT_CACHE_ROOT),'logical_bytes':total,'max_bytes':manager.max_bytes,
  'snapshots':rows,'snapshot_count':len(rows),'max_snapshots':manager.max_snapshots,
  'under_tmp':False,'canonical_files_deleted':False,'this_inventory_deletes_nothing':True,
  'authority':'read-only owned-cache inventory; normal manager may evict disposable old entries',
  'automatic_promotions':0}))
 print('PASS bounded cache',total,len(entries))
if __name__=='__main__':build()
