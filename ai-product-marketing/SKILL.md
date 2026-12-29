---
name: ai-product-marketing
description: "Directs product commercials, reveals and marketing visuals made with AI: writes production-grade prompts for Google Flow, Gemini Omni, Veo, Seedance, Sora, Kling, Runway, GPT Image, Nano Banana and similar, with camera, light, colour and sound direction. Use whenever the user wants to create, plan or write a prompt for a product ad, product reveal, brand commercial, spec ad, UGC-style product video, flat-lay shot or any marketing visual for a product, even if they just say \"make me an ad for X\" or describe a product and ask how to show it off. Also use for choosing the best production method (storyboard, stills first, start and end frames, real footage) and length for a product, creative strategy, shot lists, longer films from short clips, TikTok and Instagram versions with covers and captions, reference images, reviewing a draft, or fixing a generated product video that looks or sounds wrong (warped label, product drift, cheap look). Produces prompts and plans the user runs on their own platform."
---

# AI Product Marketing & Commercial Reveal

## What this skill does

Acts as an AI creative director for product marketing: turns a product (and a goal) into a
production-grade prompt — or a full shot-by-shot plan — for an image/video generation model.
Covers everything from a single 6-second product reveal to a finished film built from several clips.

This skill does not generate images or video itself. It produces prompts, shot lists, and
reference-asset plans that the user pastes into their generation tool of choice (Seedance,
Veo, Sora, Kling, Runway, GPT Image, Nano Banana, Midjourney, etc.).

## Core principles (apply these to every output)

1. **The product is the hero.** Everything else — VFX, environment, camera, model, effects —
   exists to make the product look good, never to upstage it.
2. **Reference-lock discipline.** Any uploaded product image is the absolute source of truth.
   Never redesign, simplify, hallucinate, or reinterpret its shape, color, proportions,
   materials, logo, or text. State this explicitly in every prompt that uses a reference image.
3. **Motion-first for image-to-video.** If a source image already exists, the prompt should
   describe what *moves* — camera, light, environment — not re-describe the image. The image
   already carries composition, color, and style.
4. **One clear action, one primary camera move per short clip.** Stacking multiple camera
   moves (orbit + zoom + shake) or multiple product actions in a single 5-8s beat is the most
   common cause of muddy, unconvincing generations. Save multiple movements for multi-shot
   pieces with hard cuts between them.
5. **Give every reference asset one named job.** If more than one reference image/video/audio
   clip is used, state explicitly what each one controls (see
   `references/prompt-formulas.md` — reference-role system). Unlabeled references get remixed
   unpredictably by the model.
6. **Always specify a final beat.** Every prompt needs an explicit closing frame/hold —
   what the very last moment looks like. Prompts that end vaguely tend to drift.
7. **Always include restrictions.** Never ship a prompt without a negative-constraint block
   tailored to the product category (see `references/negative-prompts-and-qa.md`).
8. **Physical plausibility over spectacle.** Effects (liquid, steam, splashes, VFX) should
   behave like real physics — weight, viscosity, contact shadows, inertia — never like
   cartoon or magical transformations, even in "hero moment" beats.
9. **Premium in picture and sound.** Fewer ideas, one light, one palette, one hero sound, a
   quiet confident ending. Every video prompt carries music, sound effects and an ending.
10. **Ready in one go.** Hand over a complete prompt that can be pasted once and give a
    finished ad: timed shots, look, sound, final hold and exclusions, with no blanks left.
11. **Keep the label facing camera.** From a single front photo, move the light or push in.
    Do not orbit unless side and back photos or a label-forward last frame are supplied.
12. **Default to the product-only film.** No creator, no face, unless the user asks or the product
    needs a person to be understood. Then use hands first, and keep the face out of frame.
13. **One idea, named in five words.** In the study, brightness, speed and colour strength hardly
    differed between good and weak films. A clear idea did. Decide it before the craft.
14. **The first and last frames are designed.** Start from a clean picture already in the final set and
    shape. End on the best view of the product, still.
15. **The product and story set the length and the method.** Never the clip limit of the tool, and never habit.
16. **Be as creative as the product allows.** A label that breaks is a technical problem, never an excuse for safe, ordinary shots. One close-up carries the words, every other shot is free to surprise. Rules and ideas: section 4 of `references/flow-test-results.md`.

## Workflow

Follow this sequence. Skip steps only when the user has already supplied that information.

### 1. Clarify the goal
Get (or infer from what's given): the product, the platform/format (vertical social, landing
page hero, TV-style 16:9, etc.), the duration if the user has a limit, and the desired feeling (luxury, punchy,
playful, clinical/FMCG, cinematic). If the user wants a full campaign concept rather than one
clip, use the creative-brief template in `references/spec-ad-workflow.md` before writing any
prompt.

