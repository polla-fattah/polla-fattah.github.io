---
layout: project
title: "Dengy Pertwk: Kurdish Audiobook Platform"
organization: "Pertwk"
description: "A Kurdish audiobook platform with a Flutter mobile player, web catalog, Laravel admin studio, and automated channel ingestion scripts."
date: 2026-10-26
background: "/img/heroes/projects/dengy-pertwk-audiobook.svg"
category: application
my-role: "Founder / Lead Architect"
technologies:
  - fa: true
    icon: "fas fa-mobile-alt"
    name: "Flutter / Dart"
  - fa: true
    icon: "fab fa-laravel"
    name: "Laravel Backend & Admin"
  - fa: true
    icon: "fab fa-python"
    name: "Python Audio Pipeline"
  - fa: true
    icon: "fas fa-headphones"
    name: "Audio Streaming & Sync"
---

## Highlights

- **Project Title:** _{{ page.title }}_
- **Organization:** _{{ page.organization }}_
- **My Role:** _{{ page.my-role }}_
- **Tools:** _{% for item in page.technologies %}{{ item.name }}&nbsp;&middot;&nbsp;{% endfor %}_
- **Date:** _{{ page.date | date: '%B %Y' }}_

## Project Description

Dengy Pertwk is a platform I started and built to make Kurdish audiobooks easy to organize, publish, and listen to on mobile phones. Most recorded Kurdish books previously circulated as loose voice files across social channels without clean chapter structure, proper cover art, or reliable playback bookmarking.

### Mobile Player and Public Catalog

The listener app is written in Flutter and handles chapter queues, variable playback speed, background audio controls, and local progress tracking so listeners can pick up where they left off. Alongside the mobile player, a public web catalog indexes available titles, narrators, durations, and companion PDF editions.

### Studio Admin and Channel Ingestion

Behind the player, a Laravel backend and admin studio manage book metadata, authors, chapter ordering, and cover verification. Because a large backlog of existing recordings lived in public YouTube and Telegram channels, I also wrote Python ingestion utilities that group loose audio tracks into books using cover-image boundaries, match companion PDFs, and flag missing titles for manual editorial review before publication.

![Dengy Pertwk: Kurdish Audiobook Platform interface preview](/img/business/projects/dengy-pertwk-audiobook.svg){:class="img-fluid"}

*Admin chapter queue and mobile player layout for Dengy Pertwk.*

## Technologies Used

{% for item in page.technologies %}
- {% if item.fa %}<i class="{{ item.icon }}"></i>{% endif %} {{ item.name }}
{% endfor %}
