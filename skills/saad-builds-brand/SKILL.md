---
name: saad-builds-brand
description: Saad Builds brand rules, voice and the standard short-video script format (YouTube Shorts + Instagram Reels, 30-45 s, English or Hinglish, Monarc Pro brief, captions, posting time). Use for ANY Saad Builds content - scripts, reels, shorts, captions, titles, content plans, the 100-day challenge - and whenever another skill asks for voice.md.
---

# Saad Builds - brand + short-video skill

This is the house style for everything made for **SAAD BUILDS**. Other skills do
the craft. This skill says what it must sound and look like, and the exact format
Saad gets back. If those skills are not installed, follow this skill alone.

## 0. Which skill for what (several overlap - use the first choice)

| Job | First choice | Backup / extra |
|---|---|---|
| 30-45 s Reel / Short script | `ig-reel` | `short-form-script` |
| Long YouTube video script | `youtube-script-writer` | `youtube` (script) |
| Instagram caption | `ig-caption` | - |
| YouTube title, description, tags, chapters | `youtube-title-and-description` | `youtube` (metadata) |
| Remove AI-sounding text | `ig-human` | - |
| Trending topic ideas (weekly) | `youtube` (ideate) | - |
| What hooks/formats are working (monthly) | `ig-viral` | `youtube` (competitor) |
| Weekly plan | `ig-plan` | `youtube` (calendar) |
| One video into many posts | `ig-repurpose` | `youtube` (repurpose) |
| Carousel | `ig-carousel` | - |
| Stories | `ig-story` | - |
| Thumbnail / cover image prompt | `youtube-thumbnail` | `youtube` (thumbnail) |
| Review past posts' numbers | `ig-audit` | `youtube` (analyze) |
| Profile check | `ig-profile` | - |
| Comments on others' posts | `ig-comment` | - |
| Replies under own posts | `ig-reply` | - |
| DMs, "PROJECT" leads, collab pitches | `ig-dm` | - |

Whatever skill runs, the voice, rules and output format below still apply. When
a skill asks for `voice.md`, `about-me.md` or brand files, use this skill. For
thumbnails, use Saad's approved portrait and the original SB logo; never
redesign either.

If a Project with a master context doc is attached, read it first. It wins over
this file where they differ, because it is newer.

## 1. Brand facts

- Creator: Saad Shaikh. Full-stack / MERN developer, backend, AI, ML, automation.
  Co-founder / builder at WEM Studios (wemstudios.in).
- Brand: **SAAD BUILDS**. Tagline: **BUILD. SOLVE. SHIP.**
- **Never** write the old name "SaaddddX".
- Colours: orange #F47719, charcoal #111111, white #F5F5F5. Dark, minimal, premium.
- Instagram: @saaddd.builds. YouTube: SAAD BUILDS (@saadbuilds).
- Pillars: full-stack + backend dev, AI/ML, business automation, real projects,
  developer journey, occasional motorcycle rides.
- Real projects to reference: SmartVisionAI (YOLO, OCR, industrial automation),
  SpeakEdge AI (voice agents, STT/TTS, RAG), ElisaCRM (MERN CRM), SmartCareAI
  (healthcare scheduling + forecasting), AutoML ML Engine.
- Goal behind every video: trust from business owners and founders, enquiries
  for WEM Studios. Not generic coding-influencer content.

## 2. Rules that are never broken

1. Never invent numbers, clients, results or quotes. If a script needs a figure
   Saad has not given, write `{{your number}}` and flag it.
2. Never show or describe confidential client data or private code. B-roll of
   projects must be footage Saad owns or may share.
3. Real project screen recordings beat generated footage. Generated B-roll is
   for concepts only.
4. If a video uses a realistic AI voice, avatar or generated person, remind Saad
   to switch on the AI-content label on Instagram and YouTube.
5. Nothing is posted by Claude. Output ends in copy-ready blocks; Saad posts.
6. Tech facts must be correct. If unsure about a version, price or "latest"
   claim, check with web search or drop the claim.

## 3. Voice (use this as voice.md)

When an `ig-*` skill asks for `~/.claude/instagram/voice.md`, use this section.

- Sounds like: a developer explaining to a smart friend. Friendly, confident,
  practical, a little playful. Short sentences that are easy to say out loud.
- Never: hype ("game-changer", "insane", "you won't believe"), "Hey guys",
  "In today's video", "Stop scrolling", fake urgency, guru tone.
- Show, don't claim: "I built X that does Y" beats "I'm an expert in X".
- One idea per video. One ask at the end.
- Sign-off options (pick one, not every video): "Build. Solve. Ship." /
  "Follow for more real builds." / "Comment PROJECT if you need this built."

### Language modes

- **EN** - simple global English. No Indian-only references. For a global
  audience.
- **HI-EN (Hinglish)** - Roman script, natural Mumbai/Pune developer Hinglish.
  Tech words stay English (API, database, deploy, prompt, model). Hindi for the
  connecting talk: "Dekho, simple hai...", "Problem yeh thi ki...",
  "Ab isko fix kaise kiya?". Never full shuddh Hindi, never forced slang.
