---
layout: project
title: "License Plate Recognition (LPR)"
organization: "SmartGate"
description: "A real-time vehicle and license plate recognition engine combining C++ TensorRT YOLOv8 inference with multi-frame tracking and OCR fusion."
date: 2022-01-01
background: "/img/heroes/projects/lpr-securecity.svg"
category: ai
my-role: "AI Lead / Principal Developer"
technologies:
  - fa: true
    icon: "fas fa-microchip"
    name: "C++ & CMake Engine"
  - fa: true
    icon: "fas fa-bolt"
    name: "YOLOv8, ONNX & TensorRT"
  - fa: true
    icon: "fab fa-python"
    name: "Python, PyTorch & Streamlit"
  - fa: true
    icon: "fas fa-video"
    name: "Multi-Frame Tracking & OCR"
---

## Highlights

- **Project Title:** _{{ page.title }}_
- **Organization:** _{{ page.organization }}_
- **My Role:** _{{ page.my-role }}_
- **Tools:** _{% for item in page.technologies %}{{ item.name }}&nbsp;&middot;&nbsp;{% endfor %}_
- **Date:** _{{ page.date | date: '%B %Y' }}_

## Project Description

Reading regional vehicle license plates from live roadside or gate cameras is challenging because plates vary in layout, font spacing, dust coverage, and motion blur across frames. At SmartGate, I led the engineering of a two-part License Plate Recognition (LPR) pipeline built for real-time video streams.

### C++ and TensorRT Inference Core

For production camera streams where frame latency matters, the core runtime is written in modular C++ built with CMake. Video frames pass through YOLOv8 detection models exported via ONNX and accelerated with NVIDIA TensorRT to localize vehicles and plate regions at high frame rates.

### Multi-Frame Tracking, OCR Tuning, and Record Fusion

Single-frame OCR frequently misreads one character when a vehicle is far away or partially shadowed. To make readings reliable, the pipeline tracks each vehicle across consecutive frames, runs tuned OCR (`tesserocr` and custom PyTorch models), and fuses character predictions across the track before emitting a final plate record. A companion Python and Streamlit workbench supported dataset inspection, ONNX export, and live threshold tuning.

![License Plate Recognition (LPR) interface preview](/img/business/projects/lpr-securecity.svg){:class="img-fluid"}

*Live gate camera detection stream showing YOLOv8-TensorRT bounding boxes and multi-frame fused OCR logs.*

## Technologies Used

{% for item in page.technologies %}
- {% if item.fa %}<i class="{{ item.icon }}"></i>{% endif %} {{ item.name }}
{% endfor %}
