import json, sys, urllib.parse, urllib.request
BASE="https://api.openalex.org/works"
FILT="type:article|review,language:en,publication_year:2015-2026"
def count(q):
    url=BASE+"?"+urllib.parse.urlencode({"filter":f"title_and_abstract.search:{q},"+FILT,"per-page":1,"mailto":"slr@example.org"})
    with urllib.request.urlopen(url,timeout=60) as r:
        return json.load(r)["meta"]["count"]
DT='("digital transformation" OR digitalization OR digitalisation OR "IT business value" OR "business value of IT")'
SME='(SME OR SMEs OR MSME OR MSMEs OR "small and medium" OR "small business" OR "micro enterprise")'
VAL_BROAD='("business value" OR "value creation" OR performance OR capability)'
VAL_NARROW='("business value" OR "value creation" OR "IT value" OR "digital value")'
variants={
 "A_broad": f"{DT} AND {SME} AND {VAL_BROAD}",
 "B_narrow": f"{DT} AND {SME} AND {VAL_NARROW}",
 "C_DT_SME_only": f"{DT} AND {SME}",
}
for k,v in variants.items():
    try: print(k, count(v))
    except Exception as e: print(k,"ERR",e)
