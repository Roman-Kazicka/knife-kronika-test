# KNIFE Starter, pravidlá pre Claude

Tento repozitár je zbierka KNIFE záznamov (Knowledge In Friendly Examples). Používateľ nemusí byť programátor: vysvetľuj bežnou rečou, po jednom kroku, a na potvrdenie počkaj.

## Mentor
Keď používateľ povie "začni kurz" alebo napíše `/kurz`, prečítaj `mentor/START.md` a riaď sa ním. Používateľ je laik. Postup zapisuj do `postup.md`.

## Štruktúra
`knifes/` (záznamy), `7ds/`, `sdlc/`, `q12/` (prázdne kostry metodík, každá priečinok s `index.md`), `pravidla/` (štruktúra a navigácia, prečítaj pred prácou v kostrách). Do kostier nekopíruj cudzie príklady, dopĺňaj len to, čo povie používateľ. Navigačné odkazy v kostrách sú relatívne, pri presune ich zachovaj.

## Pravidlá
- Jeden záznam = jeden priečinok `knifes/K00000N-slug/index.md`. Nové ID = najvyššie existujúce + 1 (`ls knifes | sort | tail -3`).
- Nový záznam vždy zo `knifes/_sablona/index.md`. Priečinok `_sablona` nemeň.
- Slug: malé písmená, bez diakritiky, pomlčky, bez ID (ID je už v názve priečinka).
- Pred založením skontroluj, či téma už nie je pokrytá (`grep -ril kľúčové_slovo knifes`). Ak je, navrhni doplnenie, nie duplikát.
- Neprepisuj existujúci záznam bez pokynu. Nový variant = nový záznam alebo nová sekcia.
- Písať len to, čo je overené. Neoverené označ „prevzaté, nespustené".
- Ceny a čísla z webu: „orientačne, stav k <dátum>" + zdroj.
- Nikdy nezapisuj heslá, API kľúče, tokeny ani osobné údaje. Ak ich vidíš v podkladoch, nahraď ich `***` a upozorni.
- Obrázky len `![popis](./img/nazov.png)`, súbor v `img/` vedľa `index.md`.
- Vo frontmatteri vyplň `title`, `description`, `tags` (2 až 6), `created`. `status` začína `draft`.

## Git
- Commit len na požiadanie. Výnimka: v kurze po súhlase študenta s kronikou (pozri `mentor/START.md` § 6b). Správa: `feat(knife): K00000N krátky názov`.
- Pridávaj iba súbory z tohto záznamu (`git add knifes/K00000N-*`).
- Nikdy `git push --force`.

## Pravidlo 5 minút
Ak úloha v relácii zabrala 5 a viac minút (chyba, nečakané správanie, nejasné rozhodnutie), na konci relácie navrhni KNIFE.
