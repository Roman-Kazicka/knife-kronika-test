---
title: "K000004 – Your own page with GitHub Pages"
description: "How to turn your notes into a free public web page."
tags: ["github-pages", "web", "guide"]
status: "draft"
created: "2026-12-27"
lang: en
alt: /knifes/K000004-vlastna-stranka-cez-github-pages/
---

# K000004 – Your own page with GitHub Pages

> **KNIFE** – Knowledge In Friendly Examples
> **You need:** a **public** repository ([lesson 2](../K000002-github-account-and-template-copy/index.md)).

## 🎯 What it solves
You want to share knowledge with a community, without programming and without paying for hosting.

## 🧩 How it works
GitHub Pages takes the files from your repository and shows them as a website. The starter already contains a minimal configuration (`_config.yml` and `_layouts/`), so there is nothing to install or build.

**Limitation:** on a regular account Pages work only for public repositories. Private sites need an organization on an Enterprise Cloud plan (according to the documentation, as of 2026-12-27). For private know-how you don't need a website: GitHub renders Markdown inside the repository.

## 🧪 How to use it
1. In the repository open **Settings → Pages**.
2. Under **Build and deployment** choose Source **Deploy from a branch**, branch `main`, folder `/ (root)`, **Save**.
3. Wait 1 to 3 minutes. The address appears at the top of Settings → Pages. It looks like `yourname.github.io/my-knife`. If something goes wrong, look at the **Actions** tab: it shows the build error.

## 🔍 Text status

> ✅ **Tried.** The author went through it on a test repository: the page appeared and the links work. If something differs for you, tell the mentor (Claude), it will be recorded and the text corrected. More in [Verification status](../../../stav-overenia.md).

## ✅ Summary
A public repository, one setting, and you have a page. Keep private know-how without a website.

## Sources
- GitHub documentation: Creating a GitHub Pages site
