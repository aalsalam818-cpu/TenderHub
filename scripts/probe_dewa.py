import re, urllib.request, html
from html.parser import HTMLParser

URL = "https://www.dewa.gov.ae/en/supplier/services/list-of-tender-documents"

class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.parts=[]
    def handle_data(self, data):
        value=" ".join(data.split())
        if value: self.parts.append(value)

def main():
    req=urllib.request.Request(URL, headers={"User-Agent":"Mozilla/5.0 TenderHub public source verification/1.0","Accept":"text/html"})
    with urllib.request.urlopen(req, timeout=30) as response:
        body=response.read(8_000_000).decode("utf-8","replace")
        print("HTTP",response.status,"BYTES",len(body),"URL",response.geturl())
    parser=Text(); parser.feed(body)
    text=" ".join(parser.parts)
    text=re.sub(r"\s+"," ",html.unescape(text))
    print("TEXT_CHARS",len(text),"TENDER_NO_LABELS",len(re.findall(r"Tender No\\s*:",text,re.I)))
    pattern=re.compile(
        r"Tender No\\s*:\\s*(\\d{4,14})"
        r".{0,300}?Name of Tenderer\\s*:\\s*(.*?)"
        r"\\s*Tender Status\\s*:\\s*([A-Za-z]+)"
        r".{0,500}?Floating Date\\s*:\\s*(\\d{1,2}-[A-Za-z]{3}-\\d{4})"
        r".{0,300}?Closing Date\\s*:\\s*(\\d{1,2}-[A-Za-z]{3}-\\d{4})",
        re.I|re.S)
    rows=[]
    for m in pattern.finditer(text):
        number,title,status,floating,closing=m.groups()
        rows.append((number,title.strip(),status,floating,closing))
    print("PARSED_ROWS",len(rows))
    for row in rows:
        print("ROW",repr(row))
    print("STATUS_WORDS",sorted(set(re.findall(r"Tender Status\\s*:\\s*([A-Za-z]+)",text,re.I))))
    if not rows:
        print("DIAGNOSTIC",text[text.find("Open Tenders"):text.find("Open Tenders")+3500])
        raise SystemExit("DEWA public listing parser matched zero rows")
    if len({x[0] for x in rows}) != len(rows):
        raise SystemExit("Duplicate DEWA tender numbers")
if __name__=="__main__": main()
