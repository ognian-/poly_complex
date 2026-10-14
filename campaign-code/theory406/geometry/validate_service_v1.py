import importlib.util,json,pathlib
D=pathlib.Path(__file__).parent;s=importlib.util.spec_from_file_location('svc',D/'hermitian_triple_service_v1.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);rows=[]
for label,inp in [('positive',{'receiver':m.RECEIVER,'shifts':[0,1,2]}),('changed',{'receiver':m.RECEIVER,'shifts':[0,1,4]}),('hostile-rank',{'receiver':m.RECEIVER,'shifts':[0,1,3]}),('wrong-receiver',{'receiver':'J7-F3','shifts':[0,1,2]}),('boolean',{'receiver':m.RECEIVER,'shifts':[False,1,2]}),('duplicate',{'receiver':m.RECEIVER,'shifts':[0,0,2]})]:
 try:out=m.run(inp)
 except ValueError as e:out={'status':'guard-rejected','reason':str(e)}
 rows.append({'label':label,'input':inp,'output':out})
assert rows[0]['output']['isogeny_of_odd_degree'] and rows[1]['output']['isogeny_of_odd_degree'];assert rows[2]['output']['status']=='no-odd-degree-certificate';assert all(r['output']['status']=='guard-rejected'for r in rows[3:])
(D/'service-validation-v1.json').write_text(json.dumps({'rows':rows,'status':'PASS'},indent=2)+'\n')
for r in rows[:3]:(D/('service-'+r['label']+'-input-v1.json')).write_text(json.dumps(r['input'])+'\n')
print('PASS six typed service cases')
