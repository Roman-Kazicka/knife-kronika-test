#!/usr/bin/env python3
"""Vygeneruje stránku kronika.md zo zoznamu uložení zmien (commitov) v Gite.

Funguje rovnako na Windows, Macu aj Linuxe (len Python 3 a Git).
Použitie:
    python tools/kronika.py [adresa-repozitára]
Napr.: python tools/kronika.py https://github.com/meno/moje-knife
Adresu netreba, skript si ju skúsi zistiť z nastavenia Gitu.
"""
import os
import re
import subprocess
import sys


def git(*args):
    r = subprocess.run(["git", *args], capture_output=True, text=True,
                       encoding="utf-8", check=True)
    return r.stdout


def repo_url():
    if len(sys.argv) > 1 and sys.argv[1].strip():
        return sys.argv[1].strip().rstrip("/")
    try:
        u = git("remote", "get-url", "origin").strip()
    except subprocess.CalledProcessError:
        return ""
    u = re.sub(r"^git@github\.com:", "https://github.com/", u)
    return re.sub(r"\.git$", "", u)


def main():
    out = os.environ.get("OUT", "kronika.md")
    url = repo_url()
    sep = "\x1f"
    log = git("log", "--invert-grep", "--grep=^kronika:",
              "--date=format:%Y-%m-%d %H:%M",
              f"--pretty=format:%h{sep}%ad{sep}%s")
    riadky = []
    for line in log.splitlines():
        h, datum, subj = line.split(sep, 2)
        text = subj.replace("[", "\\[").replace("]", "\\]")
        if url:
            riadky.append(f"- **{datum}** · [{text}]({url}/commit/{h})")
        else:
            riadky.append(f"- **{datum}** · {text}")
    telo = [
        "---",
        'title: "Kronika"',
        "permalink: /kronika/",
        "---",
        "",
        "# Kronika môjho učenia",
        "",
        "Každé uloženie zmeny (commit) je jeden zápis v kronike. "
        "Najnovšie je hore. Odkaz pri zápise ukáže presne, čo sa v ten deň zmenilo.",
        "",
        *riadky,
        "",
    ]
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(telo))
    print(f"Kronika zapísaná do {out} ({len(riadky)} zápisov).")


if __name__ == "__main__":
    main()
