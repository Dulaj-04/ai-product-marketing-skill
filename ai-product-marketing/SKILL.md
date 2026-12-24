---
name: ai-product-marketing
description: "Directs AI-generated product commercials, reveals, and marketing visuals — writing production-grade prompts for image/video generation models (Google Flow, Gemini Omni, Veo, Seedance, Sora, Kling, Runway, GPT Image, Nano Banana, etc.), with premium music and sound direction. Use whenever the user wants to create, plan, or write a prompt for a product ad, product reveal video, brand commercial, spec ad, UGC-style product video, flat-lay product shot, or any AI-generated marketing visual for a product — even if they just say \"make me an ad for X,\" \"I want a video of my product,\" or describe a product and ask how to show it off. Also use for choosing a creative mode or strategy, writing camera/lighting/sound direction, storyboards, shot-by-shot timed prompts, assembling reference images, or troubleshooting why a generated product video looks or sounds wrong (logo distortion, label warping, product drift). Produces prompts/plans for the user to run on their own platform."
---

# AI Product Marketing & Commercial Reveal

## What this skill does

Acts as an AI creative director for product marketing: turns a product (and a goal) into a
production-grade prompt — or a full shot-by-shot plan — for an image/video generation model.
Covers everything from a single 6-second product reveal to a full 30-second spec-ad campaign
concept.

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
12. **Default to product marketing,** not casual creator-style (UGC) videos, unless asked.

## Workflow

Follow this sequence. Skip steps only when the user has already supplied that information.

### 1. Clarify the goal
Get (or infer from what's given): the product, the platform/format (vertical social, landing
page hero, TV-style 16:9, etc.), the duration, and the desired feeling (luxury, punchy,
playful, clinical/FMCG, cinematic). If the user wants a full campaign concept rather than one
clip, use the creative-brief template in `references/spec-ad-workflow.md` before writing any
prompt.

### 2. Pick a mode
Choose (or ask the user to choose between) a creative mode — see `references/modes.md` for
the full catalog and selection guidance of modes 1 to 13, and the **Strategy library** below for
14 to 136. Offer the best two or three by name with one line each when the user wants options;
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

### 3. Plan reference assets
Decide what images/videos/audio the user needs to supply, and what job each one does
(product identity, style/lighting, camera/motion reference, character/model reference). Keep
the reference set small and purposeful — 1-3 assets beats a crowded board. Full guidance in
`references/spec-ad-workflow.md`.

### 4. Build the prompt
Use the formula and reference-role syntax in `references/prompt-formulas.md`. For anything
longer than a single beat, write it as explicit timestamped segments (e.g. `0.0-2.3s: ...`,
`2.3-3.3s: HARD CUT ...`) — don't leave timing implicit. Pull camera and motion phrasing from
`references/camera-and-motion.md` rather than inventing vague language like "cinematic" or
"amazing." Choose the writing style from **Prompt stylings**, follow **Timing and storyboard
rules**, write the audio lines from the **Premium sound guide**, and start from the **One-go
prompt template** below.

### 5. Add restrictions and QA
Append a negative-constraint block matched to the product category from
`references/negative-prompts-and-qa.md`. If the user is reviewing an already-generated video,
use the QA checklist and known-failure-modes list in that same file to diagnose what's wrong.

### 6. Present the output
Run the pre-send check under the one-go template first. Say which model and length to select.
Give the user a single, ready-to-paste prompt (or a short set of labeled variants if the
brief is ambiguous — see proactivity guidance below). Note which platform/model it's tuned
for if the user specified one. If the piece is multi-stage (e.g. product sheet → video), lay
out each stage's prompt separately and explain the handoff between them.

## When the brief is ambiguous

Don't stall on missing details. Pick the most reasonable mode and format given what's known,
state the assumption in one line, and produce a complete, usable prompt. Ask at most one
clarifying question, and only if the product category or platform is genuinely unclear (e.g.
no way to tell if this is a beverage or a beauty product).

