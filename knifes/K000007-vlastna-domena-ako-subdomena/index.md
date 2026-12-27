---
title: "K000007 – Vlastná doména: stránka na subdoméne"
description: "Ako pripojiť svoju stránku z GitHub Pages na adresu typu znalosti.moja-domena.sk."
tags: ["domena", "dns", "github-pages", "navod"]
status: "draft"
created: "2026-12-27"
---

# K000007 – Vlastná doména: stránka na subdoméne

> **KNIFE** – Knowledge In Friendly Examples
> **Potrebuješ:** funkčnú stránku z [K000004](../K000004-vlastna-stranka-cez-github-pages/index.md) a doménu u registrátora. Nie je to povinné: adresa `meno.github.io` funguje aj bez domény.

## 🎯 Čo to rieši
Máš už doménu (napr. `moja-firma.sk`) a na jej hlavnej adrese beží iný web. Znalosti chceš na adrese `znalosti.moja-firma.sk` a hlavný web nechať na pokoji.

## 🧩 Ako to funguje
Subdoména je predpona pred doménou. V nastaveniach DNS (adresár internetu) u registrátora pridáš záznam **CNAME**, ktorý hovorí: „`znalosti` ukazuje na `meno.github.io`". Hlavnú doménu sa to netýka.

## 🧪 Ako to použiť
1. V repozitári **Settings → Pages → Custom domain** napíš `znalosti.moja-firma.sk` a ulož. Toto urob **pred** DNS.
2. U registrátora otvor správu DNS a pridaj záznam:

   | Typ | Názov (host) | Hodnota |
   |---|---|---|
   | CNAME | `znalosti` | `meno.github.io` |

   Použi svoje používateľské meno na GitHube. Nepoužívaj adresu `*.pages.github.io` zo Settings. Nepoužívaj záznamy so `*` (wildcard).

3. Počkaj: DNS môže trvať minúty až hodiny, HTTPS certifikát do hodiny.
4. V Settings → Pages zapni **Enforce HTTPS**.
5. Kontrola v termináli: `dig znalosti.moja-firma.sk +nostats +nocomments +nocmd` má ukázať `meno.github.io`.

Ak publikuješ cez vlastný postup (GitHub Actions), súbor `CNAME` s jediným riadkom `znalosti.moja-firma.sk` musí byť v repozitári. Pri vstavanom nasadení z vetvy ho GitHub vytvorí sám.

**Odporúčanie:** v Settings účtu (**Pages → Add a domain**) over vlastníctvo domény. Zabráni to tomu, aby ju niekto cudzí pripojil na svoj GitHub.

## 🔍 Stav textu

> ⚠️ **Z dokumentácie, zatiaľ nevyskúšané.** Postup vychádza z oficiálnej dokumentácie, ale autor ho ešte neprešiel krok po kroku na čistom počítači. Ak sa u teba niečo líši (iné tlačidlo, iný názov), nie je to tvoja chyba: povedz to mentorovi (Claude), zapíše to a text sa opraví. Viac v časti [Stav overenia](../../stav-overenia.md).

## ✅ Zhrnutie
Doména je kozmetika. Najprv funkčná stránka, potom subdoména cez jeden CNAME záznam.

## Zdroje
- dokumentácia GitHub: Managing a custom domain for your GitHub Pages site