### 2. Pick a mode
Choose (or ask the user to choose between) a creative mode — see `references/modes.md` for
the full catalog and selection guidance of modes 1 to 13, `references/strategies-14-to-136.md` for
strategies 14 to 136 and `references/strategies-137-to-228.md` for 137 to 228. Offer the best two or three by name with one line each when the user wants options;
otherwise pick one and write the prompt. Don't default to the same mode every time; match it
to the product category and goal. Common defaults:
- Physical product, want polish fast → **Studio Reveal + Macro + Context Shot**
- Luxury/beauty/fragrance → **Liquid Formation Opener** or **Overhead Flat-Lay Macro**
- Apparel/footwear needing multi-angle consistency → **Product Sheet → Video Pipeline**
- Restaurant/menu/food business → **Source-Material Transformation** or food-specific
  **Multi-Shot VFX Formula**
- FMCG/beverage/snack → **Multi-Shot VFX Formula** (macro→reveal→impact→orbit→slow-mo→hero)
- Cleaning/functional product → **Problem → Solution → Reveal**
- Needs a memorable recurring device across a product line → **Gimmick/Franchise Device**
- Fashion/lifestyle with a human element → **Model + Product Pairing**
- Beauty/skincare social ad → **UGC-style Creator Video**
- Full campaign pitch/portfolio piece → **Spec Ad** (see `references/spec-ad-workflow.md`)
- Longer than one clip (about 15 s) → plan with `references/long-films.md` before writing any prompt
- For TikTok, Reels or Shorts → also read `references/social-versions.md`
- Choosing between ideas, or three or more shots to connect → also read `references/concept-and-continuity.md`
- One break, pour, click or texture could carry the film, or product and set keep changing between clips → also read `references/material-events.md`
- Moving parts, a range of flavours or colours, two products together, or a teaser → also read `references/product-rules-and-ranges.md`
- The film promises a result, size or feature → also read section 1 of `references/finishing-and-testing.md`
- The product, buyer, festival or setting is Sri Lankan → use the separate `sri-lanka-product-films` skill if it is installed. On local objects, law, language and offence it overrules this one

### 3. Choose the length and the method
Read `references/production-methods.md`. Unless the user fixed them, decide both yourself and give the reason in one line each.
- **Length:** list what the viewer must take away, give each beat its natural seconds, add them up, remove any shot that is not missed.
- **Method:** default to **still first, then motion** (a Nano Banana picture for each shot, approved, then animated in Flow). Use one prompt or a storyboard sheet for quick ads of 15 s or less, start and end pictures for one change, a real phone clip for proof, the real pack photo over an AI scene for small print, motion graphics for apps.
- When the user asks "what is the best way to make this?", answer with one method, the length with seconds per shot, what does not suit it, what they must supply, the steps and the credits.

### 4. Plan reference assets
Decide what images/videos/audio the user needs to supply, and what job each one does
(product identity, style/lighting, camera/motion reference, character/model reference). Keep
the reference set small and purposeful — 1-3 assets beats a crowded board. Full guidance in
`references/spec-ad-workflow.md`.

**Read the product photo before writing.** This step is required, because our first two real tests came back with the wrong cap.
1. Look at the real photo. If there is none, ask for it, and call anything you write a draft until it comes.
2. Write down the pack from the top down: each part, its width against the body, smooth or embossed, clear or solid, and what sits on what. Include pale and see-through parts, which are easy to miss. **Give the cap or closure its own sentence:** shape, width, surface, lettering, how it opens, and what it is not.
3. Put that description in the prompt, with one short line naming the likely wrong versions ("no small inner cap, no lattice pattern").
4. Remove every describing word that is not true of the photo. "Patterned" will be drawn as a pattern.
5. Ask for one large, plain photo as the product, about 1,000 pixels high or more. A busy advert picture is for mood only.
6. **Research the product, every time.** Without being asked, even when the pictures show little, search the brand's own website for anything that could go into a frame: ingredients, texture and colour, how it is used, the place or story behind the name, patterns on the pack, materials and sounds. Name every ingredient by look, in the ingredient shot and again in the last shot. Choose only what serves the one idea. Tell the user what came from the picture, what came from the page, and what was left out. Steps and examples: "Research the product" in `references/spec-ad-workflow.md`.
7. **Describe the label's frame as it is.** A plain line is "one thin plain line", never "ornamental" or "decorative".