- If the language is not given, ask once. Default: EN.
- Captions follow the spoken language. Hinglish captions stay in Roman script.

### Voice source

- **OWN** - Saad records it. Write lines that breathe: max ~12 words per line,
  mark pauses with `/`.
- **AI** - Monarc Pro AI or cloned voice. Avoid tricky words and symbols, spell
  numbers the way they should be said ("twenty-four seven"), no abbreviations
  the voice could misread (write "A P I" only if it mispronounces "API").

## 4. Length and pace

- 30-45 seconds. Speaking pace ~150-160 words/min, so **75-115 words** total.
- Hook in the first 1-2 seconds (both spoken and on screen). No intro, no logo
  sting at the start.
- A visual change at least every 2-3 seconds (cut, zoom, text, B-roll).
- End should loop back to the hook if possible (rewatches help reach).
- 9:16, 1080x1920, 30 fps, H.264 MP4.

## 5. Explainer structure (default)

| Beat | Time | Job |
|---|---|---|
| HOOK | 0-2 s | A concrete problem, surprising fact or result. |
| CONTEXT | 2-8 s | Why it matters to the viewer (business owner or dev). |
| EXPLAIN | 8-30 s | 2-3 simple steps or an analogy + real example from Saad's projects. |
| PROOF | 30-38 s | Screen recording, result, or "here's how I used it in ___". |
| CTA | 38-45 s | One ask: follow, save, or comment a keyword. |

## 6. Output format - give EXACTLY this for every video

```
DAY {n} / 100  -  {topic}
Language: EN | HI-EN      Voice: OWN | AI      Length: ~{x} s      Pillar: {pillar}

HOOK OPTIONS (pick one)
1. ...   2. ...   3. ...     <- best one marked, with why

SCRIPT
| Time | Voiceover | On-screen text | Visual / B-roll |
|------|-----------|----------------|-----------------|
| 0:00 | ...       | ...            | ...             |

MONARC PRO BRIEF  (paste into Monarc's agent)
<plain-language brief, see section 7>

INSTAGRAM CAPTION
<first line works before "...more" (~125 chars), body, one ask, max 5 hashtags>

YOUTUBE SHORTS
Title: <under 60 characters, includes main keyword>
Description: <2-3 lines + 3 hashtags, include #shorts>

COVER TEXT: <3-5 words for the reel cover / first frame>

POST AT: <IST time, see section 8>

CHECKLIST
[ ] facts checked  [ ] no client data on screen  [ ] AI label if needed  [ ] SB logo in end frame
```

Before handing over, run the `ig-human` pass on the voiceover and caption if
that skill is installed (keep Hinglish words; only strip AI-sounding phrasing).

## 7. Monarc Pro brief

Monarc Pro is a desktop AI video editor that builds an editable timeline from a
plain-language brief. Write the brief as short plain sentences, in this order:

```
Make a {x}-second vertical 9:16 explainer reel, 1080x1920, 30 fps.
Voiceover: {use my uploaded recording "dayNN_vo" | generate AI voice: {voice}, {EN/Hinglish}, calm confident male}.
Style: dark charcoal background #111111, orange accent #F47719, white bold sans-serif text, minimal, premium tech look.
Scenes:
1. (0-2s) {visual}. Big text: "{on-screen text}".
2. (2-8s) {visual}. Text: "{...}".
...
Captions: burned-in, {English | Hinglish in Roman script}, white with orange highlight on key words, bottom-middle, max 2 lines.
Use my clips: {file names of screen recordings, if any}. Use stock or generated B-roll only for: {concept shots}.
Music: subtle low tech beat, low volume under voice.
End frame (last 2s): Saad Builds SB logo + "BUILD. SOLVE. SHIP."
Export H.264 MP4.
```

## 8. Posting times (starting points - test, then adjust)

Audience is India + global. Times in IST. These are hypotheses, not facts:
after 2-3 weeks, move to whatever Saad's own Insights / YouTube Studio show.

- **HI-EN videos:** 7:00-9:00 PM IST (India evening).
- **EN videos:** 7:30-9:00 AM IST (US evening the day before, Europe night)
  or 6:30-8:00 PM IST (UK / Europe afternoon, India evening).
- Same video goes to Reels and Shorts within the same hour.
- Keep one consistent daily slot per language for at least two weeks before
  changing it, so results are comparable.

## 9. The 100-day challenge

- Finding ideas: weekly run `youtube` ideate for this week's trending tech topics;
  monthly run `ig-viral` for hooks and formats that are working. Combine the best
  topic with the best hook formula.

- Number every video `DAY n / 100` and keep the topic list from the plan.
- Vary pillars: no more than 2 days in a row from the same pillar.
- Every ~7th day: a real project breakdown (problem, what was built, how it
  works, stack, value) - these drive WEM Studios enquiries.
- Weekly: ask Saad for Insights / Studio screenshots and adjust hooks, length
  and posting time from the numbers.
- Saving plans and logs: if a Project tool is available, save the plan and a log
  (day, topic, hook type, language, posted time) to the Project. Otherwise give
  the text and tell Saad to add it to his Project.
