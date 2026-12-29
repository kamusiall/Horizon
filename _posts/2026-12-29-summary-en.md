---
layout: default
title: "Horizon Summary: 2026-12-29 (EN)"
date: 2026-12-29
lang: en
---

> From 31 items, 2 important content pieces were selected

---

1. [Sandcastle v0.21.0 adds resumable failed sessions, .env hardening and worktree locks](#item-1) ⭐️ 10.0/10
2. [FastAPI adds MCP tool support powered by FastMCP](#item-2) ⭐️ 7.0/10

---

<a id="item-1"></a>
## [Sandcastle v0.21.0 adds resumable failed sessions, .env hardening and worktree locks](https://github.com/mattpocock/sandcastle/releases/tag/v0.21.0) ⭐️ 10.0/10

Sandcastle v0.21.0 now captures an agent's session to the host when a run fails, for example on a usage limit or idle timeout, and exposes `sessionId` and `sessionFilePath` on the error so the next run can resume it. The release also reads `.sandcastle/.env` only as a plain file, protects it from tampering by bind-mount sandboxes under the `head` branch strategy, and locks each branch's worktree to one run at a time. Developers who leave coding agents running unattended can continue interrupted work instead of starting over, and parallel runs on the same branch can no longer delete a worktree out from under each other. The `.env` hardening addresses symlink manipulation, a class of weakness that has recently been reported in other AI agent tools such as LangBot, Cursor and Docker Sandboxes. Runs now fail with a clear error if `.sandcastle/.env` is a symlink, has a second hard link, is not a regular file, or sits in a symlinked `.sandcastle` directory, while a second open of a locked branch fails at once and locks left by dead processes are cleared. Other changes include optional UTC timestamps in file logs, a Windows fix for `copyToWorktree`, enforced `onSandboxReady` hook timeouts in `createSandbox()`, a cap of at most 10 seconds on `git fetch` for reused worktrees, and a fix for `git worktree prune` in Docker or Podman sandboxes damaging the host's worktree records.

github · github-actions[bot] · Dec 28, 07:17

**Background**: Sandcastle is a TypeScript library by Matt Pocock that runs coding agents inside sandboxes so they can be left to work on their own. Git worktrees give each agent its own working directory and index while sharing one object store, which lets several agents work on the same repository without file-level conflicts. A symlink is a file that points to another path, so if a host-side tool follows one planted by sandboxed code, it may read or write files outside the intended workspace.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/mattpocock/sandcastle">mattpocock / sandcastle : Orchestrate sandboxed coding agents in...</a></li>
<li><a href="https://www.augmentcode.com/guides/git-worktrees-parallel-ai-agent-execution">How to Use Git Worktrees for Parallel AI Agent Execution</a></li>
<li><a href="https://alcybr.com/blog/langbot-symlink-following-vulnerability-enables-sandbox-escape">LangBot symlink -following vulnerability enables sandbox escape</a></li>

</ul>
</details>

**Tags**: `#sandcastle`, `#coding-agents`, `#sandboxing`, `#agent-security`, `#git-worktrees`

---

<a id="item-2"></a>
## [FastAPI adds MCP tool support powered by FastMCP](https://fastapi.tiangolo.com/tutorial/mcp/) ⭐️ 7.0/10

FastAPI now supports exposing Model Context Protocol (MCP) tools through FastMCP, and its official tutorial has a page dedicated to the feature. According to one commenter who checked their own code, the release packages FastMCP as a dependency of FastAPI rather than introducing a new MCP implementation. Python developers who already build APIs with FastAPI can now offer tools directly to AI agents from within the same framework. It also raises the security stakes, because teams may wrongly assume that their existing FastAPI authentication protects those tools. The docs, as quoted by a commenter, warn that FastAPI dependencies, including global ones, do not apply to MCP tools, so requiring authentication on GET /items/{item}/stock still leaves the get_stock tool open to MCP clients. They also caution that a parameter declared only with FastAPI's Depends(), such as one that gets the current user, could be exposed by FastMCP as an argument the client can supply.

hackernews · tiangolo · Dec 28, 12:43 · [Discussion](https://news.ycombinator.com/item?id=51086720)

**Background**: The Model Context Protocol, introduced by Anthropic, is a standardized way for AI models to connect to external tools and data, letting servers expose tools that models can invoke to query databases, call APIs or run computations. FastMCP is a Python framework that turns functions into MCP tools and handles schema generation, validation, transport and authentication; its 1.0 version was incorporated into the official MCP Python SDK in 2024. FastAPI is a Python web framework whose dependency injection system, used through Depends, is a common way to add authentication and authorization to API endpoints.

<details><summary>References</summary>
<ul>
<li><a href="https://modelcontextprotocol.io/specification/2025-06-18/server/tools">Tools - Model Context Protocol</a></li>
<li><a href="https://pypi.org/project/fastmcp/">fastmcp · PyPI</a></li>
<li><a href="https://www.propelauth.com/post/fastapi-auth-with-dependency-injection">FastAPI Auth with Dependency Injection | PropelAuth</a></li>

</ul>
</details>

**Discussion**: Commenters welcomed the release, but security dominated the discussion: one highlighted the documented dependency caveats as an easy trap, another argued that agents should receive short-lived, tightly scoped credentials instead of long-lived tokens, and a third hoped for the browser-based WebMCP as a safer alternative. Others questioned how MCP tools differ from a documented REST endpoint, or noted that existing FastAPI and FastMCP users who are up to date have little to change.

**Tags**: `#MCP`, `#FastAPI`, `#FastMCP`, `#agent security`, `#Python`

---


## Also released

- [home-assistant/core released 2026.12.4](https://github.com/home-assistant/core/releases/tag/2026.12.4) · Dec 28