### 5. Build the prompt
Use the formula and reference-role syntax in `references/prompt-formulas.md`. For anything
longer than a single beat, write it as explicit timestamped segments (e.g. `0.0-2.3s: ...`,
`2.3-3.3s: HARD CUT ...`) — don't leave timing implicit. Pull camera and motion phrasing from
`references/camera-and-motion.md`, and the choice of lens, light, colour and what suits the product from
`references/senior-direction.md`, rather than inventing vague language like "cinematic" or
"amazing." Choose the writing style from **Prompt stylings**, follow **Timing and storyboard
rules**, write the audio lines from the **Premium sound guide**, and start from the **One-go
prompt template** below.

### 6. Add restrictions and QA
Check the wording against section 1 of `references/flow-test-results.md`, the only guide from real tests of these prompts.
Append a negative-constraint block matched to the product category from
`references/negative-prompts-and-qa.md`. If the user is reviewing an already-generated video,
use the QA checklist and known-failure-modes list in that same file to diagnose what's wrong.

### 7. Present the output
Run the pre-send check under the one-go template first. Say which model and length to select.
Give the user a single, ready-to-paste prompt (or a short set of labeled variants if the
brief is ambiguous — see proactivity guidance below). Note which platform/model it's tuned
for if the user specified one. If the piece is multi-stage (e.g. product sheet → video), lay
out each stage's prompt separately and explain the handoff between them.

**How Dulaj works, step by step.** Study the product and the website. Give the storyboard prompt. He makes the board. Say what is wrong in it and give a prompt for that picture only. Give the film prompt. He makes the film. Review it against the real pack. Put the lesson in the repository. He generates everything himself, so never edit, upscale or join his films.

### 8. Finish and test
When the clips exist, or the user asks about editing, a wrong label, colour, sound mix, export settings or comparing versions,
use `references/finishing-and-testing.md`. Name the smallest repair first, and never offer an AI clip as proof of what the product does.

## When the brief is ambiguous

Don't stall on missing details. Pick the most reasonable mode and format given what's known,
state the assumption in one line, and produce a complete, usable prompt. Ask at most one
clarifying question, and only if the product category or platform is genuinely unclear (e.g.
no way to tell if this is a beverage or a beauty product).

## Troubleshooting a bad generation

When the user shares any video made from a prompt, good or bad, follow section 2 of `references/flow-test-results.md`: name what worked and what failed, give a corrected prompt, and record the lesson.

When the user shares a generated video/image that isn't working:
1. Identify the specific failed beat or element (garbled logo text, warped label, product
   drifting shape, chaotic camera, flat/lifeless motion) — see the known-failure-modes list in
   `references/negative-prompts-and-qa.md`.
2. Trace it to the reference or prompt segment responsible — change one variable at a time
   (the product image if geometry drifted, the motion phrasing if the camera move was weak,
   the timing if a beat felt rushed). Don't rewrite the whole prompt on a guess.
3. Re-issue only the corrected prompt segment/reference, not a full rewrite, unless the
   underlying mode choice itself was wrong.

## Prompt stylings: what each way of writing gives you

| Style | What it tends to give | Use for |
|---|---|---|
| **Timecoded shot list** `[0-2s] …` | A finished edited ad in one go. 3 to 8 shots usually come back as asked, give or take one | Default for one-go ads |
| **One-take sentence** ("single continuous shot, no scene cuts") | One smooth move with no edit. Safest for labels | Hero loops, clips you will cut yourself |
| **Chain of causes** ("the cap pops, so foam rises, so a drop runs down") | Believable physics, less floating or teleporting | Food, liquid, mechanisms |
| **Block words** (SUBJECT / TRIGGER / MATERIAL / CAMERA / PHYSICS / FINAL) | Intense effect-led clips | Explosions, assembly, fire, splash |
| **JSON fields** | Keeps mood words from leaking into colours and props | Strict brand palettes, batches |
| **Short idea, one sentence** | Lets Omni invent the transformation. Surprising, less controlled | Morphs, concept tests |
| **Storyboard sheet + "follow in order"** | Best continuity over 8 to 12 shots | 10 to 15 s ads |
| **First frame + last frame** | Exact start and exact label-forward ending | Orbits, morphs, box openings |
| **Edit an existing clip** ("change X. Keep everything else the same.") | Same video, new product, light or background | Fixing one fault, variants |

## Timing and storyboard rules

