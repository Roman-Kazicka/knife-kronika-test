---
title: "K000010 – Claude Code: prístup do repozitára a prihlásenie na GitHub"
description: "Ako nastaviť VS Code a Claude Code tak, aby všetko za teba urobila AI, bez ručného vyrábania tokenov."
tags: ["claude-code", "vscode", "github", "prihlasenie", "navod"]
status: "draft"
created: "2026-12-27"
---

# K000010 – Claude Code: prístup do repozitára a prihlásenie na GitHub

> **KNIFE** – Knowledge In Friendly Examples
> **Potrebuješ:** VS Code s Claude Code ([K000006](../K000006-vscode-a-claude-code/index.md)) a svoj repozitár ([K000002](../K000002-github-ucet-a-kopia-startera/index.md)).

## 🎯 Čo to rieši
Chceš, aby Claude Code sám upravoval súbory, ukladal zmeny a posielal ich na GitHub. Ty len povieš, čo chceš. Nechceš sa učiť Git ani vyrábať kľúče.

## 🧩 Ako to funguje
Sú tu **tri samostatné veci**, ktoré sa ľahko pomýlia:

| Čo | Na čo | Ako to dostaneš |
|---|---|---|
| **Účet Claude** | AI vôbec funguje | prihlásiš sa v rozšírení Claude Code cez prehliadač |
| **Prístup do priečinka** | Claude smie čítať a meniť súbory v otvorenom priečinku | otvoríš priečinok projektu vo VS Code a odsúhlasíš dôveru (*Trust*) |
| **Prihlásenie na GitHub** | Claude smie poslať zmeny na GitHub | prihlásenie cez prehliadač, nie token vložený do chatu |

**Dôležité:** žiadny token, heslo ani kľúč nikdy nevkladaj do chatu s AI ani do súborov v repozitári. Prihlásenie na GitHub rieši nástroj `gh`, ktorý ťa pošle do prehliadača, kde sa prihlásiš ako zvyčajne a skopíruješ jednorazový kód. Token sa uloží do systémového úložiska hesiel.

## 🧪 Ako to použiť
1. **Otvor priečinok, nie jednotlivý súbor.** Vo VS Code: *File → Open Folder* a vyber priečinok repozitára. Pri otázke o dôvere zvoľ *Trust*. Claude Code pracuje v tomto priečinku.
2. **Otvor Claude Code** a napíš túto jednu vetu, ostatné spraví on:
   > Nie som programátor/ka. Skontroluj, či mám nainštalovaný Git a GitHub CLI (`gh`). Ak nie, nainštaluj ich (spýtaj sa ma pri každom kroku). Potom ma prihlás na GitHub cez prehliadač (`gh auth login`, GitHub.com, HTTPS, prihlásenie cez prehliadač) a nastav Git tak, aby používal toto prihlásenie. Na konci over, že môžem poslať zmenu na GitHub. Veď ma po jednom kroku a nikdy ma nežiadaj o vloženie hesla alebo tokenu do chatu.
3. **Súhlasy.** Claude Code sa pred každou akciou, ktorá niečo mení, opýta. Prečítaj si, čo chce urobiť, a ak to dáva zmysel, povoľ. Režim „preskoč všetky otázky" nezapínaj, kým nevieš, čo robí.
4. **Skús celý kruh.** Napíš: `/knife Môj prvý záznam`, pozri návrh a povedz: „Ulož zmeny a pošli ich na GitHub." Potom otvor repozitár v prehliadači a skontroluj, že tam záznam je.

**Čo nikdy nepovoľ naslepo:** vynútený push (`push --force`), zmazanie celého priečinka (`rm -rf`), tvrdé zrušenie zmien (`reset --hard`) a čítanie súborov `.env`. Pravidlo je už aj v `CLAUDE.md`.

## 🔑 A čo „API token"?
- Na bežné používanie Claude Code **nepotrebuješ** API kľúč, stačí prihlásenie účtom Claude.
- Osobný prístupový token (PAT) na GitHube potrebuješ len vo výnimočných prípadoch (napr. automatizácia). Ak ho raz budeš potrebovať, daj mu najmenšie možné oprávnenia, krátku platnosť a ulož ho do správcu hesiel, nikdy do repozitára.
- Ak ti token unikol (napr. je v repozitári), zmazanie súboru nestačí. Zruš ho v nastaveniach služby a vytvor nový.

## 🔍 Stav textu

> ⚠️ **Z dokumentácie, zatiaľ nevyskúšané.** Postup vychádza z oficiálnej dokumentácie, ale autor ho ešte neprešiel krok po kroku na čistom počítači. Ak sa u teba niečo líši (iné tlačidlo, iný názov), nie je to tvoja chyba: povedz to mentorovi (Claude), zapíše to a text sa opraví. Viac v časti [Stav overenia](../../stav-overenia.md).

## ✅ Zhrnutie
Tri oddelené veci: účet Claude, prístup do priečinka, prihlásenie na GitHub. Všetko okrem prvého prihlásenia v prehliadači urobí Claude Code. Žiadny token nikdy nevkladaj do chatu.

## Zdroje
- dokumentácia GitHub CLI: `gh auth login`
- dokumentácia Claude Code: oprávnenia (permissions)
