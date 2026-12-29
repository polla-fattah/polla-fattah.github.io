---
layout: project
title: "KRG Portal (gov.krd): Handover and Improvement Advisory"
organization: "Kurdistan Regional Government (Consultancy)"
description: "Independent technical consultancy reviewing handover readiness, citizen usability, security governance, and institutional identity alignment for gov.krd."
date: 2021-01-14
background: "/img/heroes/projects/gov-krd-handover-consultancy.svg"
category: consultancy
my-role: "Technical Handover Consultant"
technologies:
  - fa: true
    icon: "fas fa-clipboard-check"
    name: "Handover Readiness Audit"
  - fa: true
    icon: "fas fa-universal-access"
    name: "Citizen HCI & Navigation Review"
  - fa: true
    icon: "fas fa-database"
    name: "Security & DB Governance"
  - fa: true
    icon: "fas fa-landmark"
    name: "KRG Identity v3 Alignment"
---

## Highlights

- **Project Title:** _{{ page.title }}_
- **Organization:** _{{ page.organization }}_
- **My Role:** _{{ page.my-role }}_
- **Tools:** _{% for item in page.technologies %}{{ item.name }}&nbsp;&middot;&nbsp;{% endfor %}_
- **Date:** _{{ page.date | date: '%B %Y' }}_

## Project Description

When a flagship government web portal transitions between development teams and internal public-sector custodians, undocumented workflows or unclear administrative boundaries can quickly put daily publishing and security at risk. On this engagement, I served strictly as an independent technical consultant advising on the handover readiness and future improvement roadmap of the official Kurdistan Regional Government portal (`gov.krd`), rather than as the portal's original builder.

### Technical Handover and Operational Audit

My review examined whether internal teams had everything required to operate and evolve the portal safely after handover. The assessment covered editorial publishing workflows, database administration and backup continuity, access-control boundaries, and analytics/decision-support readiness for tracking public service usage.

### Citizen Navigation and Institutional Standards

Alongside backend governance, I evaluated human-computer interaction (HCI) and multilingual service discovery across Kurdish, Arabic, and English views, aligning improvement recommendations with the KRG Identity Guideline (v3) and official public-communication and social-media governance playbooks.

![KRG Portal (gov.krd): Handover and Improvement Advisory interface preview](/img/business/projects/gov-krd-handover-consultancy.svg){:class="img-fluid"}

*Handover readiness assessment domains and KRG institutional identity v3 alignment review.*

## Technologies Used

{% for item in page.technologies %}
- {% if item.fa %}<i class="{{ item.icon }}"></i>{% endif %} {{ item.name }}
{% endfor %}
