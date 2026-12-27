---
layout: publication
title: "Measuring Player's Behaviour Change over Time in Public Goods Game"
name: "measuring-players-behaviour-change-over-time-public-goods-game-sai-2016"
authors: ["Polla Fattah", "Uwe Aickelin", "Christian Wagner"]
date: 2016-09-20
background: "/img/academy/publications/conference.jpg"
type: "Conference Paper"
publisher: "SAI Intelligent Systems Conference (IntelliSys 2016), IEEE"
page: ""
citation: "Fattah, Polla, Uwe Aickelin, and Christian Wagner. \"Measuring Player's Behaviour Change over Time in Public Goods Game.\" In Proceedings of the SAI Intelligent Systems Conference (IntelliSys), London, UK, September 20-22, 2016."
link: ""
pdf: "/assets/publications/fattah-2016-measuring-behaviour-change-pgg-sai.pdf"
students: []
research_projects: ["2022-11-15-time-series"]
abstract: |
  An important issue in public goods game is whether player's behaviour changes over time, and if so, how significant it is. In this game players can be classified into different groups according to the level of their participation in the public good. This problem can be considered as a concept drift problem by asking the amount of change that happens to the clusters of players over a sequence of game rounds. In this study we present a method for measuring changes in clusters with the same items over discrete time points using external clustering validation indices and area under the curve. External clustering indices were originally used to measure the difference between suggested clusters in terms of clustering algorithms and ground truth labels for items provided by experts. Instead of different cluster label comparison, we use these indices to compare between clusters of any two consecutive time points or between the first time point and the remaining time points to measure the difference between clusters through time points. In theory, any external clustering indices can be used to measure changes for any traditional (non-temporal) clustering algorithm, due to the fact that any time point alone is not carrying any temporal information. For the public goods game, our results indicate that the players are changing over time but the change is smooth and relatively constant between any two time points.
---

## Abstract

{{ page.abstract }}

## Citation

{{ page.citation }}

## Extra info

- Type: {{ page.type }}
{% if page.link != "" %} - Link: [ {{ page.publisher }} ]({{page.link}}){: target="_blank" }{% endif %}
