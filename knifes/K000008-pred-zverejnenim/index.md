---
title: "K000008 – Pred zverejnením: bezpečnostná kontrola"
description: "Krátky zoznam, čo skontrolovať skôr, než stránku ukážeš svetu."
tags: ["bezpecnost", "kontrola", "checklist"]
status: "draft"
created: "2026-12-27"
---

# K000008 – Pred zverejnením: bezpečnostná kontrola

> **KNIFE** – Knowledge In Friendly Examples
> Inšpirované príspevkom Jana Ranostaja „Postavil som web s AI. Kam s ním?" (príspevok v komunite, 2026-12).

## 🎯 Čo to rieši
Verejný repozitár vidí každý, vrátane histórie. Chyba je trvalá.

## 🧩 Ako to funguje
Kontrolu vyrob ako nový, čistý chat, aby AI nekontrolovala vlastnú prácu s pôvodnými predpokladmi.

## 🧪 Ako to použiť
**Zoznam:**
- [ ] V súboroch nie sú heslá, API kľúče ani osobné údaje iných ľudí.
- [ ] Ak niečo také raz uniklo, v službe som ho zrušil/a a vytvoril/a nový (zmazanie súboru nestačí).
- [ ] Obrázky a texty smiem zverejniť (autor, licencia, súhlas).
- [ ] Stránku som si otvoril/a na mobile aj na počítači.
- [ ] Všetky odkazy fungujú.

**Prompt pre AI v novom chate:**
> Si skúsený bezpečnostný audítor webov. Prejdi tento projekt a nič nemeň. Hľadaj heslá, kľúče, osobné údaje a súbory, ktoré by nemali byť verejné. Pri každom zistení uveď súbor a riadok, nájdené heslo nevypisuj celé. Ak si niečo nevieš overiť, napíš to. Vysvetľuj bežnou rečou, nie som programátor. Na konci mi daj verdikt: môže ísť von / najprv opraviť.

AI veľa zachytí, ale nie je to záruka. Pri osobných údajoch a platbách nech sa pozrie aj človek.

## 🔍 Stav textu

> ⚠️ **Z dokumentácie, zatiaľ nevyskúšané.** Postup vychádza z oficiálnej dokumentácie, ale autor ho ešte neprešiel krok po kroku na čistom počítači. Ak sa u teba niečo líši (iné tlačidlo, iný názov), nie je to tvoja chyba: povedz to mentorovi (Claude), zapíše to a text sa opraví. Viac v časti [Stav overenia](../../stav-overenia.md).

## ✅ Zhrnutie
Kontrola trvá 10 minút a je to poistka pred trvalou chybou.

## Zdroje
- Jan Ranostaj, príspevok „Postavil som web s AI. Kam s ním?" (komunita, 2026-12)
