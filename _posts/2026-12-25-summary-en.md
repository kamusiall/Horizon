---
layout: default
title: "Horizon Summary: 2026-12-25 (EN)"
date: 2026-12-25
lang: en
---

> From 35 items, 5 important content pieces were selected

---

1. [Strands harness-cli v0.7.2 Adds Agent and MCP Controls.](#item-1) ⭐️ 7.0/10
2. [Neutrino-2 Compresses a 26B Reasoning Model to 4.8 GB](#item-2) ⭐️ 7.0/10
3. [Codex reportedly refuses to compose original music.](#item-3) ⭐️ 7.0/10
4. [An Essay Questions the App Store’s Future.](#item-4) ⭐️ 6.0/10
5. [A user connects Claude to Home Assistant without an integration.](#item-5) ⭐️ 6.0/10

---

<a id="item-1"></a>
## [Strands harness-cli v0.7.2 Adds Agent and MCP Controls.](https://github.com/strands-agents/harness-sdk/releases/tag/harness-cli/v0.7.2) ⭐️ 7.0/10

Strands Agents released harness-cli v0.7.2 with a Python Graph concurrency cap, retries for empty tool-use replies, and expanded model-provider support. A breaking TypeScript change makes agents close MCP connections they open. The changes give developers more control over concurrent agent work and connection lifecycles, while potentially improving resilience when model replies are empty. Developers upgrading should review the breaking changes, including the TypeScript MCP and Python retry changes. Python Graph gains max_concurrency, while TypeScript and Rust MCP clients gain autoReconnect. The release also adds ollama/ and litellm/ model strings to the Rust harness and lets Python agents update MCP tools when a server's tool list changes.

github · github-actions[bot] · Dec 23, 19:42

**Background**: Strands Graph orchestrates multiple agents using a graph of connected tasks. Model Context Protocol, or MCP, lets clients connect to servers that expose tools and other resources.

<details><summary>References</summary>
<ul>
<li><a href="https://strandsagents.com/docs/user-guide/sdk/multi-agent/graph/">Graph Multi-Agent Pattern | Strands Agents</a></li>
<li><a href="https://docs.langchain4j.dev/tutorials/mcp/">Model Context Protocol ( MCP ) | LangChain4j</a></li>

</ul>
</details>

**Tags**: `#AI agents`, `#Strands Agents`, `#MCP`, `#SDK release`, `#agent tooling`

---

<a id="item-2"></a>
## [Neutrino-2 Compresses a 26B Reasoning Model to 4.8 GB](https://www.fermionresearch.com/research/neutrino-2/) ⭐️ 7.0/10

Fermion Research says Neutrino-2 compresses a 26.4-billion-parameter reasoning model to 4.8 GB while retaining 98.8% of the official release’s accuracy. The company also reports sustained generation of 102.1 tokens per second on a fanless 16 GB MacBook Air. If the claims hold up, the smaller model could lower hardware barriers for locally run reasoning models and coding agents. Its performance and accuracy claims remain unverified independently in the supplied material. Fermion describes the model as compressed by a factor of 11 and claims support for a 131,000-token context using its Fermion-KV technology. The 4.8 GB model size should not be assumed to be the total memory needed for inference.

hackernews · thrtythreeforty · Dec 24, 06:01 · [Discussion](https://news.ycombinator.com/item?id=51033885)

**Background**: Model compression reduces the storage required for a model’s parameters, potentially allowing larger models to run on less powerful hardware. Inference is the process of running a trained model to generate an answer; its memory requirements can also depend on the length of the context being processed.

<details><summary>References</summary>
<ul>
<li><a href="https://www.fermionresearch.com/research/neutrino-2/">Neutrino-2: Frontier 26B Reasoning in 4.8 GB · Fermion Research</a></li>
<li><a href="https://www.gpuhunter.io/research/papers/2510.18672">Reasoning Language Model Inference Serving... | GPU Hunter</a></li>

</ul>
</details>

**Discussion**: Commenters were interested in the potential for local AI, but questioned whether the inference engine is proprietary and whether comparisons with heavily compressed alternatives are fair. One user reported good speed on an RTX 3090 but observed repetitive behavior in a coding test.

**Tags**: `#local-ai`, `#reasoning-models`, `#ai-agents`, `#model-compression`, `#inference`

---

<a id="item-3"></a>
## [Codex reportedly refuses to compose original music.](https://github.com/openai/codex/issues/70477) ⭐️ 7.0/10

A GitHub issue reports that OpenAI Codex now refuses requests to compose original music using MIDI, notation, or code. A commenter says an OpenAI employee confirmed that a related restriction on writing MIDI notes was intentional. The reported restriction could limit how musicians and developers use coding agents for creative projects. It also raises questions about how broadly agent guardrails affect uses beyond conventional software development. The employee confirmation cited in the discussion specifically concerns a model called Astra, so it does not establish the scope of the restriction across all Codex configurations. The reports do not explain why the restriction was introduced.

hackernews · zacalot · Dec 24, 20:02 · [Discussion](https://news.ycombinator.com/item?id=51042083)

**Background**: Codex is an OpenAI coding agent that can write and edit code, execute commands, and interact with files. MIDI represents musical instructions such as note pitch, timing, and velocity rather than recorded audio.

<details><summary>References</summary>
<ul>
<li><a href="https://openai.com/index/introducing-codex/">Introducing Codex - OpenAI</a></li>
<li><a href="https://en.wikipedia.org/wiki/MIDI">MIDI - Wikipedia</a></li>

</ul>
</details>

**Discussion**: Commenters criticized the reported refusal, with one suggesting that restrictions could encourage investment in open-weight models. Others reported different results with alternative models or claimed to have found workarounds, though those accounts are anecdotal.

**Tags**: `#OpenAI Codex`, `#AI coding agents`, `#model refusals`, `#agent guardrails`, `#MIDI`

---

<a id="item-4"></a>
## [An Essay Questions the App Store’s Future.](https://www.manton.org/2026/12/24/the-app-store-and-the.html) ⭐️ 6.0/10

An essay argues that AI-generated, on-demand personal software could challenge Apple’s App Store model. Its claim is speculative rather than an announcement of a new tool or technical breakthrough. If more people can create software tailored to their own needs, they may rely less on commercial apps and subscriptions. That could challenge developers’ economics and raise questions about how people run personal apps on their devices. The discussion centers on software made for an individual, rather than apps intended for a broad audience. A commenter noted that the App Store already has an oversupply of apps and that commercial success has always required more than coding ability.

hackernews · ingve · Dec 24, 17:56 · [Discussion](https://news.ycombinator.com/item?id=51040683)

**Background**: The App Store distributes software for Apple devices, including apps sold through subscriptions. Vibe coding uses AI assistance and natural-language instructions to create software, often through repeated prompts and revisions.

<details><summary>References</summary>
<ul>
<li><a href="https://www.hostinger.com/tutorials/vibe-coding/">Vibe coding : what it is and how it works</a></li>
<li><a href="https://arstechnica.com/ai/2025/03/is-vibe-coding-with-ai-gnarly-or-reckless-maybe-some-of-both/">Will the future of software development run on vibes ? - Ars Technica</a></li>

</ul>
</details>

**Discussion**: Some commenters predicted that personal AI-made apps would undermine the App Store, while another argued that software abundance is not new. One described using Claude Code to make a personalized 2048 game after a downloaded version was identified as malware; another said they had replaced several subscriptions with a custom app.

**Tags**: `#AI coding`, `#vibe coding`, `#App Store`, `#software distribution`, `#agent tools`

---

<a id="item-5"></a>
## [A user connects Claude to Home Assistant without an integration.](https://community.home-assistant.io/t/configured-claude-nothing-installed-on-home-assistant/1041052) ⭐️ 6.0/10

A Home Assistant user shared a setup that runs the community ha-mcp connector on a Windows PC alongside Claude Desktop, rather than installing it on Home Assistant. The connector accesses a Raspberry Pi 5 running Home Assistant through a dedicated local-only user account. The approach gives the user a separate account for controlling or cutting off the connector’s access without affecting their own account. It also avoids exposing Home Assistant directly to the internet, according to the author. The configuration uses uvx to run ha-mcp with Python 3.14 and stores a long-lived Home Assistant access token in Claude Desktop’s configuration. The author says administrator rights are needed for editing automations and dashboards; the excerpt is incomplete, and the claim that everything stays on the home network should not be taken to mean that Claude’s cloud processing is local.

rss · Home Assistant forum: MCP · Dec 24, 01:56

**Background**: Home Assistant manages smart-home devices and automations. The Model Context Protocol, or MCP, is an open standard that lets AI applications connect to external tools and data sources. In this setup, ha-mcp acts as a translator between Claude Desktop and Home Assistant.

<details><summary>References</summary>
<ul>
<li><a href="https://claude.com/docs/connectors/building/mcp">Model Context Protocol (MCP) - Claude.ai Documentation</a></li>
<li><a href="https://support.claude.com/en/articles/10949351-getting-started-with-local-mcp-servers-on-claude-desktop">Getting Started with Local MCP Servers on Claude Desktop</a></li>

</ul>
</details>

**Tags**: `#Home Assistant`, `#Claude`, `#MCP`, `#ha-mcp`, `#AI security`

---