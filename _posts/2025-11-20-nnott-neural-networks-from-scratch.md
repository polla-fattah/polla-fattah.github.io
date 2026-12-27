---
layout: post
title: "NNOTT: Learning Neural Networks from Scratch — From Python Loops to Modern CNNs"
subtitle: "A three-tier hands-on tutorial portal for students who want to understand what happens beneath PyTorch and TensorFlow"
excerpt: "Why calling model.fit() too early hides how neural networks actually learn, and how NNOTT walks students step by step from explicit scalar Python loops to vectorized NumPy/CuPy and full convolutional architectures."
date: 2025-11-20 10:00:00 +0300
background: '/img/posts/2025-11-20-nnott-neural-networks-from-scratch/banner.webp'
categories: ["Teaching", "Deep Learning", "Python", "Open Source"]
author: "Polla Fattah"
usemathjax: false
project_url: "https://polla.dev/nnott/"
---

When students begin studying deep learning or computer vision, most tutorials hand them a high-level framework on day one. Within ten lines of PyTorch or Keras, a model is training on MNIST and printing 98% accuracy. The problem shows up a few weeks later: when a loss explodes, gradients vanish, or validation accuracy stalls on a real dataset, students have no mental model of what is happening inside the black box.

I built **NNOTT — Neural Networks Optimization and Training Tutorial** ([polla.dev/nnott](https://polla.dev/nnott/)) for students who want to start from scratch and actually *see* how neural networks compute, differentiate, optimize, and scale.

## Why three implementation tiers?

Most "from scratch" tutorials stop at a two-layer toy MLP on XOR. Real-world courses then jump straight to pre-built ResNets in a framework, leaving a wide conceptual gap between manual derivatives and modern convolutional architectures.

NNOTT bridges that gap by building the **same core ideas three times**, increasing abstraction only after the underlying mechanics are clear:

1. **Tier 1 — Scalar Python Loops (`scalar/`):**
   Every neuron, activation, and layer is written with explicit Python loops. Students can trace intermediate values and gradients line by line, verifying hand-derived backpropagation directly against running code.
2. **Tier 2 — Vectorized NumPy & CuPy (`vectorized/`):**
   The exact same networks are rewritten using matrix operations—running on CPU via NumPy or seamlessly switching to GPU via CuPy (`--gpu`) through a shared backend proxy (`common/backend.py`). This tier introduces the real-world training machinery that makes deep networks work: Batch Normalization, Dropout, learning-rate schedules (multistep, cosine, ReduceLROnPlateau), Lookahead, gradient clipping, and data augmentation.
3. **Tier 3 — Full Convolutional Architectures (`convolutional/`):**
   Instead of treating CNNs as opaque library calls, NNOTT implements custom `Conv2D`, `DepthwiseConv2D`, pooling, Squeeze-and-Excitation (SE) blocks, `LayerNorm2D`, and Residual/MBConv/ConvNeXt blocks—allowing students to run and compare **seven landmark architectures** inside one unified trainer:
   - **BaselineCNN** & **LeNet-5** — compact baselines for first experiments and early CNN intuition
   - **AlexNet** & **VGG16** — depth, ReLU, dropout, augmentation, and memory profiling
   - **ResNet18** — skip connections and gradient flow in deep networks
   - **EfficientNet-Lite0** — MBConv + SE attention and mobile-friendly scaling
   - **ConvNeXt-Tiny** — modern post-ViT convolutional design (depthwise convolutions, `LayerNorm2D`, GELU)

## Code paired with an interactive curriculum

Alongside the Python modules (`scalar/`, `vectorized/`, `convolutional/`, `common/`, and `scripts/`), NNOTT includes a complete **MkDocs tutorial portal (`tutorial/`)** covering:

- Concept primers on activations, loss functions, optimizers, and normalization
- Step-by-step experiment playbooks and augmentation labs
- Architecture deep dives and misclassification / debugging guides
- Single-command quickstart launchers (`quickstart_scalar`, `quickstart_vectorized`, `quickstart_convolutional`) so students spend their time experimenting rather than fighting boilerplate

## Who should use it

If you are an undergraduate or MSc student in Computer Vision, Machine Learning, or Data Science—especially before diving into research codebases—start at **Tier 1**, trace one backward pass by hand, move to **Tier 2** to feel the speed and stability of vectorized matrix operations, and then explore **Tier 3** to see how LeNet evolves all the way to ConvNeXt.

Explore the full portal and source code at **[polla.dev/nnott](https://polla.dev/nnott/)**.
