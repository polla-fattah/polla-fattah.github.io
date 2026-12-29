---
layout: project
title: "Glaban Corporate Website"
organization: "Gredoz"
description: "A multi-sector corporate web platform built in Next.js from a formal SRS, covering energy, enterprise ERP, cybersecurity, and physical security divisions."
date: 2026-07-07
background: "/img/heroes/projects/glaban-website.svg"
category: website
my-role: "Lead Architect / Developer"
technologies:
  - fa: true
    icon: "fab fa-react"
    name: "Next.js & React"
  - fa: true
    icon: "fas fa-file-signature"
    name: "Formal SRS Architecture"
  - fa: true
    icon: "fas fa-paperclip"
    name: "Attachment Support Workflows"
  - fa: true
    icon: "fab fa-github"
    name: "GitHub Actions CI/CD"
---

## Highlights

- **Project Title:** _{{ page.title }}_
- **Organization:** _{{ page.organization }}_
- **My Role:** _{{ page.my-role }}_
- **Tools:** _{% for item in page.technologies %}{{ item.name }}&nbsp;&middot;&nbsp;{% endfor %}_
- **Date:** _{{ page.date | date: '%B %Y' }}_

## Project Description

Glaban operates across four distinct technical and industrial sectors: fuel, oil, and gas logistics; enterprise ERP software; cybersecurity services; and physical facility security. Before writing code, I prepared a formal Software Requirements Specification (SRS) to align navigation, inquiry routing, and future expansion needs across all four divisions.

### Why Next.js Over a Pure Static Site

Although a simple static brochure site was initially considered, the specification showed clear requirements for server-validated support forms with document attachments, division-specific lead routing, and planned second-phase modules including a client portal and CMS/CRM integration. Choosing Next.js with React gave us fast pre-rendered public pages today without requiring a rewrite when authenticated portal routes come online.

### Automated Build and Delivery

Each business division has structured service pages tailored to procurement and technical buyers, and deployments are automated through GitHub Actions pipelines.

![Glaban Corporate Website interface preview](/img/business/projects/glaban-website.svg){:class="img-fluid"}

*Multi-division Next.js corporate portal structure for Glaban Group.*

## Technologies Used

{% for item in page.technologies %}
- {% if item.fa %}<i class="{{ item.icon }}"></i>{% endif %} {{ item.name }}
{% endfor %}
