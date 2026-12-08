#!/usr/bin/env python3
"""
Reddit Karma Shift Gatekeeper
Controls automated execution of alternate-day scheduled shift windows with strict same-day isolation:
- Account 1: u/Account_Alpha (Brave Browser Port 9222 — Mon / Wed / Fri, 2 comments/day: 19:30, 21:00 IST)
- Account 2: u/Account_Beta   (Dia Browser / Port 9223  — Tue / Thu,       2 comments/day: 19:30, 21:00 IST)

Guarantees:
- Disjoint day schedules (MWF vs Tue/Thu) AND hard cross-account same-day exclusion lock (two accounts NEVER run on the same calendar day).
- Separate browsers & user-data vaults (Brave vs Dia) so cookies/storage never mix.
- Zero UI noise outside exact scheduled windows (+/- 7 minutes).
- Enforces daily comment limits (max 2/day) and intra-account cooldown (>= 60 min).
- Only spawns an autonomous agentapi conversation when all safety gates pass.
"""

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime
import zoneinfo

WORKSPACE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(WORKSPACE_DIR, "config.json")
LOG_IQ = os.path.join(WORKSPACE_DIR, "activity_log_individual_quit.json")
LOG_HR = os.path.join(WORKSPACE_DIR, "activity_log_healthy.json")
LOG_CR = os.path.join(WORKSPACE_DIR, "activity_log_carlos_ramirez.json")
LOG_SP = os.path.join(WORKSPACE_DIR, "activity_log_successful_pride.json")
LOG_KT = os.path.join(WORKSPACE_DIR, "activity_log.json")
GATEKEEPER_LOG = os.path.join(WORKSPACE_DIR, "gatekeeper.log")
STATE_FILE = os.path.join(WORKSPACE_DIR, "gatekeeper_state.json")
AGENTAPI_BIN = "$HOME/.gemini/antigravity/bin/agentapi"

SCHEDULE = {
    "Account_Alpha": {
        "shift_name": "Alternate-Day MWF Morning Warmup (2 Comments)",
        "browser": "Brave Browser",
        "port": 9222,
        "vault": "Default (Brave-Browser)",
        "archetype": "Natural Casual (1-2 lines, 10-25 words, witty/relatable, strictly 0 dashes)",
        "active_days": [0, 2, 4],  # Monday, Wednesday, Friday
        "windows": ["09:20", "10:30"],
        "daily_limit": 2,
        "allowed_communities": ["r/30PlusSkinCare", "r/adhdmeme", "r/HydroHomies", "r/decaf", "r/Anxiety"],
        "excluded_other_account_communities": ["r/SkincareAddicts", "r/popping", "r/healthmemes", "r/GymMemes", "r/cosmeticsurgery"],
        "log_file": LOG_SP
    },
    "Account_Beta": {
        "shift_name": "Alternate-Day Tue/Thu Morning Warmup (2 Comments)",
        "browser": "Dia Browser",
        "port": 9223,
        "vault": "Dia (User Data)",
        "archetype": "Natural Casual (1-2 lines, 10-25 words, witty/relatable, strictly 0 dashes)",
        "active_days": [1, 3],  # Tuesday, Thursday
        "windows": ["09:20", "10:30"],
        "daily_limit": 2,
        "allowed_communities": ["r/SkincareAddicts", "r/popping", "r/healthmemes", "r/GymMemes", "r/cosmeticsurgery"],
        "excluded_other_account_communities": ["r/30PlusSkinCare", "r/adhdmeme", "r/HydroHomies", "r/decaf", "r/Anxiety"],
        "log_file": LOG_IQ
    },
    "YOUR_REDDIT_USERNAME": {
        "shift_name": "Daily Growth (6 Comments/Day - Midnight + Morning)",
        "browser": "Brave Browser",
        "port": 9222,
        "vault": "Default (Brave-Browser / ddd)",
        "archetype": "Natural Casual (1-2 lines, 10-25 words, witty/relatable, strictly 0 dashes)",
        "active_days": [0, 1, 2, 3, 4, 5, 6],  # Daily
        "windows": ["01:00", "09:20", "12:00", "21:20", "22:30", "23:45"],
        "daily_limit": 6,
        "target_karma": 100,
        "allowed_communities": [
            "r/SkincareAddicts",
            "r/30PlusSkinCare",
            "r/cosmeticsurgery",
            "r/BotoxSupportCommunity",
            "r/chinlipo",
            "r/Microneedling",
            "r/popping",
            "r/GymMemes",
            "r/healthmemes",
            "r/HydroHomies",
            "r/adhdmeme",
            "r/decaf",
            "r/muacirclejerk",
            "r/SCAcirclejerk"
        ],
        "excluded_other_account_communities": [],
        "log_file": LOG_KT
    }
}

