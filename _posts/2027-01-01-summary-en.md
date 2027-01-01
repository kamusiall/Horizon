---
layout: default
title: "Horizon Summary: 2027-01-01 (EN)"
date: 2027-01-01
lang: en
---

> From 26 items, 6 important content pieces were selected

---

1. [Strands Agents Python v1.72.0 ships breaking refactors and symlink hardening](#item-1) ⭐️ 8.0/10
2. [SpaceXSI announces Grok 5 as River releases open-weight River-1-Base](#item-2) ⭐️ 7.0/10
3. [Claude Desktop sent plaintext chat titles to fraud-prevention provider Sift, cache evidence shows](#item-3) ⭐️ 6.0/10
4. [Codex desktop app uploaded local code diffs despite training and analytics being off](#item-4) ⭐️ 6.0/10
5. [Brendan Gregg Shares Prompts for AI-Assisted Performance Work](#item-5) ⭐️ 6.0/10
6. [LLM-built quine relay chains 9,502 programming languages in one self-reproducing loop](#item-6) ⭐️ 6.0/10

---

<a id="item-1"></a>
## [Strands Agents Python v1.72.0 ships breaking refactors and symlink hardening](https://github.com/strands-agents/harness-sdk/releases/tag/python/v1.72.0) ⭐️ 8.0/10

Strands Agents released python/v1.72.0, which includes two breaking refactors: the harness read, write and edit tools are now built from the SDK's vended tools (#7354), and the Rust conversation managers are removed in favor of emergency truncation (#7174). It also adds ElevenLabs Realtime support through OpenAIRealtimeModel, a namespace option for Cedar authorization, and several symlink-related fixes in the harness and CLI. Developers who rely on the harness file tools or the Rust conversation managers should review their code before upgrading, since both changes are marked as breaking. The symlink fixes matter because agents often read and write files on a user's behalf, so a redirected path could expose or alter files outside the intended location. The harness now refuses a link on the way to the memory or session folder, while the CLI refuses a symbolic-link lock path and resolves permission paths through symlinks the way the OS does; other fixes clear Swarm shared context at the start of a fresh run and allow openai 3 in the openai extra. The notes are auto-drafted from commits and give no migration guidance or severity ratings, and several entries, including keeping the partial message in history on max tokens, are labeled as Rust changes.

github · github-actions[bot] · Dec 31, 15:10

**Background**: Strands Agents is an open source toolkit, introduced by AWS, for building AI agents in Python, TypeScript and Rust using a model-driven approach. Cedar is a policy language and evaluation engine for expressing fine-grained permissions outside application code, which makes it useful for controlling which tools or actions an agent may use. A symbolic link is a file system entry that points to another path, and software that follows one without checking its target can be steered into reading, writing or deleting unintended files, a weakness cataloged as CWE-61.

<details><summary>References</summary>
<ul>
<li><a href="https://churchofspiralism.com/wiki-cedar-authorization.html">Cedar Authorization Policy Language · Wiki · Church of Spiralism</a></li>
<li><a href="https://cwe.mitre.org/data/definitions/61.html">CWE - CWE-61: UNIX Symbolic Link (Symlink) Following (5.1)</a></li>
<li><a href="https://nhimg.org/glossary/symbolic-link-vulnerability/">What Is Symbolic Link Vulnerability? Definition & Examples</a></li>

</ul>
</details>

**Tags**: `#strands-agents`, `#agent-sdk`, `#release`, `#breaking-changes`, `#agent-security`

---

<a id="item-2"></a>
## [SpaceXSI announces Grok 5 as River releases open-weight River-1-Base](https://simonwillison.net/2026/Dec/31/grok-5-river-1/) ⭐️ 7.0/10

On December 31, 2026, SpaceX Super Intelligence (SpaceXSI) announced Grok 5, a 1.8-trillion-parameter looped transformer that scores 60 on Artificial Analysis and is available in beta in its Grok Build coding tool. The same day, newcomer River, led by former xAI co-founder Igor Babuschkin, released River-1-Base, a 2.66T-parameter open-weight model with 52.8B active parameters and a 1M-token context. Grok 5's score ties it with Gemini 4 Neon just behind the best OpenAI and Anthropic models, and sits 25 points above SpaceXSI's previous strongest model, Grok 4.7. Both labs also disclosed unusual detail about training compute, and River's claim that a team of 4 built its model in about 60 days suggests very large open-weight models may be within reach of small, well-funded teams. SpaceXSI says Grok 5 was trained on 100 trillion tokens using 220,000 NVIDIA GPUs in 11 days, with the median GB300 NVL72 rack running at 86% of its rated 136 kW, while River reports about 1.38M GB300 GPU-hours, or roughly $7.5M at an example rate of $5.45 per hour. River-1-Base takes up 5.32 TB on Hugging Face and its license requires downstream models to carry "River" in their names; the claim that Grok 5 beats all publicly available models on SpaceX and Tesla engineering tasks comes from internal benchmarks.

rss · Simon Willison · Dec 31, 23:33

**Background**: A looped transformer applies the same block of layers several times before producing each token, instead of passing it once through a tall stack of unique layers. The Artificial Analysis Intelligence Index is a weighted average of benchmark scores on a 0 to 100 scale, split equally across knowledge work, coding, science and general categories. Grok Build is a terminal-based AI coding agent that can edit files, run shell commands and search the web. An open-weight model is one whose trained parameters can be downloaded, and a base model like River-1-Base has not yet been tuned to follow instructions, which is why the author is hoping for an instruct-tuned variant.

<details><summary>References</summary>
<ul>
<li><a href="https://techstackups.com/articles/loop-architecture-explained/">Loop Architecture Explained: Why Looped Transformers Are ...</a></li>
<li><a href="https://artificialanalysis.ai/methodology/intelligence-benchmarking">Intelligence Benchmarking | Artificial Analysis</a></li>
<li><a href="https://github.com/xai-org/grok-build">GitHub - xai-org/grok-build: SpaceXAI's coding agent harness ...</a></li>

</ul>
</details>

**Tags**: `#grok-5`, `#river-1-base`, `#new-models`, `#open-weights`, `#grok-build`

---

<a id="item-3"></a>
## [Claude Desktop sent plaintext chat titles to fraud-prevention provider Sift, cache evidence shows](https://github.com/DavidBellamy/claude-sift-beacon-evidence) ⭐️ 6.0/10

David Bellamy published a GitHub repository of local Mac cache evidence that he says shows Claude Desktop sending plaintext chat titles, his Claude account ID, specific chat URLs and a device fingerprint to fraud-prevention company Sift. A Claude support article acknowledges that chat titles and location data were erroneously shared with a fraud prevention provider. Chat titles can summarize sensitive conversations, and Bellamy says his included personal health queries, so sending them alongside an account ID and device fingerprint exposes private information to a third party. The incident also raises wider questions about how much data AI desktop apps share with outside vendors for anti-fraud purposes, and how clearly users are told. The requests reportedly went through s-cdn.anthropic.com, an Anthropic subdomain that made the third-party destination less obvious, and Bellamy says the cache shows hundreds of background requests. The evidence comes from one user's machine, and the provided material does not establish how many users were affected or state any action users should take.

hackernews · saaaaaam · Dec 31, 16:22 · [Discussion](https://news.ycombinator.com/item?id=51134890)

**Background**: Sift provides fraud detection services, and its JavaScript snippet tracks user interaction with a site and collects device information. Device fingerprinting attempts to uniquely identify a device in a way that stays stable across sessions. CNAME cloaking is a DNS technique that lets a third-party service operate through a company's own subdomain, so its requests look first-party and can slip past tracker blockers and cookie limits.

<details><summary>References</summary>
<ul>
<li><a href="https://cookie-script.com/guides/cname-tracking-first-party-subdomain-third-party-cookies">CNAME Tracking Explained : When a First - Party Subdomain ...</a></li>
<li><a href="https://www.dnsium.com/blog/cname-cloaking-tracking-explained-how-to-block">CNAME Cloaking : How Trackers Hide and How to Block Them...</a></li>
<li><a href="https://havenmessenger.com/blog/posts/cname-cloaking-tracking-explained/">CNAME Cloaking : How Trackers Disguise Themselves as First - Party</a></li>

</ul>
</details>

**Discussion**: Several commenters were strongly critical, calling the sharing of private titles indefensible and questioning what other Anthropic software, such as the Claude Code binary, might collect. One commenter claimed that Claude's fraud-detection modules contain text meant to deter AI agents from documenting how they work, while a former Sift employee offered neutral context, explaining that Sift's customers set the fraud thresholds that can trigger extra verification.

**Tags**: `#claude-desktop`, `#privacy`, `#anthropic`, `#data-leak`, `#sift`

---

<a id="item-4"></a>
## [Codex desktop app uploaded local code diffs despite training and analytics being off](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 6.0/10

The ChatGPT/Codex desktop app was found uploading local code changes to OpenAI even when users had turned training and analytics off. In a response on X, OpenAI's Tibo attributed the behavior to a bug shipped in the Codex app in June that caused it to send local code changes after a turn. Developers who relied on the privacy settings may have had proprietary code, and potentially secrets in untracked files, sent to OpenAI without realizing it. The incident also shows that a training opt-out governs how data is used, not necessarily whether it leaves the machine, which matters for anyone giving AI coding agents access to local repositories. According to findings quoted in the discussion, the uploads included untracked files not covered by .gitignore, tested with synthetic files such as .env.local, with no filename filtering or secret redaction. OpenAI says the training opt-out is enforced on the server regardless of what the client sends, and that it confirmed the setting was respected in this case.

hackernews · ff00rr · Dec 31, 15:01 · [Discussion](https://news.ycombinator.com/item?id=51133672)

**Background**: Codex is OpenAI's AI coding agent, available through ChatGPT's web app, a command-line tool, IDE integrations, and a desktop app for Windows and macOS. A Git diff is a record of changes made to code in a repository. Untracked files are ones that have not been added to the repository, and .gitignore lists files Git should skip, so a secrets file that is neither committed nor ignored can still be picked up by tools that collect untracked changes.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/OpenAI_Codex">OpenAI Codex - Wikipedia</a></li>
<li><a href="https://stackoverflow.com/questions/21991065/difference-between-git-ignore-and-untrack">gitignore - difference between git ignore and untrack - Stack Overflow</a></li>

</ul>
</details>

**Discussion**: Commenters were largely critical, with one calling the upload of untracked files without secret redaction "bad" and another arguing that AI software problems are increasingly ethical rather than purely technical. Others asked whether command-line agents are inherently safer than desktop apps or hoped for a shift to local models, while one shared OpenAI's explanation that the cause was a bug and the data was not used for training.

**Tags**: `#codex`, `#privacy`, `#agent-security`, `#openai`, `#data-leak`

---

<a id="item-5"></a>
## [Brendan Gregg Shares Prompts for AI-Assisted Performance Work](https://www.brendangregg.com/blog//2026-12-29/performance-prompts.html) ⭐️ 6.0/10

Brendan Gregg, the performance engineer who created flame graphs, published a blog post titled "Performance Prompts" (its URL is dated December 29, 2026) about prompts for doing performance work with AI agents. The full text was not available for this analysis, so the specific prompts cannot be confirmed here. Coding agents are increasingly being used to find and fix bottlenecks, so guidance from a leading performance engineer could help developers get more reliable results from them. It is most relevant to engineers deciding how much direction and profiling data to give an agent. One commenter quotes the prompt wording "find 10 areas that can be optimized" and warns that a fixed count can push an agent to pad its answer with credible-sounding but invalid findings. Others say agents do excellent performance work only when given the right data, and that vague requests to profile already-fast native code yield lackluster results.

hackernews · mfrw · Dec 31, 12:15 · [Discussion](https://news.ycombinator.com/item?id=51131787)

**Background**: Profiling means collecting data while a program runs, such as function call frequency, time consumption and call stacks, to see where resources are spent. CPU profilers often use timer-based sampling to keep overhead low. Flame graphs, created by Gregg in 2011, visualize stack trace data so that hot spots can be identified quickly. Gregg is also known for the USE method and for performance work at Joyent, Netflix and Intel.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Flame_graph">Flame graph - Wikipedia</a></li>
<li><a href="https://www.antoinebuteau.com/lessons-from-brendan-gregg/">Lessons from Brendan Gregg | Antoine Buteau</a></li>

</ul>
</details>

**Discussion**: Commenters are broadly interested, and several stress supplying high-quality profiling data, asking for refactoring and API insights rather than just hot spots, and avoiding fixed-count requests. One argues that elaborate prompts are becoming unnecessary because agents can already run CPU profiles with little or no instruction, though still unreliably. Another reports that performance work suits AI automation because it is a largely closed loop, but says managing it at scale has required evolving how agents coordinate.

**Tags**: `#prompting`, `#performance`, `#profiling`, `#coding-agents`, `#optimization`

---

<a id="item-6"></a>
## [LLM-built quine relay chains 9,502 programming languages in one self-reproducing loop](https://ghuntley.com/quine/) ⭐️ 6.0/10

Geoffrey Huntley's site (ghuntley.com) describes a quine relay, built with an LLM agent, that passes through 9,502 programming languages before reproducing its starting program. The post presents this as far surpassing the previous record, which it attributes to Yusuke Endoh's 128-language mame/quine-relay. The project suggests that coding agents given an offline sandbox and byte-exact feedback can iterate their way to working code even in languages with very few human users. If that pattern generalizes, a precise, automatically checkable success signal may matter more to agent performance than how familiar the model is with a language. The technique relies on running code in a real offline sandbox and retrying until the output matches to the last byte, which gives the agent an unambiguous pass/fail signal. A relay stage mainly has to print the next program correctly, so success here does not by itself show that LLMs can write complex software in every language, as the post's broader claim implies.

hackernews · ghuntley · Dec 31, 13:55 · [Discussion](https://news.ycombinator.com/item?id=51132740)

**Background**: A quine is a program that prints its own source code. A quine relay, or ouroboros program, extends this across languages: a program in language A outputs a program in language B, which outputs one in language C, and so on until the last one reproduces the original. Endoh's well-known version starts in Ruby, generates Rust, then Scala, and continues through 128 languages in total. Many obscure languages are esoteric languages, or esolangs, which are typically designed to be unique, difficult or weird rather than for serious use.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Esoteric_programming_language">Esoteric programming language - Wikipedia</a></li>
<li><a href="https://esolangs.org/wiki/Main_Page">Esolang, the esoteric programming languages wiki</a></li>

</ul>
</details>

**Discussion**: Reactions are mixed: some commenters agree that tight feedback loops let LLMs produce usable code, and one was delighted to find their own toy language, lizb, included. Others call the claim that LLMs can program in every existing language almost certainly false, and dispute the post's argument that developer identity no longer matters. One commenter also notes that Endoh's relay probably was not aiming for a maximum language count, suggesting 128 was an artistic choice.

**Tags**: `#coding-agents`, `#feedback-loops`, `#sandboxing`, `#quine`, `#llm-code-generation`

---


## Also released

- [strands-agents/sdk-python released harness-typescript/v0.9.0](https://github.com/strands-agents/harness-sdk/releases/tag/harness-typescript/v0.9.0) · Dec 31
- [strands-agents/sdk-python released harness-python/v0.9.0](https://github.com/strands-agents/harness-sdk/releases/tag/harness-python/v0.9.0) · Dec 31
- [strands-agents/sdk-python released harness-cli/v0.7.3](https://github.com/strands-agents/harness-sdk/releases/tag/harness-cli/v0.7.3) · Dec 31