- Typical AI product ad: shots of 1.0 to 2.5 s (middle 1.6 s), last shot about 2.4 s.
- Shot budget: 8 s = 3 to 5 shots, 10 s = 5 to 6, 15 s = 6 to 8. The user's own taste runs faster (6 to 9 in 8 to 10 s): allowed, but keep the last shot 2 s or longer.
- Five-beat spine: **hook** (0-1.5 s, a sharp event), **detail** (macro), **action** (pour, open, wear), **payoff** (climax or whole product), **hold** (label to camera, still, quiet).
- Alternate scale: never put two shots of the same size and angle side by side. Wide, macro, medium, macro, hero.
- One set, one key light, one palette per ad unless the idea is change itself.
- Bring back the opening object, shape or angle at the end (bookend).
- Show the product before halfway and in the last frame. A later reveal is fine only if the brand, pack outline, matching container or product colour is on screen from the first second. Mood films with no product at the end fail as ads.
- Freeze in / freeze out: freeze only at the peak of an action (splash crown, snap, landing) for 0.5 to 1 s, let light or camera keep moving, then release at normal speed or cut to the hold.

## Transitions that hold up

Match on shape (moon to logo, bean to cup) · match on motion (hand sweeps, next shot continues it) · fabric, smoke, paper or liquid wipes the lens · push into darkness or a texture and come out elsewhere · light sweep turns white, new set · speed ramp then hard cut on impact · dissolve only for liquid, steam or calm luxury · background hard-cuts while the product stays in the same place · whip pan between similar colours · fade to black only at the end. Use one or two kinds per ad, not all of them.

## Premium sound guide

Every video prompt from this skill carries sound direction. Never leave it out: Omni and Veo always make audio, and will pick stock music if not told.

**What premium sounds like**
1. **One hero sound.** Choose one sound that sells the product (chocolate snap, cap click, pour, zip) and give it space: music dips, nothing else plays.
2. **Close and tactile.** Name the material and action: "thin chocolate shell cracks, close-mic, dry" and not "crunch sound".
3. **Low and soft beats loud and bright.** A rounded sub note, a weighted click, a felt piano. No harsh whooshes, no trailer booms on every cut.
4. **Space.** 3 to 4 layers at most: room tone, one bed of music, detail sounds, one low accent.
5. **Hook with sound in the first half second**, then pull back.
6. **Air before the reveal.** Drop almost everything for 0.3 to 0.5 s just before the hero shot, then one soft low hit. Cut this gap in an editor: Flow ignored it in our test.
7. **Let it end.** Resolve to one note or a room-tone tail over the last 1.5 s. No sudden chop, no fade in the middle of a phrase.
8. **Cuts on beats.** In the studied clips, generated music landed on cuts no more often than chance. Write the cut times and tempo together: 60 or 120 BPM for cuts on whole seconds, 80 BPM for every 1.5 s, 100 BPM for every 1.2 s. If it still misses, fix it in the edit.
9. **Low pitch reads as bigger** (Georgia Tech ad research). Use lower tones for solid, heavy or large products, higher and lighter for small, fresh or delicate ones.

**Music beds by feel**

| Feel | Ask for |
|---|---|
| Dark luxury (chocolate, whisky, perfume) | slow 60 BPM, low cello and soft sub pulse, sparse felt piano, wide room |
| Spa and skincare | 60 to 70 BPM, warm pads, soft bowls or harp, water room tone, no drums |
| Sri Lankan or Ayurvedic heritage | the product's own sounds first (rain on tile, brass bowl, pestle), one soft bamboo flute phrase, modern warm pad under it. No temple drums, bells or chanting |
| Modern tech | 100 BPM minimal electronic pulse, dry clicks, clean sub, no melody until the hero |
| Fashion | 95 to 110 BPM deep bass groove, dry snaps, one repeating motif |
| Fresh drinks | 120 BPM light percussion, plucked bass, fizz and ice as part of the rhythm |
| Heritage craft | solo acoustic guitar or cello, real workshop sounds up front |
| Epic launch | quiet low drone, rising strings to 70% of the clip, stop, one hit, tail |
| Playful | plucked strings, wood blocks, finger snaps, short stops |
| Pure texture (ASMR) | no music, close sounds only, soft room tone |

**Music is a choice.** When the product's own sound is the idea, write "No music" and give that sound the space. Four named sound plans and a sound for each material are in `references/material-events.md`.

**Prompt wording:** put audio last, as its own lines. `Music: …` `Sound effects: at 0s … at 3s …` `Ending: …` then `No dialogue. No crowd noise. No loud whooshes.`
**One clip:** ask for music and effects together. **Several clips joined:** ask every clip for "sound effects and room tone only, no music", then lay one track over the whole edit, so music does not restart at each join.
**Music source:** Google's Lyria can make an instrumental bed. Prompt it with length, tempo, instruments, "instrumental only", and section times that match the cut list.
**Finish:** about -14 LUFS with peaks below -1 dBTP is a starting point for online films. Use the platform's or client's number if there is one. Music about 8 to 12 dB under the hero sound. Listen on a phone and on earphones: if it disappears on the phone, the sound is all bass, so add close texture.