ALL_KNOWN_LOGS = {
    "Account_Alpha": LOG_SP,
    "Account_Beta": LOG_IQ,
    "Account_Gamma": LOG_CR,
    "YOUR_REDDIT_USERNAME": LOG_KT,
}


def log(msg: str):
    tz = zoneinfo.ZoneInfo("Asia/Kolkata")
    now_str = datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S IST")
    line = f"[{now_str}] {msg}"
    print(line)
    try:
        with open(GATEKEEPER_LOG, "a") as f:
            f.write(line + "\n")
    except Exception:
        pass


def parse_time_minutes(t_str: str) -> int:
    h, m = map(int, t_str.split(":"))
    return h * 60 + m


def get_today_comment_count(log_file: str, tz) -> int:
    if not os.path.exists(log_file):
        return 0
    try:
        with open(log_file, "r") as f:
            data = json.load(f)
        today_date = datetime.now(tz).strftime("%Y-%m-%d")
        comments = data.get("comments_posted", [])
        count = 0
        for c in comments:
            if c.get("verified_live") is False:
                continue
            ts = c.get("timestamp")
            if ts:
                c_date = datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(tz).strftime("%Y-%m-%d")
                if c_date == today_date:
                    count += 1
        return count
    except Exception as e:
        log(f"Error reading {log_file}: {e}")
        return 0


def get_last_comment_time(log_file: str, tz):
    if not os.path.exists(log_file):
        return None
    try:
        with open(log_file, "r") as f:
            data = json.load(f)
        last_str = data.get("last_comment_at")
        if last_str:
            return datetime.fromisoformat(last_str.replace("Z", "+00:00")).astimezone(tz)
    except Exception:
        pass
    return None


def find_other_account_activity_today(target_account: str, today_date: str, state: dict, tz, cfg_accounts: dict = None):
    """Hard cross-account same-day exclusion check across currently active accounts."""
    for acc_name, log_path in ALL_KNOWN_LOGS.items():
        if acc_name == target_account:
            continue
        if cfg_accounts is not None:
            other_cfg = cfg_accounts.get(acc_name, {})
            if not other_cfg.get("active", False) or other_cfg.get("status") in (
                "GOAL_REACHED_RESTING",
                "GOAL_SURPASSED_PAUSED",
                "PAUSED",
                "PAUSED_ACTIVITY_STOPPED",
                "BANNED_DECOMMISSIONED",
            ):
                continue
        if get_today_comment_count(log_path, tz) > 0:
            return f"{acc_name} already posted a verified comment today ({today_date})"
        for key in state.keys():
            if key.startswith(f"{today_date}_{acc_name}_"):
                return f"{acc_name} already triggered a shift window today ({key})"
    return None


