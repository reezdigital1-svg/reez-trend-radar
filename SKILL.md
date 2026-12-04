---
name: trend-radar
description: Daily trend radar for motion graphics and AI video creators. Finds what is trending right now across Reddit, news and search, scores each trend for velocity, relevance and replicability, and turns the top picks into a concrete "post tomorrow" plan: hook, beat-synced 9:16 motion spec, title, description and tags. Use whenever the user asks what is trending, what they should post, for content ideas, a daily digest, or trend research for short-form video, even if they never mention motion graphics, Reddit or scoring.
---

# trend-radar

Turns "what should I post tomorrow?" into a researched, scored, ready-to-shoot
plan. The skill does not guess trends: it gathers fresh public signals, scores
them against a fixed rubric, and commits to three concrete video plans.

## Workflow (follow in order)

1. **Lock the niche and audience.** Ask only if missing: what the creator makes
   (motion graphics, AI video, SaaS demos...), their audience, and their brand
   angle. Default to motion graphics and AI video for creators and founders.
2. **Gather signals (last 24-72 hours).** Run `python scripts/fetch.py --out
   digest.json` to pull public, key-free sources into one digest (Reddit hot
   posts with velocity, Google News, Google Trends daily). If the script cannot
   reach the network, gather manually with web search using the source list in
   `references/sources.md`. Never invent a trend: every claim needs a source
   link and a timestamp.
3. **Score with the rubric in `references/scoring.md`.** Five factors, 1-5
   each: velocity, relevance, replicability, lifespan, audience fit. Show the
   table with scores and one-line reasons. Drop anything older than 72 hours
   unless it is accelerating.
4. **Commit to three picks**, one per lane: RIDE (hijack a fast-moving trend),
   TEACH (turn a trend into a how-to), CONTRARIAN (the take nobody is making).
   One idea per lane, no filler.
5. **Write the post plan for each pick** using `references/post-plan.md`: hook
   line, format (default 9:16 Short, 1080x1920, 60 fps), beat-synced motion
   spec (BPM, bars, what lands on which beat), CTA, and a metadata block
   (title under 60 chars, two-line description, 4-6 specific hashtags).
6. **Deliver one file.** Write `radar-YYYY-MM-DD.md` with the scored table,
   three plans, and the source links. Show it in full. Offer to build any plan
   as an actual video if the agent has a motion graphics pipeline available
   (for example beat-motion).

## Hard rules

- Fresh only: signals from the last 24-72 hours. Old trends need evidence they
  are accelerating, or they are out.
- Every trend line cites its source link and when it was observed.
- Scores are shown, not hidden: the user must be able to disagree with a number.
- Three plans, not ten. Depth beats breadth; each plan must be shootable
  tomorrow with one person and one pipeline.
- Never promise a trend will go viral. The radar improves odds of relevance,
  nothing more.
- Facts and numbers in video plans come only from the gathered sources; label
  anything illustrative as sample data on screen.

## Pitfalls

- Reddit velocity decays fast: a 2,000-upvote post from 40 hours ago is a worse
  signal than 200 upvotes from 3 hours ago. Trust the rubric, not raw counts.
- News headlines are not trends. A trend is something creators can respond to
  with a video within 24 hours.
- Do not stack all three picks on the same platform moment; spread them across
  the RIDE / TEACH / CONTRARIAN lanes.
- If two trends are near-identical, keep the one with the cleaner motion
  metaphor. This is a motion graphics radar, not a news digest.