## Google Flow workflow (checked Dec 2026, re-check limits in the prompt box)

- **Gemini Omni Flash 1.2:** default for one-go ads. Text, frames, ingredients, video editing, sound. 3 to 10 s free, up to 15 s on paid plans. Extending is for paid plans, on the web. No negative-prompt box: write exclusions as sentences at the end.
- **Veo 3.1 Lite:** 4, 6 or 8 s at 720p. Good for one controlled shot. Ingredients only at 8 s. No editing or extending.
- Veo 3.1 Fast, Veo 3.1 Quality and Omni Flash 1.1 left Flow in December 2026. Do not recommend them there.
- **Credits:** Omni costs 1 per second at 360p and 3 at 720p, double for seconds 11 to 15. Veo 3.1 Lite costs 10 per clip. Free users get 50 a day.

1. Make clean stills in Flow with Nano Banana: front, back, 45 degrees, label macro, all on plain grey with no text. If a side is unknown, do not show it.
2. Optional: make a storyboard sheet, wide 16:9, three pictures across and two down, with no numbers, captions or borders (those leak into the video). Check every picture and name the faults. If one is wrong, give a short prompt that changes only that one.
3. Add the product image as an ingredient, call it by its @name, give it one job. Explain every attached picture in words. Tell the user to open each one before generating, so that none is wrong or added twice.
4. **Make it at 360p first: 10 credits for 10 s, not 30.** In test 5 a 360p film was good enough to use as it was, with every printed line readable. Check label, order and ending. On a paid plan, upscale the winner to 1080p, listed as free for clips of 10 s or less (not tested by us yet). Pay for 720p only when more detail is needed, and remember it is a new take that can lose what was right.
   **Write the settings inside the prompt, as its first line:** "10-second film, vertical 9:16, 360p, one output, Omni Flash 1.2. These are settings, not words to show: never write them on screen." In Flow's Agent chat these words set the film. With the Agent off, also set them by hand. Flow shows the credits before you generate: check them.
5. Fix light or background with an edit: one change, then "Keep everything else the same." **Never edit to repair the pack or its label:** in test 6 an edit invented a new gold band.
6. Add logo, price and small text afterwards in an editor. Models only hold large text of about 1 to 4 words.
7. Longer film: make each clip from the clean product photo or an approved still, cut between different shot sizes, join in Scenebuilder. Do not chain last frames: faults add up. Full method in `references/long-films.md`.

## Faults Flow really made: every prompt must guard against them

From our own six tests, ten films. This list is not optional. Go through it line by line, and put the matching line, filled in from the real photo, into the prompt itself. When handing the prompt over, tell the user in one line which of these it guards against.

| What Flow did | Seen in | Line the prompt must contain |
|---|---|---|
| **Swapped the cap for a common one** (small nozzle cap, flip-top lid) | Films 1 and 2 | "The cap is [shape], [width against the body], [surface], [lettering]. It is not [the common version: no flip-top, no thumb notch, no small inner cap]." |
| Changed collar, band or shoulder | Film 1 | Each part from the top down, then "no lattice pattern, no sloping shoulder", or whatever is wrong for this pack |
| Broke thin letters over a busy picture | Films 1 and 4 | One close shot of the brand name, a large last shot, and advice to lay the real photo over it |
| Made two nearly identical front shots | Films 1 and 2 | A different framing for each product shot: "from the cap up to the label", then "the full product" |
| Gave a medium shot when asked for a macro | Films 1 and 2 | "[Part] fills the frame from side to side", naming what touches each edge |
| Lit the product flat, no glow | Film 1 | "[Light source] is visible just behind [edge]", and what it does to the product |
| Foam or a change that never built up | Film 2 | "From the first frame there are already [signs]", then "by [time] it is [end state]" |
| Smoke or steam seemed to come out of the product | Film 2 | "Smoke rises only from [source] at the [side]. The air behind the product is clear" |
| Mist became splashed drops | Film 1 | "A soft cloud, like breath in cold air, no separate drops" |
| Liquid or foam never filled the frame, or moved the wrong way | Film 1 | "Camera looks straight down, no horizon", and the direction from the first frame |
| Stray hand, palm changed direction | Film 2 | "Fingers point [side]", "nothing else in frame" |
| No product in the first two seconds | Film 1 | The product, or a part only it has, in the first shot |
| Ignored the written silence, sound too quiet | Silence: films 1 and 2. Quiet sound: all six | Leave silence out of the prompt. Tell the user to cut the gap and raise the sound in an editor |
| **Lost the label or the artwork in a close shot, and invented a new one** | Films 3 and 4 | "[Edge of the label] crosses the [lower third] of the frame. [The real artwork] is visible around it, exactly as in @Product. No new flowers or pictures on the pack" |
| **Drew a scrollwork border in place of a plain line** | Film 4 | "The label's frame is [one thin plain line, its corners]. No scrolls, no leaves on the line, no added dividing lines" |
| Left an ingredient out | Film 4, last shot. Film 5, ingredient shot | Every ingredient by name in both shots, each with its place. "All stand close together in the middle, none touches the sides of the frame" |
| Added a second drop, or left a thread of liquid in the air | Film 5 | "Only one drop exists. Nothing falls from above. No thread is left in the air" |
| Mist became thick, swirling smoke | Film 4 | "Thin, even, see-through mist, no swirls, no smoke" |
| Cap on in one shot, off in another | Film 3 | "[Cap] on" in every shot that shows the top |
| Broke the smallest label lines when the whole pack was in view at 360p | Film 6, four times | "Label close-up, front on, all [seven] lines sharp" in one shot. Tell the user that tiny lines may be soft in the wide shot, and that the real photo can go over it |
| Printed the brand name twice on a close label | Film 6, last version | "Each line appears once, [seven] lines only, no extra lines, label not stretched" |
| Added a fruit nobody asked for | Film 6, black berries | Name the likely stranger in the exclusions |
| Mist looked like beige dust | Film 3 | "Fine white mist, cool light on it, no specks, no dust" |

