"""Open articles (CC0, CC BY, CC BY-SA) from the publishers' own pages: the PDF that the page itself announces (citation_pdf_url).

  HARVEST_MANIFEST=articles python3 -u scripts/article_pdfs.py pakistan     # scripts/countries/<country>-articles.json

For each article: robots.txt of the host is read (our name and ClaudeBot must both be let in), the page is opened, a Creative
Commons link without NC or ND must stand on it, then the PDF is saved to articles/<host>/<id>.pdf. Everything else is listed
in articles/_link_only.json with the reason. One request every 5 seconds, or the host's own delay."""
import html, json, os, re, sys, time, urllib.parse, urllib.request, urllib.robotparser
sys.path.insert(0, os.path.dirname(__file__))
from common import ROOT, RateLimiter, fetch, load_manifest, already_have, write_file, record
UA = "islam.museum research (https://islam.museum)"; done = load_manifest(); left = []; RB = {}
rows = json.load(open(os.path.join(os.path.dirname(__file__), "countries", sys.argv[1] + "-articles.json"))); L = RateLimiter(0.2); saved = 0

def allowed(u):
    p = urllib.parse.urlparse(u); b = f"{p.scheme}://{p.netloc}"
    if b not in RB:
        r = urllib.robotparser.RobotFileParser()
        try:
            q = urllib.request.urlopen(urllib.request.Request(b + "/robots.txt", headers={"User-Agent": UA}), timeout=30)
            r.parse(q.read().decode("utf8", "replace").splitlines() if q.status == 200 else ["User-agent: *", "Disallow: /"])
        except urllib.error.HTTPError as e: r.parse([] if e.code in (404, 410) else ["User-agent: *", "Disallow: /"])
        except Exception: r.parse(["User-agent: *", "Disallow: /"])
        RB[b] = r; time.sleep(2)
    d = RB[b].crawl_delay("*")
    if d: time.sleep(min(float(d), 60))
    return RB[b].can_fetch(UA, u) and RB[b].can_fetch("ClaudeBot", u)

for x in rows:
    u, why = x["url"], None
    rel = f"articles/{urllib.parse.urlparse(u).netloc.replace('www.', '')}/{re.sub(r'[^A-Za-z0-9._-]+', '-', x['id'])[:90]}.pdf"
    if already_have(done, rel): continue
    try:
        if not allowed(u): why = "robots.txt"
        else:
            b, _, final = fetch(u, L, timeout=60); t = b.decode("utf8", "replace")
            final = final if isinstance(final, str) and final.startswith("http") else u
            cc = set(re.findall(r"creativecommons\.org/(licenses/[a-z-]+/[0-9.]+|publicdomain/zero/1\.0)", t))
            m = re.search(r'<meta[^>]+citation_pdf_url["\'][^>]*content=["\']([^"\']+)', t) or re.search(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]*citation_pdf_url', t)
            if not cc: why = "no Creative Commons link on the page"
            elif any("nc" in c or "nd" in c.split("/")[1].split("-") for c in cc): why = "NC or ND on the page: " + ", ".join(sorted(cc))
            elif not m: why = "no PDF address on the page"
            else:
                pdf = urllib.parse.urljoin(final, html.unescape(m.group(1)))
                if not allowed(pdf): why = "robots.txt closes the PDF"
                else:
                    d, _, _ = fetch(pdf, L, timeout=180)
                    if d[:5] != b"%PDF-": why = "the address does not give a PDF"
                    else:
                        write_file(rel, d); saved += 1
                        record(urllib.parse.urlparse(u).netloc, x["id"], rel, pdf, "https://creativecommons.org/" + sorted(cc)[0] + " (link on the article's page)", {"kind": "article", "title": x["title"], "author": x.get("author"), "year": x.get("year"), "page": u})
    except Exception as e: why = "error: " + str(e)[:100]
    print("SAVED" if not why else "LEFT", x["title"][:60], "" if not why else "| " + why, flush=True)
    if why: left.append({"id": x["id"], "title": x["title"], "url": u, "reason": why})
write_file("articles/_link_only.json", json.dumps(left, ensure_ascii=False, indent=1).encode()); print("saved", saved, "left", len(left))