## Troubleshooting a bad generation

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
- Show the product before halfway and in the last frame. Mood films with no product at the end fail as ads.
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
6. **Air before the reveal.** Drop almost everything for 0.3 to 0.5 s just before the hero shot, then one soft low hit.
7. **Let it end.** Resolve to one note or a room-tone tail over the last 1.5 s. No sudden chop, no fade in the middle of a phrase.
8. **Cuts on beats.** In the studied clips, generated music landed on cuts no more often than chance. Write the cut times and tempo together: 60 or 120 BPM for cuts on whole seconds, 80 BPM for every 1.5 s, 100 BPM for every 1.2 s. If it still misses, fix it in the edit.
9. **Low pitch reads as bigger** (Georgia Tech ad research). Use lower tones for solid, heavy or large products, higher and lighter for small, fresh or delicate ones.

**Music beds by feel**

| Feel | Ask for |
|---|---|
| Dark luxury (chocolate, whisky, perfume) | slow 60 BPM, low cello and soft sub pulse, sparse felt piano, wide room |
| Spa and skincare | 60 to 70 BPM, warm pads, soft bowls or harp, water room tone, no drums |
| Sri Lankan or Ayurvedic heritage | soft bamboo flute phrase, hand-drum pulse kept low, temple-like bell once at the end, modern warm pad under it |
| Modern tech | 100 BPM minimal electronic pulse, dry clicks, clean sub, no melody until the hero |
| Fashion | 95 to 110 BPM deep bass groove, dry snaps, one repeating motif |
| Fresh drinks | 120 BPM light percussion, plucked bass, fizz and ice as part of the rhythm |
| Heritage craft | solo acoustic guitar or cello, real workshop sounds up front |
| Epic launch | quiet low drone, rising strings to 70% of the clip, stop, one hit, tail |
| Playful | plucked strings, wood blocks, finger snaps, short stops |
| Pure texture (ASMR) | no music, close sounds only, soft room tone |

**Prompt wording:** put audio last, as its own lines. `Music: …` `Sound effects: at 0s … at 3s …` `Ending: …` then `No dialogue. No crowd noise. No loud whooshes.`
**One clip:** ask for music and effects together. **Several clips joined:** ask every clip for "sound effects and room tone only, no music", then lay one track over the whole edit, so music does not restart at each join.
**Music source:** Google's Lyria can make an instrumental bed. Prompt it with length, tempo, instruments, "instrumental only", and section times that match the cut list.
**Finish:** about -14 LUFS, peaks below -1 dBTP for social. Music about 8 to 12 dB under the hero sound. Listen on a phone and on earphones: if it disappears on the phone, the sound is all bass, so add close texture.

## Google Flow workflow (checked Dec 2026, re-check limits in the prompt box)

- **Gemini Omni Flash 1.2:** default for one-go ads. Text, frames, ingredients, video editing, extending, sound. 3 to 10 s free, up to 15 s on paid plans. No negative-prompt box: write exclusions as sentences at the end.
- **Veo 3.1 Lite:** 4, 6 or 8 s at 720p. Good for one controlled shot. Ingredients only at 8 s. No editing or extending.

1. Make clean stills in Flow with Nano Banana: front, back, 45 degrees, label macro, all on plain grey with no text. If a side is unknown, do not show it.
2. Optional: make a storyboard sheet with no numbers, captions or borders (those leak into the video).
3. Add the product image as an ingredient, call it by its @name, give it one job.
4. Draft at 360p, check label, order and ending, then repeat at 720p and upscale the winner.
5. Fix with an edit: one change, then "Keep everything else the same."
6. Add logo, price and small text afterwards in an editor. Models only hold large text of about 1 to 4 words.
7. Longer film: save the last frame, use it as the next clip's first frame, or join in Scenebuilder.

## One-go prompt template

```
[10]-second product film, [9:16], [5] shots with clean cuts.
@Product is the exact product: same shape, colours, cap and label in every shot. Label faces camera and stays sharp. Use @Product only as reference; never show the reference photo itself.
Look: [one set]. [One key light and its direction]. Palette: [3 colours]. [Lens feel].
[0-1.5s] HOOK: [size, angle]. [One event]. [Camera].
[1.5-3.5s] DETAIL: macro of [exact named part]. [Light movement].
[3.5-5.5s] ACTION: [cause, so effect]. [Camera].
[5.5-7.5s] PAYOFF: [peak moment], brief slow motion.
[7.5-10s] HOLD: @Product centred, upright, label to camera, very slow push-in, almost still to the last frame.
Music: [tempo, 2 to 3 instruments, mood], builds to 7s, drops out for half a second, one soft low note on the final shot.
Sound effects: [hero sound at time], [detail sound at time]. Close, dry, natural.
Ending: music resolves to one held note and quiet room tone.
No dialogue, no on-screen text, no extra products, no other logos, no label changes, no camera shake.
```

