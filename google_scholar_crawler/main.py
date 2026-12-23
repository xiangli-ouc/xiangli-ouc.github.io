from scholarly import scholarly
import json
from datetime import datetime
import os

scholar_id = (os.environ.get("GOOGLE_SCHOLAR_ID") or "4tUWtNAAAAAJ").strip()
author: dict = scholarly.search_author_id(scholar_id)
scholarly.fill(author, sections=["basics", "indices", "counts", "publications"])
author["updated"] = str(datetime.now())
author["publications"] = {v["author_pub_id"]: v for v in author.get("publications", [])}

os.makedirs("results", exist_ok=True)
with open("results/gs_data.json", "w", encoding="utf-8") as outfile:
    json.dump(author, outfile, ensure_ascii=False)

citedby = author.get("citedby", 0)
shieldio_data = {
    "schemaVersion": 1,
    "label": "citations",
    "message": f"{citedby}",
}
with open("results/gs_data_shieldsio.json", "w", encoding="utf-8") as outfile:
    json.dump(shieldio_data, outfile, ensure_ascii=False)
