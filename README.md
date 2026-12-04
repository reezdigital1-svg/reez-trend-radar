# trend-radar

Daily trend radar for motion graphics and AI video creators: what's trending
today and what to post tomorrow.

A skill for AI agents (Claude, Claude Code, and other SKILL.md-compatible
agents). The agent gathers fresh public signals, scores them on a fixed
rubric, and produces a one-file daily radar with three ready-to-shoot video
plans — each with a hook, beat-synced motion spec, CTA and full metadata.

## What is inside

```
trend-radar/
  SKILL.md                    the workflow the agent follows
  scripts/fetch.py            public, key-free signal pull (Reddit, Google News, Google Trends)
  references/sources.md       source list with manual fallbacks
  references/scoring.md       the 5-factor rubric and the RIDE/TEACH/CONTRARIAN lanes
  references/post-plan.md     the post-plan template with the motion spec table
```

## Usage

Install the skill in your agent, then ask:

- "What's trending in motion graphics today?"
- "Build me tomorrow's posting plan"
- "Run the trend radar"

Or run the fetcher standalone:

```bash
python scripts/fetch.py --out digest.json --geo US --subs motiongraphics,AfterEffects
```

## Requirements

Python 3.8+ (standard library only). Network access for the fetch script; if
offline, the agent falls back to manual search.