Remove the capital beat names before handing it over, so they cannot appear on screen.

**Before giving any prompt, check:** times add up and touch · one event and one move per shot · every set item named · label never turns away unless back views are supplied · final hold 2 s or more · hero sound chosen · tempo fits cuts · exclusions included · length fits the model.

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
Music: 60 BPM, low cello and soft felt piano, sparse and warm, gently rising until 7 seconds, then silence for half a second, then one deep soft note.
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
| Brand name prints itself on bowls, walls, clothes | "Props are plain and unbranded" |
| Food changes type or colour between shots | Repeat the exact colour in the look line and exclude the wrong one |
| Section titles or shot numbers appear on screen | Remove titles from the board and write "no on-screen text" |
| End shot too short | Give it its own time range of 2 s or more |
| Giant beams and flares after "light glides" | "Soft narrow highlight on the surface only, no visible beams" |
| Beautiful but forgettable | The product is missing at the end, or there are too many ideas. Keep one |

## Strategy library (14 to 136; 1 to 13 are in `references/modes.md`)

Drawn from what worked on screen in the study of 282 AI ads; the sound lines are directions based on sound-design research. Format: what happens and how it is shot. *Best for.* S: sound. `1` = works as one shot, `+` = needs cuts. Combine at most one opening, one middle idea and one ending.

### Openings: win the first second
14. **Light wakes the product** `1` Black frame, one narrow light finds an edge, then the whole form. Locked or slow push. *Anything premium.* S: low swell, one soft tick as the form reads.
15. **Glint in the dark** `+` A tiny spark on metal or glass, cut to macro. *Watches, jewellery, bottles.* S: fine glass ping, then near silence.
16. **Macro first, name later** `+` Two or three unreadable close textures before the full product. *Bags, shoes, tech.* S: material sounds only, music enters at the reveal.
17. **Eye opens** `+` Eye macro in a slit of sun opens, cut to product. *Beauty, eyewear.* S: held breath, soft air, first note on opening.
18. **One drop starts it** `1` Drop falls, lands, everything grows from the ring. *Skincare, oil, honey, drinks.* S: round close drip, long tail.
19. **The opening action** `+` Cap pops, lid lifts, zip runs, in extreme close-up. *Drinks, jars, boxes.* S: that action is the hero sound, no music for the first second.
20. **One word on the food** `+` Sizzling macro with one word such as "Hungry?". *Restaurants.* S: loud sizzle, cut dead on the next shot.
21. **Flash-forward** `+` Half a second of the climax, black, then start the story. *Action, launches.* S: hit, silence, quiet restart.
22. **Break it free** `+` Hammer cracks a crystal or ice block and the product is inside. Slow motion on impact. *Lip tint, cold drinks.* S: dry crack, falling shards, low note.
23. **Tear or peel** `+` Wrapper tears toward the lens and reveals the next scene. *Snacks, sweets.* S: foil crinkle and one clean rip.
24. **Silhouette to detail** `1` Backlit outline first, front light rises slowly. *Desserts, perfume, cars.* S: rising pad, soft low hit at full light.
25. **Empty set, product arrives** `1` Beautiful empty place for one beat, product lands or slides in with weight. *Furniture, shoes, packs.* S: room tone, then one solid contact sound.
26. **Curtain parts** `1` Sheer fabric opens to product or person. *Skincare, fashion.* S: soft cloth, air, first chord.
27. **Calm inside chaos** `+` Everything rushes or breaks in blur, product is perfectly still. *Tech, tea, wellness.* S: muffled city noise closing to quiet around the product.

