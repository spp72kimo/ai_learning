---
title: "# To override the data argument"
source: "https://docs.nvidia.com/nemo-framework/user-guide/latest/llms/mixtral.html.md"
author:
published:
created: 2026-12-14
description:
tags:
  - "clippings"
---
## Markdown Content: Mixtral[#](https://docs.nvidia.com/nemo-framework/user-guide/latest/llms/mixtral.html.md#mixtral "Link to this heading")

Released in December 2023, Mistral AI’s second marquee model, Mixtral-8x7B, is one of the first performant and open-source (Apache 2.0) Sparse Mixture of Experts Model (SMoE). The key distinguishing feature of Mixtral’s SMoE implementation, compared to Mistral 7B, is the inclusion of a router network that guides tokens through a set of two groups of parameters (experts) of a possible eight. This allows the model to perform better and be significantly larger without a corresponding significant increase in cost and latency. More specific details are available in the companion paper “[Mixtral of Experts](https://arxiv.org/abs/2401.04088)”.

Released in April 2024, Mistral AI’s second SMoE model, Mixtral-8x22B sets a new standard for performance and efficiency within the AI community. It is a sparse Mixture-of-Experts (SMoE) model that uses only 39B active parameters out of 141B, offering unparalleled cost efficiency for its size “[announcement page](https://mistral.ai/news/mixtral-8x22b/)”.

In the following documentation pages we use the terms “mixtral” and “mixtral\_8x22b” to refer to the Mixtral-8x7B and Mixtral-8x22B models, respectively.

We provide recipes for pretraining and finetuning Mixtral models for two sizes: 8x7B, and 8x22B. The recipes use NeMo 2.0 and [NeMo-Run](https://github.com/NVIDIA/NeMo-Run). These recipes configure a `run.Partial` for one of the [nemo.collections.llm](https://docs.nvidia.com/nemo-framework/user-guide/nemo-2.0/index.html) api functions introduced in NeMo 2.0. The recipes are hosted in [mixtral\_8x7b](https://github.com/NVIDIA/NeMo/blob/main/nemo/collections/llm/recipes/mixtral_8x7b.py#L80) and [mixtral\_8x22b](https://github.com/NVIDIA/NeMo/blob/main/nemo/collections/llm/recipes/mixtral_8x22b.py#L78) files.