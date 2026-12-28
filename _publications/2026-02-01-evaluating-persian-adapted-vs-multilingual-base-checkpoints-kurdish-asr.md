---
layout: publication
title: "Evaluating Persian-Adapted vs. Multilingual Base Checkpoints for Low-Resource Kurdish Automatic Speech Recognition"
name: "evaluating-persian-adapted-multilingual-checkpoints-kurdish-asr"
authors: ["Muayad Ahmad Ramadan", "Polla Fattah"]
date: 2026-02-01
background: "/img/academy/publications/journal.jpg"
type: "Journal Article"
publisher: "Academic Journal of International University of Erbil"
page: ""
citation: "Ramadan, Muayad Ahmad, and Polla Fattah. \"Evaluating Persian-Adapted vs. Multilingual Base Checkpoints for Low-Resource Kurdish Automatic Speech Recognition.\" Academic Journal of International University of Erbil (2026). https://doi.org/10.63841/iue34507"
link: "https://doi.org/10.63841/iue34507"
pdf: "/assets/publications/ramadan-2026-kurdish-asr-checkpoints.pdf"
abstract: "Transfer learning is central to automatic speech recognition (ASR) for low-resource languages. In multistage fine-tuning, a pretrained model is first adapted to a related \"bridge\" language and then to the target language. Persian is an obvious candidate bridge for Central Kurdish (Sorani), since the two languages share a modified Arabic script and some phonology. This study tests that assumption. Instead of running the Persian adaptation stage itself, it takes publicly available Persian-adapted checkpoints released by other developers and compares them with their multilingual-base parents as starting points for Kurdish fine-tuning, with the rest of the pipeline held constant. Two architectures were used: wav2vec2 XLS-R-300M with full fine-tuning and Whisper large-v3 with QLoRA. Each was initialized in two ways (multilingual-base or Persian-adapted) and trained under two data conditions (Kurdish only, or Kurdish mixed with Persian), giving eight configurations evaluated on the Common Voice Sorani and AsoSoft test sets. The Persian-adapted checkpoints gave higher pooled Sorani WER than the multilingual-base checkpoints, by about 19 points for XLS-R and about 3 points for Whisper. The pattern was not uniform: on the small AsoSoft test set, which shares speakers and sentences with the training data, the Persian-adapted Whisper models had lower WER than their multilingual-base counterparts. Mixing a small amount of Persian data into Kurdish fine-tuning lowered pooled WER slightly in all four configurations, by 0.35 to 1.44 points. Each configuration was trained once, so these small differences are treated as inconclusive. The results show that a checkpoint described as Persian-adapted should not be assumed to be a better starting point for Sorani ASR than a general multilingual checkpoint, and that checkpoint provenance should be treated as an explicit experimental variable."
students: ["moaiad"]
research_projects: ["2023-04-01-kurdish-asr"]
---
## Abstract

{{ page.abstract }}

## Citation

{{ page.citation }}

## Extra info

- Type: {{ page.type }}
{% if page.link != "" %} - Link: [ {{ page.publisher }} ]({{page.link}}){: target="_blank" }{% endif %}
