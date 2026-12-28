---
layout: publication
title: "Multi-Factor Classification Using Deep Learning for X-Ray Image Classification"
name: "multi-factor-classification-deep-learning-xray-images"
authors: ["Alaa Adham Ibrahim", "Polla Fattah"]
date: 2025-01-20
background: "/img/academy/publications/journal.jpg"
type: "Conference Paper"
publisher: "International Conference on Engineering and Innovative Technology (SU-ICEIT)"
page: ""
citation: "Ibrahim, Alaa Adham, and Polla Fattah. \"Multi-Factor Classification Using Deep Learning for X-Ray Image Classification.\" International Conference on Engineering and Innovative Technology (SU-ICEIT), 2025. https://doi.org/10.31972/iceit2024.047"
link: "https://doi.org/10.31972/iceit2024.047"
pdf: "/assets/publications/ibrahim-2025-multi-factor-xray-classification.pdf"
students: ["alaa"]
research_projects: ["2023-10-08-general-medical"]
abstract: "Medical imaging has become one of the most critical tools in today’s diagnostic procedures, giving a detailed view of internal body structures. Skeletal radiographs (X-rays) are instrumental in assessing bone conditions and anomalies. This research employs deep learning models to predict patients’ age and gender based on skeletal radiographs, enhancing diagnostic quality and speed. A diverse set of skeletal X-ray images was collected and preprocessed by converting to grayscale, resizing, and normalizing. Pre-trained models (VGG-16, MobileNet, EfficientNetB0) were used as benchmarks, and custom-designed Convolutional Neural Networks (CNNs) optimized for skeletal radiograph analysis were developed. The custom models demonstrated superior performance, particularly the 6-block CNN model, achieving an age prediction mean absolute error (MAE) of 4.25 and a gender classification accuracy of 90%. This study underscores the importance of dataset quality and model architecture in improving predictive accuracy."
---

## Abstract

{{ page.abstract }}

## Citation

{{ page.citation }}

## Extra info

- Type: {{ page.type }}
{% if page.link != "" %} - Link: [ {{ page.publisher }} ]({{page.link}}){: target="_blank" }{% endif %}
