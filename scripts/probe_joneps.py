"""Read-only probe of Jordan's official JONEPS public tender listing."""
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from urllib.error import URLError
import time
import subprocess
from urllib.parse import urljoin
from datetime import datetime, timezone
import json
import re

URL = "https://www.joneps.gov.jo/ep/invt/selectListTendInvitAL.do"

class Probe(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows=[]; self.row=None; self.cell=None; self.anchor=None
        self.links=[]; self.forms=[]; self.controls=[]; self.scripts=[]
        self.in_script=False; self.script_text=""
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=="tr":
            self.row={"cells":[]}
            self.rows.append(self.row)
        elif tag in ("td","th") and self.row is not None:
            self.cell={"text":"","links":[]}
            self.row["cells"].append(self.cell)
        elif tag=="a":
            self.anchor={"href":a.get("href",""),"text":""}
        elif tag=="form":
            self.forms.append({"action":urljoin(URL,a.get("action","")),"method":a.get("method","GET")})
        elif tag in ("input","select","button"):
            self.controls.append({"tag":tag,**{k:a.get(k,"") for k in ("name","id","type","value","onclick","onchange")}})
        elif tag=="script":
            self.in_script=True; self.script_text=""
            if a.get("src"): self.scripts.append(urljoin(URL,a["src"]))
    def handle_data(self,data):
        v=" ".join(data.split())
        if self.in_script: self.script_text+=data
        if v and self.cell is not None: self.cell["text"]=(self.cell["text"]+" "+v).strip()
        if v and self.anchor is not None: self.anchor["text"]=(self.anchor["text"]+" "+v).strip()
    def handle_endtag(self,tag):
        if tag=="a" and self.anchor is not None:
            if self.anchor["href"]:
                self.links.append(self.anchor)
                if self.cell is not None: self.cell["links"].append(self.anchor)
            self.anchor=None
        elif tag in ("td","th"): self.cell=None
        elif tag=="tr": self.row=None
        elif tag=="script":
            if self.script_text.strip(): self.scripts.append({"inline":self.script_text[:20000]})
            self.in_script=False; self.script_text=""

def main():
    body=None; status=0; final=""; attempts=[]
    candidates=[
      URL+"?searchTendStatusCd=Opened",
      URL+"?menuId=EP03000000&noneMn=Y",
      URL+"?menuId=EP03000000&noneMn=Y&subMenuId=EP03010100&upperMenuId=EP03010000",
      URL,
      URL.replace("www.","")
    ]
    for candidate in candidates:
        try:
            command=["curl","-L","--connect-timeout","6","--max-time","15","-sS","-A","Mozilla/5.0 TenderHub public listing","-H","Accept: text/html,application/xhtml+xml","-w","\\n__STATUS__:%{http_code}\\n__FINAL__:%{url_effective}",candidate]
            proc=subprocess.run(command,capture_output=True,text=True,timeout=18)
            raw=proc.stdout
            marker=re.search(r"\n__STATUS__:(\d+)\n__FINAL__:(.*)$",raw)
            if marker:
                status=int(marker.group(1)); final=marker.group(2).strip(); body=raw[:marker.start()]
                attempts.append({"url":candidate,"curl_exit":proc.returncode,"status":status,"bytes":len(body.encode("utf-8")),"stderr":proc.stderr[:350]})
                if status==200 and body: break
            else:
                attempts.append({"url":candidate,"curl_exit":proc.returncode,"error":proc.stderr[:350] or "No HTTP status"})
        except Exception as exc:
            attempts.append({"url":candidate,"error":type(exc).__name__,"message":str(exc)[:250]})
    if not body:
        print(json.dumps({"source":"Jordan JONEPS","attempts":attempts},ensure_ascii=False,indent=2))
        raise SystemExit("JONEPS unreachable from the GitHub Actions runner HTTP client")
    p=Probe(); p.feed(body)
    rows=[x for x in p.rows if any(c["text"] for c in x["cells"])]
    samples=[]
    for row in rows:
        cells=[c["text"] for c in row["cells"]]
        if cells: samples.append({"cells":cells,"links":[l for c in row["cells"] for l in c["links"]]})
    pagination=[l for l in p.links if re.search(r"page|paging|first|next|last|selectListTendInvit",l["href"],re.I)]
    result={
      "source":("Jordan JONEPS official public tender list" if "joneps.gov.jo" in final else "Jordan Government Tenders Department official under-offering list"),
      "url":URL,"final_url":final,"http_status":status,"connection_attempts":attempts,
      "checked_at":datetime.now(timezone.utc).isoformat(timespec="seconds"),
      "html_bytes":len(body.encode("utf-8")),
      "page_title":(re.search(r"<title[^>]*>(.*?)</title>",body,re.I|re.S).group(1).strip() if re.search(r"<title[^>]*>(.*?)</title>",body,re.I|re.S) else ""),
      "nonempty_table_rows":len(rows),
      "sample_rows":samples[:15],
      "forms":p.forms[:30],"controls":p.controls[:120],
      "pagination_links":pagination[:60],
      "links":p.links[:100],"scripts":p.scripts[:50],
      "result_count_hints":re.findall(r".{0,50}(?:نتائج|results|الصفحة).{0,80}",body,re.I)[:20],
      "detail_link_candidates":[l for l in p.links if any(x in (l["href"]+" "+l["text"]).lower() for x in ("tend","invit","detail","view"))][:80]
    }
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if status!=200 or not rows:
        raise SystemExit("JONEPS public listing did not expose parseable table rows.")

if __name__=="__main__": main()