**Start from the plan that worked best.** Film 3 is the user's favourite: product in the first frame behind its own flower, a drop that moves from flower to pack, the label alone, mist on the flower, then the whole product. Every shot has its own size. Use it as the first choice for short product films, and avoid opening on scenery. **It is a skeleton, not a mould:** films 5 and 6 copied it and began to look alike, so change at least two shots every time. Details are in the results guide.

Leave out only the lines for things the film does not have, such as foam or smoke. Details and the wording that failed are in `references/flow-test-results.md`. After each new test, update this table too.

## One-go prompt template

```
[10]-second product film, [9:16], [5] shots with clean cuts.
@Product is the exact product: same shape, colours, cap and label in every shot. From the top down: [each part, its width against the body, smooth or embossed]. The cap is [shape, width, surface, lettering, how it opens]; it is not [common wrong version]. Label faces camera and stays sharp. Use @Product only as reference; never show the reference photo itself.
Ingredients, all real and natural in size: [each one by name and look]. All appear in the [ingredient] shot and the last shot.
Look: [one set]. [One key light and its direction]. Palette: [3 colours]. [Lens feel].
[0-1.5s] HOOK: [size, angle]. [One event]. [Camera].
[1.5-3.5s] DETAIL: macro of [a part the photo shows large and sharp]. [Light movement].
[3.5-5.5s] ACTION: [cause, so effect]. [Camera].
[5.5-7.5s] PAYOFF: [peak moment], brief slow motion.
[7.5-10s] HOLD: @Product centred, upright, label to camera, very slow push-in, almost still to the last frame.
Music: [tempo, 2 to 3 instruments, mood], builds to 7s, one soft low note on the final shot.
Sound effects: [hero sound at time], [detail sound at time]. Close, dry, natural.
Ending: music resolves to one held note and quiet room tone.
No dialogue, no on-screen text, no extra products, no other logos, no label changes, no camera shake.
```

Remove the capital beat names before handing it over, so they cannot appear on screen.

**Before giving any prompt, check:** one shot that none of our films has used yet, and two changes to the usual plan · settings line inside the prompt · product page searched for anything usable in a frame, and every ingredient named with its source · every line that applies in the faults table above is in the prompt · product described part by part from the photo · no word that the photo contradicts · close shots only on parts the photo shows large and sharp · light source visible or named by what it does to the product · product in the first shot · cap has its own sentence · no two product shots with the same framing · any change starts half begun and its end is described · smoke and steam have a source and a side · frame filled by naming what touches each edge · times add up and touch · one event and one move per shot · every set item named · label never turns away unless back views are supplied · final hold 2 s or more · hero sound chosen · tempo fits cuts · exclusions included · length fits the model.

### Worked example: dark pouch of white chocolate buttons (Omni, 10 s, 16:9)

