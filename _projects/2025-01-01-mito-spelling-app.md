---
layout: project
title: "Trilingual Spelling and Vocabulary App"
organization: "Personal"
description: "An offline Flutter app and Python vocabulary pipeline built for my son to practice Grade 1 to 6 English spelling alongside Kurdish and Arabic meanings."
date: 2025-01-01
background: "/img/heroes/projects/mito-spelling-app.svg"
category: application
my-role: "Creator / Developer"
technologies:
  - fa: true
    icon: "fas fa-mobile-alt"
    name: "Flutter (Android & iOS)"
  - fa: true
    icon: "fab fa-python"
    name: "Python Data Cleaning Pipeline"
  - fa: true
    icon: "fas fa-database"
    name: "Offline SQLite Word Bank"
  - fa: true
    icon: "fas fa-language"
    name: "English, Kurdish & Arabic"
---

## Highlights

- **Project Title:** _{{ page.title }}_
- **Organization:** _{{ page.organization }}_
- **My Role:** _{{ page.my-role }}_
- **Tools:** _{% for item in page.technologies %}{{ item.name }}&nbsp;&middot;&nbsp;{% endfor %}_
- **Date:** _{{ page.date | date: '%B %Y' }}_

## Project Description

I built this app for my son to help him practice school English spelling and vocabulary from Grade 1 through Grade 6 in a calm, distraction-free environment without ads or internet dependency. Generic spelling apps rarely connect English school words to both Central Kurdish and Arabic meanings in the way children in our schools actually learn them.

### Python Curriculum Cleaning Pipeline

School word lists originally existed as inconsistent Excel sheets across grade levels. I wrote a Python pipeline to clean spelling variants, normalize Kurdish and Arabic script entries, attach age-appropriate context hints, and compile everything into a single lightweight SQLite database bundled directly inside the mobile app.

### Offline Flutter Practice Experience

The mobile application is built in Flutter for Android and iOS and runs completely offline. Children see the Kurdish and Arabic equivalents alongside a short hint, assemble the English spelling interactively, get immediate letter-by-letter feedback, and track mastery set by set across grades.

![Trilingual Spelling and Vocabulary App interface preview](/img/business/projects/mito-spelling-app.svg){:class="img-fluid"}

*Interactive letter-tile spelling prompt showing Kurdish and Arabic equivalents with Grade 1 to 6 progress.*

## Technologies Used

{% for item in page.technologies %}
- {% if item.fa %}<i class="{{ item.icon }}"></i>{% endif %} {{ item.name }}
{% endfor %}
