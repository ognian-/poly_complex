from pathlib import Path
import json,hashlib,urllib.request
P=Path(__file__).parent
urls=[('Fisher-visible2torsion','https://www.dpmms.cam.ac.uk/~taf1000/papers/visible2torsion.pdf'),('Cremona-Fisher2008quartic','https://www.dpmms.cam.ac.uk/~taf1000/papers/quarticequiv.pdf')]
rows=[]
for sid,u in urls:
 try:
  r=urllib.request.urlopen(u,timeout=25);b=r.read();rows.append({'id':sid,'url':u,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'status':'primary-body-read-and-digested','local_pdf_saved':False});print(sid,len(b),flush=True)
 except Exception as e:rows.append({'id':sid,'url':u,'status':'body-digest-unavailable','error':str(e)});print(sid,str(e),flush=True)
(P/'primary-web-body-pins-v1.json').write_text(json.dumps({'schema':'Theory406PrimaryBodyPins-v1','rows':rows,'mirror_mutation':False,'corpus_download_management':False,'automatic_promotions':0},indent=2)+'\n')
