---
layout: project
title: "Gredoz Official Website"
organization: "Gredoz"
description: "A fast, zero-database corporate website for Gredoz built with Jekyll, compressed Sass, and structured Markdown service collections."
date: 2023-08-17
background: "/img/heroes/projects/gredoz-website.svg"
category: website
my-role: "Co-Founder / Developer"
technologies:
  - fa: true
    icon: "fas fa-code"
    name: "Jekyll Static Architecture"
  - fa: true
    icon: "fab fa-sass"
    name: "Modular Compressed Sass"
  - fa: true
    icon: "fab fa-markdown"
    name: "Weight-Sorted Collections"
  - fa: true
    icon: "fab fa-git-alt"
    name: "Git-Based Publishing"
---

## Highlights

- **Project Title:** _{{ page.title }}_
- **Organization:** _{{ page.organization }}_
- **My Role:** _{{ page.my-role }}_
- **Tools:** _{% for item in page.technologies %}{{ item.name }}&nbsp;&middot;&nbsp;{% endfor %}_
- **Date:** _{{ page.date | date: '%B %Y' }}_

## Project Description

For Gredoz's own company website, we wanted a fast, low-maintenance web presence that communicates our engineering services and team background clearly without running a heavyweight CMS or database server that needs constant security patching.

### Collection-Driven Static Architecture

I built the site on Jekyll using weight-sorted Markdown collections for `services` and `team` profiles alongside a compressed Sass stylesheet pipeline. Adding a new service line or updating team biographies is a simple Git commit that compiles into static HTML and CSS, giving sub-second page loads and zero server-side attack surface.

![Gredoz Official Website interface preview](/img/business/projects/gredoz-website.svg){:class="img-fluid"}

*Corporate landing page and weight-sorted engineering service cards for Gredoz.*

## Technologies Used

{% for item in page.technologies %}
- {% if item.fa %}<i class="{{ item.icon }}"></i>{% endif %} {{ item.name }}
{% endfor %}
