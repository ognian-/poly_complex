import json,sys,time
d=json.load(open(sys.argv[1]))
mode=d.get("mode")
if mode=="timeout": time.sleep(2)
if mode=="guard":
 print(json.dumps(dict(status="guard-rejected",automatic_promotions=0)));raise SystemExit(2)
print(json.dumps(dict(schema="TEST-ONLY-Output-v1",automatic_promotions=1 if mode=="promotion" else 0,status="budget-stop-valid-enclosures" if mode=="partial" else "accepted",literal=d.get("literal"))))
