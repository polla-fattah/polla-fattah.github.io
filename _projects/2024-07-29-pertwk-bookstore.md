---
layout: project
title: "Pertwk Online Bookstore"
organization: "Pertwk"
description: "An online print bookstore built on Laravel 10, Filament 3, and Livewire 3 with rich literary catalog metadata and EaglePost courier integration."
date: 2024-07-29
background: "/img/heroes/projects/pertwk-bookstore.svg"
category: application
my-role: "Founder / Lead Developer"
technologies:
  - fa: true
    icon: "fab fa-laravel"
    name: "Laravel 10 & Livewire 3"
  - fa: true
    icon: "fas fa-columns"
    name: "Filament 3 Admin"
  - fa: true
    icon: "fas fa-shipping-fast"
    name: "EaglePost API & Webhooks"
  - fa: true
    icon: "fas fa-cloud"
    name: "S3 Media & Automated Backups"
---

## Highlights

- **Project Title:** _{{ page.title }}_
- **Organization:** _{{ page.organization }}_
- **My Role:** _{{ page.my-role }}_
- **Tools:** _{% for item in page.technologies %}{{ item.name }}&nbsp;&middot;&nbsp;{% endfor %}_
- **Date:** _{{ page.date | date: '%B %Y' }}_

## Project Description

Pertwk is an online bookstore created to make discovering and ordering print books across Kurdistan and Iraq reliable for everyday readers. Generic e-commerce templates treat books like t-shirts, ignoring the literary metadata that readers actually browse by.

### Literary Catalog and Reader Engagement

Built with Laravel 10, Livewire 3, and a Filament 3 administration back-office, the store models books alongside author biographies, literary awards, notable book quotes, curated reading collections, promotional coupons, and reader achievement levels. Stock movements are recorded in dedicated inventory logs, with book covers and media stored on S3-compatible object storage and protected by automated Spatie backups.

### Direct Courier Dispatch with EaglePost

To eliminate manual copying of shipping addresses between the store and delivery couriers, I integrated the EaglePost pickup and delivery API directly into order fulfillment. Confirming an order schedules courier pickup automatically, while incoming EaglePost webhooks keep shipment status updated from dispatch through final cash settlement.

![Pertwk Online Bookstore interface preview](/img/business/projects/pertwk-bookstore.svg){:class="img-fluid"}

*Print bookstore catalog, Filament v3 operations, and live EaglePost shipment webhook tracking.*

## Technologies Used

{% for item in page.technologies %}
- {% if item.fa %}<i class="{{ item.icon }}"></i>{% endif %} {{ item.name }}
{% endfor %}
