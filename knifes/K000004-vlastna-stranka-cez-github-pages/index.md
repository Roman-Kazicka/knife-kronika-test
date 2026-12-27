---
title: "K000004 – Vlastná stránka cez GitHub Pages"
description: "Ako zo svojich záznamov spraviť verejnú webovú stránku zadarmo."
tags: ["github-pages", "web", "navod"]
status: "draft"
created: "2026-12-27"
alt: /en/knifes/K000004-your-own-page-with-github-pages/
---

# K000004 – Vlastná stránka cez GitHub Pages

> **KNIFE** – Knowledge In Friendly Examples
> **Potrebuješ:** **verejný** repozitár ([K000002](../K000002-github-ucet-a-kopia-startera/index.md)).

## 🎯 Čo to rieši
Chceš sa podeliť o znalosti s komunitou a nechceš kvôli tomu programovať ani platiť hosting.

## 🧩 Ako to funguje
GitHub Pages zoberie súbory z repozitára a zobrazí ich ako web. Štartér už obsahuje minimálnu konfiguráciu (`_config.yml` a `_layouts/`), takže netreba nič inštalovať ani stavať.

**Obmedzenie:** Pages sú na bežnom účte len pre verejné repozitáre. Súkromné stránky vyžadujú organizáciu s plánom Enterprise Cloud (podľa dokumentácie, stav k 2026-12-27). Pre súkromné know-how web nepotrebuješ: GitHub vykreslí Markdown aj v repozitári.

## 🧪 Ako to použiť
1. V repozitári otvor **Settings → Pages**.
2. V časti **Build and deployment** zvoľ Source **Deploy from a branch**, vetva `main`, priečinok `/ (root)`, **Save**.
3. Počkaj 1 až 3 minúty. Adresa sa objaví hore v Settings → Pages.

Adresa bude tvaru `meno.github.io/moje-knife`. Ak sa niečo pokazí, pozri záložku **Actions**: je tam chybové hlásenie zostavenia.

## 🔍 Stav textu

> ✅ **Vyskúšané.** Autor ho prešiel na testovacom repozitári: stránka sa zobrazila a odkazy fungujú.
> Ak sa u teba niečo líši, povedz to mentorovi (Claude), zapíše to a text sa opraví. Viac v časti [Stav overenia](../../stav-overenia.md).

## ✅ Zhrnutie
Verejný repozitár, jedno nastavenie, a máš stránku. Súkromné know-how nechaj bez webu.

## Zdroje
- dokumentácia GitHub: Creating a GitHub Pages site
