import pandas as pd, re
D=pd.read_csv("data/korpus_2022_2026.csv")
t=(D.title.fillna("")+". "+D.abstract.fillna("")).str.lower()
dt=t.str.contains(r"digital transformation|digitali[sz]ation|digital technolog|digital capabilit")
out=t.str.contains(r"business value|value creation|firm performance|business performance|organi[sz]ational performance|sme performance|financial performance|competitive advantage")
mech=t.str.contains(r"mediat|mechanism|process|pathway|how ")
rev=t.str.contains(r"systematic (literature )?review|bibliometric|meta-analys|literature review|scoping review")
S=D[dt&out&mech&~rev].copy()
print("eligible for synthesis",len(S), "(dt",int(dt.sum()),"dt&out",int((dt&out).sum()),")")
S.to_csv("hasil/korpus_sintesis.csv",index=False)
gt=D[t.str.contains("grounded theory")]; print(gt[["year","title","source"]].to_string())
S=S.sort_values("cited_by",ascending=False)
with open("hasil/top_abstracts.txt","w") as f:
    for _,r in S.head(30).iterrows():
        f.write(f"[{r.openalex_id}] {r.authors.split('; ')[0] if isinstance(r.authors,str) else ''} ({r.year}) {r.title} | {r.source} | cit {r.cited_by}\n{r.abstract[:1100]}\n\n")