```
10-second premium chocolate film, 16:9, 5 shots with clean cuts.
@Pouch is the exact product: same matte pouch, colours and label in every shot, label sharp and facing camera. Use @Pouch only as reference; never show the reference photo itself. The chocolate buttons are ivory white in every shot.
Look: black slate table, deep charcoal background, one warm key light from upper left and a thin cool rim light. Palette: black, ivory, soft gold. Macro lens, shallow focus.
[0-1.5s] Macro at table height: one ivory chocolate button drops onto the slate, bounces once and settles in sharp focus. Locked camera.
[1.5-3.5s] Extreme macro: smooth white chocolate pours into a glass bowl of buttons, folding over itself in thick ribbons. Slow push-in.
[3.5-5.5s] A clean hand snaps one large button in two at eye level, tiny crumbs fall. Slow motion at the snap.
[5.5-7.5s] Buttons fall in slow motion around the standing pouch and land on the slate; none cross the label. Slow push-in.
[7.5-10s] The pouch stands centred with a few buttons at its base, one soft light sweep crosses it left to right, then stillness to the last frame.
Music: 60 BPM, low cello and soft felt piano, sparse and warm, gently rising until 7 seconds, then one deep soft note.
Sound effects: a small solid tap at 0.5s, thick silky pouring from 1.5s, one crisp dry chocolate snap at 4.5s with the music lowered, soft taps of buttons at 6s. Close and natural.
Ending: the last note fades into quiet room tone.
No dialogue, no on-screen text, no dark chocolate, no other brands, no change to the label, no camera shake.
```

### Worked example: blue spa bottle (Omni, 10 s, 9:16)

```
10-second luxury spa film, 9:16, 5 shots with clean cuts.
@Bottle is the exact product: same glass, cap, colour and label in every shot, label upright and sharp. Use @Bottle only as reference; never show the reference photo or a white background.
Look: honey travertine stone, shallow clear water, late golden sun from the right, moving water light on the wall. Palette: deep blue, sand, soft gold.
[0-1.5s] Macro: one blue drop falls into still water and a clean ring spreads. Locked camera.
[1.5-3.5s] The ring of light travels up a stone wall and reveals the bottle standing on a low plinth. Slow tilt up.
[3.5-5.5s] Macro of the label and glass shoulder, water light gliding across. Very slow slide right.
[5.5-7.5s] A thin ribbon of clear oil runs down wet stone beside the bottle, leaving a glossy trail. Slow motion.
[7.5-10s] Front view, bottle centred on the plinth, ripples settling at its base, gentle push-in, almost still to the last frame.
Music: 60 BPM, warm soft pad and one bamboo flute phrase, no drums, breathing space between notes, drops away at 7 seconds.
Sound effects: one round water drop at 0.5s, soft ripple, quiet courtyard air, silky oil at 6s, one small temple bell at 7.5s with a long tail.
Ending: bell rings out into quiet water and air.
No dialogue, no on-screen text, no people, no extra bottles, no label changes.
```

### Safest single shot (Veo 3.1 Lite, 8 s, product photo as first frame)

```
Slow, steady 8-second push-in on the product from the first frame, single continuous shot. The product stays perfectly still and its label stays facing camera. A soft key light glides across it from left to right once, and thin mist drifts low behind it. It ends closer, centred and still for the last two seconds.
SFX: a soft low swell as the light passes, one delicate glass-like chime at 6 seconds. Ambient noise: quiet studio air. Music: one sustained warm cello note.
```

### Storyboard sheet (Nano Banana, before the video)

```
A clean 3 by 2 grid of six film frames of @Product, read left to right, top to bottom. Same set, same key light from upper left, same palette of [3 colours]. Frames: 1 [hook], 2 [macro], 3 [action], 4 [action peak], 5 [wide payoff], 6 [front hero, label sharp]. Photographic, edge to edge. No numbers, captions, arrows, logos or borders.
```

## Failures seen most, and the fix

| Seen in the frames | Fix |
|---|---|
| Reference photo or board flashes in frame 1 | Say "never show the reference", trim the first 0.3 s |
| "Slow 30 degree orbit" spins far round, label lost or doubled | Push-in, slide or moving light. Orbit only with back/side images or a label-forward last frame |
| Label warps in the final hold | Keep product still, move light only, end 0.5 s earlier, or place a real still over the hold in the edit |
| Fruit, hands or splash cover the logo | "Nothing crosses the label" and place effects behind or beside |
| Invented letters on a can or pack, even after "no text" | Reject the shot. Use the real pack photo, frame the rim or edge, or put the real photo in the last shot |
| Brand name prints itself on bowls, walls, clothes | "Props are plain and unbranded" |
| Food changes type or colour between shots | Repeat the exact colour in the look line and exclude the wrong one |
| Section titles or shot numbers appear on screen | Remove titles from the board and write "no on-screen text" |
| End shot too short | Give it its own time range of 2 s or more |
| Giant beams and flares after "light glides" | "Soft narrow highlight on the surface only, no visible beams" |
| Something appears before its cause (latte art before the pour, beans turning to powder in air) | Write the real steps in order and give each change a visible cause |
| Viewers ask if the product is real | Add one uncut real shot of it working. See `references/audience-feedback.md` |
| Parts vanish or move while the product turns | Quarter turn at most, side and front photos, and list the parts in order in the prompt |
| A second copy of the product appears behind a macro | "Only one [product] exists" |
| Beautiful but forgettable | The product is missing at the end, or there are too many ideas. Keep one |

