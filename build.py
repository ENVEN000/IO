#!/usr/bin/env python3
"""Generador de io.enven.org.

Uso:  python build.py            -> regenera todas las páginas HTML en la raíz
      python build.py --check    -> verifica que lo publicado coincide con el generador

Fuentes:
  src/partials/nav.html, footer.html, tail.html   (menú, pie y botones: un solo lugar)
  src/pages/<ruta>/index.html                     (cabecera propia + contenido de cada página)
  src/site.json                                   (datos que se repiten: nombre, teléfono, enlaces)
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
SITE = json.load(open(os.path.join(SRC, "site.json"), encoding="utf-8"))


def read(p):
    return open(p, encoding="utf-8").read()


PARTIALS = {k: read(os.path.join(SRC, "partials", k + ".html")) for k in ("nav", "footer", "tail")}


def pages():
    base = os.path.join(SRC, "pages")
    for dp, _, fs in os.walk(base):
        for f in sorted(fs):
            if f.endswith(".html"):
                full = os.path.join(dp, f)
                yield os.path.relpath(full, base).replace(os.sep, "/")


def root_of(rel):
    return "/" if rel == "404.html" else "../" * rel.count("/")


def section_of(rel):
    return "/" + rel.split("/")[0] + "/" if "/" in rel else None


def render(rel):
    src = read(os.path.join(SRC, "pages", rel))
    vars_ = dict(SITE)
    m = re.match(r"<!-- build: (.*?) -->\n", src)
    if m:
        for pair in m.group(1).split(";"):
            k, v = pair.split("=", 1)
            vars_[k.strip()] = v.strip()
        src = src[m.end():]
    nav = PARTIALS["nav"]
    sec = section_of(rel)
    if sec:
        nav = re.sub(r'(<a href="%s")(?= aria-haspopup|>(?!Ver todo))' % re.escape(sec), r'\1 aria-current="page"', nav)
    html = src.replace("{{nav}}", nav).replace("{{footer}}", PARTIALS["footer"]).replace("{{tail}}", PARTIALS["tail"])
    vars_["root"] = root_of(rel)
    for k, v in vars_.items():
        html = html.replace("{{" + k + "}}", str(v))
    left = re.findall(r"\{\{[a-z_]+\}\}", html)
    if left:
        raise SystemExit("Marcadores sin resolver en %s: %s" % (rel, sorted(set(left))))
    return html


def main():
    check = "--check" in sys.argv
    bad = 0
    n = 0
    for rel in pages():
        html = render(rel)
        out = os.path.join(ROOT, rel)
        n += 1
        if check:
            if not os.path.exists(out) or read(out) != html:
                print("DIFIERE:", rel)
                bad += 1
        else:
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "w", encoding="utf-8", newline="").write(html)
    print(("Verificadas" if check else "Generadas"), n, "páginas" + (" · %d con diferencias" % bad if check else ""))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
