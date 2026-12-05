import pandas as pd, collections, json, sys, time
sys.path.insert(0,"scripts"); from oa import get
D=pd.read_csv("data/korpus_2022_2026.csv")
c=collections.Counter(r for s in D.referenced_works.fillna("") for r in set(s.split("; ")) if r)
top=c.most_common(30)
ids="|".join(i for i,_ in top)
d=get({"filter":"openalex_id:"+ids,"per-page":50,"select":"id,display_name,publication_year,authorships,primary_location,cited_by_count"})
meta={w["id"].split("/")[-1]:w for w in d["results"]}
rows=[]
for i,n in top:
    w=meta.get(i,{}); a=w.get("authorships") or []
    au=(a[0]["author"]["display_name"].split()[-1] if a else "")+(" et al." if len(a)>2 else (" & "+a[1]["author"]["display_name"].split()[-1] if len(a)==2 else ""))
    src=((w.get("primary_location") or {}).get("source") or {}).get("display_name","")
    rows.append({"id":i,"n_dikutip_korpus":n,"penulis":au,"tahun":w.get("publication_year"),"judul":w.get("display_name"),"sumber":src})
    print(n,au,w.get("publication_year"),(w.get("display_name") or "")[:80],"|",src[:35])
pd.DataFrame(rows).to_csv("hasil/referensi_paling_dikutip.csv",index=False)
time.sleep(1)
# classic IS works
for q in ["How IT creates business value: a process theory synthesis","Information technology and organizational performance: An integrative model of IT business value","Understanding digital transformation: A review and a research agenda"]:
    r=get({"search":q,"per-page":1,"select":"id,display_name,publication_year,cited_by_count"})["results"][0]
    i=r["id"].split("/")[-1]; print(q[:40],"->",r["display_name"][:60],r["publication_year"],i,"cited in corpus:",c.get(i,0)); time.sleep(1)