### Studio hero
28. **Moving light, still product** `1` Camera and product locked, one highlight travels across. The safest label shot. *Any pack.* S: soft pass of air with the light, one held note.
29. **Push-in plus one atmosphere** `1` Slow dolly in with only steam, mist or dust moving. The most reliable one-take. *Coffee, candles, food.* S: room tone and the steam or pour.
30. **Black-set macro tour** `+` Same black studio, every angle, 6 to 12 quick details. *Phones, tools, watches.* S: dry click per detail on a 120 BPM grid.
31. **One light, one colour** `+` Everything black except one gold or red light and matching particles. *Chips, chocolate, spirits.* S: low pulse and one close texture.
32. **Guided inspection** `+` Three or four slow macros, one or two words each, then wide. *Handmade bags, embroidery.* S: solo string or plucked instrument, soft leather touches.
33. **Cap-to-base tilt** `1` Slow tilt down a sculptural bottle, focus following. *Perfume, spirits.* S: single descending phrase.
34. **Mirror plinth** `1` Dead-centre symmetry on black gloss, reflection complete. *Cans, cosmetics.* S: deep room tone, one low note.
35. **Window-shadow morning** `1` Dappled leaf or window shadow drifts over cream linen or plaster. *Sneakers, lip tint, soap.* S: quiet morning air, soft piano, touch sounds.
36. **Water light** `1` Moving water reflections on wall and product. *Spa, blue glass, serum.* S: gentle water, warm pad.
37. **Low smoke noir** `+` Thin low fog, slivers of light, slow tilt. *Cologne, whisky.* S: low cello, distant air, no drums.
38. **One-colour world** `+` Set, props and clothes share the product colour; product label is the only contrast. *Beauty, drinks.* S: one instrument family, one motif.
39. **Colour-block snap** `+` Background colour hard-cuts with each quarter turn of pose. *Youth tech, sweets.* S: snap or click on each colour.
40. **Same place, worlds change** `+` Product frozen in the same frame position while backgrounds hard-cut every half second. *Phones, bags, speakers.* S: each world gives a half-second of its own sound, then silence.
41. **Ingredient orbit** `1` Product floats still, ingredients circle behind and in front, never across the label. *Juice, snacks, supplements.* S: soft swirl, light bells kept very low.
42. **Burst from the pack** `1` Contents leap from behind or inside, slow, then settle. *Snacks, chocolate, cereal.* S: soft low thump, many small taps as they land.
43. **Frozen splash** `1` Splash freezes, camera slides sideways, then time releases. *Drinks, perfume.* S: splash cuts to near silence during the freeze, returns on release.
44. **Glass edge portrait** `1` Low tilt up along glass edges, god-ray behind. *Perfume, serum.* S: rubbed-glass tone, airy pad.
45. **Range line-up** `+` Single hero, then the family slides in behind. *Collections, flavours.* S: one note per product building a chord.
46. **Empty space** `1` Small product, huge quiet frame, almost no motion. *Luxury, confident brands.* S: room tone only, one sound at the end.
47. **Crate or cube unfolds** `1` Box walls fall open, ceiling light rises. *Launches, shoes, gadgets.* S: weighted panel thuds, soft, evenly spaced.

### Food and drink
48. **The long pour** `1` Side-lit thick or clear pour, slow, one direction. *Chocolate, coffee, oil.* S: pour pitch rises as the vessel fills.
49. **Enrobing** `+` Coating slides over the bar and closes, nuts land, set, crack. *Chocolate, ice cream.* S: silky flow, tiny taps, one snap.
50. **The snap** `1` Two hands break it at eye level, crumbs in slow motion. *Biscuits, chocolate.* S: dry close snap alone, no music for half a second.
51. **The pull** `1` Slice or sandwich lifts, cheese or caramel stretches. *Pizza, desserts.* S: soft stretch, fire or room behind.
52. **Build ladder** `+` Each layer drops into place, camera rises one step per layer. *Biryani, burgers, cakes.* S: each layer has its own tuned landing sound.
53. **Black-glove kitchen** `+` 8 to 14 fast process shots, gloved hands, dark kitchen, finished dish. *Burgers, steak.* S: knife, sizzle, press, plate as the rhythm.
54. **Origin to pack** `+` Field, pick, press or grind, drop, finished pack. *Oil, tea, honey, cocoa.* S: outdoors opens to studio quiet, one instrument throughout.
55. **Explode and reassemble** `+` Finished food separates in the air, camera passes through, lands whole. *Burgers, sandwiches.* S: whoosh kept soft, silence in the float, one solid landing.
56. **Inside the drink** `+` Camera under the surface among bubbles and ice. *Cola, juice.* S: muffled underwater fizz, clear again on exit.
57. **Cold proof** `+` Frost, beads of water, hand lifts it from ice. *Cans, bottles.* S: ice clink, one bead running, cap or tab.
58. **Recipe in four moves** `+` Scoop, ice, pour, stir, hero with pack. *Coffee, cocoa, milk.* S: four clean kitchen sounds in tempo.
59. **Top-down stop motion** `1` Beans, sugar or fruit arrange themselves around the cup. *Coffee, snacks.* S: small wooden ticks, playful plucks.
60. **Tiny workers** `1` Miniature chefs or cranes build the real dish, end on real scale. *Desserts, ice cream.* S: little tools, then full warm room sound at real scale.
61. **Vortex** `1` Top view swirl of cream or milk pulls the camera in. *Latte, chocolate.* S: circular stir, falling tone.
62. **Sound made visible** `+` Grain dances on a vibrating plate to a note, then pours into the pot. *Grains, spices, speakers.* S: one pure low tone and rice-like patter.
63. **Hearth** `+` Fire behind, food in front, warm rim light. *Pizza, grill, bread.* S: fire crackle, deep room, one bite.
64. **Bite turns the day** `+` Cold blue scene, first bite, light turns warm. *Chocolate, snacks, tea.* S: dull hum opens into full warm music on the bite.
65. **Layer labels** `1` Dessert separates neatly, one short label per layer. *Sundaes, cakes.* S: soft pop per label.
66. **Five plates, five cuts** `+` Five food macros at 0.7 s, then friends, then logo. *Restaurants.* S: five different food sounds in tempo.
67. **Edible world** `1` Slow push through a village made of the ingredients to the pack. *Yogurt, sweets.* S: light music box kept dry, gentle air.

