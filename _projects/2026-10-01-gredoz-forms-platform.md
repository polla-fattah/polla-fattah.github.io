---
layout: project
title: "Forms and Submission Platform"
organization: "Gredoz"
description: "A self-hosted multilingual form builder and internal submission system built as an on-premise replacement for cloud form tools."
date: 2026-10-01
background: "/img/heroes/projects/gredoz-forms-platform.svg"
category: application
my-role: "System Architect"
technologies:
  - fa: true
    icon: "fas fa-server"
    name: "Self-Hosted Web Stack"
  - fa: true
    icon: "fas fa-shield-alt"
    name: "2FA & Access Policies"
  - fa: true
    icon: "fas fa-language"
    name: "Kurdish, Arabic & English UI"
  - fa: true
    icon: "fas fa-calendar-alt"
    name: "Gregorian & Kurdish Calendars"
---

## Highlights

- **Project Title:** _{{ page.title }}_
- **Organization:** _{{ page.organization }}_
- **My Role:** _{{ page.my-role }}_
- **Tools:** _{% for item in page.technologies %}{{ item.name }}&nbsp;&middot;&nbsp;{% endfor %}_
- **Date:** _{{ page.date | date: '%B %Y' }}_

## Project Description

Many local institutions rely on external cloud tools like Google Forms for daily internal reporting because traditional enterprise software takes too long to adapt when fields change. For organizations that need all records and attachments to stay on their own servers, I architected a self-hosted forms and structured submission platform serving around twenty-five internal sections.

### Standing Forms and Central Inbox

Administrators can define standing reporting forms or one-off questionnaires with typed text fields, multiple-choice inputs, date pickers, and local file attachments. Submissions land in a permissioned central inbox alongside internal announcements, making it straightforward for section heads to review daily operational reports in one place.

### Localization and Operational Controls

The interface supports Central Kurdish, Arabic, and English, and displays dates in both the Gregorian and Kurdish calendars. On the security side, the platform includes optional per-user two-factor authentication, role-scoped visibility per organizational unit, and a working-hours access lock that restricts routine form entry outside approved shift windows.

![Forms and Submission Platform interface preview](/img/business/projects/gredoz-forms-platform.svg){:class="img-fluid"}

*Form builder controls, access policies, and dual-calendar submission view.*

## Technologies Used

{% for item in page.technologies %}
- {% if item.fa %}<i class="{{ item.icon }}"></i>{% endif %} {{ item.name }}
{% endfor %}
