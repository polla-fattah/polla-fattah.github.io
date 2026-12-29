---
layout: project
title: "Prisk: Gas Delivery App"
organization: "SmartGate"
description: "A mobile gas cylinder ordering and fleet dispatch platform connecting household and business customers with nearby delivery trucks."
date: 2026-09-01
background: "/img/heroes/projects/prisk-gas-delivery.svg"
category: application
my-role: "Software Development Team Manager"
technologies:
  - fa: true
    icon: "fas fa-mobile-alt"
    name: "Customer & Driver Mobile Apps"
  - fa: true
    icon: "fas fa-truck"
    name: "Zone Routing & Dispatch"
  - fa: true
    icon: "fas fa-server"
    name: "Order & Fleet Backend API"
  - fa: true
    icon: "fas fa-map-marked-alt"
    name: "Location-Based Matching"
---

## Highlights

- **Project Title:** _{{ page.title }}_
- **Organization:** _{{ page.organization }}_
- **My Role:** _{{ page.my-role }}_
- **Tools:** _{% for item in page.technologies %}{{ item.name }}&nbsp;&middot;&nbsp;{% endfor %}_
- **Date:** _{{ page.date | date: '%B %Y' }}_

## Project Description

Buying domestic cooking and heating gas cylinders in our cities traditionally meant waiting for neighborhood distribution trucks to pass by or making repeated phone calls to local depots. Prisk was built at SmartGate as a dedicated gas delivery application that lets households and small businesses order cylinders directly from their phones.

### Customer Ordering and Driver Companion Apps

Customers place an order by selecting cylinder quantity and pinning their delivery address, receiving clear pricing and an arrival estimate. On the fulfillment side, truck drivers use a companion mobile interface that groups nearby requests within their assigned city zone, tracks loaded cylinder inventory on the vehicle, and updates delivery status in real time.

### Depot Operations and Fleet Oversight

For gas suppliers and dispatch coordinators, the central management panel tracks active trucks across zones, monitors daily cylinder turnover, and reconciles completed cash or account deliveries at the end of each route.

![Prisk: Gas Delivery App interface preview](/img/business/projects/prisk-gas-delivery.svg){:class="img-fluid"}

*Customer cylinder ordering app paired with live city-zone truck dispatch.*

## Technologies Used

{% for item in page.technologies %}
- {% if item.fa %}<i class="{{ item.icon }}"></i>{% endif %} {{ item.name }}
{% endfor %}
