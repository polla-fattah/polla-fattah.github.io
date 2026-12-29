---
layout: project
title: "Shareholder Profit Distribution System"
organization: "Gredoz"
description: "A web accounting tool for calculating periodic Iraqi Dinar (IQD) dividend pools, tracking dated share transfers, and issuing shareholder payout statements."
date: 2026-10-19
background: "/img/heroes/projects/shareholder-profit-distribution.svg"
category: application
my-role: "Lead Architect / Developer"
technologies:
  - fa: true
    icon: "fab fa-laravel"
    name: "Laravel REST API"
  - fa: true
    icon: "fab fa-vuejs"
    name: "Vue.js & TypeScript"
  - fa: true
    icon: "fas fa-database"
    name: "PostgreSQL"
  - fa: true
    icon: "fas fa-vial"
    name: "PHPUnit, Vitest & Playwright"
---

## Highlights

- **Project Title:** _{{ page.title }}_
- **Organization:** _{{ page.organization }}_
- **My Role:** _{{ page.my-role }}_
- **Tools:** _{% for item in page.technologies %}{{ item.name }}&nbsp;&middot;&nbsp;{% endfor %}_
- **Date:** _{{ page.date | date: '%B %Y' }}_

## Project Description

Managing profit payouts across a group of shareholders in spreadsheets quickly breaks down once ownership percentages change mid-year or partial transfers take effect in specific months. I designed and built this application to turn periodic dividend distribution into an auditable ledger workflow.

### Equity Ledger and Dated Transfers

Each shareholder stake is stored with an explicit effective month rather than as a single overwritten percentage. When a profit pool in Iraqi Dinars (IQD) is declared for a given month or quarter, the calculation engine reconstructs the exact ownership table valid for that period, allocates payouts down to the dinar without rounding drift, and locks posted cycles against accidental edits.

### Verification and Statement Output

The backend runs on Laravel and PostgreSQL, paired with a Vue.js and TypeScript interface built on Vite. Because financial distribution errors carry real cost, the calculation rules and UI workflows are covered by unit, component, and browser tests using PHPUnit, Vitest, and Playwright, and every closed cycle produces clean per-shareholder payout statements.

![Shareholder Profit Distribution System interface preview](/img/business/projects/shareholder-profit-distribution.svg){:class="img-fluid"}

*Periodic IQD dividend pool allocation and verified shareholder ledger view.*

## Technologies Used

{% for item in page.technologies %}
- {% if item.fa %}<i class="{{ item.icon }}"></i>{% endif %} {{ item.name }}
{% endfor %}
