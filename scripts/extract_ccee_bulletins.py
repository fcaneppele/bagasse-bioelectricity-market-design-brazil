"""Extract structured records from the two CCEE SUM001 judicial-actions bulletins cited in the paper.

The original CCEE documents are NOT redistributed in this repository (no explicit reproduction
permission was found on ccee.org.br). This script retrieves them from their Internet Archive copies,
records the SHA-256 of the exact bytes retrieved, and writes only extracted factual fields:

  data/derived/ccee_sources.csv          one row per CCEE document cited (notice, URLs, hash, date)
  data/derived/ccee_sum001_adjustments.csv  one row per adjustment listed in the two bulletins

Usage:  python scripts/extract_ccee_bulletins.py [--cache DIR]
Requires: pdfminer.six (pip install pdfminer.six)
"""
import argparse, csv, datetime, gzip, hashlib, html, io, os, re, sys

import urllib.request
from pdfminer.high_level import extract_text

SOURCES = [
    {
        "ref": "CCEE (2014)", "notice_no": "432/14", "kind": "html",
        "title": "Ajustes relativos às ações judiciais do relatório SUM001 (Sumário) - jun/14",
        "reference_month": "2014-06", "published": "2014-07-29",
        "url": "https://www.ccee.org.br/pt/web/guest/-/co-ajustes-relativos-as-acoes-judiciais-do-relatorio-sum001-sumario-jun-14",
        "wayback": "https://web.archive.org/web/20261130154333/https://www.ccee.org.br/pt/web/guest/-/co-ajustes-relativos-as-acoes-judiciais-do-relatorio-sum001-sumario-jun-14",
    },
    {
        "ref": "CCEE (2023)", "notice_no": "952/23", "kind": "none",
        "title": "Reformulação do mecanismo de alocação de energia do ACL para o ACR",
        "reference_month": "", "published": "2023-12-11",
        "url": "https://www.ccee.org.br/web/guest/-/co-reformulacao-do-mecanismo-de-alocacao-de-energia-do-acl-para-o-acr",
        "wayback": "https://web.archive.org/web/20261130154439/https://www.ccee.org.br/web/guest/-/co-reformulacao-do-mecanismo-de-alocacao-de-energia-do-acl-para-o-acr",
    },
    {
        "ref": "CCEE (2026)", "notice_no": "", "kind": "pdf",
        "title": "Ajustes relativos às ações judiciais do relatório SUM001 - Março-2026",
        "reference_month": "2026-03", "published": "",
        "url": "https://www.ccee.org.br/documents/80415/31124691/CO%20-%20Ajustes%20relativos%20%C3%A0s%20a%C3%A7%C3%B5es%20judiciais%20do%20relat%C3%B3rio%20SUM001%20-%20Mar%C3%A7o-2026.pdf/925c93d7-e74b-fcd6-f86a-88b784be405e",
        "wayback": "https://web.archive.org/web/20261130154500/https://www.ccee.org.br/documents/80415/31124691/CO%20-%20Ajustes%20relativos%20%C3%A0s%20a%C3%A7%C3%B5es%20judiciais%20do%20relat%C3%B3rio%20SUM001%20-%20Mar%C3%A7o-2026.pdf/925c93d7-e74b-fcd6-f86a-88b784be405e",
    },
]

DEPOSITED = {  # copies deposited in docs/source_documents/ from v1.2.1
    "CCEE (2014)": "yes: docs/source_documents/CCEE_CO_432-14_SUM001_2014-07-29.pdf (PDF rendering of the archived web page)",
    "CCEE (2023)": "yes: docs/source_documents/CCEE_CO_952-23_2023-12-11.pdf (PDF rendering of the archived web page)",
    "CCEE (2026)": "yes: docs/source_documents/CCEE_SUM001_2026-03.pdf (original PDF)",
}

CNJ = re.compile(r"\d{4,7}-?\d{2}\.\d{4}\.\d\.\d{2}\.\d{4}")
SUGAR = re.compile(r"\b(UNICA|ÚNICA|a[çc]úcar|sucro|etanol|álcool|usinas? de cana)\b", re.I)


def raw_url(wayback):
    # "id_" returns the archived bytes without the Wayback toolbar
    return re.sub(r"/web/(\d+)/", r"/web/\1id_/", wayback, count=1)


def fetch(src, cache):
    path = os.path.join(cache, re.sub(r"\W", "_", src["ref"]))
    if os.path.exists(path):
        data = open(path, "rb").read()
    else:
        req = urllib.request.Request(raw_url(src["wayback"]), headers={"User-Agent": "Mozilla/5.0", "Accept-Encoding": "identity"})
        with urllib.request.urlopen(req, timeout=180) as r:
            data = r.read()
        open(path, "wb").write(data)
    sha = hashlib.sha256(data).hexdigest()
    if data[:2] == b"\x1f\x8b":
        data = gzip.decompress(data)
    return data, sha


