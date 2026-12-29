---
layout: project
title: "Examination Invigilation and Rotation System"
organization: "Ministry of Education (General Directorate of Examinations)"
description: "A containerized web system built for the General Directorate of Examinations in Erbil to assign invigilation teams and rotate hall managers without conflicts."
date: 2026-08-03
background: "/img/heroes/projects/exam-invigilation-system.svg"
category: application
my-role: "Project Lead / Principal Architect"
technologies:
  - fa: true
    icon: "fab fa-docker"
    name: "Docker Compose Stack"
  - fa: true
    icon: "fas fa-random"
    name: "Constraint Rotation Engine"
  - fa: true
    icon: "fas fa-file-excel"
    name: "Excel & CSV Roster Import"
  - fa: true
    icon: "fas fa-print"
    name: "Official Assignment Reports"
---

## Highlights

- **Project Title:** _{{ page.title }}_
- **Organization:** _{{ page.organization }}_
- **My Role:** _{{ page.my-role }}_
- **Tools:** _{% for item in page.technologies %}{{ item.name }}&nbsp;&middot;&nbsp;{% endfor %}_
- **Date:** _{{ page.date | date: '%B %Y' }}_

## Project Description

Assigning thousands of teachers and hall managers across public examination centers is a high-stakes administrative task where manual spreadsheets risk placing educators in their own schools or repeating the same pairings across rounds. I led the design and delivery of version 2.0 of this system for the Ministry of Education's General Directorate of Examinations in Erbil.

### Roster Ingestion and Fair Rotation

Directorate staff import teacher, school, and examination center rosters directly from existing Excel and CSV files. The assignment engine distributes invigilation teams across halls according to capacity requirements and rotates hall managers across geographic sectors while enforcing conflict checks so staff are not assigned to restricted or home-school centers.

### On-Premise Deployment and Handover

Because examination assignments are sensitive prior to exam day, the entire application runs locally inside the directorate as a self-contained Docker Compose stack with no external cloud dependency. The release included printable official assignment tables and a complete operational manual for examination committee staff.

![Examination Invigilation and Rotation System interface preview](/img/business/projects/exam-invigilation-system.svg){:class="img-fluid"}

*Conflict-checked hall manager rotation and invigilation team distribution matrix.*

## Technologies Used

{% for item in page.technologies %}
- {% if item.fa %}<i class="{{ item.icon }}"></i>{% endif %} {{ item.name }}
{% endfor %}
