from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators'];fld=cat[116]['coefficient_field'];P=PolynomialRing(QQ,'x');K=NumberField(P(fld['absolute_polynomial']),'k');k=K.gen();z12=sage_eval(fld['z12_in_k'],locals={'k':k});g0=sage_eval(fld['g_in_k'],locals={'k':k});gp0=P(cat[0]['coefficient_field']['g_polynomial'].replace('w','x'));rr0=sorted(gp0.roots(QQbar,multiplicities=False),key=lambda a:(a.real(),a.imag()));wantg=rr0[cat[0]['coefficient_field']['g_root_index']];wantz=(QQbar(3).sqrt()+QQbar(-1).sqrt())/2
print('findingK64retainedembedding',time.time()-start,flush=True);embs=K.embeddings(QQbar);matches=[e for e in embs if e(g0)==wantg and e(z12)==wantz];assert len(matches)==1;emb=matches[0];print('embeddingfound',time.time()-start,flush=True);rows=[]
for j in [25,91]:
 ff=cat[j]['coefficient_field'];poly=P(ff['g_polynomial'].replace('w','x'));roots=poly.roots(QQbar,multiplicities=False);roots=sorted(roots,key=lambda a:(a.real(),a.imag()));wanted=roots[ff['g_root_index']];print('factoringgactual',j,time.time()-start,flush=True);kkroots=poly.roots(K,multiplicities=False);gg=next((r for r in kkroots if emb(r)==wanted),None)
 if gg is None:rows.append(dict(catalog_index=j,actualg_in_K64=False,factor_degrees=[f.degree()for f,m in poly.change_ring(K).factor()]));continue
 C=PolynomialRing(K,'c');cv=C.gen();expr=ff['c_equation'].replace('³','^3').replace('²','^2');cp=sage_eval(expr,locals={'c':cv,'g':gg});croots=cp.roots(K,multiplicities=False)
 if cp.degree()==1:cc=croots[0]
 else:
  # Principalcomplexcuberoot usesargumentin(-pi,pi], exactlyretainedbyQQbar radical.
  wantc=wanted**(QQ(2)/3);cc=next((r for r in croots if emb(r)==wantc),None)
 rows.append(dict(catalog_index=j,actualg_in_K64=True,g=str(gg),c_in_K64=cc is not None,c=str(cc)if cc is not None else None,g_minpoly=str(poly),c_equation=expr))
out=dict(schema='Theory434ActualConicLiteralFieldBindings-v1',base_field=fld,embedding_k_image=str(emb(k)),rows=rows,authority='ExactrootmatchingwithinretainedK64; nofieldsharingassumption',automatic_promotions=0,seconds=time.time()-start)
(D/'conic-literal-fields-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS literalfieldbinding',[(r['catalog_index'],r.get('actualg_in_K64'),r.get('c_in_K64'))for r in rows],flush=True)
