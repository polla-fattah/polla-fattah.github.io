---
layout: project
title: "Inventory Management System"
organization: "Personal"
description: "A multi-warehouse inventory, transfer verification, and multi-currency invoicing system built with Laravel and Laravel Nova."
date: 2024-01-01
background: "/img/heroes/projects/inventory-management.svg"
category: application
my-role: "Lead Developer"
technologies:
  - fa: true
    icon: "fab fa-laravel"
    name: "Laravel & Laravel Nova"
  - fa: true
    icon: "fas fa-boxes"
    name: "Multi-Warehouse Stock & Transfers"
  - fa: true
    icon: "fas fa-file-invoice-dollar"
    name: "IQD / USD Invoicing & Payments"
  - fa: true
    icon: "fas fa-user-check"
    name: "Role & Inspector Verification"
---

## Highlights

- **Project Title:** _{{ page.title }}_
- **Organization:** _{{ page.organization }}_
- **My Role:** _{{ page.my-role }}_
- **Tools:** _{% for item in page.technologies %}{{ item.name }}&nbsp;&middot;&nbsp;{% endfor %}_
- **Date:** _{{ page.date | date: '%B %Y' }}_

## Project Description

Small and mid-sized distribution businesses frequently outgrow basic accounting packages once they need to track stock across multiple depots, handle both print/book attributes and general merchandise, and settle invoices in more than one currency. I built this inventory and invoicing application on Laravel and Laravel Nova to handle daily warehouse and billing operations cleanly.

### Catalog Structure and Verified Transfers

Products can be organized by division, category, and brand, with optional print-specific metadata when tracking book editions alongside standard SKUs. Moving stock between a main depot and branch locations creates a tracked warehouse transfer record that requires inspector verification before quantities settle into receiving stock.

### Multi-Currency Accounts and Invoicing

On the commercial side, the system manages customer and supplier accounts, sales and purchase invoices, partial or full payment receipts, and live balances across local and foreign currencies (IQD and USD), governed by role-based back-office permissions.

![Inventory Management System interface preview](/img/business/projects/inventory-management.svg){:class="img-fluid"}

*Multi-warehouse stock balances, inspector-checked transfers, and dual-currency invoicing in Laravel Nova.*

## Technologies Used

{% for item in page.technologies %}
- {% if item.fa %}<i class="{{ item.icon }}"></i>{% endif %} {{ item.name }}
{% endfor %}
