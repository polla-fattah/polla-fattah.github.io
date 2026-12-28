---
layout: publication
title: "Advancing Offline Handwritten Text Recognition: A Systematic Review of Data Augmentation and Generation Techniques"
name: "advancing-offline-handwritten-text-recognition-data-augmentation-generation-techniques"
authors: ["Yassin Hussein Rassul", "Aram M Ahmed", "Polla Fattah", "Bryar A Hassan", "arwa", "Tarik A Rashid", "Joan Lu"]
date: 2025-07-01
background: "/img/academy/publications/journal.jpg"
type: "Preprint"
publisher: "arXiv"
page: ""
citation: "Rassul, Yassin Hussein, Aram M. Ahmed, Polla Fattah, Bryar A. Hassan, Arwaa W. Abdulkareem, Tarik A. Rashid, and Joan Lu. \"Advancing Offline Handwritten Text Recognition: A Systematic Review of Data Augmentation and Generation Techniques.\" arXiv preprint arXiv:2507.06275 (2025)."
link: "https://arxiv.org/abs/2507.06275"
pdf: "/assets/publications/rassul-2025-offline-htr-augmentation-review.pdf"

# CROSS-REFERENCES - REMEMBER TO UPDATE THESE WHEN CHANGES OCCUR:
# 1. When adding a student author, add their student ID here
# 2. When this publication comes from a research project, add the project ID here
# 3. Update the corresponding student/research files with this publication ID
students: ["arwa"]  # Student IDs (lowercase, no spaces)
research_projects: ["2023-01-15-kurdish-ocr"]  # Research project IDs
abstract: "Offline Handwritten Text Recognition (HTR) systems play a crucial role in applications such as historical document digitization, automatic form processing, and biometric authentication. However, their performance is often hindered by the limited availability of annotated training data, particularly for low-resource languages and complex scripts. This paper presents a comprehensive survey of offline handwritten data augmentation and generation techniques designed to improve the accuracy and robustness of HTR systems. We systematically examine traditional augmentation methods alongside recent advances in deep learning, including Generative Adversarial Networks (GANs), diffusion models, and transformer-based approaches. Furthermore, we explore the challenges associated with generating diverse and realistic handwriting samples, particularly in preserving script authenticity and addressing data scarcity. This survey follows the PRISMA methodology, ensuring a structured and rigorous selection process. Our analysis began with 1,302 primary studies, which were filtered down to 848 after removing duplicates, drawing from key academic sources such as IEEE Digital Library, Springer Link, Science Direct, and ACM Digital Library. By evaluating existing datasets, assessment metrics, and state-of-the-art methodologies, this survey identifies key research gaps and proposes future directions to advance the field of handwritten text generation across diverse linguistic and stylistic landscapes."
---

## Abstract

{{ page.abstract }}

## Citation

{{ page.citation }}

## Extra info

- Type: {{ page.type }}
{% if page.link != "" %} - Link: [ {{ page.publisher }} ]({{page.link}}){: target="_blank" }{% endif %}

