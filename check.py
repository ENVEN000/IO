#!/usr/bin/env python3
"""Verificaciones de calidad sobre las páginas generadas (python check.py)."""
import glob, json, os, re, sys, collections
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.abspath(__file__))
DOMAIN = "https://io.enven.org"
errs = []
rel = lambda p: os.path.relpath(p, ROOT).replace(os.sep, "/")
pages = [p for p in sorted(glob.glob(os.path.join(ROOT, "**/index.html"), recursive=True)) if not rel(p).startswith("src/")]
titles, descs = collections.Counter(), collections.Counter()


def exists(path):
    path = path.split("#")[0].split("?")[0]
    full = os.path.join(ROOT, path.lstrip("/"))
    return os.path.isfile(full) or os.path.isfile(os.path.join(full, "index.html"))


for p in pages:
    s = open(p, encoding="utf-8").read()
    r = rel(p)
    url = DOMAIN + "/" + (r[:-10] if r != "index.html" else "")
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    d = re.search(r'<meta name="description" content="(.*?)"', s)
    if not t: errs.append(f"{r}: sin <title>")
    else: titles[t.group(1)] += 1
    if not d: errs.append(f"{r}: sin meta description")
    else: descs[d.group(1)] += 1
    if len(re.findall(r"<h1[ >]", s)) != 1: errs.append(f"{r}: debe tener exactamente un H1")
    c = re.search(r'<link rel="canonical" href="(.*?)"', s)
    if not c or c.group(1) != url: errs.append(f"{r}: canónica {c.group(1) if c else None} != {url}")
    for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try: json.loads(blk)
        except Exception as e: errs.append(f"{r}: JSON-LD inválido ({e})")
    for h in re.findall(r'(?:href|src)="([^"]+)"', s):
        if re.match(r"(https?:|mailto:|tel:|#|data:|javascript:)", h): continue
        base = os.path.dirname("/" + r)
        target = h if h.startswith("/") else os.path.normpath(os.path.join(base, h)).replace(os.sep, "/")
        if not exists(target): errs.append(f"{r}: enlace roto {h}")
for k, v in titles.items():
    if v > 1: errs.append(f"título repetido ({v}): {k}")
for k, v in descs.items():
    if v > 1: errs.append(f"descripción repetida ({v}): {k[:60]}")
sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
for u in re.findall(r"<loc>(.*?)</loc>", sm):
    path = urlparse(u).path
    if not exists(path): errs.append(f"sitemap: {u} no existe")
print(f"{len(pages)} páginas revisadas · {len(errs)} problemas")
for e in errs: print(" -", e)
sys.exit(1 if errs else 0)
