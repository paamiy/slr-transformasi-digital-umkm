import json, time, urllib.parse, urllib.request, urllib.error
def get(params, path="works"):
    url=f"https://api.openalex.org/{path}?"+urllib.parse.urlencode(params)
    for i in range(10):
        try:
            with urllib.request.urlopen(url,timeout=90) as r: return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429,500,502,503): time.sleep(4*(i+1)); continue
            raise
