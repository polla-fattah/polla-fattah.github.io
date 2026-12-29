---
layout: project
title: "Multi-Tenant Retail Platform"
organization: "Gredoz"
description: "A multi-tenant commerce and point-of-sale platform combining a Laravel core, merchant web back-office, offline-capable POS register, and customer and driver apps."
date: 2026-06-26
background: "/img/heroes/projects/multi-tenant-retail-shop.svg"
category: application
my-role: "Chief Architect"
technologies:
  - fa: true
    icon: "fab fa-laravel"
    name: "Laravel Multi-Tenant Core"
  - fa: true
    icon: "fab fa-js"
    name: "TypeScript & Vite Back-Office"
  - fa: true
    icon: "fas fa-cash-register"
    name: "Offline-Capable POS App"
  - fa: true
    icon: "fas fa-mobile-alt"
    name: "Shop, Marketplace & Driver Apps"
---

## Highlights

- **Project Title:** _{{ page.title }}_
- **Organization:** _{{ page.organization }}_
- **My Role:** _{{ page.my-role }}_
- **Tools:** _{% for item in page.technologies %}{{ item.name }}&nbsp;&middot;&nbsp;{% endfor %}_
- **Date:** _{{ page.date | date: '%B %Y' }}_

## Project Description

Retailers running both physical checkout counters and online delivery often suffer from split inventory or fragile cloud POS setups that freeze whenever internet connectivity drops. At Gredoz, I architected this multi-tenant retail platform to support physical store operations and online commerce on one shared data model without letting public traffic interfere with in-store sales.

### Dual-Gateway Traffic Isolation

A central architectural decision was splitting the platform across two logical application gateways backed by the Laravel core. Merchant operations, including the TypeScript/Vite back-office and in-store point-of-sale terminals, communicate through an isolated merchant gateway, while public browsing and promotional traffic from the customer marketplace app hit a separate public gateway. Traffic spikes on the consumer storefront never slow down checkout lanes.

### Four Purpose-Built Mobile Surfaces

Rather than bloating one mobile app with every role, the client layer is divided into four focused applications: an offline-capable `register` POS app with hardware-independent receipt printing, a `shop` manager app for stock and pricing adjustments, a `marketplace` app for customers, and a `driver` app for local order fulfillment.

![Multi-Tenant Retail Platform interface preview](/img/business/projects/multi-tenant-retail-shop.svg){:class="img-fluid"}

*Offline-capable POS register terminal alongside the dual-gateway mobile application suite.*

## Technologies Used

{% for item in page.technologies %}
- {% if item.fa %}<i class="{{ item.icon }}"></i>{% endif %} {{ item.name }}
{% endfor %}
