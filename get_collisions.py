import requests
import pandas as pd

URL = "https://services2.arcgis.com/11XBiaBYA9Ep0yNJ/arcgis/rest/services/Traffic_Collisions/FeatureServer/0/query"

rows = []
while True:
    params = {
        "where": "1=1",                 # every row
        "outFields": "*",               # every column
        "returnGeometry": "false",
        "orderByFields": "OBJECTID",    # keeps the pages in order
        "resultOffset": len(rows),      # skip the rows we already have
        "resultRecordCount": 2000,      # the most the site sends at once
        "f": "json",
    }
    page = requests.get(URL, params=params, timeout=60).json()["features"]
    if not page:                        # an empty page means we're done
        break
    rows += [item["attributes"] for item in page]
    print(len(rows), "rows so far")

df = pd.DataFrame(rows)
df.to_csv("data/collisions_raw.csv", index=False)
print(df.shape)