def html_text(data):
    t = data.decode("utf-8", "ignore")
    t = re.sub(r"<(script|style).*?</\1>", "", t, flags=re.S)
    t = html.unescape(re.sub(r"<[^>]+>", "\n", t))
    t = re.sub(r"[ \t\r\f\v]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n", t)


def field(block, label, nxt):
    m = re.search(label + r"\s*:?\s*(.*?)(?=" + nxt + r"|\Z)", block, re.S | re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip(" .;") if m else ""


def items_2014(text):
    body = text[text.find("Decisões judiciais:"):]
    body = body[: body.find("Mais Lidas")] if "Mais Lidas" in body else body
    parts = re.split(r"\n(\d{1,2})\.\s*\n", "\n" + body)
    out = []
    for i in range(1, len(parts) - 1, 2):
        no, block = int(parts[i]), parts[i + 1]
        head = re.sub(r"\s+", " ", block.split("Objeto do Ajuste")[0]).strip()
        out.append({"annex": "", "item_no": no,
                    "adjustment_name": re.split(r" [-–] ", head, maxsplit=1)[0].strip(),
                    "header": head,
                    "agents_impacted": field(block, r"Agentes Impactados", r"\n\d{1,2}\.\s*\n")})
    return out


def items_2026(text):
    """The 2026 PDF has no 'Agentes Impactados' label; the impact is stated in 'Descrição/Descritivo do Ajuste'."""
    text = re.sub(r"\n\s*\d{1,2}\.\s*\n", "\n", text)  # drop item numbers split onto their own lines
    text = re.sub(r"[ \t]+", " ", text)
    split_at = text.find("ANEXO II")
    starts = [m.start() for m in re.finditer(r"Nome do Ajuste\s*:", text)]
    out = []
    for n, st in enumerate(starts, 1):
        block = text[st: starts[n] if n < len(starts) else len(text)]
        name = re.sub(r"\s+", " ", field(block, r"Nome do Ajuste", r"Objeto do Ajuste|Descri"))
        desc = field(block, r"Descri(?:ção|tivo) do Ajuste", r"Nome do Ajuste|ANEXO")
        obj = field(block, r"Objeto do Ajuste", r"Descri|Nome do Ajuste|ANEXO")
        out.append({"annex": "I" if st < split_at else "II", "item_no": n, "adjustment_name": name,
                    "header": name + " " + obj, "agents_impacted": desc or obj})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=os.path.join(os.path.expanduser("~"), ".cache", "ccee_bulletins"))
    a = ap.parse_args()
    os.makedirs(a.cache, exist_ok=True)
    os.makedirs("data/derived", exist_ok=True)
    today = datetime.date.today().isoformat()
    src_rows, adj_rows = [], []
    for s in SOURCES:
        data, sha = fetch(s, a.cache)
        src_rows.append({**{k: s[k] for k in ("ref", "notice_no", "title", "reference_month", "published", "url", "wayback")},
                         "sha256_retrieved": sha, "retrieved_from": raw_url(s["wayback"]), "retrieved_on": today,
                         "redistributed": DEPOSITED.get(s["ref"], "no")})
        if s["kind"] == "none":
            continue
        text = html_text(data) if s["kind"] == "html" else extract_text(io.BytesIO(data))
        items = items_2014(text) if s["kind"] == "html" else items_2026(text)
        for it in items:
            blob = it["header"] + " " + it["agents_impacted"]
            adj_rows.append({"source_ref": s["ref"], "notice_no": s["notice_no"], "reference_month": s["reference_month"],
                             "annex": it["annex"], "item_no": it["item_no"], "adjustment_name": it["adjustment_name"][:200],
                             "case_numbers": "; ".join(dict.fromkeys(CNJ.findall(it["header"]))),
                             "cites_cnpe_03_2013": "yes" if re.search(r"CNPE\s*0?3/(20)?13", blob) else "no",
                             "sugarcane_keyword": "yes" if SUGAR.search(blob) else "no",
                             "impact_or_description": it["agents_impacted"][:400]})
        print(f"{s['ref']}: {len(items)} adjustments, sha256 {sha[:12]}...", file=sys.stderr)
    for name, rows in (("ccee_sources.csv", src_rows), ("ccee_sum001_adjustments.csv", adj_rows)):
        with open(os.path.join("data/derived", name), "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    main()
