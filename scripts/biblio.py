import pandas as pd, json, re, collections, itertools, networkx as nx
D=pd.read_csv("data/korpus_utama_core.csv")
D=D[D.year>=2022].copy()
print("N",len(D)); print(D.year.value_counts().sort_index().to_dict())
D.to_csv("data/korpus_2022_2026.csv",index=False)
# sources
print(D.source.value_counts().head(12).to_dict())
# countries per paper
cc=collections.Counter(c for s in D.countries.fillna("") for c in set(s.split("; ")) if c)
print("countries",cc.most_common(12))
print("Indonesia papers",cc.get("ID"))
# methods
txt=(D.title.fillna("")+". "+D.abstract.fillna("")).str.lower()
def has(p): return txt.str.contains(p,regex=True)
M={}
M["review"]=has(r"systematic (literature )?review|bibliometric|meta-analys|literature review|scoping review")
M["kuantitatif"]=has(r"structural equation|pls-sem|sem\b|smartpls|regression|survey|questionnaire|panel data|respondents|hypothes")&~M["review"]
M["kualitatif"]=has(r"case stud|interview|qualitative|grounded theory|thematic analysis|focus group|ethnograph")&~M["review"]
M["campuran"]=M["kuantitatif"]&M["kualitatif"]
M["gt"]=has(r"grounded theory")
M["dsr"]=has(r"design science")
M["fsqca"]=has(r"fsqca|qualitative comparative")
for k,v in M.items(): print(k,int(v.sum()))
qual_only=(M["kualitatif"]&~M["kuantitatif"]).sum(); quant_only=(M["kuantitatif"]&~M["kualitatif"]).sum()
print("qual_only",qual_only,"quant_only",quant_only,"other",len(D)-qual_only-quant_only-M["campuran"].sum()-M["review"].sum())
# theories
T={"Resource-Based View":r"resource-based|\brbv\b","Dynamic capabilities":r"dynamic capabilit","TOE framework":r"technology[- ]organi[sz]ation[- ]environment|\btoe\b","TAM/UTAUT":r"technology acceptance|\btam\b|utaut","Diffusion of innovation":r"diffusion of innovation","Knowledge-based view":r"knowledge-based view","Absorptive capacity":r"absorptive capacity","IT business value":r"business value of (it|information technology)|it business value|it value","Contingency theory":r"contingency theory","Institutional theory":r"institutional theory","Stakeholder theory":r"stakeholder theory"}
TC={k:int(has(v).sum()) for k,v in T.items()}; print(TC)
# mediators / mechanisms
MED={"Inovasi (produk/proses)":r"innovation performance|product innovation|process innovation|innovation capabilit|innovativeness|technological innovation",
 "Inovasi model bisnis":r"business model innovation",
 "Kapabilitas dinamis":r"dynamic capabilit",
 "Agilitas organisasi":r"agility|agile",
 "Kapabilitas digital":r"digital capabilit",
 "Orientasi kewirausahaan":r"entrepreneurial orientation",
 "Pemasaran digital":r"digital marketing|social media marketing|e-marketing",
 "Manajemen pengetahuan / absorptive":r"knowledge management|absorptive capacity|knowledge sharing",
 "Rantai pasok / operasi":r"supply chain|operational efficiency|operations",
 "Ketahanan (resilience)":r"resilien",
 "Keberlanjutan / ESG":r"sustainab|green|esg",
 "Kapabilitas TI/analitik data":r"big data|analytics capabilit|it capabilit|data-driven",
 "Kepemimpinan / dukungan manajemen":r"leadership|top management",
 "Keuangan digital / fintech":r"fintech|digital financ|digital payment|mobile money",
 "Kecerdasan artifisial":r"artificial intelligence|\bai\b|machine learning"}
mech=has(r"mediat|mechanism|pathway|channel|through")
MC={k:int((has(v)).sum()) for k,v in MED.items()}; print("theme counts",MC)
print("mediation-papers",int(mech.sum()))
MCm={k:int((has(v)&has(r"mediat")).sum()) for k,v in MED.items()}; print("as mediator", MCm)
# outcome measures
OUT={"Kinerja keuangan":r"financial performance|profitab|sales growth|revenue","Kinerja perusahaan (umum)":r"firm performance|business performance|organi[sz]ational performance|sme performance","Keunggulan bersaing":r"competitive advantage","Nilai bisnis / penciptaan nilai":r"business value|value creation|value co-creation","Kinerja keberlanjutan":r"sustainab[a-z]* performance","Kinerja inovasi":r"innovation performance","Kinerja ekspor/internasional":r"export|internationali"}
OC={k:int(has(v).sum()) for k,v in OUT.items()}; print(OC)
json.dump({"years":D.year.value_counts().sort_index().to_dict(),"sources":D.source.value_counts().head(10).to_dict(),"countries":cc.most_common(15),"methods":{k:int(v.sum()) for k,v in M.items()},"qual_only":int(qual_only),"quant_only":int(quant_only),"theories":TC,"themes":MC,"mediators":MCm,"outcomes":OC,"N":len(D)},open("hasil/stats.json","w"),indent=1,default=int)
