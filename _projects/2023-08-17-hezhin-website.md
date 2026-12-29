---
layout: project
title: "Hezhin Website"
organization: "Gredoz"
description: "A lightweight static corporate website for Hezhin IT services featuring responsive branding and structured service and team collections."
date: 2023-08-17
background: "/img/heroes/projects/hezhin-website.svg"
category: website
my-role: "Web Architect / Developer"
technologies:
  - fa: true
    icon: "fas fa-globe"
    name: "Jekyll Static Site"
  - fa: true
    icon: "fab fa-sass"
    name: "Responsive Sass Styling"
  - fa: true
    icon: "fas fa-layer-group"
    name: "Service & Team Collections"
  - fa: true
    icon: "fas fa-tachometer-alt"
    name: "Zero-Database Hosting"
---

## Highlights

- **Project Title:** _{{ page.title }}_
- **Organization:** _{{ page.organization }}_
- **My Role:** _{{ page.my-role }}_
- **Tools:** _{% for item in page.technologies %}{{ item.name }}&nbsp;&middot;&nbsp;{% endfor %}_
- **Date:** _{{ page.date | date: '%B %Y' }}_

## Project Description

Hezhin needed a straightforward corporate website to present its IT solutions, network infrastructure offerings, and technical support services cleanly on both mobile phones and desktop screens.

### Lightweight Build and Easy Content Updates

Using a static Jekyll setup with dedicated `services` and `team` collections, compressed Sass stylesheets, and separate desktop and mobile brand assets, we delivered a site that loads almost instantaneously on mobile connections and costs virtually nothing to host or maintain over years of operation.

![Hezhin Website interface preview](/img/business/projects/hezhin-website.svg){:class="img-fluid"}

*Static service catalog and build profile for the Hezhin IT website.*

## Technologies Used

{% for item in page.technologies %}
- {% if item.fa %}<i class="{{ item.icon }}"></i>{% endif %} {{ item.name }}
{% endfor %}
