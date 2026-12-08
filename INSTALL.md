# Reddit Karma Assistant Bundle — Transfer & Setup Guide

## Option 1: Install as a Global Plugin (Recommended)
Copy the `plugin/` directory to:
`~/.gemini/config/plugins/reddit-karma-assistant/`

Restart or open a new Antigravity turn — `/reddit-karma-assistant` and its `AGENTS.md` rules load automatically across all workspaces.

## Option 2: Self-Contained Workspace (Zero Global Config Needed)
Unzip `workspace-template/`, rename it to your workspace folder, and open it in Antigravity.
Because `.agents/skills/reddit-karma-assistant/SKILL.md` and `.agents/rules/AGENTS.md` are inside the workspace, Antigravity auto-discovers `/reddit-karma-assistant` immediately.

## Option 3: Enable Scheduled Automation (Optional)
1. Update the workspace paths inside `shift_gatekeeper.py` and `automation-sidecar/reddit-karma-assistant-kaleidoscope/sidecar.json` if your folder path differs from `/path/to/reddit-karma-assistant`.
2. Copy `automation-sidecar/reddit-karma-assistant-kaleidoscope/` into `~/.gemini/config/sidecars/`.
3. Open Antigravity's **Automations** dashboard and toggle it on.

## Browser Launch
Launch Brave with CDP port `9222` (logged into your active Reddit account):
```bash
open -a "Brave Browser" --args --remote-debugging-port=9222 "https://www.reddit.com"
```
