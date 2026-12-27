---
title: "K000009 – Režimy práce: súkromný náhľad a verejná vizitka"
description: "Dva spôsoby, ako pracovať so zbierkou: len pre seba na vlastnom počítači, alebo verejne na webe."
tags: ["rezimy", "lokalny-server", "github-pages", "navod"]
status: "draft"
created: "2026-12-27"
---

# K000009 – Režimy práce: súkromný náhľad a verejná vizitka

> **KNIFE** – Knowledge In Friendly Examples

## 🎯 Čo to rieši
Nie všetko, čo si zapíšeš, chceš ukázať svetu. Potrebuješ vedieť, ako si zbierku pozrieť len pre seba, ako normálnu stránku a nie ako technické rozhranie GitHubu, a ako z nej spraviť vizitku.

## 🧩 Ako to funguje

| | 🔒 Súkromný režim | 🌍 Verejný režim |
|---|---|---|
| Repozitár | Private | Public |
| Kde to vidíš | na vlastnom počítači, ako stránka | na webe, adresa pre každého |
| Na čo | vlastné know-how, firemné postupy, pokusy | vizitka, zdieľanie s komunitou |
| Nástroj | lokálny náhľad (`tools/nahlad.py`) | GitHub Pages ([K000004](../K000004-vlastna-stranka-cez-github-pages/index.md)) |
| Kto zmeny uvidí | len ty | každý, po 1 až 3 minútach od odoslania na GitHub |

Pozor: **verejný repozitár je verejný celý**, aj s históriou zmien a poznámkami o postupe. Preto sa oplatí učiť sa v súkromnom a zverejniť až hotové.

## 🧪 Ako to použiť

**🔒 Súkromný režim, úroveň 1: náhľad vo VS Code (bez inštalácie navyše).**
Otvor súbor `.md` a stlač `Ctrl+Shift+V` (Mac: `Cmd+Shift+V`). Vedľa sa zobrazí vykreslený text.

**🔒 Súkromný režim, úroveň 2: lokálny náhľad ako stránka (odporúčané).**
Zbierka sa ukáže s bočnou lištou a kapitolami, ako normálny web. Beží len na tvojom počítači a funguje rovnako na Windows, Macu aj Linuxe. Potrebuje Python 3. Najjednoduchšie je nechať to na Claude Code:

> Nainštaluj, čo treba, a spusti lokálny náhľad zbierky (`tools/nahlad.py`). Veď ma po jednom kroku. Používam Windows / Mac (vyber).

Alebo ručne, v termináli vo VS Code, v priečinku projektu:

```text
python -m pip install markdown pyyaml
python tools/nahlad.py
```

Na Windows môže fungovať aj `py` namiesto `python`. Otvorí sa prehliadač s adresou `http://127.0.0.1:4000`. Po úprave súboru stačí stránku obnoviť. Náhľad zastavíš klávesmi `Ctrl+C`.

**🌍 Verejný režim.**
Repozitár Public, zapni Pages podľa [K000004](../K000004-vlastna-stranka-cez-github-pages/index.md). Voliteľne vlastná doména podľa [K000007](../K000007-vlastna-domena-ako-subdomena/index.md). Pred zverejnením prejdi [K000008](../K000008-pred-zverejnenim/index.md). Na zostavenie stránky stačí GitHub, u seba nič nenainštaluješ.

**Môžeš kombinovať.** Súkromný repozitár na prácu a druhý, verejný, kam kopíruješ len hotové záznamy.

## 🔍 Stav textu

> ⚠️ **Čiastočne vyskúšané.** Zostavenie verejného webu je automaticky overené na Windows, Macu aj Linuxe. Lokálny náhľad (`tools/nahlad.py`) autor vyskúšal na Macu, na Windows zatiaľ nie. Ak sa u teba niečo líši, povedz to mentorovi (Claude), zapíše to a text sa opraví. Viac v časti [Stav overenia](../../stav-overenia.md).

## ✅ Zhrnutie
Súkromne pracuješ v lokálnom náhľade, verejne pustíš Pages. Učiť sa je lepšie v súkromnom repozitári a zverejniť až to, čo chceš ukázať.

## Zdroje
- dokumentácia VS Code: Markdown preview
- dokumentácia Python: modul `http.server`