### Beauty, spa and fragrance
68. **Drop on skin** `1` Clear drop lands, holds its shape, sinks in. *Serum, oil.* S: tiny wet touch, soft breath.
69. **Cream ribbon** `1` Thick ribbon folds, spatula draws one line. *Cream, mask.* S: smooth low glide, no squelch.
70. **Dry earth blooms** `+` Drop hits cracked ground, water spreads, flowers open, product. *Moisturiser.* S: dry wind to water to birds, one chord.
71. **Statue to skin** `1` Marble face warms into living skin. *Anti-ageing, luxury skincare.* S: faint stone crackle to a breath.
72. **Petal or butterfly becomes makeup** `+` It lands on the lips and turns to colour. *Lipstick, blush.* S: soft wings, one chime.
73. **Ripple reveal** `+` Ripple in gold or water opens to model, then bottle. *Perfume.* S: deep drop, ring tone.
74. **Fabric wipe** `+` Billowing cloth crosses the lens and hides each cut. *Sunscreen, fashion.* S: cloth pass on every transition.
75. **Single graphic shape** `+` A red sun disc or arch behind the subject in a pale set. *Minimal skincare.* S: one drum or gong, very soft.
76. **Forest table** `1` Product on moss or stone among real leaves and light rays. *Herbal, tea, Ayurveda.* S: forest air, bamboo flute.
77. **Dusk to bottle** `+` Sunset figure, fabric, skin, then bottle silhouette fades last. *Perfume.* S: long strings, sea air, fades to the bottle's glass tone.
78. **Ink in water** `1` Coloured cloud unfolds in clear liquid. *Perfume, dye, tea.* S: underwater hush, slow pad.
79. **Notes as places** `+` Each scent note is one location: citrus grove, wood room, sea rock. *Fragrance, candles.* S: one ambience per note, same melody over all.
80. **Backlit mist** `1` One spray crosses a dark frame, droplets glow. *Perfume, face mist, hair.* S: close fine spray, long silence.
81. **Application to hero** `+` Brush or finger macro, result, then face with product. *Nails, lips, mascara.* S: soft brush, small cap click at the end.
82. **Dew becomes pearl** `1` Water bead turns to a pearl or capsule. *Jewellery, serum.* S: drip that rings like glass.
83. **Toss to camera** `+` Playful throw, product fills the lens, cut on contact. *Hair, youth beauty.* S: soft catch on the beat.
84. **Glass factory** `1` Fruit enters clear tubes, flows, fills the bottle. *Vitamin serum, juice.* S: glass taps, flowing liquid, gentle machine rhythm.
85. **Three quiet shots** `+` Skin, person in air, product with one line. Nothing else. *Dermatology, premium basics.* S: air, one breath, one note.

