---
layout: project
title: "Banzin: Fuel Station Management API"
organization: "Gredoz"
description: "A Laravel 11 REST backend for fuel stations tracking underground tank storage states, per-grade fuel pricing, customer accounts, and pump sales."
date: 2024-08-20
background: "/img/heroes/projects/banzin-fuel-system.svg"
category: application
my-role: "Backend Architect / Developer"
technologies:
  - fa: true
    icon: "fab fa-laravel"
    name: "Laravel 11 & PHP 8.2"
  - fa: true
    icon: "fas fa-lock"
    name: "Laravel Sanctum Auth"
  - fa: true
    icon: "fas fa-gas-pump"
    name: "Tank & Pricing Domain Models"
  - fa: true
    icon: "fas fa-vial"
    name: "PHPUnit API Test Suite"
---

## Highlights

- **Project Title:** _{{ page.title }}_
- **Organization:** _{{ page.organization }}_
- **My Role:** _{{ page.my-role }}_
- **Tools:** _{% for item in page.technologies %}{{ item.name }}&nbsp;&middot;&nbsp;{% endfor %}_
- **Date:** _{{ page.date | date: '%B %Y' }}_

## Project Description

Fuel stations deal with constant price updates, high daily transaction volume, and strict reconciliation between dispensed liters and underground storage tank levels. Banzin was built as a clean backend service to model daily station operations accurately and expose them through a token-secured REST API.

### Tank States, Pricing, and Transactions

Written on Laravel 11 and PHP 8.2 with Laravel Sanctum authentication, the domain layer separates physical `StorageTank` definitions from time-stamped `StorageState` readings and `FuelPrice` revisions. Every recorded `FuelTransaction` links the dispensed fuel grade, volume, active unit price, and walk-in or fleet `Customer` account while deducting volume against the corresponding tank ledger.

### Automated API Verification

To prevent silent stock drift when fuel prices change mid-shift or concurrent pump transactions arrive, core endpoints and balance invariants are verified through PHPUnit feature and API test suites.

![Banzin: Fuel Station Management API interface preview](/img/business/projects/banzin-fuel-system.svg){:class="img-fluid"}

*Storage tank telemetry gauges, active fuel grade pricing, and Sanctum-authenticated transaction log.*

## Technologies Used

{% for item in page.technologies %}
- {% if item.fa %}<i class="{{ item.icon }}"></i>{% endif %} {{ item.name }}
{% endfor %}
