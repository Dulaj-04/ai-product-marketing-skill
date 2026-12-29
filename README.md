<img src="assets/banner.svg" alt="AI Product Marketing: the product is the hero. Light, sound and one idea." width="100%">

# AI product marketing

A Claude skill that directs product films made with AI, mainly in **Google Flow**. Give it a product and it returns an idea, a shot plan with sound, and a prompt ready to paste.

**[Download the skill (zip)](download/ai-product-marketing.zip)**, then upload it to Claude as a skill.

**Main focus:** films with no creator, where the product is the hero. Creator-style ads are covered too.

## Start here

| I want to | Open |
|---|---|
| Use the skill in Claude | [The zip](download/ai-product-marketing.zip) |
| Make a film for the Sri Lankan market | [Sri Lankan product films](https://github.com/Dulaj-04/sri-lanka-product-films), a separate skill |
| See what the study taught | [What we learned](docs/what-we-learned.md) |
| **See what our own prompts really made** | [Our own tests](our-tests/README.md), the evidence that counts most |
| Pick an idea | [Strategy index, 278 ideas](docs/strategy-index.md) |
| Know the best way to make a film for my product | [Production methods](ai-product-marketing/references/production-methods.md) |
| Join short clips into a longer film | [Long films](ai-product-marketing/references/long-films.md) |
| Read or paste everything at once | [Playbook](docs/playbook.md) |
| Check the evidence | [Research](research/README.md) |

Then ask Claude something like:

> Make me a film for this spa bottle, 9:16, no people. Give me three ideas first.

> What is the best way to make a video for this watch, and how long should it be?

## What is in the skill

[SKILL.md](ai-product-marketing/SKILL.md) holds the principles, workflow, timing, sound, Google Flow steps and ready prompts. It opens these guides when they are needed:

| Step | Guide | What it does |
|---|---|---|
| **Decide** | [Production methods](ai-product-marketing/references/production-methods.md) | 16 ways to make the film, which suits which product, and how long it should be |
| | [Concept and continuity](ai-product-marketing/references/concept-and-continuity.md) | Testing ideas, connecting shots, planning every length |
| | [Modes](ai-product-marketing/references/modes.md) and [campaigns](ai-product-marketing/references/spec-ad-workflow.md) | 13 full ad structures, creative briefs |
| **Direct** | [Senior direction](ai-product-marketing/references/senior-direction.md) | Lens, angle, light, colour, effects, how AI moves products |
| | [Material events](ai-product-marketing/references/material-events.md) | One-action films, keeping product and set the same, music or no music |
| | [Product rules and ranges](ai-product-marketing/references/product-rules-and-ranges.md) | What each product may do, when to reject a draft, sets of films, teasers |
| | [Camera and motion](ai-product-marketing/references/camera-and-motion.md) | Words for camera, light and movement |
| **Build** | [Prompt formulas](ai-product-marketing/references/prompt-formulas.md) | How to write the prompt and name each reference |
| | [Long films](ai-product-marketing/references/long-films.md) | Joining short clips, beat plans, two complete films |
| **Check and post** | [Flow test results](ai-product-marketing/references/flow-test-results.md) | What our own prompts gave, and better wording |
| | [Restrictions and checks](ai-product-marketing/references/negative-prompts-and-qa.md) | What to rule out, known faults, final checklist |
| | [Finishing and testing](ai-product-marketing/references/finishing-and-testing.md) | True promises, real labels over a shot, colour, sound, export, comparing versions |
| | [Audience feedback](ai-product-marketing/references/audience-feedback.md) | What viewers complain about and praise, with fixes |
| | [Social versions](ai-product-marketing/references/social-versions.md) | TikTok, Instagram and Shorts, captions, tests, creator style |

### Where the 278 ideas are

The [strategy index](docs/strategy-index.md) lists them all with the products they suit.

| Numbers | Where they came from | File |
|---|---|---|
| 1 to 13 | Full ad structures | [modes](ai-product-marketing/references/modes.md) |
| 14 to 136 | First video study | [strategies-14-to-136](ai-product-marketing/references/strategies-14-to-136.md) |
| 137 to 228 | Later video study, written studies 1 and 2 | [strategies-137-to-228](ai-product-marketing/references/strategies-137-to-228.md) |
| 229 to 240 | Viewer comments | [audience-feedback](ai-product-marketing/references/audience-feedback.md) |
| 241 to 254 | Written study 3 | [concept-and-continuity](ai-product-marketing/references/concept-and-continuity.md) |
| 255 to 263 | Written study 4 | [material-events](ai-product-marketing/references/material-events.md) |
| 264 to 278 | Written study 5, and two Gemini clips | [product-rules-and-ranges](ai-product-marketing/references/product-rules-and-ranges.md) |

## For the Sri Lankan market

[Sri Lankan product films](https://github.com/Dulaj-04/sri-lanka-product-films) is a second skill in its own repository. It adds local ideas, objects, festivals, advertising rules and language. Each works alone. Together, this one gives the camera and editing craft and that one gives the local truth.

## What stands behind it

| Evidence | Amount |
|---|---:|
| **Films made from our own prompts and compared with the real product** | **1** |
| Videos viewed as still frames | about 5,900 |
| Product-only brand films tagged for angle, place, light and device | 1,560 |
| Clips checked from first to last frame for camera movement | 365 |
| Graded lessons, one per video | 1,083 |
| References read in seven written studies, not viewed | 735 |
| Sources behind the 16 production methods, read and not tested | about 40 |
| Viewer comments read | about 1,770 |
| TikTok and Instagram posts viewed | 0 |

**Honest limits:** only one prompt has been test-run in Google Flow so far ([report](our-tests/test-01-orange-body-spray/report.md)), videos were not played with sound, and no sales results were studied.

## Folders

```
ai-product-marketing/        the skill
  SKILL.md                   start here: principles, workflow, ready prompts
  references/                17 guides, opened when needed
sri-lanka-product-films/     only a pointer: that skill has its own repository
our-tests/                   films made from our own prompts, one full report each
docs/
  what-we-learned.md         everything the study taught, in one read
  strategy-index.md          all 278 ideas in one table (generated)
  playbook.md                every guide in one page (generated)
download/                    the skill as a zip, ready to upload (generated)
research/
  ad-videos/                 1,083 graded lessons and the raw notes
  brand-videos/              4,297 brand films: findings, list, tags
  written-studies/           seven written studies, lessons and originals
  production-methods/        sources behind the 16 methods
  viewer-comments/           what about 1,770 comments say
  social-platforms/          TikTok and Instagram rules and formats
  study-log.md               every round, in order
tools/                       rebuild and check scripts
CHANGELOG.md                 what was added, and when
```

**After changing a guide:** run `python3 tools/build.py`, then `python3 tools/check.py`. The first rebuilds the playbook, index, lessons and zip. The second checks links, numbering, counts and the zip. Do not edit generated files by hand.
