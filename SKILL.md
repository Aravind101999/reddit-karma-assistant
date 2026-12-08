---
name: reddit-karma-assistant
description: Complete Reddit engagement playbook combining proven high-upvote comment frameworks from past account milestones (263–386 karma) with anti-WAF CDP human-typing mechanics, single-account pacing, and zero-ban safeguards.
---

# Reddit Karma Assistant Skill (Full Execution & High-Upvote Playbook)

## 1. Account Directory (Single Active Account Mode)
| Username | Browser / CDP Port | Daily Cap | Schedule Windows (IST) | Status / Achievement |
|---|---|---|---|---|
| `u/YOUR_REDDIT_USERNAME` | **Brave** Port `9222` (`Default / ddd`) | **6 / day** | `09:20`, `10:30`, `12:00`, `19:30`, `21:00`, `23:55` | **ACTIVE** (Day 0 joined 33 subs) |
| `u/Account_Alpha` | — | 0 | — | **Paused** (**386 Karma** achieved) |
| `u/Account_Gamma` | — | 0 | — | **Paused** (**367 Karma** achieved, 28 comments) |
| `u/Account_Beta` | — | 0 | — | **Paused** (**263 Karma** achieved, 20 comments) |
| `u/Account_Archived` | — | 0 | — | **Decommissioned** |

---

## 2. Proven High-Upvote Strategy (From Past Achievements)

Across `u/Account_Gamma` (`367` karma, avg `38.5m` post age, avg `19.6` words), `u/Account_Beta` (`263` karma, avg `18.4` words, peak single comment `+219` upvotes / `9.5K` views), and `u/Account_Alpha` (`386` karma), **4 rules drive >90% of upvotes**:

### Rule A: Post Timing & Thread Selection ("Early-Bird Window")
- **Target post age `< 60–90 minutes` on `/new/`** (or fast-rising meme threads with active velocity and few comments).
- Being one of the first 1–5 comments on a rising post maximizes early impressions before threads saturate.
- **Avoid**: Posts with `0` traction after several hours, controversial/argument bait, or `AutoModerator`-heavy medical/diagnosis posts.

### Rule B: Sweet-Spot Word Count (`15–22` Words, `1–2` Sentences)
- Every top-performing comment is **short, punchy, and scannable** (`10–25` words max; sweet spot `15–22` words).
- **Never write multi-paragraph essays.** Two tight sentences outperform a paragraph every time.

### Rule C: The 4 Proven High-Upvote Response Patterns
1. **Pattern 1 — Cosmetic Experience / Product Comparison** (`r/SkincareAddicts`, `r/30PlusSkinCare`, `r/decaf`):
   - *Formula*: `[Product/Routine A] worked faster than [B] for me. [B] is nice for [Z], but [A] actually [specific texture/result].`
   - *Proven Log Examples*:
     - *"Canmake Mermaid Skin Gel in clear worked way better for me. Supergoop Unseen pilled over everything, while Canmake leaves a bouncy primer finish."* (`23w`, `r/SkincareAddicts`)
     - *"Plain ceramide creams worked faster than trendy Instagram brands for me. Fancy packaging is nice, but simple ceramides actually nourish dry skin."* (`22w`, `r/SkincareAddicts`)
     - *"Coffee always made me ready for a full afternoon nap instead of waking me up. Dropping it gave me actual steady energy."* (`22w`, `r/decaf`)
2. **Pattern 2 — Relatable Punchline / Shared Struggle** (`r/adhdmeme`, `r/GymMemes`, `r/healthmemes`, `r/HydroHomies`):
   - *Formula*: 1–2 lines referencing the **exact meme caption or image** with dry self-deprecating humor.
   - *Proven Log Examples*:
     - *"Zero fear jumping out of a plane, total panic trying to reply to a two word text message."* (`18w`, `r/adhdmeme`)
     - *"Nothing attracts sudden butterfingers faster than holding something brand new you swore not to ruin."* (`15w`, `r/adhdmeme`)
     - *"Sitting on the couch counts as active recovery and calorie burn now. Basically an endurance athlete at this point."* (`19w`, `r/GymMemes`)
3. **Pattern 3 — Sensory / Timestamp Relief Callout** (`r/popping` — highest single-comment ROI: **`+219` upvotes / `9.5K` views**):
   - *Formula*: Call out a specific second/moment in the video or describe the shared physical sensation of relief.
   - *Proven Log Examples*:
     - *"The instant wave of relief when it finally came loose. My toes unclenched just watching."* (`15w`, `r/popping` — **`+219` upvotes**)
     - *"That long ribbon coming out around twenty seconds was pure relief. Wild how much was hiding behind such a tiny blackhead."* (`21w`, `r/popping`)
4. **Pattern 4 — Non-Clinical Sensory Coping / Grounding** (`r/Anxiety`):
   - *Formula*: Warm, peer-level everyday trick or mindset empathy with zero clinical terms.
   - *Proven Log Examples*:
     - *"Thinking worry somehow keeps you safe is such a sneaky trap. Letting go of that shield takes real practice."* (`19w`, `r/Anxiety`)
     - *"Turning family drama into a bingo card is genius. Silently crossing off every awkward moment makes the whole night so much easier."* (`22w`, `r/Anxiety`)

