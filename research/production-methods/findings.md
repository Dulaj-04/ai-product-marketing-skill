# How AI product films are made: evidence behind the methods guide

25 December 2026. The result is `production-methods.md` in the skill. This page says where each part came from and how far to trust it.

## Limits

- Nothing was generated. No method was test-run by us in Google Flow.
- We found no fair test that compares these methods on one product. Most sources are one maker's account, and several sell the tool they describe.
- Reddit could not be opened. Its advice came through articles that quote it. Two pages on X and one on a technology site bar automated reading, so they were not read.
- Pages were read through a tool that summarises them. Figures were not checked in the original recordings or data.
- The lengths by product, the "best for" advice and the seconds for each beat are our judgement.

## Google's own pages

| Source | Used for |
|---|---|
| [Flow models and features](https://support.google.com/flow/answer/16352836) | Clip lengths, frames, ingredients, extend, which model does what |
| [Create videos in Flow](https://support.google.com/flow/answer/16353334) | Start and end slots, ingredients, plain background advice |
| [Edit videos and build scenes](https://support.google.com/flow/answer/16935718) | Editing up to 10 s or 15 s, three follow-ups, upload limits, saving a frame, extend with 3 images |
| [Omni prompt guide](https://deepmind.google/models/gemini-omni/prompt-guide/) | Storyboard "in order starting top left", first and last frames, one change at a time |
| [Omni developer guide](https://aistudio.google.com/docs/omni) | Video references: three clips of up to 3 s. This is the developer service, not a promise about Flow |

## Makers and testers

| Method | Source | What it reports |
|---|---|---|
| M1 | [AGI Hunt](https://agihunt.info/en/p/1a1d7284888d73a11985d53b8fe) | 15 s water ad from one timed prompt in Flow, storyboard written first |
| M1 | [AI for Mortals](https://www.aiformortals.co/blog/gemini-omni-flash-1-2-tested) | Three timed beats close to on time. Camera changes by edit failed every time |
| M1 | [Segmind review](https://blog.segmind.com/gemini-omni-1-2-flash-review/) | 20 tests of Omni 1.2. About one instruction in four skipped |
| M2 | [AI Fire](https://www.aifire.co/p/nano-banana-2-kling-3-0-cinematic-ai-ad-workflow-2026) | 3 by 3 sheet keeps one look, but logos blur and need repair |
| M2 | [Pranav Arya](https://pranavarya.com/blog/2026-07-13-ai-storyboard-pipeline-product-film.html) | 30 s, nine shots from one sheet, three days with revisions |
| M2, M3 | [Teragrid](https://teragrid.studio/guides/storyboard-to-video) | Crop the sheet into single pictures, or the grid may be copied |
| M3 | [Kestos contest film](https://imastudio.com/blog/how-to-make-a-34-second-ai-commercial-a-professional-creative-directors-full-workflow) | 34 s, about 10 frames first, about 30% of clips usable |
| M3 | [Shot.is](https://shot.is/blog/keyframe-to-video-workflow) | Approve stills, then 4 to 8 s clips with one motion |
| M3, M9 | [Scene Makers, one photo](https://scenemakers.club/guides/ai-product-ad-from-photo) and [methods](https://scenemakers.club/ai-product-videos) | Quotes Reddit: a can animated straight from its photo changed flavour, a composed still held better |
| M4 | [9g ANTIПА](https://map9g.com/en/cases/ai-antipa/) | 19 s, seven shots, a start and an end frame for each |
| M4 | [Masonry](https://masonry.so/blog/exploded-view-animation-guide-nanobananapro-kling) | Parts coming apart: 5 to 8 layers, one line, locked camera |
| M4 | [Hypernatural](https://hypernatural.ai/skill/hn/nano-banana-derive-last-frame) | Make the last frame as an edit of the first |
| M3, M5 | [Flow Matrix](https://aiflowmatrix.com/google-flow-frames-vs-ingredients/) | Frames lock the picture, ingredients lock the thing. Not both in one generation |
| M6 | [Frame chaining](https://pranavarya.com/blog/2026-07-10-frame-chaining-ai-video-technique.html) | Works with a still camera, errors add up with a moving one |
| M7 | [Runway Aleph review](https://flami.pro/en/blog/runway-aleph-review) | Backgrounds were strongest. Over all jobs, about 6 in 10 first tries usable. First version of the tool |
| M7, M8 | [Segmind swaps](https://blog.segmind.com/ai-video-editor-ugc-outfit-background-product-swap/) | One product swap kept its label. Real logos in the source caused refusals |
| M9 | [Primores](https://primores.org/wiki/marketing/ai-product-video-fidelity/), [Magic Boat](https://www.magicboat.net/mobile/en/blog/ai-beverage-video-labels), [Lamina](https://uselamina.ai/blog/hybrid-ai-product-video-test-for-ecommerce-reels) | Real pack over an AI scene. Lamina measured only render time and names no quality winner |
| M10 | [Mejba Ahmed](https://www.mejba.me/blog/gemini-omni-video-editing-features), [Scenario](https://help.scenario.com/en/articles/spatial-prompting-for-videos-generation/) | Arrows followed after 2 to 4 tries, and must be told to vanish |
| M12 | [Morax](https://www.moraxphotography.com/ai-product-ad-london) | 27 shots blocked in Blender, 46 s generated for a 30 s film |
| M12 | [Delivery ad, two ways](https://higgsfield.ai/@khaledelrefay/blogs/delivery-ad-blender-vs-prompt) | Guide gave better camera and position. Only one of its scenes used the same model on both sides |
| M12 | [45 s car ad](https://higgsfield.ai/@sanjii/blogs/i-made-a-45-second-ai-commercial-for-31-instead-of-460-full-workflow) | Fewer retakes. Grey fog and flat boxes leaked into the picture |
| M13 | [Gusto, Brew Watch](https://www.gusto.film/work/brew-watch-co-ai-generated-product-commercial) | 3D watch in AI places for accuracy |
| M15 | [Vanja](https://vanja.io/motion-graphics-claude-code/) | Code suits short films led by type and music |
| M16 | [Android Authority](https://www.androidauthority.com/google-flow-agent-multi-shot-videos-3746988/) | Up to 60 s, Ultra on desktop, wider release planned for early 2027 |

M11 and M14 have no maker's test behind them. M11 is ordinary editing practice.

## Research papers

- [STAGE](https://arxiv.org/html/2512.12372v1): a start and end frame for each shot scored better on consistency than the methods it was compared with. 20 samples in its viewer study.
- [DrawVideo](https://arxiv.org/html/2605.23508): a drawn frame for each shot improved control and consistency on most measures. Ten viewers, animation only.

Both test their authors' own systems, on stories and not on products.

## Our own viewed clips

| Clip | What happened with the board |
|---|---|
| `SD03722` | Order kept, one colour world, graded A |
| `02366` | The grid itself moved |
| `03086`, `03565`, `04160` | Board seen in the first frame |
| `04200` | Board captions appeared as words in the film |
| `SD04363`, `SD03529`, `SD02924` | Plan or character sheet left on screen |

We did not record how every clip was made, so these show what can happen, not how often.

## Length

| Source | Finding | Caution |
|---|---|---|
| [Varan and others, 2020](https://arf-research-dox.s3.amazonaws.com/Supplementary+Materials/MediaScience/Varan+et+al.+2020+JAR+60(1,+March),+54-70.pdf) | Unaided brand recall: 60 s 23%, 30 s 15%, 15 s 12%, 7 s 9% | Laboratory, viewers made to watch |
| [Google, one snack brand](https://www.thinkwithgoogle.com/_qs/documents/341/unskippable-video-advertising-ad-recall-brand-favorability.pdf) | 30 s skipped least, 15 s most. Only the 15 s cut clearly raised recall | One ad |
| [MNTN](https://research.mountain.com/creative-analysis/the-long-and-the-short-of-it-shorter-ads-drive-more-site-visits-but-longer-ads-fuel-conversions/) | 15 s brought more site visits, 30 s more purchases | Television ads, seller of TV ads, no split by product |
| [TikTok](https://ads.tiktok.com/business/en/guides/video-advertising-guide) | Suggests 21 to 34 s | No data shown |

We found no reliable study of the best length for each product type.

## The test that would settle most of this

One product, one 10 s idea, 720p: M1, M2, M3 and M9, two tries each. Score label, shape, order, movement and credits spent. Then correct the guide.
