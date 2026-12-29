---
layout: project
title: "Azadi Hospital Patient Care Management System"
organization: "SmartGate"
description: "A 16-document clinical software architecture, UI wireframe package, and five-phase engineering specification prepared for Azadi Hospital."
date: 2026-09-14
background: "/img/heroes/projects/azadi-hospital-system.svg"
category: consultancy
my-role: "Principal Software Architect"
technologies:
  - fa: true
    icon: "fas fa-hospital"
    name: "Clinical Information Architecture"
  - fa: true
    icon: "fas fa-sitemap"
    name: "SAD, SRS & API Contracts"
  - fa: true
    icon: "fas fa-desktop"
    name: "Interactive HTML Wireframes"
  - fa: true
    icon: "fas fa-tasks"
    name: "5-Phase WBS & Traceability"
---

## Highlights

- **Project Title:** _{{ page.title }}_
- **Organization:** _{{ page.organization }}_
- **My Role:** _{{ page.my-role }}_
- **Tools:** _{% for item in page.technologies %}{{ item.name }}&nbsp;&middot;&nbsp;{% endfor %}_
- **Date:** _{{ page.date | date: '%B %Y' }}_

## Project Description

Hospital software projects often stall when development begins before clinical departments agree on patient identifiers, order handoffs, and ward boundaries. At SmartGate, I led the technical architecture and specification package for the Azadi Hospital Patient Care Management System (AZH-PCMS), turning clinical and administrative requirements into an actionable blueprint before implementation.

### Sixteen-Document Engineering Package

Rather than delivering a single high-level summary, we produced sixteen linked engineering documents covering business and product requirements (BRD and PRD), formal software requirements (SRS and non-functional targets), clinical use cases, a complete data dictionary, software architecture decisions (SAD/ADD), and interface control documents defining internal API contracts.

### Clinical Wireframes and Phased Rollout

To validate daily workflows with medical and administrative staff early, the package included interactive HTML screen wireframes for patient registration, outpatient triage, inpatient wards, laboratory and radiology orders, pharmacy checks, and discharge billing. All requirements were mapped through a bidirectional traceability matrix, patient load estimates, a work breakdown structure, and a five-phase delivery schedule.

![Azadi Hospital Patient Care Management System interface preview](/img/business/projects/azadi-hospital-system.svg){:class="img-fluid"}

*Clinical workstation wireframe and five-phase implementation roadmap for Azadi Hospital.*

## Technologies Used

{% for item in page.technologies %}
- {% if item.fa %}<i class="{{ item.icon }}"></i>{% endif %} {{ item.name }}
{% endfor %}
