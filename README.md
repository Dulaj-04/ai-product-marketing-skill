<img src="assets/banner.svg" alt="AI Product Marketing: the product is the hero. Light, sound and one idea." width="100%">

# AI product marketing

A Claude skill that directs product films made with AI, mainly in **Google Flow**. Give it a product and it returns an idea, a shot plan with sound, and a prompt ready to paste.

**Main focus:** films with no creator, where the product is the hero. Creator-style ads are covered too.

## Start here

| I want to | Open |
|---|---|
| Use the skill in Claude | [Download the zip](download/ai-product-marketing.zip) and upload it as a skill |
| See what the study taught | [What we learned](docs/what-we-learned.md) |
| Pick an idea | [Strategy index, 276 ideas](docs/strategy-index.md) |
| Know the best way to make a film for my product | [Production methods](ai-product-marketing/references/production-methods.md) |
| Join short clips into a longer film | [Long films](ai-product-marketing/references/long-films.md) |
| Read or paste everything at once | [Playbook](docs/playbook.md) |
| Check the evidence | [Research](research/README.md) |

Then ask Claude something like:

> Make me a film for this spa bottle, 9:16, no people. Give me three ideas first.

> What is the best way to make a video for this watch, and how long should it be?

## What is in the skill

| Guide | What it does |
|---|---|
| [SKILL.md](ai-product-marketing/SKILL.md) | Principles, workflow, timing, sound, Google Flow steps, ready prompts |
| [Production methods](ai-product-marketing/references/production-methods.md) | 16 ways to make the film, step by step, which suits which product, and how long it should be |
| [Senior direction](ai-product-marketing/references/senior-direction.md) | Lens, angle, light, colour, effects, how AI moves products |
| [Concept and continuity](ai-product-marketing/references/concept-and-continuity.md) | Testing ideas, connecting shots, planning every length |
| [Material events](ai-product-marketing/references/material-events.md) | One-action films, keeping product and set the same, music or no music |
| [Product rules and ranges](ai-product-marketing/references/product-rules-and-ranges.md) | What each product may do, when to reject a draft, sets of films, teasers |
| [Long films](ai-product-marketing/references/long-films.md) | Joining short clips, beat plans, two complete films |
| [Social versions](ai-product-marketing/references/social-versions.md) | TikTok, Instagram and Shorts, captions, tests, creator style |
| [Audience feedback](ai-product-marketing/references/audience-feedback.md) | What viewers complain about and praise, with fixes |
| [Modes](ai-product-marketing/references/modes.md), [14 to 136](ai-product-marketing/references/strategy-library.md), [137 to 228](ai-product-marketing/references/strategies-137-on.md) | The ideas in full. 229 to 276 are in the audience, concept, material and product rules guides above |
| [Prompt formulas](ai-product-marketing/references/prompt-formulas.md), [camera and motion](ai-product-marketing/references/camera-and-motion.md), [restrictions and checks](ai-product-marketing/references/negative-prompts-and-qa.md), [campaigns](ai-product-marketing/references/spec-ad-workflow.md) | The working tools for writing and fixing prompts |

## What stands behind it

| Evidence | Amount |
|---|---:|
| Videos viewed as still frames | about 5,900 |
| Product-only brand films tagged for angle, place, light and device | 1,560 |
| Clips checked from first to last frame for camera movement | 365 |
| Graded lessons, one per video | 1,083 |
| References read in six written studies, not viewed | 735 |
| Sources behind the 16 production methods, read and not tested | about 40 |
| Viewer comments read | about 1,770 |
| TikTok and Instagram posts viewed | 0 |

**Honest limits:** the prompts have not been test-run in Google Flow yet, videos were not played with sound, and no sales results were studied.

## Folders

```
ai-product-marketing/   the skill: SKILL.md and its guides
docs/                   what we learned, strategy index, playbook
download/               the skill as a zip, ready to upload
research/               lessons, video lists, written studies, comments
tools/                  rebuild and check scripts
```

**After changing a guide:** run `python3 tools/build.py`, then `python3 tools/check.py`. The first rebuilds the playbook, index, lessons and zip. The second checks links and numbering.
