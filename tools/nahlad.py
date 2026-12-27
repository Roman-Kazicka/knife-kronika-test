#!/usr/bin/env python3
"""Lokálny náhľad zbierky ako webovej stránky (súkromný režim).

Beží len na tvojom počítači (adresa 127.0.0.1), nikto iný ho neuvidí.
Funguje na Windows, Macu aj Linuxe. Potrebuje Python 3 a dve knižnice:
    python -m pip install markdown pyyaml
Spustenie:
    python tools/nahlad.py          (na Windows aj: py tools\\nahlad.py)
Potom otvor v prehliadači http://127.0.0.1:4000 . Zastavíš ho klávesmi Ctrl+C.
Po úprave súboru stačí obnoviť stránku v prehliadači.
"""
import html
import http.server
import mimetypes
import os
import posixpath
import re
import socketserver
import sys
import urllib.parse
import webbrowser

try:
    import markdown
    import yaml
except ImportError:
    print("Chýbajú knižnice. Spusti:  python -m pip install markdown pyyaml")
    sys.exit(1)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = int(os.environ.get("PORT", "4000"))
SKIP_DIRS = {".git", ".github", ".claude", "vendor", "node_modules", "_site",
             "_layouts", "_data", "_sablona", "tools", ".bundle", ".jekyll-cache"}
SKIP_FILES = {"CLAUDE.md", "postup.md"}


def citaj(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def rozdel_hlavicku(text):
    m = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if not m:
        return {}, text
    try:
        meta = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        meta = {}
    return meta, text[m.end():]


def uprav_pre_python_markdown(telo):
    """Python-markdown je prísnejší než Jekyll (kramdown): pred zoznamom chce prázdny
    riadok a vnorený obsah odsadený o 4 medzery. Zdrojové súbory nemeníme."""
    out, v_bloku, v_zozname = [], False, False
    zoznam = re.compile(r"^\s*([-*+]|\d+\.)\s+")
    for riadok in telo.split("\n"):
        if riadok.lstrip().startswith("```"):
            v_bloku = not v_bloku
            out.append(riadok)
            continue
        if v_bloku:
            out.append(riadok)
            continue
        je_pol = bool(re.match(r"^\d+\.\s+", riadok))
        if je_pol:
            v_zozname = True
        elif riadok.strip() and not riadok.startswith(" ") and not zoznam.match(riadok):
            v_zozname = False
        if v_zozname and re.match(r"^ {3}(?! )", riadok):
            riadok = " " + riadok
        if zoznam.match(riadok) and out and out[-1].strip() and not zoznam.match(out[-1]) \
                and not out[-1].startswith(" "):
            out.append("")
        out.append(riadok)
    return "\n".join(out)


def zisti_stranky():
    """Vráti slovníky: url -> súbor a súbor -> url."""
    url2f, f2url = {}, {}
    for d, dirs, files in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for n in files:
            if not n.endswith(".md") or n in SKIP_FILES:
                continue
            p = os.path.join(d, n)
            rel = os.path.relpath(p, ROOT).replace(os.sep, "/")
            meta, _ = rozdel_hlavicku(citaj(p))
            if meta.get("permalink"):
                url = str(meta["permalink"])
            elif n == "index.md":
                dd = posixpath.dirname(rel)
                url = "/" + (dd + "/" if dd else "")
            else:
                url = "/" + rel[:-3] + "/"
            if not url.endswith("/"):
                url += "/"
            url2f[url] = rel
            f2url[rel] = url
    return url2f, f2url


def styl():
    try:
        h = citaj(os.path.join(ROOT, "_layouts", "default.html"))
        m = re.search(r"<style>(.*?)</style>", h, re.S)
        return m.group(1) if m else ""
    except OSError:
        return ""


def navigacia(lang):
    nazov = "kapitoly_en.yml" if lang == "en" else "kapitoly.yml"
    try:
        return yaml.safe_load(citaj(os.path.join(ROOT, "_data", nazov))) or []
    except OSError:
        return []


def prepis_odkazy(h, subor, f2url):
    zakladna = posixpath.dirname(subor)

    def nahrad(m):
        cesta = m.group(2)
        if re.match(r"^(https?:|mailto:|#|/)", cesta):
            return m.group(0)
        cast, _, kotva = cesta.partition("#")
        if cast.endswith(".md"):
            cil = posixpath.normpath(posixpath.join(zakladna, cast))
            if cil in f2url:
                return f'{m.group(1)}"{f2url[cil]}{"#" + kotva if kotva else ""}"'
        return m.group(0)

    return re.sub(r'(href=)"([^"]*)"', nahrad, h)


def stranka(url, url2f, f2url):
    rel = url2f[url]
    meta, telo = rozdel_hlavicku(citaj(os.path.join(ROOT, rel)))
    lang = meta.get("lang", "sk")
    vnutro = markdown.markdown(uprav_pre_python_markdown(telo), extensions=["tables", "fenced_code", "sane_lists"])
    vnutro = prepis_odkazy(vnutro, rel, f2url)
    nav = navigacia(lang)
    lista = []
    for g in nav:
        lista.append(f"<h4>{html.escape(g['skupina'])}</h4><ul>")
        for p in g["polozky"]:
            on = ' class="on"' if p["url"] == url else ""
            lista.append(f'<li><a href="{p["url"]}"{on}>{html.escape(p["nazov"])}</a></li>')
        lista.append("</ul>")
    # predošlá / ďalšia kapitola
    pager = ""
    if len(nav) > 1:
        kurz = nav[1]["polozky"]
        idx = next((i for i, p in enumerate(kurz) if p["url"] == url), -1)
        if idx >= 0:
            pr = f'<a href="{kurz[idx-1]["url"]}">← {html.escape(kurz[idx-1]["nazov"])}</a>' if idx > 0 else ""
            nx = f'<a href="{kurz[idx+1]["url"]}">{html.escape(kurz[idx+1]["nazov"])} →</a>' if idx < len(kurz) - 1 else ""
            pager = f'<div class="pager"><span>{pr}</span><span>{nx}</span></div>'
    titul = html.escape(str(meta.get("title", "")))
    return f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titul}</title><style>{styl()}</style></head>