### Technology
86. **Fly through the parts** `1` Product separates, camera passes between components, turns, it closes. *Phones, audio.* S: silence on the split, light mechanical ticks, solid lock at the end.
87. **Shards assemble** `1` Glass or metal pieces lock into the device, screen lights. *Laptops, wearables.* S: precise clicks getting closer, one soft low lock.
88. **Wireframe to real** `1` Light lines draw it, material fills in. *Cars, gadgets.* S: thin electronic trace, then weight.
89. **Show the invisible** `+` Air, heat, sound or signal drawn as soft light through the real structure. *Cooling, hoods, filters.* S: airflow pitch follows the picture.
90. **Dive into the mechanism** `1` Through the dial or lens into moving parts. *Watches, cameras.* S: ticking grows larger, then stops at the reveal.
91. **Clear cutaway** `+` Solid shell turns transparent for one beat. *Earbuds, bottles, tools.* S: soft glass sweep and tiny motor tone.
92. **Floating interface** `+` Glass cards tilt in space, one button press, one number counts up. *Apps, software.* S: rounded taps, rising three-note figure.
93. **It leaves the screen** `1` Food, car or product comes out of a phone. *Delivery, shops.* S: thin phone sound becomes full and wide.
94. **Speed metaphor** `+` Product line cut against jet, car or animal with the same angle. *Phones, shoes.* S: engine tone matched to the product's own hum.
95. **Follow the light line** `1` One line of light runs through a dark place and draws the product or logo. *Cars, pens, drinks.* S: steady tone that resolves when the line closes.
96. **Power-on** `1` Almost black, logo or indicator lights. *Laptops, appliances.* S: soft weighted click, warm hum.
97. **Quiet device, quiet day** `+` Window, commute, work, night lamp. Product small and natural. *Earbuds, lamps.* S: city noise falls away when it is used, returns when removed.
98. **One claim, one shot** `+` Each benefit is one action the eye can check, ending with one real number. *Appliances, power banks.* S: one clean cue per claim. Use only true, supplied claims.

### Fashion, shoes, jewellery
99. **Laces to landing** `+` Lace macro, step into water, run, floating hero. *Sneakers.* S: tight lace pull, splash, footfalls in tempo.
100. **Born from its material** `+` Drop, ripple, leather, stitch, edge, finished shoe. One colour throughout. *Leather goods.* S: thread pull, needle, low resolve.
101. **Creature to garment** `+` Feather, swan, wings, down jacket. *Outerwear, fabric.* S: feather-soft air, wing beat, zip.
102. **Only the product has colour** `+` Black and white world, coloured shoe. *Sport, fashion.* S: thin dry sound, full bass when product is in frame.
103. **Wet-street walk** `+` Night reflections, low tracking on steps. *Sneakers, coats.* S: steps, distant traffic, deep slow bass.
104. **Linen unboxing** `+` Box on cream linen, lid lifts, tissue, macro, on foot, back on box. *Shoes, gifts.* S: cardboard slide, tissue, no voice, soft piano.
105. **Place, body, fabric** `+` Location, water, step, sun, face, fabric macro with name on it. *Summer fashion.* S: pool water, warm guitar.
106. **Sliver of light** `+` Half a face, half a product, rest black. *Bags, watches, cologne.* S: heartbeat-slow low pulse.
107. **Sparkle in order** `1` A small light walks along each stone or facet. *Jewellery.* S: very quiet glass notes, never glittery noise.
108. **Shape rhyme** `+` Round window, eye, cup, dial, logo: same shape, same place. *Watches, lenses, cosmetics.* S: same note on every match.
109. **Into the bag** `1` Slow turn, flap opens, camera enters the lining. Supply interior photos. *Bags, cases.* S: clasp click, leather, hush inside.

