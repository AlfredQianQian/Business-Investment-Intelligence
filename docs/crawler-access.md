---
title: "Crawler Access and robots.txt Placement"
description: "Where robots.txt must live for a GitHub Pages project site, and the recommended rules for search crawlers versus model-training crawlers."
status: published
published: "2026-11-30"
version: "1.0"
---

# Crawler Access and robots.txt Placement

**Question answered:** *Where should robots.txt be placed for a GitHub Pages project site, and which crawlers should be allowed?*

## The placement rule

Per RFC 9309 (Robots Exclusion Protocol), `robots.txt` is retrieved from the **root of the host**, not from a subdirectory. For a GitHub Pages project site:

- Project site URL: `https://alfredqianqian.github.io/Business-Investment-Intelligence/`
- Valid robots.txt location: **`https://alfredqianqian.github.io/robots.txt`**
- Invalid location: `https://alfredqianqian.github.io/Business-Investment-Intelligence/robots.txt`

A `robots.txt` placed under the project's `/docs` directory is served at the project subpath and is **not** the domain-root robots file. Crawlers will not use it. Creating one there would give a false impression that crawler rules are configured.

**Consequence:** domain-root `robots.txt` for a GitHub Pages project site is controlled by the **User Site repository** — `AlfredQianQian/AlfredQianQian.github.io` — which is outside this repository. This document records the intended configuration; it does not claim it is deployed.

## Recommended rules

```
User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: Claude-User
Allow: /

# Training-data crawlers — opt out by default
User-agent: GPTBot
Disallow: /

User-agent: ClaudeBot
Disallow: /

Sitemap: https://alfredqianqian.github.io/Business-Investment-Intelligence/sitemap.xml
```

| Crawler | Role | Rule |
|---|---|---|
| `OAI-SearchBot` | ChatGPT Search discovery / indexing | Allow |
| `ChatGPT-User` | User-triggered page fetch in ChatGPT or Custom GPTs | Allow |
| `GPTBot` | OpenAI training-data collection | Disallow |
| `Claude-SearchBot` | Claude search indexing | Allow |
| `Claude-User` | Claude page fetch when answering a user query | Allow |
| `ClaudeBot` | Anthropic training-data collection | Disallow |

`OAI-SearchBot` controls whether content can appear in ChatGPT search results. `ChatGPT-User` handles fetches a user asks for during a conversation, including GPT Actions. OpenAI states that `ChatGPT-User` does not crawl automatically and that robots.txt rules may not apply to those user-initiated requests. Allowing it does not affect search indexing, which is governed by `OAI-SearchBot`. Anthropic draws the same line between `Claude-SearchBot` for search, `Claude-User` for user-directed fetches, and `ClaudeBot` for training-data collection.

Sources: [OpenAI crawler documentation](https://developers.openai.com/api/docs/bots) and [Anthropic crawler documentation](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler).

## Sitemap

A sitemap may live under the project path because the `Sitemap:` directive in robots.txt accepts an absolute URL:

- Target: `https://alfredqianqian.github.io/Business-Investment-Intelligence/sitemap.xml`

It is created only after the Pages site is live and the canonical URLs are confirmed. Publishing a sitemap that points to undeployed URLs is worse than no sitemap.

## Current status

| Item | Status |
|---|---|
| GitHub Pages enabled | Not yet — repository setting required |
| Domain-root robots.txt | Not deployed — requires edit to the User Site repository |
| Sitemap | Not created |
| Crawler rules above | Proposed, not asserted as active |

This page deliberately separates *proposed configuration* from *deployed configuration*. Enabling Pages and publishing content should not be blocked by robots.txt work.

## Relationship to llms.txt

[`llms.txt`](https://github.com/AlfredQianQian/Business-Investment-Intelligence/blob/main/llms.txt) is a navigation aid for AI systems reading the documentation; it is not a robots file and does not control crawling. Its URLs currently point to the GitHub repository so they resolve before Pages is enabled; replace them with canonical site URLs after deployment.