<body><div class="wrap">
<nav class="side"><a class="brand" href="/">🔪 Moje KNIFE (náhľad)</a>
<div class="lang"><a href="/">SK</a> · <a href="/en/">EN</a></div>
{''.join(lista)}</nav>
<main>{vnutro}{pager}</main></div></body></html>""".encode("utf-8")


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def posli(self, kod, telo, typ):
        self.send_response(kod)
        self.send_header("Content-Type", typ)
        self.send_header("Content-Length", str(len(telo)))
        self.end_headers()
        self.wfile.write(telo)

    def do_GET(self):
        url = urllib.parse.unquote(urllib.parse.urlparse(self.path).path)
        url2f, f2url = zisti_stranky()
        u = url if url.endswith("/") else url + "/"
        if u in url2f:
            self.posli(200, stranka(u, url2f, f2url), "text/html; charset=utf-8")
            return
        # statické súbory (obrázky ...), nikdy nie skryté priečinky
        cesta = posixpath.normpath(url).lstrip("/")
        casti = cesta.split("/")
        fs = os.path.join(ROOT, *casti)
        if (not any(c.startswith(".") for c in casti) and not casti[0] in SKIP_DIRS
                and not fs.endswith(".md") and os.path.isfile(fs)
                and os.path.abspath(fs).startswith(ROOT)):
            typ = mimetypes.guess_type(fs)[0] or "application/octet-stream"
            with open(fs, "rb") as f:
                self.posli(200, f.read(), typ)
            return
        self.posli(404, "Stránka sa nenašla.".encode("utf-8"), "text/plain; charset=utf-8")


def main():
    with socketserver.ThreadingTCPServer(("127.0.0.1", PORT), Handler) as srv:
        srv.allow_reuse_address = True
        adresa = f"http://127.0.0.1:{PORT}"
        print(f"Náhľad beží na {adresa}  (zastavíš ho klávesmi Ctrl+C)")
        if "--bez-prehliadaca" not in sys.argv:
            webbrowser.open(adresa)
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            print("\nNáhľad zastavený.")


if __name__ == "__main__":
    main()
