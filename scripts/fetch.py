import json, time, urllib.parse, urllib.request, urllib.error, datetime
BASE="https://api.openalex.org/works"
FILT="type:article|review,language:en,publication_year:2015-2026"
DT='("digital transformation" OR digitalization OR digitalisation OR "IT business value" OR "business value of IT")'
SME='(SME OR SMEs OR MSME OR MSMEs OR "small and medium" OR "small business" OR "micro enterprise")'
MID='("business value" OR "value creation" OR "IT value" OR "digital value" OR "firm performance" OR "business performance" OR "organizational performance" OR "digital capability" OR "dynamic capability")'
Q=f"{DT} AND {SME} AND {MID}"
def get(params):
    url=BASE+"?"+urllib.parse.urlencode(params)
    for i in range(8):
        try:
            with urllib.request.urlopen(url,timeout=90) as r: return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429,500,502,503): time.sleep(3*(i+1)); continue
            raise
    raise RuntimeError("failed")
page=1; out=[]
while True:
    d=get({"filter":f"title_and_abstract.search:{Q},"+FILT,"per-page":200,"page":page,"sort":"publication_year:asc,cited_by_count:desc","mailto":"slr@example.org"})
    out+=d["results"]; page+=1
    print(len(out), "/", d["meta"]["count"], flush=True)
    if not d["results"] or len(out)>=d["meta"]["count"]: break
    time.sleep(1.2)
json.dump({"query":Q,"filter":FILT,"retrieved":datetime.datetime.utcnow().isoformat()+"Z","results":out},
          open("data/openalex_raw.json","w"))
print("done", len(out))