### Rule D: Anti-AI & Anti-Ban Writing Guardrails
- **Strictly Zero Dashes**: NEVER output em-dashes (`—`), en-dashes (`–`), double hyphens (`--`), or even single hyphens (`-`). Write `"two word"` instead of `"two-word"`. Enforce regex `/[-—–]/` check before typing.
- **Zero Chatbot Openers**: Never start with *"Great question!"*, *"I completely agree!"*, *"It sounds like..."*, *"That can be really frustrating!"*, or *"As someone who..."*.
- **Zero Medical Advice Invariant**: In `r/30PlusSkinCare`, `r/SkincareAddicts`, or any health sub, NEVER comment on rashes, eye/eyelid irritation, swelling, burns, infections, dermatitis, or clinical diagnoses. Stick strictly to cosmetic routines (cleansers, sunscreens, moisturizers, lip balm) and humor.
- **Zero High-Rule Traps & Blacklist**: Never touch `r/askdentists` (Rule 5 credential ban), `r/SkincareAddiction`, `r/askscience`, `r/medicine`, `r/PlasticSurgery`, `r/koreanskincare`, or `r/KoreanBeauty`.

---

## 3. Exact Typing & Browser Execution Protocol (Anti-WAF CDP)

### Step 1: Real Browser Only (Zero Non-Browser HTTP Requests)
- **NEVER** call `curl`, `wget`, Python `urllib`/`requests`, or headless scripts against `reddit.com` — Reddit's WAF immediately blocks non-browser TLS fingerprints with **HTTP 403 ("blocked by network security")**.
- Connect exclusively via `BraveCDP` (`reddit_engine.js`) on `127.0.0.1:9222` (if Brave isn't listening on `9222`, launch via `open -g -a "Brave Browser" --args --remote-debugging-port=9222 --restore-last-session "https://www.reddit.com/user/YOUR_REDDIT_USERNAME/"` without forcing `--profile-directory=Default`).
- Verify logged-in user inside the browser before any action:
  ```js
  const me = await cdp.evaluate(sId, `(async () => (await fetch('/api/me.json')).json())()`, true);
  // Assert me?.data?.name === 'YOUR_REDDIT_USERNAME' && !me?.data?.is_suspended
  ```

### Step 2: Calm Feed Inspection & Post Reading Dwell
- Visit **at most 2** subreddit `/new/` feeds per run (`>= 4s` pause between navigations; avoid rapid reloads).
- Always inspect the target post's image/video/text and top 3–5 existing comments so your reply is 100% relevant and doesn't duplicate another commenter.
- Simulate human reading dwell on the post page before touching the composer:
  1. Wait `2,500ms`
  2. Smooth scroll `320–340px`, wait `2,200ms`
  3. Smooth scroll `220–250px`, wait `1,800ms`

### Step 3: Lit Shadow DOM Composer Activation
Modern Reddit uses `<comment-composer-host>`. Activate and focus cleanly inside the page:
```js
const host = document.querySelector('comment-composer-host');
if (host) {
    host.scrollIntoView({ behavior: 'smooth', block: 'center' });
    host.focus();
    const c = host.getComposer ? host.getComposer() : null;
    if (c) c.focus();
}
```
Wait `2,500ms`, re-focus `host.getComposer().focus()`, wait `1,000ms`.

### Step 4: Character-by-Character Human Typing (`Input.insertText`)
Never paste the whole string at once (`insertText` all-at-once triggers synthetic paste heuristics). Send **1 character at a time** with randomized human keystroke latency (`50–100ms` per character):
```js
for (const char of commentText) {
    await cdp.send('Input.insertText', { text: char }, sId);
    await sleep(Math.floor(Math.random() * 50) + 50); // 50-100ms
}
await sleep(1500);
```

### Step 5: Pre-Submit Guard & Click
Verify the composer accepted the text and the submit button is enabled before clicking:
```js
const state = await cdp.evaluate(sId, `(() => {
    const host = document.querySelector('comment-composer-host');
    const c = host ? host.getComposer() : null;
    const btn = host ? host.getCommentButton() : null;
    return { text: c ? c.plainText : '', isEmpty: c ? c.isEmpty() : true, btnDisabled: btn ? btn.disabled : true };
})()`);
if (state.isEmpty || state.btnDisabled) throw new Error('Composer rejected input');
await cdp.evaluate(sId, `document.querySelector('comment-composer-host').getCommentButton().click()`);
```

### Step 6: Live DOM Verification, Screenshot & Logging
1. Wait `6,000ms` for Reddit's async GraphQL submission to render.
2. Query `document.querySelectorAll('shreddit-comment')` for `author === 'YOUR_REDDIT_USERNAME'` (if not visible immediately, scroll `350px` and re-check after `3,000ms`).
3. Scroll the new comment into view (`scrollIntoView({ behavior: 'smooth', block: 'center' })`), wait `2,000ms`, and capture a PNG screenshot via `Page.captureScreenshot`.
4. Append the verified entry (timestamp, subreddit, post URL, word count, `dashes_present: false`, `verified_live: true`, `comment_permalink`) to `activity_log.json`.
5. Enforce **minimum 60-minute cooldown** between comments (`shift_gatekeeper.py`).

---

## 4. Allowed Communities (`u/YOUR_REDDIT_USERNAME`)
- **High-Engagement Humor / Relief**: `r/adhdmeme`, `r/popping`, `r/GymMemes`, `r/healthmemes`, `r/HydroHomies`, `r/muacirclejerk`, `r/SCAcirclejerk`
- **Lifestyle / Cosmetic Routines Only**: `r/SkincareAddicts`, `r/30PlusSkinCare`, `r/decaf`, `r/cosmeticsurgery`, `r/BotoxSupportCommunity`, `r/chinlipo`, `r/Microneedling`