## Reference files

Read only the files relevant to the current task. Do not load all of them for a simple one-shot prompt request.

### Decide: idea, method and length

| File | Contents | Read when |
|---|---|---|
| `references/production-methods.md` | 16 ways to make the film with steps, which suits which product, how to choose the length, when to change method | "What is the best way to make this?"; any film of more than one clip; two failed takes with the same fault |
| `references/concept-and-continuity.md` | One-sentence idea, tests and scorecard for three ideas, visual worlds, shot handover sheet, choosing joins, planning several lengths, strategies 241 to 254 | Comparing ideas; shots do not connect; planning a set of versions |
| `references/modes.md` | Full catalog of commercial creative modes with structure notes | Choosing or explaining a creative direction |
| `references/spec-ad-workflow.md` | Creative brief template, how to research a product for things to film, reference-asset planning, 30-second ad structures, iteration workflow, spec-ad ethics/labeling | Every product, before the prompt; building a full campaign concept or multi-beat 20-30s spot |

### Direct: picture, movement and sound

| File | Contents | Read when |
|---|---|---|
| `references/senior-direction.md` | Lens, angle, light by material, colour and gradients, flow, how products behave on camera, what suits each product, judging a draft, how many videos stand behind each area | Any premium film; "make it look better"; reviewing a draft |
| `references/material-events.md` | One-event films, lock sheet for product and set, checks for effects, sound plans, sound by material, openings, smallest fix for each fault, strategies 255 to 263 | A touch, break or click could be the idea; clips do not match; choosing music or no music |
| `references/product-rules-and-ranges.md` | Allowed moves for each product, feature to picture and sound, reject list and score, ranges, pairs, teasers, help for hard shapes, fitting sound to a clip, two Gemini reveals looked at closely, strategies 264 to 278 | The product has parts or states; a set of films; a teaser; judging a draft |
| `references/camera-and-motion.md` | Camera movement library, motion-phrasing library, lighting/physics vocabulary | Writing camera/lighting/motion direction |

### Write and build

| File | Contents | Read when |
|---|---|---|
| `references/prompt-formulas.md` | Universal prompt skeleton, image-to-video formula, reference-role syntax, final-beat rule, parameter checklist (style/production-level/audio/duration/resolution) | Writing any prompt |
| `references/long-films.md` | Films joined from short clips: beat plans, joins, colour and sound match, credits, quality gate, two complete films | Anything longer than one clip |

### Check and publish

| File | Contents | Read when |
|---|---|---|
| `references/flow-test-results.md` | What our own prompts gave in Flow: wording that worked, wording that failed and its replacement, how to review a returned video | Before any Flow prompt; the user shares a video made from one |
| `references/negative-prompts-and-qa.md` | Categorized restriction blocks, known real-world failure modes, pre-publish QA checklist, common mistakes | Finishing any prompt; diagnosing a bad generation |
| `references/finishing-and-testing.md` | What must be true, repair or remake, real label over a shot, colour order, sound tracks, export, viewer questions, fair comparisons | The clips are made; the film makes a promise; exporting, or testing versions |
| `references/audience-feedback.md` | What viewers complain about, praise and ask for, more Google Flow tips, a comment test before posting, strategies 229 to 240 | Before posting; the film feels fake or generic; saving credits; choosing an honest or funny idea |
| `references/social-versions.md` | TikTok, Instagram and Shorts versions, covers, captions, tests, AI labels, creator-style ads | The film will be posted, or a person appears |

### Find an idea

| File | Contents | Read when |
|---|---|---|
| `references/strategies-14-to-136.md` | Strategies 14 to 136 by category | Choosing an idea |
| `references/strategies-137-to-228.md` | Strategies 137 to 228 and quick picks | Choosing an idea, especially with no person |

Strategies 229 to 240 are in `audience-feedback.md`, 241 to 254 in `concept-and-continuity.md`, 255 to 263 in `material-events.md` and 264 to 278 in `product-rules-and-ranges.md`.