### Story and concept
110. **Temperature turn** `+` Cold blue problem, product, warm gold life. Exactly one turn. *Tea, food, wellness.* S: muffled and narrow becomes open and wide.
111. **The clean wave** `1` One spray and a clean band travels across the dirt. *Cleaning, repair, paint.* S: spray, smooth sweep, bright quiet room.
112. **One drop saves the world** `+` Dead stadium, garden or city revives from a drop, then product. *Skincare, drinks, seasonal events.* S: empty wind to life, stop, product note.
113. **World folds into product** `1` City, fire or landscape collapses into the object. *Pens, perfume, cars.* S: everything sucks to silence, one tap.
114. **Heritage relay** `+` Maker's bench, first user, great moment, today. *Watches, family brands.* S: tool sounds, one theme growing. True history only.
115. **Duel or dance** `+` A matador, dancer or tide stands for the feeling, product closes it. *Spirits, fragrance.* S: steps and cloth as rhythm.
116. **Giant product in the world** `1` Bottle as building, tub in a tiny town, can as a house. *Outdoor-style ads, launches.* S: huge low resonance, small human sounds.
117. **Poster comes alive** `1` Flat poster begins to move, cream spills out of its frame. *Beauty, events.* S: paper stillness, then real liquid.
118. **Pop-up book** `1` Paper city unfolds and builds the product. *Stationery, gifts, festivals.* S: paper folds in tempo.
119. **Handwritten café** `1` Painted scene, notes write themselves around the drink. *Cafés, tea.* S: pencil, soft jazz trio.
120. **One day, one product** `+` Dawn, work, dusk, night. Same product, same frame position. *Bottles, bags.* S: one melody, changing air.
121. **Refrain shot** `+` Return to the same emblem image between scenes. *Brand films.* S: same two notes each return.
122. **Bookend** `+` First and last frame match, but now lit, full or finished. *Anything.* S: opening sound returns softer.
123. **Straight-face absurd** `+` Impossible claim played seriously in a beautiful room. *Pet, snacks, novelty.* S: dry room, long pause, no comedy sounds.
124. **Shared table** `+` Macro, hands, generations together, pack in the middle. *Family food, tea, festivals.* S: cups, low laughter, acoustic warmth.
125. **Four chapters** `+` Origin, craft, moment, brand card in one look. *15 s and longer.* S: one theme, four textures.
126. **Product's own view** `1` Camera is the ice cube, the bottle or the shelf looking out. *Drinks, storage.* S: heard from inside, muffled then clear.
127. **It spreads** `+` One person uses it, the street joins, freeze on product. *Audio, drinks.* S: headphone-thin music becomes full street sound.

### Words, logo and endings
128. **Word per beat** `+` One short word with one product pose, then the full line. *Watches, sport.* S: dry beat, stop on the last word.
129. **Copy beside the product** `1` Product on one third, two short lines fade in on the empty side. *Every clean ending.* S: held note, no extra effect on the text.
130. **Letters you can touch** `1` Giant 3D letters or the brand spelled in the product itself. 1 to 5 letters. *Snacks, launches.* S: pieces landing in tempo.
131. **Particles to logo** `1` Dust, sparks or liquid gather into metal. Best from a logo image as last frame. *Stings.* S: gathering air, one lock tone.
132. **Paper tear to line** `1` Bright scene tears away to a quiet cream card. *Sport, lifestyle.* S: real paper rip, then nothing.
133. **Shape to logo** `+` Moon, wheel or cup matches the round mark. *Round logos.* S: one note held across the cut.
134. **Pure texture** `+` No music. Close hands, wrap, pour, snap. *Chocolate, soap, stationery.* S: everything close, dry and unhurried.
135. **Doodled sounds** `+` White hand-drawn words such as "pop" over real unboxing. *Playful snacks.* S: real sound exactly with each word.
136. **Cut to a new material** `1` A blade passes and the same shape is now glass, wood or cake. *Teasers, loops.* S: each cut sounds like its material.

## Reference files

| File | Contents | Read when |
|---|---|---|
| `references/modes.md` | Full catalog of commercial creative modes with structure notes | Choosing or explaining a creative direction |
| `references/prompt-formulas.md` | Universal prompt skeleton, image-to-video formula, reference-role syntax, final-beat rule, parameter checklist (style/production-level/audio/duration/resolution) | Writing any prompt |
| `references/camera-and-motion.md` | Camera movement library, motion-phrasing library, lighting/physics vocabulary | Writing camera/lighting/motion direction |
| `references/negative-prompts-and-qa.md` | Categorized restriction blocks, known real-world failure modes, pre-publish QA checklist, common mistakes | Finishing any prompt; diagnosing a bad generation |
| `references/spec-ad-workflow.md` | Creative brief template, reference-asset planning, 30-second ad structures, iteration workflow, spec-ad ethics/labeling | Building a full campaign concept or multi-beat 20-30s spot |

Read only the files relevant to the current task — don't load all of them for a simple
one-shot prompt request.
