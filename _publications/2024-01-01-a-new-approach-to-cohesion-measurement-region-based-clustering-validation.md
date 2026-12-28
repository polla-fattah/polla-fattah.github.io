---
layout: publication
title: "A New Approach to Cohesion Measurement: Region-Based Clustering Validation"
name: "new-approach-cohesion-measurement-region-based-clustering-validation"
authors: ["sakar", "Polla Fattah"]
date: 2024-01-01
background: "/img/academy/publications/journal.jpg"
type: "Journal Article"
publisher: "ZANCO Journal of Pure and Applied Sciences"
page: "49-62"
citation: "Salih, Sakar Salar, and Polla Fattah. \"A New Approach to Cohesion Measurement: Region-Based Clustering Validation.\" ZANCO Journal of Pure and Applied Sciences 36, no. 1 (2024): 49–62. doi:10.21271/zjpas.36.1.5."
link: ""
pdf: "/assets/publications/salih-2024-region-based-clustering-validation.pdf"

# CROSS-REFERENCES - REMEMBER TO UPDATE THESE WHEN CHANGES OCCUR:
# 1. When adding a student author, add their student ID here
# 2. When this publication comes from a research project, add the project ID here
# 3. Update the corresponding student/research files with this publication ID
students: []  # Student IDs (lowercase, no spaces)
research_projects: ["2022-11-15-time-series"]  # Research project IDs
abstract: "Clustering assigns objects to clusters based on similarity, aiming to ensure that objects within the same cluster are similar and those in different clusters are dissimilar. Evaluating clustering quality is crucial and challenging. Thus, researchers have proposed clustering validation indices namely internal and external validation indices. Internal indices assess clustering quality using intrinsic information within a dataset. We focus on internal validation indices for their real-world applicability. In this paper, we have proposed a novel region-based internal validation (RCV) index. Our index incorporates the division of each cluster into three distinct regions which are the inner, middle, and outer regions. According to the clusters' center and their corresponding radius, we split each cluster into the aforementioned regions. The average distance is then computed for each region, and a penalty factor is applied to these average distances. By summing up the three penalized average distances, a Region Cluster Validation (RCV) score is obtained for each cluster. The RCV scores for all clusters are then summed together to yield an overall measure of cluster validity. A lower index value indicates better clustering quality. Experiment results on the synthetic and real-world datasets exhibit the usability and effectiveness of the RCV index."
---

## Abstract

{{ page.abstract }}

## Citation

{{ page.citation }}

## Extra info

- Type: {{ page.type }}
{% if page.link != "" %} - Link: [ {{ page.publisher }} ]({{page.link}}){: target="_blank" }{% endif %}

