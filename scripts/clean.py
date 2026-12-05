import json, re, csv, collections
raw=json.load(open("data/openalex_raw.json"))
W=raw["results"]
def abstract(inv):
    if not inv: return ""
    pos={}
    for w,ps in inv.items():
        for p in ps: pos[p]=w
    return " ".join(pos[i] for i in sorted(pos))
def norm(t): return re.sub(r"[^a-z0-9]","",(t or "").lower())
log=collections.OrderedDict(); log["identified"]=len(W)
W=[w for w in W if not w.get("is_retracted")]; log["after_remove_retracted"]=len(W)
W=[w for w in W if not w.get("is_paratext")]; log["after_remove_paratext"]=len(W)
seen_doi=set(); seen_t=set(); keep=[]
for w in sorted(W,key=lambda x:-(x.get("cited_by_count") or 0)):
    doi=(w.get("doi") or "").lower(); t=norm(w.get("title"))
    if (doi and doi in seen_doi) or (t and t in seen_t): continue
    if doi: seen_doi.add(doi)
    if t: seen_t.add(t)
    keep.append(w)
W=keep; log["after_dedup_doi_title"]=len(W)
W=[w for w in W if w.get("title")]; log["after_remove_no_title"]=len(W)
for w in W: w["_abs"]=abstract(w.get("abstract_inverted_index"))
W=[w for w in W if len(w["_abs"].split())>=50]; log["after_remove_no_abstract(<50 words)"]=len(W)
W=[w for w in W if not ((w.get("primary_location") or {}).get("source") or {}).get("is_suspected_hijacked")]; log["after_remove_hijacked_source"]=len(W)
rows=[]
for w in W:
    loc=w.get("primary_location") or {}; src=loc.get("source") or {}
    auths=w.get("authorships") or []
    rows.append({
     "openalex_id":w["id"].split("/")[-1],"doi":(w.get("doi") or "").replace("https://doi.org/",""),
     "title":w["title"],"year":w.get("publication_year"),"type":w.get("type"),
     "source":src.get("display_name",""),"source_type":src.get("type",""),"issn_l":src.get("issn_l",""),
     "authors":"; ".join((a.get("author") or {}).get("display_name","") for a in auths),
     "countries":"; ".join(sorted({c for a in auths for c in (a.get("countries") or [])})),
     "institutions":"; ".join(sorted({i.get("display_name","") for a in auths for i in (a.get("institutions") or [])})),
     "cited_by":w.get("cited_by_count",0),"fwci":w.get("fwci"),
     "keywords":"; ".join(k.get("display_name","") for k in (w.get("keywords") or [])),
     "primary_topic":((w.get("primary_topic") or {}).get("display_name","")),
     "field":(((w.get("primary_topic") or {}).get("field") or {}).get("display_name","")),
     "is_core":src.get("is_core"),"listed_in":"; ".join(src.get("listed_in") or []),
     "sinta":next((x.split("-")[1].upper() for x in (src.get("listed_in") or []) if x.startswith("sinta-")),""),
     "open_access":(w.get("open_access") or {}).get("is_oa"),
     "n_references":len(w.get("referenced_works") or []),
     "referenced_works":"; ".join(r.split("/")[-1] for r in (w.get("referenced_works") or [])),
     "abstract":w["_abs"]})
rows.sort(key=lambda r:(r["year"] or 0, -r["cited_by"]))
with open("data/korpus_lengkap.csv","w",newline="",encoding="utf-8") as f:
    cw=csv.DictWriter(f,fieldnames=list(rows[0])); cw.writeheader(); cw.writerows(rows)
json.dump([{k:v for k,v in w.items() if k!="_abs"} for w in W],open("data/korpus_bersih.json","w"))
core=[r for r in rows if r["is_core"] is True]; log["corpus_utama_cwts_core"]=len(core)
sinta12=[r for r in rows if r["sinta"] in ("S1","S2")]; log["korpus_indonesia_sinta1_2"]=len(sinta12)
for name,rs in [("korpus_utama_core.csv",core),("korpus_sinta1_2.csv",sinta12)]:
    with open("data/"+name,"w",newline="",encoding="utf-8") as f:
        cw=csv.DictWriter(f,fieldnames=list(rows[0])); cw.writeheader(); cw.writerows(rs)
json.dump(log,open("data/prisma_log.json","w"),indent=1)
for k,v in log.items(): print(k,v)

for nm,rs in [("core",core),("sinta12",sinta12)]:
    print(nm, sorted(collections.Counter(r["year"] for r in rs).items()))
print(collections.Counter(r["source"] for r in core).most_common(15))
for r in sorted(core,key=lambda r:-r["cited_by"])[:10]: print(r["cited_by"],r["year"],r["source"][:30],"|",r["title"][:80])
