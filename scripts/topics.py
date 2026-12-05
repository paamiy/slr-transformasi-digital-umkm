import pandas as pd, numpy as np, re, json, collections, itertools, networkx as nx
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.decomposition import NMF
D=pd.read_csv("data/korpus_2022_2026.csv")
txt=(D.title.fillna("")+". "+D.abstract.fillna("")).str.lower()
txt=txt.str.replace(r"smes?|msmes?|small and medium[- ]sized enterprises|small and medium enterprises|digital transformation|digitali[sz]ation|study|research|results|findings|paper|data|using|based|firms?|enterprises?|significant(ly)?|effect|impact|influence|positive(ly)?|variables?|analysis|role","",regex=True)
stop=list(ENGLISH_STOP_WORDS)+["also","however","thus","may","can","use","used","new","however","among","well","within","show","shows","indicate","provide","provides","study","sample","model"]
V=TfidfVectorizer(stop_words=stop,ngram_range=(1,2),min_df=8,max_df=0.5)
X=V.fit_transform(txt); terms=np.array(V.get_feature_names_out())
res={}
for k in [6,7,8]:
    m=NMF(n_components=k,random_state=42,init="nndsvda",max_iter=600).fit(X)
    W=m.transform(X); lab=W.argmax(1)
    print("k",k,"recon",round(m.reconstruction_err_,2))
    for t in range(k):
        print(t,(lab==t).sum()," | ".join(terms[m.components_[t].argsort()[::-1][:12]]))
    res[k]=(m,W,lab)
m,W,lab=res[7]
names=["Adopsi teknologi dan penciptaan nilai","Pemasaran digital dan media sosial","Adopsi AI dan kesiapan organisasi","Literasi dan inklusi keuangan digital","Rantai pasok dan ketahanan","Kapabilitas dinamis dan kepemimpinan digital","Inovasi hijau dan keberlanjutan"]
D["topic"]=[names[i] for i in lab]
tab=pd.crosstab(D.topic,D.year)
print(tab)
# top representative docs per topic
for t in range(7):
    idx=np.argsort(-W[:,t])[:3]
    print(names[t]); [print("   ",D.year.iloc[i],D.title.iloc[i][:90]) for i in idx]
D[["openalex_id","doi","title","year","source","cited_by","topic"]].to_csv("hasil/topik_per_artikel.csv",index=False)
tab.reset_index().to_csv("hasil/topik_per_tahun.csv",index=False)
json.dump({"names":names,"terms":{names[t]:list(terms[m.components_[t].argsort()[::-1][:8]]) for t in range(7)},"counts":D.topic.value_counts().to_dict(),"by_year":{n:{int(y):int(tab.loc[n,y]) for y in tab.columns} for n in tab.index}},open("hasil/topics.json","w"),indent=1)
