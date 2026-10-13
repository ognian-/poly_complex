exec(open('campaign-code/theory401/geometry/probe_sections_v1.py').read().split("I=R.ideal(P)")[0])
I=R.ideal(P);t=time.time(); L=I.transformed_basis('fglm');print('lexlen',len(L),'sec',time.time()-t,flush=True)
pathlib.Path('campaign-code/theory401/geometry/section-lex-v1.json').write_text(json.dumps({'basis':list(map(str,L))},indent=2)+'\n')
for h in L:print(str(h)[:1000])
