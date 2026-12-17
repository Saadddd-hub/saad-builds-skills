# Saad Builds Skills

Claude skills for **SAAD BUILDS** content: YouTube Shorts and Instagram Reels
explainers (30-45 s, English or Hinglish), built in Monarc Pro and posted by hand.

**BUILD. SOLVE. SHIP.**

## What's inside (19 skills)

**Always on:** `saad-builds-brand` - brand rules, voice (EN + Hinglish), the
script format, Monarc Pro brief, posting times, 100-day rules, and a
"which skill for what" guide. Saad Builds (own).

**Core - use every day**

| Skill | What it does | Source |
|---|---|---|
| `ig-reel` | Hooks from 26 formulas, hook scoring, timed beat sheet | instagram-agent-skill |
| `ig-caption` | Caption that works before "... more", hashtag check | instagram-agent-skill |
| `ig-human` | Removes AI-sounding phrasing, em dashes, hidden characters | instagram-agent-skill |
| `youtube-title-and-description` | YouTube titles, description, chapters, tags, pinned comment | pm-claude-skills |
| `youtube` | `/youtube ideate`, `shorts`, `metadata`, `seo`, `calendar`, `analyze` and more | claude-youtube (API scripts removed) |

**Planning and research**

| Skill | What it does | Source |
|---|---|---|
| `ig-plan` | Weekly content plan | instagram-agent-skill |
| `ig-viral` | Finds reels beating their own account's average, names the hook formula (monthly). Needs Claude in Chrome, or paste reel links + views | instagram-agent-skill |
| `ig-repurpose` | One long video or post into many short ones | instagram-agent-skill |
| `ig-audit` | Reviews your posted videos' numbers, what to do more of | instagram-agent-skill |
| `ig-profile` | Scores your profile out of 100 | instagram-agent-skill |

**Extra formats - use when needed**

| Skill | What it does | Source |
|---|---|---|
| `short-form-script` | Backup Reels/Shorts script writer | pm-claude-skills |
| `youtube-script-writer` | Long YouTube video scripts | pm-claude-skills |
| `youtube-thumbnail` | Thumbnail image prompt for Gemini from a title + your photo | social-media-skills (charlie947) |
| `ig-carousel` | Carousel / swipe posts | instagram-agent-skill |
| `ig-story` | Daily stories plan | instagram-agent-skill |

**Engagement and leads**

| Skill | What it does | Source |
|---|---|---|
| `ig-comment` | Comments on other people's posts | instagram-agent-skill |
| `ig-reply` | Replies under your own posts | instagram-agent-skill |
| `ig-dm` | DMs, "PROJECT" leads, collab pitches | instagram-agent-skill |

None of these skills post anything. Claude writes; Saad posts. Several skills
overlap on purpose; `saad-builds-brand` says which one to use first.

## Install in Claude (web / desktop chat)

1. Settings > Capabilities: turn on **Code execution and file creation**.
2. Get the ZIPs: download them from this repo's `dist/` folder, or build them
   (see "Build the ZIPs" below).
3. **Customize > Skills > + > Create skill > Upload a skill**, pick one ZIP,
   switch it on. Repeat for each ZIP.
4. Use them inside the **Content Create** Project so Claude also reads the
   master context.

## Install in Claude Code

```bash
git clone https://github.com/<your-username>/saad-builds-skills.git
# Windows (PowerShell)
Copy-Item -Recurse saad-builds-skills\skills\* $HOME\.claude\skills\
# Mac / Linux
cp -r saad-builds-skills/skills/* ~/.claude/skills/
```

Or as a plugin:

```
/plugin marketplace add <your-username>/saad-builds-skills
/plugin install saad-builds-skills@saad-builds-skills
```

## How to use

Ask in plain words inside the Project, for example:

- `Plan week 1 of my 100-day challenge`
- `Day 3: explain what an API is, Hinglish, 40 seconds, AI voice`
- `Make the caption and YouTube title for this script`
- `/youtube ideate: tech explainers, find trends from this week` for fresh ideas (weekly)
- `/ig-viral` to find which hooks and formats are working for tech creators (monthly)
- `/youtube shorts` or `/ig-reel` to call a skill directly

Every video comes back as: hook options, timed script table, Monarc Pro brief,
Instagram caption, YouTube title + description, cover text, posting time,
checklist.

## Add a new skill later

1. Copy `templates/new-skill/` to `skills/<new-name>/`.
2. Edit `SKILL.md`: set `name:` (lowercase-with-hyphens, same as the folder)
   and a clear `description:` that says when to use it.
3. Build its ZIP: `python scripts/package_skills.py <new-name>`.
4. Upload `dist/<new-name>.zip` in Claude, then commit and push.

To update a skill in Claude: change the files, rebuild its ZIP, delete the old
skill in Customize > Skills, upload the new ZIP.

## Build the ZIPs

Needs Python 3.

```bash
python scripts/package_skills.py           # every skill -> dist/
python scripts/package_skills.py ig-reel   # one skill
```

## Credits and licences

All third-party skills are MIT licensed. Each copied skill folder keeps its own
`LICENSE`, and copies are in `third_party_licenses/`.

- `ig-*` (13 skills): [instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill)
  by Jake Schincariol. Unchanged.
- `youtube`: [claude-youtube](https://github.com/AgriciDaniel/claude-youtube)
  by Daniel Agrici. Changed: removed the `execution/` API scripts and the
  `tools:` frontmatter list, added a "Live data" note so it works without API keys.
- `youtube-script-writer`, `youtube-title-and-description`, `short-form-script`:
  [pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) by Mohit Aggarwal. Unchanged.
- `youtube-thumbnail`: [social-media-skills](https://github.com/charlie947/social-media-skills)
  by Charlie Hills. Unchanged.
- `saad-builds-brand`, scripts and templates: Saad Builds, MIT (see `LICENSE`).
