# KNIFE Starter

**Repozitár:** https://github.com/KNIFE-Framework/knife-starter · **Kurz na webe:** https://knife-framework.github.io/knife-starter/

**KNIFE = Knowledge In Friendly Examples.** Jeden záznam = jedna vec, ktorú si sa naučil/a, napísaná tak, aby ju o pol roka pochopil/a aj niekto iný, alebo ty sám/sama.

Toto je prázdna dielňa s poriadkom. Obsahuje štyri metodiky ako **prázdne kostry** (KNIFE, 7Ds, SDLC, Q12), pravidlá pre AI a jeden vzorový záznam. Žiadne cudzie projekty ani inštancie. Mapu nájdeš v [index.md](./index.md).

## Prečo to robiť
- Čo si vyriešil raz, nehľadáš druhý raz.
- Keď AI niečo pokazí, v Gite sa vrátiš k verzii, ktorá fungovala.
- Kolegovia dostanú tvoje know-how bez školenia. Stačí im odkaz.

![Ako to celé funguje](./img/model.svg)

## Najrýchlejší začiatok
Otvor [mentor/index.md](./mentor/index.md): vlož prompt do chatu s Claude a on ťa povedie. Alebo vo VS Code s Claude Code napíš `/kurz`.

## Kapitoly po ruke
V priečinku `knifes/` je 8 krátkych lekcií, od účtu na GitHube cez vlastnú stránku až po doménu. Zoznam je v [index.md](./index.md). Prvé štyri nepotrebujú žiadnu inštaláciu.

## Inštalácia s Claude Code (asi 15 minút)

Potrebuješ: účet na [github.com](https://github.com), editor [VS Code](https://code.visualstudio.com) a Claude Code (rozšírenie vo VS Code). Git si vie nainštalovať AI, ak ho nemáš.

1. **Vytvor si vlastnú kópiu.** Na stránke tohto repozitára klikni **Use this template → Create a new repository**. Zvoľ **Private** (súkromný), názov napr. `moje-knife`.
2. **Stiahni ju k sebe.** Vo VS Code: *View → Command Palette → Git: Clone*, vlož adresu svojho nového repozitára, vyber priečinok.
3. **Otvor Claude Code** v tomto priečinku a napíš:
   > Prečítaj README.md a CLAUDE.md. Povedz mi jednou vetou, ako tu budeme pracovať.
4. **Vyskúšaj.** Napíš `/knife Ako som si nastavil/a ...` (jedna veta o tom, čo si sa naučil/a). Claude založí záznam v `knifes/`.
5. **Ulož.** Napíš Claudovi: *„Uloži zmeny do Gitu a pošli ich na GitHub."*

Ak sa niekde zasekneš, vlož chybu Claudovi, zvyčajne ju vyrieši sám. Pri inštalácii môžeš použiť aj tento prompt:

> Nie som programátor/ka. Pomôž mi nastaviť tento projekt: Git, prepojenie s GitHubom (súkromný repozitár). Veď ma po jednom kroku a počkaj, kým ti napíšem, že je hotový.

## Ako to vyzerá v praxi

```
knifes/
  _sablona/index.md                  <- šablóna, nemeň
  K000001-ako-zacat-s-knife/         <- jeden záznam = jeden priečinok
    index.md
    img/                             <- obrázky (voliteľné)
  K000002-...                        <- ďalší záznam
7ds/   sdlc/   q12/                  <- metodiky, prázdne kostry
pravidla/                            <- pravidlá štruktúry a navigácie
```

**Začni len s KNIFE.** 7Ds, SDLC a Q12 použi, až keď budeš mať projekt, ktorý si zaslúži poriadok. Vtedy napíš Claudovi: *„Založ v 7ds/ záznam k môjmu projektu X a prečítaj pravidla/."*

**Pravidlo 5 minút:** ak ti niečo zabralo 5 a viac minút (chyba, nejasné rozhodnutie, objav), zaslúži si to záznam. Na konci práce napíš Claudovi: *„Navrhni KNIFE z tejto relácie."*

## Čo robí záznam dobrým
1. **Zmeraný, nie dohadnutý.** Uveď dátum, verziu a čo si naozaj overil.
2. **Spustiteľný príklad.** Vstup a výstup, nie len teória.
3. **Príčina, nie symptóm.** Prečo to nefungovalo, nie len čo si klikol.
4. **Najúčinnejšie rady prvé.**

## Príklady, ako to vyzerá, keď je to vyplnené
- Moje záznamy KNIFE: https://knifes.systemthinking.sk
- Moja vizitka: https://kazicka.systemthinking.sk
- Príklady z predmetu STHDF: (doplniť odkazy)

## Bezpečnosť
- Do záznamov nepíš heslá, API kľúče ani osobné údaje iných ľudí.
- Repozitár nechaj súkromný, kým nerozhodneš, že niečo zdieľaš.
- Zdieľať môžeš jednotlivý záznam (skopírovaním), nemusíš otvárať celý repozitár.

## Licencia
Štartér je zdieľaný pod CC BY 4.0. Svoje záznamy si licencuj, ako chceš.
