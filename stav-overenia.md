---
title: "Stav overenia"
permalink: /stav-overenia/
---

# Stav overenia

Tu je na jednom mieste, **čo je už vyskúšané a čo ešte nie**. Je to užitočné pre teba (vieš, kde sa môžeš zasekať) aj pre autora (vie, čo ešte testovať).

Každá kapitola má na konci značku:
- ✅ **Vyskúšané:** autor (s Claude) to naozaj spustil a výsledok sa potvrdil.
- ⚠️ **Z dokumentácie:** postup je z oficiálnej dokumentácie, ale zatiaľ nikto ho neprešiel krok po kroku.

| Čo | Kto overil | Ako | Kedy | Výsledok |
|---|---|---|---|---|
| Web sa zostaví na Macu | autor s Claude | lokálne, program Jekyll | 2026-12-27 | ✅ 73 stránok, 273 odkazov bez chyby |
| Web sa zostaví na Windows, Macu, Linuxe | GitHub (automaticky) | GitHub Actions, súbor `.github/workflows/test-web.yml` | 2026-12-27 | ✅ všetky tri |
| Stránka sa zverejní cez GitHub Pages, odkazy fungujú | autor s Claude | testovací verejný repozitár, 4 stránky odpovedali | 2026-12-27 | ✅ |
| Pages sú na bežnom účte len pre verejné repozitáre | autor | prečítaná dokumentácia GitHub, nevyskúšané | 2026-12-27 | ⚠️ |
| Postup pre vlastnú doménu (CNAME) | autor | z dokumentácie GitHub, bez skutočnej domény | 2026-12-27 | ⚠️ |
| Prihlásenie na GitHub cez `gh auth login` | nikto | z dokumentácie GitHub CLI | | ⚠️ |
| Náhľad Markdownu vo VS Code, lokálny server | nikto | | | ⚠️ |
| Názvy tlačidiel na GitHube v kapitolách 2 až 5 | nikto | | | ⚠️ |
| **Celý kurz prejde laik na čistom počítači** | nikto | | | ⚠️ najväčšie neoverené riziko |

## Ako môžeš pomôcť
Keď kurz prechádzaš, mentor (Claude) si zapisuje do súboru `postup.md` v tvojom repozitári, čo sa ti podarilo a čo sa líšilo od návodu. Ak chceš, pošli ten súbor autorovi. Kurz sa podľa toho opraví a značka ⚠️ zmení na ✅.
