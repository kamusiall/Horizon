---
layout: default
title: "Horizon Summary: 2026-12-24 (EN)"
date: 2026-12-24
lang: en
---

> From 40 items, 10 important content pieces were selected

---

1. [Claude Code Now Writes Nearly 100% of Code at Anthropic, Says Founder](#item-1) ⭐️ 9.0/10
2. [Firecracker vs. gVisor for AI Agent Sandboxes](#item-2) ⭐️ 8.0/10
3. [Strands Agents Python SDK v1.71.0 Adds MCP Lifecycle Management and New Model Support](#item-3) ⭐️ 7.0/10
4. [OpenAI Models Refuse Legitimate Security Tasks Despite Daybreak Access](#item-4) ⭐️ 7.0/10
5. [Moonshot Releases Kimi 3.2 Flash for Fast, Cost-Effective Inference](#item-5) ⭐️ 7.0/10
6. [Hacker News Users Share Experiences with DeepSeek Harness](#item-6) ⭐️ 7.0/10
7. [Datasette Edit: Browser-Based SQLite Database Manipulation Tool](#item-7) ⭐️ 7.0/10
8. [datasette-export-database 0.3a3 fixes code execution vulnerability spotted by Claude](#item-8) ⭐️ 7.0/10
9. [Strands Agents TypeScript SDK v1.30.0 Released](#item-9) ⭐️ 6.0/10
10. [Dashboard Tracking Hacker News Sentiment on AI Labs and Models](#item-10) ⭐️ 6.0/10

---

<a id="item-1"></a>
## [Claude Code Now Writes Nearly 100% of Code at Anthropic, Says Founder](https://simonwillison.net/2026/Dec/23/boris-cherny/) ⭐️ 9.0/10

Boris Cherny, founder of the Claude Code team at Anthropic, revealed that Claude Code now writes nearly 100% of all code merged at Anthropic, up from a low single-digit percentage when the tool launched in February 2025. He also disclosed that the team has completely abandoned long-term roadmaps in favor of a process-focused approach to rapid iteration. This claim from inside one of the world's leading AI companies suggests that AI-assisted coding has crossed a critical threshold where human-written code is becoming the exception rather than the norm at frontier AI labs. If accurate, it signals a fundamental transformation in software development practices that could foreshadow similar shifts across the broader industry. Cherny reported that code generation by Claude rose from low single-digit percentages at launch to over 80% within fifteen months, and now approaches 100%, with Cherny personally not having written code by hand in over a year. The team's roadmap cycles compressed dramatically from 4-6 months to 2-3 months to 1 month before being abandoned entirely in favor of iterating on their process for deciding what to build next.

rss · Simon Willison · Dec 23, 10:29

**Background**: Claude Code is Anthropic's agentic coding tool that operates in the terminal and IDE, capable of understanding codebases, editing files, running commands, and helping developers ship faster. It launched in February 2025 alongside Claude 3.7 Sonnet as a practical application of frontier reasoning capabilities for software development. Cherny's blog post title, 'We are entering the software singularity,' evokes the idea of a tipping point where AI-generated code becomes so dominant that traditional development practices are fundamentally redefined.

<details><summary>References</summary>
<ul>
<li><a href="https://claude.com/product/claude-code">Claude Code by Anthropic | AI coding agent and assistant</a></li>
<li><a href="https://www.anthropic.com/news/claude-3-7-sonnet">Claude 3.7 Sonnet and Claude Code \ Anthropic</a></li>

</ul>
</details>

**Tags**: `#Claude Code`, `#AI coding tools`, `#software development`, `#Anthropic`, `#AI agents`

---

<a id="item-2"></a>
## [Firecracker vs. gVisor for AI Agent Sandboxes](https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes) ⭐️ 8.0/10

E2b.dev published a comparison of Firecracker microVMs and gVisor for sandboxing AI agents, prompting a high-engagement community discussion on the tradeoffs between the two isolation technologies. The discussion surfaced practical performance numbers and deployment experiences from practitioners running extensive test suites and live migration platforms. As AI agents increasingly execute untrusted or third-party code, choosing the right sandboxing technology becomes critical for security and performance. This comparison helps developers weigh stronger kernel isolation against deployment simplicity and overhead when building AI agent infrastructure. Firecracker uses hardware virtualization via KVM to provide lightweight microVMs with a minimal attack surface, while gVisor implements a user-space kernel that intercepts syscalls but shares more of the host kernel in its common deployment mode. Community benchmarks show gVisor can impose 2-2.6x overhead in some workloads, whereas Kata microVMs and Firecracker tend to have lower overhead with stronger isolation.

hackernews · rtam07 · Dec 23, 19:56 · [Discussion](https://news.ycombinator.com/item?id=51028083)

**Background**: Firecracker is an open-source virtualization technology developed by AWS that creates lightweight microVMs combining hardware virtualization security with fast startup times. gVisor, developed by Google, is a container sandbox that inserts a user-space kernel between the container and the host kernel to reduce attack surface, though it typically shares more kernel surface than microVM approaches. Both technologies are commonly used to isolate untrusted workloads in multi-tenant and AI agent environments.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/firecracker-microvm/firecracker">GitHub - firecracker - microvm / firecracker : Secure and fast microVMs...</a></li>
<li><a href="https://en.wikipedia.org/wiki/GVisor">gVisor - Wikipedia</a></li>
<li><a href="https://pandastack.io/blog/gvisor-sandbox-explained">gVisor Sandboxing Explained for Container... — PandaStack Blog</a></li>

</ul>
</details>

**Discussion**: tptacek emphasized that Firecracker exposes less shared kernel surface than gVisor, making it more isolated, while practitioners shared mixed performance results: some found gVisor only 5% slower and easiest to operate, while others measured 2-2.6x overhead and switched to Kata or Firecracker. One commenter highlighted Firecracker's ability to live-migrate running sandboxes in under 0.5 seconds and its battle-testing by AWS Lambda, while another noted Kata microVMs offered better isolation with acceptable overhead after tuning.

**Tags**: `#ai-agents`, `#sandboxing`, `#security`, `#firecracker`, `#gvisor`

---

<a id="item-3"></a>
## [Strands Agents Python SDK v1.71.0 Adds MCP Lifecycle Management and New Model Support](https://github.com/strands-agents/harness-sdk/releases/tag/python/v1.71.0) ⭐️ 7.0/10

Strands Agents released Python SDK v1.71.0, introducing ToolProvider-based MCP connection lifecycle management, support for gemini-helium, ollama, and litellm model strings, graph max_concurrency caps, and retry strategies for empty tool use replies. The release also includes fixes for Claude Opus/Sonnet 5.6 model info, MCP auto-reconnect support, and web_fetch offset parameters. This release strengthens Strands Agents' position as a production-ready AI agent framework by improving MCP connection management, which is critical for agents that interact with external tools and data sources. The addition of ollama and litellm model string support broadens compatibility with self-hosted and gateway-proxied LLMs, giving developers more flexibility in model selection. Retry strategies for empty tool use replies address a common reliability pain point in agent workflows. The ToolProvider change makes McpClient a provider so agents automatically close the MCP connections they open, and MCP tools can now be swapped when a server's tool list changes at runtime. The release also adds autoReconnect to McpClient, HttpDecisionModel with AWSSigV4Auth, and a default 30-second timeout for hosted System One decision models. Notable fixes include rejecting negative or non-finite ExponentialBackoff multipliers and keeping LocalFileStorage files private by refusing links.

github · github-actions[bot] · Dec 23, 19:42

**Background**: Strands Agents is an open-source, model-driven framework developed by AWS for building and running AI agents with minimal code, featuring a lightweight customizable agent loop for autonomous reasoning. The Model Context Protocol (MCP) is an open standard for connecting AI applications to external systems, data sources, and tools, replacing fragmented integrations with a single protocol. LiteLLM is an open-source LLM gateway that provides a unified API for accessing over 100 different AI model providers in OpenAI-compatible format.

<details><summary>References</summary>
<ul>
<li><a href="https://strandsagents.com/">Strands Agents | The open source toolkit for production AI agents</a></li>
<li><a href="https://modelcontextprotocol.io/">What is the Model Context Protocol ( MCP )? - Model Context Protocol</a></li>
<li><a href="https://en.wikipedia.org/wiki/LiteLLM">LiteLLM</a></li>

</ul>
</details>

**Tags**: `#ai-agents`, `#mcp`, `#sdk-release`, `#strands-agents`, `#tool-use`

---

<a id="item-4"></a>
## [OpenAI Models Refuse Legitimate Security Tasks Despite Daybreak Access](https://news.ycombinator.com/item?id=51027707) ⭐️ 7.0/10

Users report that OpenAI models, including 6.1-Sol and 6.3-Astra, are refusing to assist with legitimate security tasks like Capture The Flag (CTF) challenges and sanitizer debugging, even when Daybreak Blue access is enabled. The models are halting analysis upon encountering cryptographic symbols or security-adjacent requests, citing cybersecurity risk policies. This overzealous safety filtering significantly hampers the usability of AI coding agents for security professionals and researchers who rely on these tools for legitimate defensive work. It mirrors broader industry concerns about "enshittification" in AI models, where aggressive safety measures degrade the product's utility for its core user base. Despite Daybreak Blue being designed to offer fewer refusals for defensive cybersecurity workflows, the model 6.1-Sol still refused to break trivial XOR "encryption" and stopped reverse engineering a Go binary upon seeing symbols like `sbox` and `rkeys`. Additionally, users report model routing issues where GPT-6.3 Astra redirects to 5.6 Luna.

hackernews · stackghost · Dec 23, 19:26

**Background**: Daybreak is OpenAI's initiative to bring together tools and models for cybersecurity, with Daybreak Blue offering reduced refusals for defensive workflows on supported models. "Enshittification" refers to the process where online platforms decline in quality over time, a concern now being applied to AI models as aggressive safety tuning limits their capabilities. Ghidra is a free and open-source reverse engineering tool developed by the NSA, commonly used by security researchers to analyze binaries.

<details><summary>References</summary>
<ul>
<li><a href="https://openai.com/daybreak/">Daybreak : Frontier Intelligence for Cyber Defense | OpenAI</a></li>
<li><a href="https://en.wikipedia.org/wiki/Enshittification">Enshittification - Wikipedia</a></li>
<li><a href="https://github.com/NationalSecurityAgency/ghidra">GitHub - NationalSecurityAgency/ ghidra : Ghidra is a software reverse ...</a></li>

</ul>
</details>

**Discussion**: The community largely agrees with the frustration, sharing similar experiences of models refusing legitimate debugging tasks like running sanitizers on crashing code. Users recommend turning to open-weight models on trusted providers like LunaRoute for security-adjacent work, while others suggest distributed community training of models as an alternative, and one user humorously notes that refusal-prone tasks could serve as a CAPTCHA.

**Tags**: `#ai-coding-tools`, `#model-safety`, `#security`, `#openai`, `#agent-usability`

---

<a id="item-5"></a>
## [Moonshot Releases Kimi 3.2 Flash for Fast, Cost-Effective Inference](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart) ⭐️ 7.0/10

Moonshot AI has released Kimi K3.2 Flash, a lightweight model designed for fast and cost-effective inference with a 1 million token context window. The model supports text, image, and video inputs, and offers adjustable reasoning effort levels. This release provides developers with an affordable, high-speed inference option priced at $0.15–$1 per 1 million tokens, which is critical for AI coding tools and agents where latency and cost are key constraints. It also highlights a broader industry trend where Chinese AI labs are focusing on practical, profitable models rather than solely chasing frontier capabilities. The model features a 1 million token context window and supports multimodal inputs including text, images, and video. Users can adjust the reasoning effort to low, high, or max, though the model has noted limitations such as scope overreach where it may over-explore during tasks.

hackernews · ma2kx · Dec 23, 06:27 · [Discussion](https://news.ycombinator.com/item?id=51019176)

**Background**: Moonshot AI is a Chinese technology company that develops the Kimi series of large language models and chatbots. Inference optimization is a critical area in AI development focused on reducing the latency and computational cost of running models, making them more accessible for consumer and production applications.

<details><summary>References</summary>
<ul>
<li><a href="https://artificialanalysis.ai/models/kimi-k3-2-flash">Kimi K 3 . 2 Flash - Intelligence, Performance & Price... | Artificial Analysis</a></li>
<li><a href="https://huggingface.co/silkcompute/Kimi-K3.2-Flash-Uncensored">silkcompute/ Kimi -K 3 . 2 - Flash -Uncensored · Hugging Face</a></li>
<li><a href="https://grokipedia.com/page/kimi-chatbot">Kimi (chatbot)</a></li>

</ul>
</details>

**Discussion**: The community generally views the model as a practical, cost-effective tool rather than a frontier-breaking release, with some users praising China's strategy of prioritizing profitable, useful models. However, there are concerns about potential compute limitations in Chinese labs affecting future developments, and some users are curious about the model's specific architecture and browser tool capabilities.

**Tags**: `#AI Models`, `#Moonshot`, `#Kimi`, `#Inference`, `#AI Coding`

---

<a id="item-6"></a>
## [Hacker News Users Share Experiences with DeepSeek Harness](https://news.ycombinator.com/item?id=51021542) ⭐️ 7.0/10

An active Hacker News thread has surfaced real-world user experiences with DeepSeek Harness, an open-source AI coding agent. Users highlight its efficient read/write/edit tools, model flexibility, and minimal restrictions compared to vendor-locked alternatives. This discussion provides practical, hands-on insights for developers evaluating AI coding tools, particularly those seeking open-source, model-agnostic alternatives to proprietary solutions. The feedback highlights the growing trend of developers preferring flexible, unrestricted agent frameworks that can pair with various local or cloud models. DeepSeek Harness is built on an "everything is a plugin" architecture powered by Cordis, allowing users to run it as a desktop app or web UI. Some users noted that it sends telemetry by default to DeepSeek, and one user mentioned that the "Reasonix" harness was retired because its prefix cache-aligned feature was integrated directly into DeepSeek Harness.

hackernews · SweetSoftPillow · Dec 23, 11:29

**Background**: DeepSeek Harness is an open-source agent framework developed by DeepSeek AI for building and running AI agents, capable of working with documents, spreadsheets, and code. It features a plugin-first local agent runtime, traceable sessions, and multiple runtime modes. The tool is currently in a developer preview phase and can be integrated with local model runners like Ollama.

<details><summary>References</summary>
<ul>
<li><a href="https://www.deepseek.com/en/harness/">DeepSeek Harness | Explore the limits of intelligence</a></li>
<li><a href="https://github.com/deepseek-ai/deepseek-harness">GitHub - deepseek -ai/ deepseek - harness : DeepSeek Harness ...</a></li>
<li><a href="https://docs.ollama.com/integrations/deepseek-harness">DeepSeek Harness - Ollama</a></li>

</ul>
</details>

**Discussion**: The overall sentiment is positive, with users praising the harness for its efficient tooling and lack of unnecessary refusals, allowing for unrestricted full system access when paired with containers. However, there are concerns about default telemetry being sent to DeepSeek, and some users are still looking for completely vendor-independent alternatives that support a wider range of models.

**Tags**: `#ai-coding-tools`, `#deepseek`, `#coding-agents`, `#developer-tools`, `#open-weights`

---

<a id="item-7"></a>
## [Datasette Edit: Browser-Based SQLite Database Manipulation Tool](https://simonwillison.net/2026/Dec/23/datasette-edit/) ⭐️ 7.0/10

Simon Willison introduced Datasette Edit, a new browser-based tool for creating, modifying, and cleaning SQLite databases. It optionally integrates a Datasette Agent backend via OpenRouter to provide AI-powered data exploration and cleaning operations. This tool allows users to manipulate SQLite databases entirely in their browser, ensuring privacy and eliminating the need for server-side processing. The optional AI integration demonstrates a practical, high-value application of AI agents for data cleaning tasks. Datasette Edit evolved from Datasette Lite, utilizing WebAssembly and Pyodide to run entirely in the browser. The AI-powered features require connecting a Datasette Agent backend to an existing OpenRouter account.

rss · Simon Willison · Dec 23, 23:55

**Background**: Datasette is an open-source tool for exploring and publishing data, typically using SQLite databases. Pyodide is a Python distribution compiled to WebAssembly, allowing Python packages to run directly in the browser. OpenRouter is an AI routing service that provides a unified API to access various large language models.

<details><summary>References</summary>
<ul>
<li><a href="https://grokipedia.com/page/Pyodide">Pyodide</a></li>
<li><a href="https://en.wikipedia.org/wiki/OpenRouter">OpenRouter</a></li>
<li><a href="https://librealts.com/software/datasette/">Datasette | Free & Open Source | LibreAlts</a></li>

</ul>
</details>

**Tags**: `#AI agents`, `#Datasette`, `#SQLite`, `#Data Cleaning`, `#WebAssembly`

---

<a id="item-8"></a>
## [datasette-export-database 0.3a3 fixes code execution vulnerability spotted by Claude](https://simonwillison.net/2026/Dec/22/datasette-export-database/) ⭐️ 7.0/10

Datasette plugin datasette-export-database version 0.3a3 fixes a bug where exporting a database with a malicious filename could trigger code execution, as reported in GitHub issue #8. The vulnerability was discovered by Claude Opus 5.6 while the plugin was being integrated into another project. This release patches a serious code execution vulnerability that could have been exploited through crafted filenames during database export, making it an important security update for anyone running the plugin. The fact that the bug was identified by an AI model (Claude) highlights the growing role of AI coding assistants in catching security flaws during routine development work. The fix addresses a path or filename handling issue that could allow arbitrary code execution when a user exports a database with a specially crafted name. The vulnerability was tracked as GitHub issue #8 and the patched version is labeled 0.3a3, indicating an alpha release.

rss · Simon Willison · Dec 22, 23:57

**Background**: Datasette is an open-source tool for exploring and publishing data, particularly SQLite databases, allowing users to import, export, and manage data through a web interface. The datasette-export-database plugin extends Datasette by enabling users with the appropriate permission to download a fresh snapshot of any on-disk SQLite database on demand. Because the plugin handles filenames during the export process, improper sanitization of those filenames can create security risks such as code execution.

<details><summary>References</summary>
<ul>
<li><a href="https://datasette.io/plugins/datasette-export-database">datasette - export - database - a plugin for Datasette</a></li>
<li><a href="https://github.com/datasette/datasette-export-database">GitHub - datasette/ datasette - export - database : Export a copy of...</a></li>

</ul>
</details>

**Tags**: `#security`, `#datasette`, `#ai-coding-tools`, `#bug-fix`, `#vulnerability`

---

<a id="item-9"></a>
## [Strands Agents TypeScript SDK v1.30.0 Released](https://github.com/strands-agents/harness-sdk/releases/tag/typescript/v1.30.0) ⭐️ 6.0/10

Version 1.30.0 of the Strands Agents TypeScript SDK has been released, introducing MCP client connection lifecycle management via a new ToolProvider, retry strategies for empty tool use replies, and support for Ollama and LiteLLM model strings. The release also includes numerous fixes and features such as auto-reconnect for MCP clients, max concurrency caps for graphs, and telemetry improvements. This release significantly improves the robustness and flexibility of AI agents built with Strands by ensuring proper resource cleanup for MCP connections and expanding compatibility with popular model gateways like LiteLLM and local model runners like Ollama. These enhancements make the SDK more suitable for production environments where reliability and multi-provider support are critical. Notable breaking changes include the introduction of ToolProvider making McpClient a provider responsible for closing connections, and the retry strategy for empty tool use replies now rejecting negative or non-finite ExponentialBackoff multipliers. The update also adds an autoReconnect feature to the TypeScript and Rust McpClient and allows swapping an agent's MCP tools when the server's tool list changes.

github · github-actions[bot] · Dec 23, 19:42

**Background**: Strands Agents is an open-source, model-driven framework developed by AWS for building and running AI agents with minimal code. The Model Context Protocol (MCP) is an open standard for connecting AI applications to external data sources and tools, which Strands uses to enable agents to interact with various services. LiteLLM is an open-source AI gateway that provides a unified API for accessing over 100 different large language model providers, while Ollama is a tool for running large language models locally.

<details><summary>References</summary>
<ul>
<li><a href="https://strandsagents.com/">Strands Agents | The open source toolkit for production AI agents</a></li>
<li><a href="https://modelcontextprotocol.io/">What is the Model Context Protocol ( MCP )? - Model Context Protocol</a></li>
<li><a href="https://en.wikipedia.org/wiki/LiteLLM">LiteLLM</a></li>

</ul>
</details>

**Tags**: `#ai-agents`, `#mcp`, `#sdk-release`, `#agent-design`, `#tool-use`

---

<a id="item-10"></a>
## [Dashboard Tracking Hacker News Sentiment on AI Labs and Models](https://www.adriankrebs.ch/hn-lab-sentiment/) ⭐️ 6.0/10

A new dashboard presented on Hacker News tracks community sentiment regarding major AI labs and their models over time. The tool visualizes how perceptions of companies like OpenAI and Anthropic evolve based on HN discussions. Community sentiment can influence developer adoption and tool selection in the AI ecosystem. Tracking these perceptions provides insight into which labs are gaining or losing trust among technically-minded users. The dashboard reveals that OpenAI has been viewed consistently less favorably than Anthropic on Hacker News. It also shows a drop in mentions for most models except DeepSeek since 2023, prompting questions about whether overall AI discussion is declining.

hackernews · hubraumhugo · Dec 23, 17:46 · [Discussion](https://news.ycombinator.com/item?id=51026332)

**Background**: Hacker News is a popular social news website focused on technology and startups, where "Show HN" posts allow creators to share their projects with the community. Model refusal behavior refers to an AI model's decision not to comply with a request, which is a key aspect of AI safety and usability discussions. Sentiment analysis tools process text data to determine the emotional tone behind words, often used to gauge public opinion on topics or brands.

<details><summary>References</summary>
<ul>
<li><a href="https://nhimg.org/glossary/model-refusal/">What Is Model Refusal ? Definition & Examples</a></li>
<li><a href="https://news.ycombinator.com/show">Show | Hacker News</a></li>

</ul>
</details>

**Discussion**: Commenters expressed surprise that OpenAI is viewed worse than Anthropic, with some preferring OpenAI's business-like persona over Anthropic's perceived moral superiority. Others called for more focus on open model alternatives rather than lab rivalries, and one user suggested the dashboard should transition to real-time voting. There was also interest in a model refusal benchmark to measure how often models decline to complete tasks.

**Tags**: `#ai-labs`, `#sentiment-analysis`, `#anthropic`, `#openai`, `#community`

---