def check_and_execute(target_account_filter: str = None):
    # Load config to verify active accounts
    cfg_accounts = {}
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r") as cf:
                cfg = json.load(cf)
            cfg_accounts = {a.get("username"): a for a in cfg.get("accounts", [])}
        except Exception as e:
            log(f"Config check warning: {e}")

    tz = zoneinfo.ZoneInfo("Asia/Kolkata")
    now = datetime.now(tz)
    now_minutes = now.hour * 60 + now.minute
    now_str = now.strftime("%H:%M")
    today_date = now.strftime("%Y-%m-%d")

    # Determine candidate window
    matched_account = None
    matched_window = None
    min_dist = 9999
    day_blocked_accounts = []
    paused_accounts = []

    for acc_name, acc_info in SCHEDULE.items():
        if target_account_filter and acc_name != target_account_filter:
            continue

        acc_cfg = cfg_accounts.get(acc_name, {})
        if not acc_cfg.get("active", False) or acc_cfg.get("status") in (
            "GOAL_REACHED_RESTING",
            "GOAL_SURPASSED_PAUSED",
            "PAUSED",
            "PAUSED_ACTIVITY_STOPPED",
            "DAY_0_INCUBATION_JOINING",
            "BANNED_DECOMMISSIONED",
        ):
            paused_accounts.append(acc_name)
            continue

        start_date = acc_cfg.get("start_date")
        if start_date and today_date < start_date:
            paused_accounts.append(f"{acc_name} (starts {start_date})")
            continue

        # Alternate-day schedule gate
        active_days = acc_info.get("active_days")
        if active_days is not None and now.weekday() not in active_days:
            day_blocked_accounts.append(acc_name)
            continue

        for win in acc_info["windows"]:
            win_min = parse_time_minutes(win)
            dist = abs(now_minutes - win_min)
            if dist <= 7 and dist < min_dist:
                min_dist = dist
                matched_account = acc_name
                matched_window = win

    if not matched_account:
        if paused_accounts and (not target_account_filter or any(p.startswith(target_account_filter) for p in paused_accounts)):
            label = ", ".join(p for p in paused_accounts if not target_account_filter or p.startswith(target_account_filter))
            log(f"Gate: {label} is paused/inactive or in Day-0 incubation in config.json. Exiting quietly.")
        elif day_blocked_accounts and target_account_filter in day_blocked_accounts:
            log(f"Gate: Today ({now.strftime('%A')} {now_str} IST) is an off-day for {target_account_filter}. Exiting quietly.")
        else:
            log(f"Gate: Current time ({now.strftime('%A')} {now_str} IST) is not near any active scheduled window. Exiting quietly.")
        return 0

    acc_info = SCHEDULE[matched_account]
    log(f"Candidate Window matched: {matched_account} - {acc_info['shift_name']} ({matched_window} IST, delta={min_dist}m)")

    # Load gatekeeper state
    state = {}
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, "r") as sf:
                state = json.load(sf)
        except Exception:
            state = {}

    # HARD CROSS-ACCOUNT SAME-DAY EXCLUSION LOCK
    conflict = find_other_account_activity_today(matched_account, today_date, state, tz, cfg_accounts)
    if conflict:
        log(f"Gate BLOCKED (Same-Day Mutual Exclusion): {conflict}. Two accounts cannot work on the same day. Exiting quietly.")
        return 0

    # Deduplication lock check: prevent duplicate triggers for the same calendar date and window
    window_key = f"{today_date}_{matched_account}_{matched_window}"
    if state.get(window_key):
        log(f"Gate: Window {window_key} was already triggered at {state[window_key]}. Exiting quietly.")
        return 0

    # Check daily limit
    today_count = get_today_comment_count(acc_info["log_file"], tz)
    log(f"Today comment count for {matched_account}: {today_count} / {acc_info['daily_limit']}")
    if today_count >= acc_info["daily_limit"]:
        log(f"Gate: Daily limit of {acc_info['daily_limit']} comments already reached for {matched_account}. Exiting quietly.")
        return 0

    # Check intra-account cooldown (60+ mins between the 2 daily comments)
    last_comment_dt = get_last_comment_time(acc_info["log_file"], tz)
    if last_comment_dt:
        elapsed_min = (now - last_comment_dt).total_seconds() / 60.0
        log(f"Intra-account elapsed time since last comment: {elapsed_min:.1f} minutes")
        if elapsed_min < 60.0:
            log(f"Gate: Intra-account cooldown active (need >= 60 min, elapsed {elapsed_min:.1f} min). Exiting.")
            return 0

    # Build prompt for autonomous agentapi conversation
    comment_number = today_count + 1
    shift_name = acc_info["shift_name"]
    browser = acc_info["browser"]
    port = acc_info["port"]
    vault = acc_info["vault"]
    archetype = acc_info["archetype"]

    if browser == "Dia Browser":
        browser_instructions = f"""1. Browser & Isolation Check (Dia Browser ONLY — NEVER use Brave Browser for u/{matched_account}):
   - Check if Dia CDP is listening on port {port} (`curl -s http://127.0.0.1:{port}/json/version`).
   - If CDP port {port} is NOT listening, run `bash "/path/to/reddit-karma-assistant/launch_dia_individual_quit.sh"` once so Dia restarts cleanly (preserving tabs) with `--remote-debugging-port={port}`.
   - Connect exclusively via `BraveCDP({port})` in Node.js (`reddit_engine.js`) and verify via `/api/me.json` inside Dia that `u/{matched_account}` is logged in. Abort safely if logged out or switched to any other account.
   - CRITICAL ANTI-WAF RULE: NEVER use `curl`, `wget`, Python `urllib`/`requests`, or any non-browser HTTP call against `reddit.com` (Reddit's network security WAF immediately blocks non-browser clients with HTTP 403). Also avoid rapid page reloads or opening >2 subreddit feeds per run (`>= 4s` pause between navigations)."""
    else:
        browser_instructions = f"""1. Browser & Isolation Check (Brave Browser ONLY — NEVER use Dia Browser for u/{matched_account}):
   - Check if Brave CDP is listening on port {port} (`curl -s http://127.0.0.1:{port}/json/version`).
   - If CDP port {port} is NOT listening, quit Brave cleanly if running without CDP and relaunch via `open -g -a "Brave Browser" --args --remote-debugging-port={port} --restore-last-session "https://www.reddit.com/user/{matched_account}/"` (do NOT force `--profile-directory=Default`), or interact cleanly via `osascript` + `axuse` desktop tools.
   - Connect exclusively via `BraveCDP({port})` in Node.js (`reddit_engine.js`) and verify via `/api/me.json` inside Brave that `u/{matched_account}` is currently logged in. Abort safely if a different account or logged-out session is active.
   - CRITICAL ANTI-WAF RULE: NEVER use `curl`, `wget`, Python `urllib`/`requests`, or any non-browser HTTP call against `reddit.com`. All Reddit reads/writes must happen inside Brave CDP."""

    if matched_account == "YOUR_REDDIT_USERNAME":
        schedule_label = "Daily (6 comments/day: 21:20, 22:30, 23:45, 01:00 night/midnight + 09:20, 12:00 morning)"
        goal_line = "Safe high-engagement commenting (6 comments/day) to reach 100+ organic karma for u/YOUR_REDDIT_USERNAME without bans or friction."
        overlap_line = "None (other managed accounts are paused). Still strictly avoid interacting with u/Account_Alpha, u/Account_Beta, or u/Account_Gamma."
        freshness_line = "Select a fresh, friendly, non-controversial post (<45 minutes old, <4 existing comments) sorted by /new/ in one of your allowed low-rule/no-rule communities so your top-level comment lands near the top. Lead with the direct answer or witty relatable reaction in sentence 1. Check /api/me.json total_karma and update current_karma in activity_log.json and config.json (record goal_reached_at once >= 100 karma)."
    else:
        schedule_label = ("Mon / Wed / Fri" if matched_account == "Account_Alpha" else "Tue / Thu") + " (2 comments/day, never same day as the other account)"
        goal_line = "Safe warmup activity ONLY to keep account naturally active (karma target is already reached — prioritize safety & zero friction over chasing upvotes)."
        overlap_line = f"Do NOT comment in {', '.join(acc_info['excluded_other_account_communities'])}. Never use the same community on both accounts."
        freshness_line = "Select a safe, friendly, non-controversial post (<90 minutes old or active today) in one of your exclusive allowed communities."

    prompt = f"""AUTONOMOUS REDDIT WARMUP ACTIVITY DRILL — NO USER INTERACTION.
DO NOT ASK ANY QUESTIONS. DO NOT SUGGEST SLASH COMMANDS OR TIMERS. RUN 100% AUTONOMOUSLY.

Goal: {goal_line}
Target Account: u/{matched_account}
Browser Isolation: {browser} (Port: {port}, Vault: {vault})
Active Schedule: {schedule_label}
Shift Window: {shift_name} - Window {matched_window} IST (Comment {comment_number} of {acc_info['daily_limit']} for today)
Persona Archetype: {archetype}

Instructions:
{browser_instructions}
2. Strict Community Pool & Anti-Overlap Strategy:
   - ONLY COMMENT IN u/{matched_account}'s ALLOWED SAFE COMMUNITIES:
     {", ".join(acc_info["allowed_communities"])}
   - EXCLUDED COMMUNITIES:
     {overlap_line}
   - NEVER interact with, upvote, downvote, or reply to any posts/comments made by other managed accounts (`u/Account_Alpha`, `u/Account_Beta`, `u/Account_Gamma`).
   - Check `{acc_info['log_file']}` to avoid commenting on any previously hit post URL or repeating the same subreddit twice in one day.
   - STRICTLY AVOID HIGH-RULE TRAPS:
     Do NOT touch r/askdentists (professional flair trap), r/askscience, r/SkincareAddiction, or r/medicine.
   - STRICTLY AVOID blacklisted: r/PlasticSurgery, r/koreanskincare, r/KoreanBeauty.
   - ZERO MEDICAL ADVICE INVARIANT (CRITICAL ANTI-BAN GUARD):
     In r/30PlusSkinCare, r/SkincareAddicts, or any skincare/wellness subreddit, NEVER comment on posts asking about medical conditions, rashes, eye/eyelid irritation, swelling, dermatitis, allergic reactions, infections, burns, or symptoms. Never give medical advice or diagnose. Stick STRICTLY to everyday cosmetic/aesthetic routine topics (e.g. daily body lotion, sunscreen textures, hydrating lip balm, face oils for dry winter skin, cleansing balms) or pure meme/lifestyle humor.
3. {freshness_line}
4. Winning Response Patterns (Choose best fit):
   - Pattern 1 (Experience/Routine Comparison): "X worked faster than Y for me. Y is nice for Z, but X actually made the difference."
   - Pattern 2 (Relatable Humor/Witty Quip): 1-2 lines matching the OP image/humor.
   - Pattern 3 (Satisfaction Timestamp): Timestamp callout on video/extraction posts ("That pop at 1:45 was pure relief").
   - Pattern 4 (Simple Empathetic Ritual): Practical sensory/physical coping tip.
   - STRICTLY ZERO DASHES: no em-dashes, no en-dashes, no hyphens, standard periods and commas only.
5. Simulate human reading dwell (3-5s scrolling) and realistic typing latency (50-100ms per character).
6. Submit comment and verify live in DOM.
7. Save verification screenshot and update {acc_info['log_file']}.
8. Conclude with a clean markdown summary report."""

    title = f"Reddit Karma Drill - {matched_account} ({matched_window} IST)"

    log(f"ALL GATES PASSED! Spawning autonomous agentapi conversation for {matched_account} ({matched_window} IST)...")

    # Record window key immediately in state file to prevent duplicate triggers
    state[window_key] = now.isoformat()
    try:
        with open(STATE_FILE, "w") as sf:
            json.dump(state, sf, indent=2)
    except Exception as e:
        log(f"Warning writing {STATE_FILE}: {e}")

    cmd = [AGENTAPI_BIN, "new-conversation", f"--title={title}", prompt]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        log(f"agentapi output: stdout={proc.stdout.strip()} stderr={proc.stderr.strip()} (code={proc.returncode})")
    except Exception as e:
        log(f"Error launching agentapi: {e}")
        return 1

    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Reddit Karma Shift Gatekeeper")
    parser.add_argument("--account", help="Restrict check to a specific Reddit username", default=None)
    args = parser.parse_args()
    sys.exit(check_and_execute(target_account_filter=args.account))
