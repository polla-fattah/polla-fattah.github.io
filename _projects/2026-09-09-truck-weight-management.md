---
layout: project
title: "Truck Weight Management System"
organization: "SmartGate"
description: "An industrial weighbridge platform linked directly to truck scale hardware for recording gross, tare, and net weights, printing receipts, and syncing accounting portals."
date: 2026-09-09
background: "/img/heroes/projects/truck-weight-management.svg"
category: application
my-role: "Software Development Team Manager"
technologies:
  - fa: true
    icon: "fab fa-laravel"
    name: "Laravel & OpenAPI (Swagger)"
  - fa: true
    icon: "fab fa-js"
    name: "TypeScript, Vite & Tailwind"
  - fa: true
    icon: "fas fa-weight-hanging"
    name: "Serial Weighbridge Link"
  - fa: true
    icon: "fab fa-gitlab"
    name: "GitLab CI Pipeline"
---

## Highlights

- **Project Title:** _{{ page.title }}_
- **Organization:** _{{ page.organization }}_
- **My Role:** _{{ page.my-role }}_
- **Tools:** _{% for item in page.technologies %}{{ item.name }}&nbsp;&middot;&nbsp;{% endfor %}_
- **Date:** _{{ page.date | date: '%B %Y' }}_

## Project Description

Industrial sites and fuel logistics depots rely on heavy truck weighbridges where manual weight entry creates room for transcription mistakes and disputed cargo tickets. At SmartGate, I led the development of a dedicated Truck Weight Management System deployed on custom workstation hardware connected directly to the physical weighbridge scale, used in production by commercial operators including Bedco.

### Direct Scale Readout and Ticket Issuance

The station software reads live weight telemetry from the scale controller, captures gross and tare measurements for incoming and outgoing tankers or cargo trucks, computes net load weight automatically, and prints official stamped weigh tickets on the spot. Tying ticket creation directly to stabilized scale readings prevents manual overrides at the gate.

### Separate Admin, Accountant, and Customer Views

Beyond the weighhouse PC, the system runs a Laravel REST backend documented with Swagger/OpenAPI and a TypeScript and Tailwind web interface deployed through GitLab CI. Role-specific portals allow site administrators to monitor gate activity, accountants to reconcile shipment invoices, and commercial customers to verify their own fleet load histories.

![Truck Weight Management System interface preview](/img/business/projects/truck-weight-management.svg){:class="img-fluid"}

*Live serial scale readout, active weigh ticket, and multi-portal transaction log.*

## Technologies Used

{% for item in page.technologies %}
- {% if item.fa %}<i class="{{ item.icon }}"></i>{% endif %} {{ item.name }}
{% endfor %}
