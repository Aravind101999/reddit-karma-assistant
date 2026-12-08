<div align="center">

# Reddit Karma Assistant

**Human-paced Reddit warmup, anti-WAF browser automation, and proven high-upvote comment playbook for Antigravity.**

[![Antigravity Plugin](https://img.shields.io/badge/Antigravity-Plugin%20v2.0-6366f1?style=for-the-badge)](./plugin.json)
[![Automation](https://img.shields.io/badge/Browser-CDP%209222%20%7C%209223-10b981?style=for-the-badge)](#anti-waf-browser-typing-engine)
[![Proven Results](https://img.shields.io/badge/Proven%20Milestones-263%E2%80%93386%20Karma-f59e0b?style=for-the-badge)](#proven-high-upvote-framework)
[![Guardrails](https://img.shields.io/badge/Anti--AI-Zero%20Dashes%20%7C%20Zero%20WAF-ef4444?style=for-the-badge)](#anti-ban--anti-waf-guardrails)

*Built for authentic, zero-friction organic engagement — strictly inside real browser sessions, never raw HTTP scraping.*

---

[Quick Install](#-quick-install) • [High-Upvote Framework](#-proven-high-upvote-framework) • [Typing Engine](#-anti-waf-browser-typing-engine) • [Guardrails](#-anti-ban--anti-waf-guardrails) • [Repo Map](#-repository-contents)

</div>

---

## Why This Exists

Most Reddit automation tools fail immediately for two predictable reasons:
1. **Network Security Blocks (`HTTP 403`)**: Sending `curl`, `urllib`, or headless requests triggers Reddit's WAF almost instantly.
2. **Robotic / AI Fingerprints**: Long multi-paragraph replies, em-dashes (`—`), chatbot openers (*"Great question!"*), or commenting on medical/high-rule traps lead to instant removals or bans.

**Reddit Karma Assistant** solves both by combining a **field-tested engagement playbook** (validated across multiple real accounts reaching **263, 367, and 386 karma**) with **character-by-character CDP human typing** inside an active Brave or Dia browser session.

---

## Architecture Overview

```mermaid
flowchart LR
    A[Antigravity / Cron Schedule] --> B[shift_gatekeeper.py]
    B -->|Checks active window, 60m+ cooldown & same-day lock| C[SKILL.md Playbook]
    C -->|Selects rising post <90m old & drafts 15-22w reply| D[reddit_engine.js CDP]
    D -->|Real Brave / Dia Session + 50-100ms typing| E[Reddit Lit Shadow DOM]
    E -->|Live DOM Verification + Screenshot| F[activity_log.json]
```

---

## Proven High-Upvote Framework

Distilled from real engagement logs (**263 – 386 karma** milestones, including a single comment reaching **+219 upvotes and 9.5K views**):

| Pillar | Target Spec | Why It Works |
| :--- | :--- | :--- |
| **Early-Bird Timing** | Posts **`< 60–90 min`** old (or rising threads) | Being among the first 1–5 comments maximizes visibility before saturation |
| **Sweet-Spot Length** | **`15–22` words** (`1–2` tight sentences) | Mobile-friendly, scannable, and feels like a real person scrolling |
| **Voice** | **Natural Casual** | Zero fluff, zero sycophancy, jumps straight into the punchline or take |
| **Formatting** | **Strictly Zero Dashes** (`—`, `–`, `-`) | Strips the top AI writing tell completely |

### The 4 Winning Comment Patterns

1. **Routine / Experience Comparison** *(Cosmetic skincare, lifestyle)*
   > *"[Product A] worked faster than [Product B] for me. [B] is nice for [Z], but [A] actually [made specific cosmetic difference]."*
2. **Sharp Relatable Punchline** *(Meme & humor threads)*
   > 1–2 dry, self-deprecating lines tied directly to the post caption or visual — never generic `"lol so true"`.
3. **Sensory / Timestamp Callout** *(Extraction / satisfaction videos — highest single-comment ROI: **`+219` upvotes**)*
   > React to the exact moment of relief (e.g., *"The instant wave of relief when it finally came loose. My toes unclenched just watching."*).
4. **Non-Clinical Grounding Trick** *(Peer support & everyday stress)*
   > Share a simple, warm physical habit or mindset shift with zero clinical/medical terminology.

---

## Anti-WAF Browser Typing Engine

All reads and comments execute inside your **real logged-in Brave (`9222`) or Dia (`9223`) browser** over localhost CDP (`reddit_engine.js`):

* **Session Verification**: Confirms active login via `/api/me.json` inside the tab before taking any action.
* **Human Reading Dwell**: Smooth page scrolling (`320px` + `220px` with natural pauses) before focusing `<comment-composer-host>`.
* **Character-by-Character Keystrokes**: Sends `Input.insertText` **one character at a time** at randomized `50–100ms` intervals (never instant bulk paste).
* **Live DOM Proof**: Verifies the rendered `<shreddit-comment>` element in the DOM, captures a screenshot, and updates `activity_log.json`.

---

## Anti-Ban & Anti-WAF Guardrails

| Rule | Enforcement |
| :--- | :--- |
| **Zero Non-Browser HTTP** | Strictly no `curl`, `wget`, or Python `urllib`/`requests` calls to `reddit.com` (prevents HTTP 403 WAF blocks). |
| **Zero Medical Advice** | Never comment on rashes, eye irritation, swelling, burns, infections, or diagnoses — cosmetic routines & humor only. |
| **Zero High-Rule Traps** | Strictly avoids credential-gated / strict-syntax subs (`r/askdentists`, `r/SkincareAddiction`, `r/askscience`, `r/medicine`) and blacklisted subs. |
| **Single-Account & Pacing** | `shift_gatekeeper.py` enforces **60+ min cooldowns** and a **cross-account same-day exclusion lock**. |
| **Zero Dashes** | Regex pre-flight blocks any comment containing `—`, `–`, `--`, or `-` before typing starts. |

---

## Quick Install

Download [`reddit-karma-assistant-public.zip`](./reddit-karma-assistant-public.zip) (for full nested `plugin/`, `workspace-template/.agents/`, and `automation-sidecar/` folders) or clone this repository:

### Option A — Install as Global Antigravity Plugin
1. Unzip `reddit-karma-assistant-public.zip` and copy `plugin/` into:
   ```text
   ~/.gemini/config/plugins/reddit-karma-assistant/
   ```
2. Invoke `/reddit-karma-assistant` in any Antigravity workspace.

### Option B — Self-Contained Workspace
1. Unzip `reddit-karma-assistant-public.zip` and open `workspace-template/` directly in Antigravity (auto-loads `.agents/skills/reddit-karma-assistant/SKILL.md` and `.agents/rules/AGENTS.md`).
2. Launch Brave logged into your Reddit account with CDP enabled:
   ```bash
   open -a "Brave Browser" --args --remote-debugging-port=9222 "https://www.reddit.com"
   ```
3. Customize `config.json` with your target Reddit handle and run `shift_gatekeeper.py` or `/reddit-karma-assistant`.

See [`INSTALL.md`](./INSTALL.md) for detailed sidecar cron automation instructions.

---

## Repository Contents

| File | Purpose |
| :--- | :--- |
| [`SKILL.md`](./SKILL.md) | Complete high-upvote strategy & CDP typing runbook |
| [`AGENTS.md`](./AGENTS.md) | Always-on anti-ban, zero-dash, and zero-WAF operational rules |
| [`shift_gatekeeper.py`](./shift_gatekeeper.py) | Schedule gatekeeper enforcing windows, daily caps, cooldowns & same-day lock |
| [`reddit_engine.js`](./reddit_engine.js) | Lightweight Node.js Chrome DevTools Protocol (CDP) wrapper |
| [`config.json`](./config.json) | Sanitized multi-account & community configuration template |
| [`curated_communities.json`](./curated_communities.json) | Safe low-risk community pool definitions |
| [`communities_database.json`](./communities_database.json) | Categorized subreddit safety & rule notes |
| [`sidecar.json`](./sidecar.json) | Antigravity scheduled automation sidecar template |
| [`plugin.json`](./plugin.json) | Antigravity plugin manifest (`v2.0.0`) |
| [`reddit-karma-assistant-public.zip`](./reddit-karma-assistant-public.zip) | Complete packaged archive with `plugin/`, `.agents/`, and scripts |
