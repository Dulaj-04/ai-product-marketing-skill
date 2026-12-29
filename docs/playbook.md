# AI product marketing playbook: the whole guide in one file

A reading and pasting copy, built from the files in `ai-product-marketing/` by `tools/build.py`. Edit those files, not this one.
File names mentioned below are parts of this playbook or files in that folder. Six tests in Google Flow, ten films, stand behind the rules in the Flow test results guide. The other prompts are untested.

## Contents of this playbook

- [Core principles (apply these to every output)](#core-principles-apply-these-to-every-output)
- [Prompt stylings: what each way of writing gives you](#prompt-stylings-what-each-way-of-writing-gives-you)
- [Timing and storyboard rules](#timing-and-storyboard-rules)
- [Transitions that hold up](#transitions-that-hold-up)
- [Premium sound guide](#premium-sound-guide)
- [Google Flow workflow (checked Dec 2026, re-check limits in the prompt box)](#google-flow-workflow-checked-dec-2026-re-check-limits-in-the-prompt-box)
- [Faults Flow really made: every prompt must guard against them](#faults-flow-really-made-every-prompt-must-guard-against-them)
- [One-go prompt template](#one-go-prompt-template)
- [Failures seen most, and the fix](#failures-seen-most-and-the-fix)
- [Production methods: how to make the film, and how long it should be](#production-methods-how-to-make-the-film-and-how-long-it-should-be)
- [Concept and continuity: choosing the idea, then holding it together](#concept-and-continuity-choosing-the-idea-then-holding-it-together)
- [Creative Modes for AI Product Commercials](#creative-modes-for-ai-product-commercials)
- [Spec Ad / Full Campaign Workflow](#spec-ad--full-campaign-workflow)
- [Senior direction: what an experienced eye decides before the prompt](#senior-direction-what-an-experienced-eye-decides-before-the-prompt)
- [Material events: one action, a locked product, one true sound](#material-events-one-action-a-locked-product-one-true-sound)
- [Product rules and ranges: what the product may do, and films for a whole family](#product-rules-and-ranges-what-the-product-may-do-and-films-for-a-whole-family)
- [Camera & Motion Library](#camera--motion-library)
- [Prompt Formulas & Structure](#prompt-formulas--structure)
- [Long films: joining short clips into one film](#long-films-joining-short-clips-into-one-film)
- [Flow test results: what our prompts really gave](#flow-test-results-what-our-prompts-really-gave)
- [Restrictions, Known Failure Modes & QA](#restrictions-known-failure-modes--qa)
- [Finishing and testing: from good clips to a film you can publish](#finishing-and-testing-from-good-clips-to-a-film-you-can-publish)
- [What viewers say, and what to change](#what-viewers-say-and-what-to-change)
- [Social versions: TikTok, Instagram, Shorts and creator-style ads](#social-versions-tiktok-instagram-shorts-and-creator-style-ads)
- [Strategy library (14 to 136)](#strategy-library-14-to-136)
- [Strategies 137 to 228](#strategies-137-to-228)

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


---

## Production methods: how to make the film, and how long it should be

Read this when the user asks how to make a film, which method is best for a product, or how long it should run, and before planning any film of more than one clip.
The other guides say what to show. This one says how to build it.

**How sure we are.** Built on 25 December 2026 from Google's own pages, makers' written accounts, two research papers, our 5,900 viewed videos and a written study supplied by the user.
Nobody has yet compared these methods side by side on one product, and only M1 and M2 have been tried in Google Flow by us, in six tests. The "best for" advice is judgement from that evidence. Correct it when a real test disagrees.

### Contents

1. How to answer "what is the best way to make this?"
2. The 16 methods at a glance
3. Choose the method
4. Choose the length and the flow
5. By product: flow, length, method
6. The procedures
7. Rules that hold for every method
8. Where the sources disagree
9. Example answer

### 1. How to answer "what is the best way to make this?"

Give **one** recommendation, not a list. In this order:

1. **Method**, named in plain words, and one sentence on why it suits this product.
2. **Length and shots**, worked out with section 4, with seconds for each shot.
3. **What does not suit it**, one or two methods, each with the reason.
4. **What the user must supply**: photos, a phone clip, a 3D file.
5. **Steps**, copied from section 6 and filled in for this product.
6. **Credits**, and the backup method if the first test fails.

Then write the prompts. Ask a question only if the answer changes the method. Usually that is "Do you have the real product in your hands?" If there is no answer, assume the user has photos only and Google Flow.
Most good films mix two methods: one for the shots, one for the last picture of the pack.

### 2. The 16 methods at a glance

Label risk means how likely the pack is to change. Evidence: **G** Google documents the feature, **T** a maker reports a test or finished film, **O** seen in our own viewed clips, **A** advice only.

| | Method | In short | Label risk | In Flow | Evidence |
|---|---|---|---|---|---|
| **M1** | One prompt, timed shots | Product photo plus one prompt gives a whole short ad | Medium | Yes | G T O |
| **M2** | Storyboard sheet | One image of 4 to 6 frames, then one video that follows it | Medium | Yes | G T O |
| **M3** | Still first, then motion | Make and approve a picture for each shot, then animate each one | Low to medium | Yes | G T |
| **M4** | Start and end picture | Make both, the model fills the change between them | Low at both ends, higher in the middle | Yes | G T O |
| **M5** | Product references | Clean product views as ingredients, a new scene each time | Medium | Yes | G T |
| **M6** | Continue the shot | Extend a clip, or start the next from a saved frame | Grows with every step | Extend needs a paid plan | G T |
| **M7** | Film it, AI changes the world | Real phone clip of the real product, new background or light | Low, still check | Where uploads can be edited | G T |
| **M8** | Stand-in swap | Film or generate a plain unbranded object, then swap in the product | Medium | Same as M7 | T |
| **M9** | Real pack over an AI scene | AI makes the empty scene, the real cut-out goes on top in an editor | None from AI | Scene in Flow, join in an editor | T A |
| **M10** | Drawn path | Arrows on the picture show the camera or object where to go | Medium | Worth one test | T |
| **M11** | Moving still | Slow zoom or slide on an approved picture, in the editor | None after approval | No video credits | A |
| **M12** | Grey 3D guide | Simple grey boxes and a camera, then AI paints the look | Medium | No, needs a tool that follows a guide video | T |
| **M13** | Real 3D product | A true 3D model of the pack inside an AI world | None from AI | World in Flow, join outside | T |
| **M14** | Copy a camera move | A short clip lends its camera path | Medium | Check the prompt box | G A |
| **M15** | Motion graphics | Type, screens and shapes moved by an editor or by code | None | No | T |
| **M16** | One-chat film | An agent plans, makes, scores and edits up to 60 s | Medium | Ultra early access, desktop | G |

**Words only, no picture**, is not on the list on purpose. The model invents the pack. Use it only for empty scenes, textures and mood shots with no product.

### 3. Choose the method

**First, the shots.** Take the first line that is true.

| If | Use | Because |
|---|---|---|
| It is an app, a website or a service | **M15** with real screens | Video models change numbers and small words |
| The buyer may doubt that it works, fits, cleans or closes, and the user has the product | **M7** for that shot, M3 for the rest | Only a real shot is proof |
| The idea is one change: closed to open, raw to finished, parts to whole | **M4** | Both ends are approved before any motion |
| The camera must travel an exact path through a space, or many shots must hit exact seconds | **M12**. In Flow only: split it into cuts, or test M10 once | Words describe a path badly |
| One uncut action truly needs longer than one clip | **M6**, two or three links at most | Nothing else keeps the same movement |
| The film is 15 s or less, letters on the pack are large, and speed matters more than control | **M1**, or **M2** if the order of shots matters | One or two generations give a full ad |
| Anything else | **M3** | A bad picture is cheap to fix. A bad video is not |

**Then, the last picture of the pack.**

| The pack | Last shot |
|---|---|
| Large, simple letters | M3, checked at full size |
| Small print, a fine logo, a dial, engraving, a legal line | **M9** or **M11** with the real photo |
| It must turn and show its back | Film it, or **M13**. Never from one front photo |

**When to change method.** Two failed takes with the same fault mean the method is wrong, not the wording.

| Fault | Move from | To |
|---|---|---|
| Label keeps changing | M1, M2 or M5 | M3 with less movement, then M9 |
| Shots come in the wrong order or run together | M1 | M2, then M3 |
| Board or its borders show on screen | M2 | M3 |
| Good start, wrong ending | M3 | M4 |
| Middle melts between two good pictures | M4 | Bring the pictures closer, or cut between two M3 shots |
| Each clip is a little less like the pack | M6 | A cut to a new M3 shot made from the first photo |
| Camera ignores the path | M10 | M12, or simple cuts |
| Looks pasted on | M9 | Fix contact shadow, light side and grain |

### 4. Choose the length and the flow

There is no fixed length. **The story sets it, never the clip limit of the tool.** Decide it for the user and say why in one line.

1. **Write what the viewer must take away**, one line each. One line is one beat. Most products have two to four.
2. **Order the beats** so each one causes a question that the next answers: what is that, what is it made of, what does it do, what is it called.
3. **Give each beat its natural time:**

| Beat | Seconds | Why |
|---|---|---|
| Opening event | 1.5 to 3 | Enough to see one thing happen |
| Fast action: snap, click, splash | 1.5 to 2.5 | It is over quickly. Do not stretch it |
| Detail: stitch, dial, texture | 2 to 3 | Time to find it and enjoy it |
| Slow material: honey, cream, oil, steam, fabric | 3 to 5 | Rushing makes it look thin |
| Proof: it cleans, folds, fits | 3 to 6 | The viewer must see before, act and after |
| Change of place, light or use | 2 to 4 | Time to understand where we are |
| Pack, still | 2 to 4 | Read the name once, calmly |

4. **Add them up.** That is the length.
5. **Take out each shot in turn.** If nothing is lost, leave it out and shorten the film.
6. **Fit it to the place.** A paid social post usually wants the shorter end. A website, a launch or a shop screen can take the longer end. Obey a hard limit such as 6 s by keeping the opening, the best event and the pack.
7. **Only now plan the clips.** Generate about a second extra at each end of a shot and trim it. Three full 10 s clips do not make a safe 30 s film, because nothing is left to trim.

**What makes a film longer or shorter**

| Longer | Shorter |
|---|---|
| A process or a before and after | One sound, one snap, one shine |
| Slow, rich materials | Low price, bought on impulse |
| New kind of product that needs explaining | A product everyone knows |
| Several true features, a range, a high price | One feature |

**What research says, carefully.** In one published set of lab studies, viewers named the brand unaided after 60 s ads 23% of the time, 30 s 15%, 15 s 12% and 7 s 9%. Each extra second added less. Viewers there were made to watch, so real feeds are harsher.
In one brand's YouTube test the 30 s cut was skipped least, not the 15 s one. TikTok suggests 21 to 34 s for most ads but shows no data. None of these tells you the right length for a product, so use the steps above.

Above about 40 s the film needs a turn: a new place, light or question. Above 60 s, make two films unless the user has a reason.

### 5. By product: flow, length, method

Starting points, from judgement. Change them when the idea asks for it. The numbers are seconds per shot.
Where it says M7 and the user has no real product to film, use M3 for the look and leave the proof out. Never generate a result and show it as proof.

| Product | Flow | Shots and length | Make the shots with | Last picture | Does not suit |
|---|---|---|---|---|---|
| Perfume | light finds edge, glass, place or fabric, spray, pack | 3+3+4+3+4 = 17 | M3 | M9 or M11 for fine letters | M1 with orbits, M6 |
| Cream, serum | drop, texture, spread, pack | 2+4+3+3 = 12 | M3 | M3 | Fast cuts, M12 |
| Spa oil, honey, syrup | drop, ribbon of oil, light through glass, pack | 2+5+3+4 = 14 | M3 | M3 | M1 with many shots |
| Chocolate, sweets | snap, inside, fold or pour, pack | 2+2+3+3 = 10 | M1 to find the idea, M3 to finish | M3 | M12, slow openings |
| Cold drink | tab or drop, pour, bubbles, pack in frost | 1.5+2.5+2+3 = 9 | M1 or M3 | M9 if the can has small print | Liquid across the label |
| Hot food, restaurant | flame or steam, cook, cut open, full dish, name | 2+3+3+4+3 = 15 | M7, the real dish | M7 | Fully made food for a real menu |
| Packed food | ingredient, making, serving, pack | 2+3+3+3 = 11 | M2 or M3 | M9 | M6 |
| Jewellery | one glint, stone, metal line, whole piece | 2+3+3+4 = 12 | M3, moving light only | M11 or M9 | M5, turns, M6 |
| Watch | edge of light, dial, side, strap, whole watch | 2+3+3+3+4 = 15 | M3 | M9, or M13 if it turns | M1, anything that moves the hands |
| Shoes | step, sole, bend, side view | 1.5+2+3+2.5 = 9 | M7 for the bend, M3 for the rest | M3 | M6, turning past the photos |
| Bag, clothing | hand or air moves it, grain, clasp, inside, whole | 2+3+2+3+3 = 13 | M7 or M3 | M3 | M4 between two colours |
| Small technology | one edge, one part moves, feature seen, whole | 2+3+5+3 = 13 | M3, M4 for open and close | M9 for ports and screens | Invented insides |
| Machine, appliance | problem, start, work, result, whole | 2+2+6+4+3 = 17 | M7 | M7 or M9 | M1 for the proof |
| Cleaning product | dirt, use, clean line, room, pack | 2+3+5+3+3 = 16 | M7, one take | M9 | Any made-up cleaning |
| Furniture, home | light enters, material, use, room | 3+3+5+5 = 16 | M3, M4 for morning to evening | M3 | Fast cuts |
| Candle, craft | hands or tool, making, lit, still | 3+6+4+4 = 17 | M7 | M7 or M3 | M1, handmade work must be real |
| Car, bike | detail, line of light, road, whole | 3+4+8+5 = 20 | M3, M12 for road shots | M3 | M1 with many angles |
| App, service | problem, tap, result, name | 2+4+5+3 = 14 | M15 with real screens | M15 | M1 to M6 for screens |
| Range, gift set | one, its material, next, next, all together | 3+3+3+3+4 = 16 | M3, camera and set locked | M9 | M4 from one pack to another |

**Not in the table?** Ask what makes someone buy it. Its look: M3. Its result: M7. Something it turns into or opens to: M4. Its screen: M15. Then take the seconds from section 4: quick, hard materials run short, slow, soft ones run long.

### 6. The procedures

Credits use the rates in `long-films.md`, section 1: Omni 1 per second at 360p and 3 at 720p, Veo 3.1 Lite 10 per clip. Flow stills come from a separate allowance.

#### M1. One prompt, timed shots

**Good at:** a full ad fast, testing ideas. **Weak at:** small labels, exact timing, fixing one shot alone.
A maker published a 15 s drink ad made this way, and one hands-on test found three timed beats landed close to on time. Another tester found about one instruction in four was skipped.

1. Clean product photo in Flow as an ingredient.
2. Write the one-go template in `SKILL.md`: 3 to 5 shots for 10 s, one event each.
3. Make it at 360p. Judge idea, order and pack. If it is right, this can be the final film (test 5).
4. For more detail, upscale it on a paid plan. A 720p run is a new take. If only one shot is wrong, remake that shot with M3 and cut it in.

**Credits, 10 s film:** 10 at 360p, 30 at 720p. Two 360p takes and one at 720p cost 50.

#### M2. Storyboard sheet

**Good at:** order, one light and one palette over many shots. **Weak at:** detail, since each frame on the sheet is tiny.
Google's guide shows a sheet being followed "in order starting top left". Seen in our clips: a board kept the order in a skincare ad, but in others the grid itself moved, flashed in the first frame, or its captions appeared in the film.

1. List 4 to 6 shots in words. More than that leaves too little time for each in 10 s.
2. Make one sheet with the prompt in `SKILL.md`. Same product, set and light. No numbers, captions, arrows or borders.
3. Check the pack in every frame. Repair a weak frame with the product photo as reference.
4. Add the sheet and the product photo as ingredients. Write: "Use @Board only as a guide to the order, starting top left. Show each frame full screen, one after another. Never show the board or a grid."
5. Add the time for each shot, then sound.
6. Trim the first 0.3 s if the sheet flashes. If the grid shows twice, change to M3.

**Tested three times by us (tests 4, 5 and 6).** In test 6 the board gave the order and the set, but Flow ignored its close last picture. Test 5, with exact label words and at 360p, came out usable for 10 credits. In test 4: Order, set and ingredients were followed and the grid never showed. The label was invented in two close shots although the board had it right, so describe the label's frame and artwork exactly in the film prompt too. The sheet came out 16:9 with nearly square frames, so add: "Its frames are wider than this film: recompose every shot as a full tall 9:16 picture. Never stretch the product."

**Credits:** as M1.

#### M3. Still first, then motion (the default)

This is the "Nano Banana, then video" method. **Good at:** control, premium light, films of any length. **Weak at:** speed, since every shot is made alone.
It is the method most makers describe. One contest film of 34 s used about 10 frames first, and still kept only about 30% of its clips.

1. **Product truth.** Photograph front, 45 degrees, side, back, and the label close. Plain background.
2. **Hero still.** Make the best single picture in the film's set with Nano Banana. Approve pack, light and colours. This becomes the look for all shots.
3. **One still per shot.** Give the image model the product photo and the hero still. "Same product, same set, same light. New view: [size, angle, event about to happen]." You may find the shots on a sheet first, then remake each at full size and in the final shape.
4. **Compare with the real product** at full size: letters, cap, seams, count. Never animate a wrong still.
5. **Time them.** Put the stills in an editor for their planned seconds and play it with a rough sound. Cut what drags. This costs no video credits.
6. **Animate.** In Flow choose Video, then Frames, and add the still as start frame. Describe only what moves: one event, one camera move, what stays still, the last moment.
7. Draft at 360p, check first, middle and last frame, then final.
8. Join, one music track, titles in the editor.

A cropped or hidden side will be invented. Build the event into the still: a wave already forming moves well, a wave from nothing does not.
**Credits, four shots of 3 s each:** two drafts of each 24, one final of each 36, total 60.

#### M4. Start and end picture

**Good at:** opening, closing, assembling, day to night, raw to finished, landing exactly on the pack. **Weak at:** pictures that are too different, which jump or melt.
One studio made its 19 s perfume film from seven shots, each with a start and an end picture.

1. Decide the **end picture first** if the pack must land perfectly.
2. Make the second picture as an **edit of the first**, not a new picture: "Same photo. Change only: [the lid is open]." Camera, light and background stay.
3. List what must match: camera, light side, size, pack, props. Compare them side by side.
4. In Flow use Frames with a start and an end. Veo 3.1 Lite lists first and last frames. Omni shows the slots on the web, so check your prompt box.
5. Describe the journey: "The lid lifts straight up, slows and rests. Camera locked. No new parts."
6. Hold a moment at each end. Look at the middle frames, where faults hide.

**Parts coming apart:** 5 to 8 broad layers on one line, locked camera, no turning. Show only parts you know are real. Use the maker's drawing when buyers may rely on it.
**A change that runs badly forward** may run well backwards: make it falling apart, then reverse the clip. Never reverse a pour, smoke or walking.
**Credits:** Veo 3.1 Lite 10 per try.

#### M5. Product references

**Good at:** new angles and places for the same pack, many versions. **Weak at:** exact framing and small letters.

1. Two or three clean pictures, one job each: @Front for the pack, @Label for the letters, @Set for the room only.
2. Choose Video, then Ingredients. Name each and say what to take from it.
3. Describe the new shot. Do not describe the pack again in different words.
4. Go back to these same pictures for every shot, never to a frame from an earlier clip.

Flow lists Frames and Ingredients as separate modes. To get both, put the references into the still (M3), then animate it.
**Credits:** Veo 3.1 Lite takes ingredients only at 8 s, 10 per clip. Omni by the second.

#### M6. Continue the shot

**Good at:** one calm action longer than a clip. **Weak at:** labels, splashes, turning glass and moving cameras. Faults add up at each step.

1. End the first clip still moving, not settled. Ask for "carries on at the same slow speed to the last frame".
2. **Paid plan:** Extend, and describe only how the same action goes on. Add the product photo.
3. **Free plan:** pause where the picture is sharp and the movement steady, save that frame, and use it as the next start frame. It need not be the last frame. Say direction and speed again.
4. If the new clip starts with a pause, trim it. Look at 10 frames on each side of the join.
5. Compare with the **original product photo** every time, not with the clip before.
6. After two or three links, cut to a new shot made from the original photo.

A matching picture is not enough. If the speed or direction changes, the join shows. If it fails twice, cut to another angle.

#### M7. Film it, AI changes the world

**Good at:** proof, real food, handmade work, clothes that bend. **Weak at:** a bad original. AI does not make a dull shot interesting.
A reviewer testing a similar tool, Runway Aleph, found background changes the strongest use. Over all its jobs, about 6 in 10 first tries were usable.

1. Phone on a stand, window light from one side, clean lens. One action, 5 to 8 s, nothing crossing the label.
2. Keep other brands out of the picture. In one test real logos in the background made the tool refuse the edit.
3. Upload to Flow and select the part to edit: up to 10 s, or 15 s on paid plans. Google limits this to some countries. If it is missing, use M9.
4. One change: "Change only the background to [honey stone wall, late sun from the left]. Keep the product, its label, the hand, the movement and the framing exactly the same."
5. Compare label and shape with the original clip. Then change light, as a second step. Flow allows three follow-up edits.
6. Do not ask an edit for new camera movement. Film the movement.
7. Keep the real sound.

Never use the edit to improve the result being proved.

#### M8. Stand-in swap

**Good at:** difficult hand movements, and one good clip reused for a range. **Weak at:** products with a different shape from the stand-in.

1. Film or generate a plain, unbranded object of the **same size and shape**, doing the action.
2. As a video edit, with the product photo as reference: "Replace only the plain bottle with @Product. Keep the hand, movement, light and framing the same."
3. Check size, grip and shadow, then the label in every second.

One published test kept a label readable through a shake and a sip. That is one test, made with a paid service.
Do not copy someone else's ad and swap in your product.

#### M9. Real pack over an AI scene

**Good at:** exact labels, legal text, a safe last shot. **Weak at:** turning, hands, liquid touching the pack, strong reflections.

1. Cut out the sharp product photo as a PNG with a clear background. Do not redraw it.
2. Make the scene with its place empty: "Empty stone plinth, clear space in the centre. Locked camera. Mist moves only behind." Same height, lens and light side as the photo.
3. Place the cut-out in an editor such as CapCut or DaVinci Resolve. Sit it on something.
4. Add a dark contact shadow, a softer wide shadow, a faint reflection and a little grain. Match white and black levels.
5. Nothing crosses the front, unless it is a separate layer you control.
6. Watch the bottom edge once. If it slides or floats, use a locked scene.

**Halfway version:** put the real cut-out into a still, blend it with Nano Banana, check the letters, then animate with M3. Better movement, but the letters can change again.
**Credits:** one 8 s Veo 3.1 Lite scene 10.

#### M10. Drawn path

**Good at:** a flight path or an object's route that is hard to say in words. **Weak at:** repeatability.

1. Copy the start picture and draw one clear arrow, away from the label. Mark the start and end.
2. Prompt: "Follow the arrow as the camera path. Remove the arrow at once, it is never visible. [Speed]. [End view]."
3. Expect 2 to 4 tries. Look for leftover marks and trim the first frames.
4. Still wrong? Describe the path in words from the clean picture, or cut it into two shots.

#### M11. Moving still

**Good at:** the last pack picture, jewellery, small budgets. **Weak at:** anything that should really move.

1. Approve a sharp picture, at least 1.5 times larger than the film.
2. In the editor move slowly from 100 to about 106% over 3 to 4 s.
3. Add one soft light sweep behind or across it, plus a real sound.
4. Use it for one or two shots. A whole film of these looks like slides.

#### M12. Grey 3D guide

**Good at:** exact camera, timing and positions, cars, rooms, many shots. **Weak at:** preparation, and it needs a video model that accepts a guide clip, such as Seedance.
A London studio blocked out 27 shots this way for a 30 s film and generated 46 s in all. In a small comparison the camera, positions and cuts followed the plan better than with a prompt alone, yet one shot was clearer without it.

1. Build boxes in Blender at real sizes. Put a plain shape of the true product in place.
2. Animate the camera. Check the timing as a grey film.
3. Remove names, colours and fog, because models copy them.
4. Give the model the grey clip for movement only, plus product and look pictures.
5. Prompt what each box is, and "keep the camera and cuts exactly".

**In Flow today:** take stills from the grey film and use them to make M3 or M4 pictures.

#### M13. Real 3D product

**Good at:** turns, close-ups, moving parts, many films of one product. **Weak at:** cost and time for a single film. One watch commercial used a 3D model in AI places for exactly this accuracy.

1. Get the true 3D file from the maker, or have one built from measurements. A model made by AI from photos guesses the hidden sides, so check it.
2. Put the approved label file on it.
3. Render it with a clear background, using the scene's light side and camera.
4. Join it with the AI scene as in M9.

#### M14. Copy a camera move

1. Film the move yourself with a box in place of the product, 3 s or less.
2. Add it as a video reference where the tool allows. Google's developer guide allows up to three clips of 3 s. Check whether your Flow prompt box offers it.
3. "@Move gives the camera path only. Do not use its objects, light or place."
4. Compare with a plain "slow push-in" prompt. For simple moves, words are enough.

#### M15. Motion graphics

**Good at:** apps, prices, offers, numbers, titles, versions in several languages. **Weak at:** real materials.

1. Record the real screen or export the real design.
2. Write the words first. One thought on screen at a time.
3. Build in an editor, or let Claude write it as code with Remotion or HyperFrames.
4. Move for a reason: the finger taps, then the card opens. Hold each line long enough to read twice.
5. Mix with one M3 shot of the phone in a real place if it feels cold.

#### M16. One-chat film

Google's Flow agent can plan, make, score and edit up to 60 s from one chat. In December 2026 it is early access for Ultra on desktop, with more users planned for early 2027.
Give it the shot list from section 4, the product photos, the look and the ending. Do not let it choose the story. Check every shot as usual.

### 7. Rules that hold for every method

1. **Product photos stay the truth.** A frame from a clip is never the new reference.
2. **Time before motion.** Stills on a timeline show a boring film for free.
3. **Test the hardest shot first**, at 360p. If it fails, choose another method before making the easy ones.
4. **Plan each ending.** *Stop* for the pack. *Carry on* when the next clip continues the movement. *Impact* when the next shot shows the result. If every clip starts and ends slowly, the film stops and starts.
5. **Cut when you can, continue only when you must.**
6. **Letters, price and logo go on in the editor.**
7. **Say it plainly.** Show true parts and true results, and label AI work where the platform asks.

### 8. Where the sources disagree

| Question | One side | Other side | What this skill does |
|---|---|---|---|
| Give the model the whole storyboard sheet? | Google shows it, and makers use it | One storyboard tool's guide warns it may copy the grid or mix shots. Our clips show both results | Sheet for one short clip. Separate pictures when the label matters or the film has several clips |
| Animate the pack photo directly? | Quickest start | Makers quoted from Reddit saw flavours and small print change. A composed still did better | Put the product into the set first |
| Next clip from the last frame? | Common advice for long films | Several makers and our own rule say faults add up | Only for one unbroken action, two or three links |
| Ask an edit for a new camera move? | One tester got a good zoom-out | A later test of Omni 1.2 failed every time | Put the camera in the first prompt |
| Numbers on the board? | One guide wants them | Captions appeared inside films we viewed | No writing on the board. Say "starting top left" |
| Fixed cut patterns for 30 s? | The user's sixth study gives several | Our long films had about 16 shots in 24 to 60 s | Time each beat with section 4 |

Two research papers support planning with pictures. Methods using a drawn frame, or a start and end frame for each shot, scored better on consistency than the methods they were compared with. Those tests used stories and animation, not products.

### 9. Example answer

**User:** "I have a blue glass spa oil bottle. What is the best way to make the video?"

> **Use still first, then motion.** Glass and oil depend on light, and you can approve the light in a picture before spending video credits.
>
> **Length: 14 seconds, four shots.** One drop falls (2 s). Oil runs in a slow ribbon beside the bottle (5 s, because oil looks thin when rushed). Sun moves through the blue glass (3 s). The bottle stands still, name readable (4 s).
>
> **Not suited:** one prompt for everything, because the oil needs time and the label may change. Long continued clips, because glass reflections drift.
>
> **I need:** front and side photos, and one close photo of the label.
>
> **Steps:** 1. Make the hero picture of the bottle on wet stone. 2. Make the other three pictures from it. 3. Play them for 14 seconds with rough sound. 4. Animate the oil first, since it is hardest. 5. Animate the rest, join, add one music track.
>
> **Credits:** clips of 4, 7, 5 and 6 seconds leave room to trim. Two drafts of each cost 44 and one final of each costs 66, so 110, or three days on the free plan.
>
> **Backup:** if the label changes in the last shot, put your real bottle photo over the empty scene.

Then give the four picture prompts and four motion prompts.

---

## Concept and continuity: choosing the idea, then holding it together

Read this to choose between ideas, to plan how one shot hands over to the next, to plan several lengths at once, or for strategies 241 to 254.

Built from a written study of 278 portfolio references, supplied by the user. We read it; we did not watch the films. Its author saw a still
or part of a clip for 67, read the maker's own description for 77 (9 had both), and had only a title for 143. Nothing here has been test-run in
Google Flow. Where it disagreed with our own viewed evidence, ours was kept.

### Contents

1. Say the idea in one sentence
2. Four tests that kill weak ideas
3. Score three ideas
4. Pick one world, add at most one more
5. The handover sheet: how shots connect
6. Which join to use
7. Plan all the lengths together
8. Sound that matches the distance
9. Strategies 241 to 254
10. Ready example: strategy 250, fruit drink

### 1. Say the idea in one sentence

"[Buyer] wants [feeling or result]. [One true thing about the product] gives it. We show this by [one physical event], and end on [the pack or proof]."

Example: "Someone tired wants a calm evening. The oil is slow and thick. We show it by one drop that takes the whole film to land, and end on the bottle in still water."

If the sentence needs "cinematic", "luxury" or "particles" to sound good, there is no idea yet.

### 2. Four tests that kill weak ideas

1. **Rival test.** Put a competitor's pack in the film. If it still works, the idea is not about this product.
2. **Tool test.** Would it still be a good idea drawn in pencil? If not, it is only an effect.
3. **After the bang.** What does the viewer understand after the splash or explosion? If nothing, use a smaller, exact action.
4. **Promise test.** The opening asks a question. Does the last picture answer it?

### 3. Score three ideas

Offer three ideas that differ in the product truth they use, not only in colour. Score each line 0 to 5, multiply by the weight, divide the total by 5.

| Question | Weight |
|---|---|
| Is the product exact and easy to recognise? | 20 |
| Is there one clear benefit? | 15 |
| Could only this product use the idea? | 15 |
| Does something carry the eye from shot to shot? | 10 |
| Are light, colour and material under control? | 10 |
| Does it open, prove and pay off? | 10 |
| Can the movement be made believably in short AI clips? | 10 |
| Does it work muted, with one clear hero sound? | 5 |
| Does it end on a still, readable product in the right frame shape? | 5 |

Say one line of evidence for each score. The weights are a working guide, not measured facts.
**Drop it at any score** if the product is wrong, a claim is untrue, the label cannot be read, or the inside of the product would have to be invented.

### 4. Pick one world, add at most one more

| World | Picture | Movement | Hero sound | Goes wrong when |
|---|---|---|---|---|
| **Quiet luxury** | Few things, dark space, controlled reflections | Slow push, long hold | One close touch | Nothing happens |
| **Clean precision** | Centred, pale, even light | One part moves on one line | Exact click | Cold, or sounds like a medical claim |
| **Energy** | Low angle, diagonal, rough ground | Wait, burst, contact, settle | Footfall, air | Product becomes a blur |
| **Appetite and touch** | Macro, side light, true texture | Slow liquid, one break | Crack, pour, fizz | Every liquid moves like water |
| **Built and technical** | Edge light, layers, one axis | Parts align and stop | Soft lock | Invented inner parts |
| **One odd thing** | Ordinary place, one impossible change | Cause, surprise, calm | Real street or room | Two impossible things at once |
| **Craft** | Warm side light, worn tools | Hands, process, finished piece | Real tool | Fake factory story |
| **Daily ritual** | Real window light, real surfaces | One habit, start to finish | Room and cup | Too polished to believe |

Mixing three or more is the usual reason a film looks expensive but says nothing. A planned clash of two can be strong: smooth earbuds on wet moss, or one red point in a black room.
**Let the look come from the product.** A writing tablet can have paper grain. A soft shoe can look like warm film. Do not add grain only as a filter.

### 5. The handover sheet: how shots connect

For films with three or more shots, fill this in before writing prompts. It takes a minute and prevents most jumps.

| Shot | Eye lands at | Stays the same | Changes | Feeling |
|---|---|---|---|---|
| 1 | left third, glint on cap edge | blue glass, light from left | dark to first light | what is it? |
| 2 | left third, shoulder curve | same curve and light | edge becomes glass | touch |
| 3 | centre, drop falling | blue, light from left | still to moving | calm grows |
| 4 | centre, full bottle | all of it | movement stops | rest |

- **Always keep at least two of these across a cut:** place in frame, colour, shape, light side, direction of movement.
- **Never change direction, brightness and size in the same cut** unless the shock is the idea.
- If a glint leaves on the right, start the next shot with the eye on the right.
- The background must not be larger, brighter and faster than the product at the same moment.
- To keep the product and set themselves the same, fill in the lock sheet in `material-events.md`, section 2.
- Write each prompt's first and last picture from this sheet. The last picture of one clip should agree with the first of the next.

### 6. Which join to use

| Situation | Use | Fails when |
|---|---|---|
| Same place, same action | Cut in the middle of the action | Hand or direction flips |
| Different size, similar shape | Shape match in the same spot | The two shapes have no link in the story |
| Time passes | Plain cut, or a slow dissolve in a calm film | A half-seen double label |
| New mood in a luxury film | A highlight passes, then the new light | It looks like a laser |
| Moving past something | A post, door edge or hand fills the frame | The next colour does not fit |
| Quiet film, new place | Let the next sound start 0.3 to 0.5 s before the picture | The sound has no source |
| The final pack | No effect. Stop and hold | Text and glints keep bouncing |

A join that bends the label has failed, however good it looks. Add sound that leads or trails a cut in the editor, not in the prompt.

### 7. Plan all the lengths together

Decide the 6, 10, 15 and 30 s versions while planning, not by trimming at the end. Each needs its own opening, proof and still ending.

- **6 s:** clue, one action, pack. The pack holds 2 s or more. Omni can make it in one clip; with Veo 3.1 Lite, choose 6 s.
- **10 to 15 s:** add one proof. Use the shot budget in `SKILL.md`, which comes from ads we measured.
- **30 s:** add a second proof and a change of place or light. See `long-films.md`.
- **Several features?** Make one tiny film for each, with the same camera side, light and ending, instead of one crowded film.
- **Range of colours or flavours?** Make one exact master, then change one thing.
- **Tall and wide:** compose each one. Do not crop a wide film into a tall one.

### 8. Sound that matches the distance

- Macro picture: close, dry, detailed sound. Wide picture: softer, with the room around it.
- Match the size. A small cap gets a small click, not a boom.
- Thick liquid is low, soft and slow. Thin liquid is bright and quick.
- Let silence come just before the one action that matters.
- The product's own sounds can become the rhythm. See 245.
- Flow makes sound with the picture, so keep sound lines in the prompt. For joined films ask for effects and room tone only, then add music once.

### 9. Strategies 241 to 254

Same format as the other lists. `1` = works as one shot, `+` = needs cuts. The last mark says what the study's author had: `s` a still or part of a clip, `t` only the maker's own description.
Learn the idea, never copy the film.

241. **On the test rig** `+` The product sits in a dark machine that presses, bends or shakes it once, then stands on the real ground it was made for. *Shoes, tools, luggage.* `s` S: clamp, one press, silence, footstep. Suggest care, not a test result.
242. **The product draws the cut** `+` The line it makes becomes the next picture: a pen stroke becomes a road, a stitch becomes a seam, icing becomes a hill. *Pens, sewing, icing, printers.* `t` S: the real stroke runs over the cut.
243. **One cloth, many moods** `1` Fabric falls over the product, wraps it tight, then slides off. Repeat the same move with a new cloth for each version. *Gifts, luggage, perfume, festival ranges.* `t` S: heavy cloth, pull, soft fall.
244. **Nature already does it** `+` A living thing shows the quality first: a stem bends and returns, a leaf sheds water. Cut to the product doing the same in the same frame. *Flexible shoes, raincoats, soft fabric.* `t` S: leaf, then cloth, same rhythm. Only if the product truly does it.
245. **Its own sounds make the song** `+` Cap, step, pour and click repeat until they are the beat. Pictures cut only on those sounds. *Shoes, drinks, keyboards, cosmetics.* `t` S: nothing but the product. Build the rhythm in an editor.
246. **One feature, one tiny film** `+` Three or four films of 6 s with the same light, angle and ending. Each shows one feature by one action. *Speakers, shoes, bottles, bags.* `t` S: a new action sound, the same last note.
247. **Edge over the wave** `1` A thin product seen exactly side-on, held level above slow dark ripples that echo its line. One highlight runs along the edge. *Phones, knives, bars of chocolate, slim packs.* `s` S: low water, one long clean tone.
248. **The ball finds its way** `1` A ball rolls along a clean wooden track, one simple turn, and stops against the product or drops into its place. *Services, apps, toys, easy-to-use goods.* `s` S: wood roll, small knock, stop.
249. **The mechanism shows the colour** `1` Everything is black. A switch slides or a lid turns and the one bright colour appears underneath. *Devices, lipstick, tools, lids.* `s` S: slide, one firm click.
250. **Harvest line** `+` Oversized fruit rolls on a clean steel belt through a glasshouse, wet and glowing. The pack comes along the same belt in the same place. *Juice, scent, shampoo, jam.* `s` S: rollers, drops, soft stop. Show only true ingredients.
251. **Colour lives in the thickness** `1` Light passes slowly through a coloured, see-through part, so the deep edge is richer than the thin middle. Whole product after. *Soap, glass, resin, jelly, sunglasses.* `t` S: near silence, one glass tone.
252. **Two textures meet** `+` Oil and cream, or crisp and soft, move from opposite sides with the same light, touch once, then the pack stands between them. *Two-step skincare, filled sweets.* `t` S: one thick, one thin, a small meeting sound.
253. **What it was, what it is** `+` The true source material, the true process, the finished thing in the same place and size. *Reused glass, handmade paper, leather offcuts.* `t` S: rough, working, smooth. Only with facts from the maker.
254. **Rings from the part** `1` Dial, speaker or button stays centred and soft rings spread from it, colouring the set in the product's own colour. *Speakers, watches, game pads, lids.* `s` S: one low pulse for each ring, then still.

| Need | Try |
|---|---|
| Safest with one front photo | 251, 254; 247 needs a side photo |
| A set of posts from one idea | 243, 246, 249 |
| Food and drinks | 242, 250, 252 |
| A service or app | 246, 248 |
| First and last frame needed | 243, 248, 249 |

### 10. Ready example: strategy 250, fruit drink (Omni, 10 s, 9:16)

Not test-run yet. Change the fruit to the one that is really in the product.

```
10-second fresh drink film, 9:16, 5 shots with clean cuts.
@Bottle is the exact product: same shape, cap, colour and label whenever it appears, label upright and sharp. Use @Bottle only as reference; never show the reference photo itself.
Look: a clean steel roller belt inside a bright glasshouse, soft morning light from the left, pale green leaves far behind in soft focus. Palette: mango yellow, silver, soft green. Real fruit skin with small marks and water drops.
[0-1.5s] Low at belt height: one huge ripe mango rolls slowly towards the lens and stops, wet and glowing. The yellow bottle cap is visible, soft, further back on the belt. Locked camera.
[1.5-3.5s] Macro: one drop of water runs down the mango skin in the centre of the frame. Locked camera.
[3.5-5.5s] Top view: a clean half mango rests on the steel, thick golden juice spreads slowly beside it. Locked camera.
[5.5-7.5s] Same belt, same low angle as the first shot: @Bottle glides in upright from behind and stops where the mango stood. Locked camera.
[7.5-10s] Front view: @Bottle centred, one mango soft behind it, small drops on the glass away from the label, very slow push-in, almost still to the last frame.
Music: 80 BPM, light plucked bass and soft wood percussion, stops at 7 seconds, one warm note on the final shot.
Sound effects: slow metal rollers from 0s, one round drop at 2.5s, thick juice at 4s, a soft solid stop at 7s. Close and natural.
Ending: the last note fades into quiet glasshouse air.
No dialogue, no on-screen text, no people, no extra bottles, no other logos, nothing crosses the label, highlights never clip.
```

---

## Creative Modes for AI Product Commercials

Each mode below is a distinct creative/structural direction. Pick one (or combine two) based
on product category and goal — don't default to the same mode for every request. Modes
describe *look and structure*; pair them with a narrative arc from `spec-ad-workflow.md` when
building anything longer than ~10 seconds.

---

### 1. Studio Reveal + Macro + Context Shot

**What it is:** Product emerges from near-darkness in a seamless studio (specular light
travels across an edge, backdrop lifts from black to lit), then cuts to extreme macro detail
shots of 2-4 distinct features, then cuts to a real-world context shot (worn, used, placed).

**Best for:** Footwear, tech accessories, watches, tools — anything with distinct tactile
details worth isolating.

**Structure:** Typically 3 phases — reveal (2-2.5s) → macro detail sequence (3-4 hard-cut
segments, ~1s each) → context/use shot (1.5-2s). State exact cut timestamps; specify camera
motion per phase (orbit+push-in for reveal, locked macro with slow product rotation for
details, tracking shot for context).

**Key discipline:** Name every macro subject precisely (e.g. "lacing area: cream flat laces
crossing metal eyelets, gold dubrae, toe-box perforations" not "close-up of the shoe"). Vague
macro direction is where logo/text hallucination happens most.

---

### 2. Liquid Formation / Signature Opener

**What it is:** The product materializes from flowing liquid, smoke, or particles as a
recurring branded device — same mechanic every time, product swaps. Liquid physically
resolves into the exact uploaded product on the final frame of the opener.

**Best for:** Fragrance, skincare, beverages, luxury goods — anything liquid-adjacent or
wanting a premium "unveiling" feel. Works well as a signature device across a product line.

**Structure:** Opener is short (2-3s) and constant across a whole series; everything after it
should be product-specific and never reuse the same environment/choreography twice.

**Key discipline:** Match the liquid's viscosity/color/behavior to the product itself (thin
and clear for a fragrance mist, thick and glossy for a cream). Never let the liquid effect
obscure or graze the logo. State explicitly: "the transformation ends here — no repeated
transformation effects later in the video."

---

### 3. Multi-Angle Product Sheet → Video Pipeline

**What it is:** A two-stage process. Stage 1: generate a still reference sheet — 4-5 angles
of the exact same product (3/4, front hero, side, back, macro) on a clean backdrop, used as
the single source of truth. Stage 2: animate from that sheet.

**Best for:** Apparel, watches, anything where the model needs multiple consistent angles
across a longer or multi-shot video (footwear, jewelry, packaged goods with detailed
branding).

**Structure:** Stage 1 prompt must be exhaustive — exact material/color/proportion/logo
description, explicit view labels, format/layout instructions, "no invented details" lock.
Stage 2 prompt references the sheet as `@sheet` or `@image1`/`@image2` and never re-describes
the product — only motion, camera, and environment.

**Key discipline:** The character-sheet stage is worth over-investing in; every downstream
shot inherits its accuracy or its errors.

---

### 4. Storyboard Compression (Panel Grid → Single Prompt)

**What it is:** Plan the commercial as a written storyboard (e.g. 9 panels in a 3x3 grid,
each with its own framing/action/lighting), then compress that storyboard into one dense,
continuous generation prompt with implied timing per beat.

**Best for:** FMCG/CPG products (food, drink, supplements) needing a full "morning routine" or
"before/during/after" arc within a short clip.

**Structure:** Write the full panel-by-panel storyboard first (title each panel, describe
composition/lighting/action), establish a consistent color palette and "motion arc" line
across all panels, then convert to a flowing prompt that references each beat's timing
(e.g. "0-1s...", "1-2s...").

**Key discipline:** Keep one consistent color palette and mood word set named explicitly in
every panel description, or the compressed prompt drifts stylistically between beats.

---

### 5. Problem → Solution → Reveal (Functional Demo)

**What it is:** A narrative demo: visible problem (stain, mess, friction) → product acts on
it → clean/resolved result → product hero shot.

**Best for:** Cleaning products, functional/utility products, anything selling efficacy over
aesthetics.

**Structure (30s version):** 0-6s friction/problem, 6-20s product in action, 20-26s payoff,
26-30s packshot. Shorter versions compress proportionally but keep all four beats.

**Key discipline:** The transformation must be *physical and literal* — show the mechanism
(water breaking apart dirt, detergent particles catching light) not just a magic disappearance.
Explicitly forbid unrelated ingredients/objects appearing (a strict negative-constraint list
matters more here than in most other modes, since demo scenes tend to accumulate clutter).

---

### 6. Overhead Flat-Lay Macro

**What it is:** 90-degree top-down shot, product nested into a themed bed of organic/thematic
objects (fruit, ingredients, fabric, petals) with studio macro lighting. Written more like a
still-photography brief than a cinematography one.

**Best for:** Beauty, skincare, food/beverage — anything where an aesthetic, editorial,
Pinterest/Instagram-native single-frame or slow-pan look fits better than active camera work.

**Structure:** Usually near-static — a slow pan or micro-dolly rather than complex camera
movement. Specify still-photography parameters explicitly: lens (e.g. 85mm macro), shutter
speed, ISO, aperture, resolution, aspect ratio — this register benefits from photographic
precision language more than cinematic verbs.

**Key discipline:** Name the surrounding objects specifically and thematically tied to the
product's flavor/scent/ingredient story, not generic "flowers and leaves."

---

### 7. Source-Material Transformation

**What it is:** An existing piece of content — a menu, poster, package, page — physically
transforms/emerges into 3D, with the source material staying intact and legible underneath or
around the transformation.

**Best for:** Restaurants (menu → dish), any business with existing print/graphic assets they
want brought to life rather than replaced.

**Structure:** Establish the full source material first, then each element (dish, product,
etc.) emerges from its exact position on the source, tied to a camera move traveling across
the source material.

**Key discipline:** Only transform elements clearly identifiable in the source — never invent
items not present. Give each transformed element behavior appropriate to what it actually is
(steam only on hot items, never on cold; condensation only on chilled items; no exaggerated
magical effects — the transformation should read as physical and elegant, not cartoonish).

---

### 8. Multi-Shot VFX Formula (Macro → Reveal → Impact → Orbit → Slow-Mo → Hero)

**What it is:** A reusable six-beat rhythm retargeted per product: macro detail → product
reveal → dynamic VFX impact (water/ice/chocolate/milk/coffee — matched to the product) →
camera orbit → slow-motion → final hero frame.

**Best for:** Beverages, snacks, any packaged product with an evocative surrounding
substance (a drink's condensation and ice, a chocolate spread's flowing ganache, a cereal's
milk splash).

**Structure (6-8s):** 0-1s macro detail, 1-2s product reveal (fast pull-back), 2-4s VFX
impact (the substance explodes/sweeps around the product), 4-5.5s camera orbit with
parallax, 5.5-7s extreme slow-motion on the VFX peak, 7-8s hero finish with a light sweep
across the logo.

**Key discipline:** Match the VFX substance to the actual product category (water/ice for a
cold beverage, chocolate/hazelnuts for a spread, milk/cookies for cereal) — never generic
"sparkles" or unrelated particles. The product stays rigid and centered throughout; only the
substance, camera, and light move.

---

### 9. Model + Product Pairing (Editorial)

**What it is:** A generated human model wears/uses/interacts with the product in an
editorial, fashion-commercial register — slow wrist/hand reveals, intense or serene gaze,
tailored camera language.

**Best for:** Watches, jewelry, fragrance, fashion accessories — luxury goods that benefit
from human context and scale.

**Structure:** Typically needs two reference sheets (product + model/character turnaround),
generated separately, then combined in the video-generation stage. Use a slow, deliberate
pace — cinematic stillness reads as luxury more than fast cuts do.

**Key discipline:** Keep the model's expression/wardrobe consistent across the whole piece by
locking it in the reference sheet, same as the product. The product should get at least one
true macro hero moment independent of the model (not always in-hand).

---

### 10. Gimmick / Franchise Device

**What it is:** A memorable non-product mechanic (a visual gag, superhero-style effect, or
other signature device) that wraps around any product and can be reused across a whole
product line by only swapping the product description.

**Best for:** Playful/youth-oriented brands, building a recognizable recurring social series.

**Structure:** Keep the mechanic, backdrop, and "performer" element fixed and identical every
time; only the product being acted upon changes. Write the prompt so the swappable part is
clearly isolated (a single sentence describing the product) from the fixed mechanic.

**Key discipline:** Keep any text/branding on the product short and high-contrast — anything
long or low-contrast is the first thing to blur or drift during a fast mechanic.

---

### 11. Illustration / Style Transfer

**What it is:** Turning a real product photo into a stylized illustration treatment
(papercut, claymation, anime, watercolor, etc.) rather than photoreal cinematography.

**Best for:** Children's brands, storybook/craft aesthetics, seasonal or campaign-specific
stylization.

**Structure:** Usually a single still image, not a video. Describe the target medium's
physical characteristics precisely (paper layer depth and cut edges for papercut; brush
texture and pigment pooling for watercolor) rather than just naming the style.

---

### 12. UGC-Style Creator Video

**What it is:** A generated "creator" holds/shows the product on camera in an authentic,
handheld-but-smooth, casual register — mimicking organic social content rather than a polished
commercial.

**Best for:** Beauty, skincare, consumer apps, anything performing well as native social
content (TikTok, Reels).

**Structure:** Single creator, single product, single setting, single simple gesture (lift,
turn toward camera, one natural expression). Natural daylight, handheld-but-stable camera.

**Key discipline:** No fake/implied claims, no readable fake label or nutrition text, no
distorted hands — hands and faces are the highest-risk element in this mode. Keep the spoken
hook (if any) short and natural, not scripted-sounding.

---

### 13. Spec Ad (Full Campaign Concept)

**What it is:** A complete, portfolio-grade concept commercial (typically up to 30 seconds)
built from a proper creative brief, not just a prompt — used to pitch an idea or demonstrate
directorial judgment rather than to promote a specific real launch.

**When to use:** The user wants a full campaign piece, a portfolio/pitch piece, or explicitly
asks for something longer/more complete than a single reveal clip.

**See `spec-ad-workflow.md` for the full process** — brief template, reference planning,
30-second structures, and labeling/ethics requirements specific to spec work.

---

## Spec Ad / Full Campaign Workflow

Use this when the user wants a complete concept commercial (typically up to ~30 seconds)
rather than a single reveal clip — a portfolio piece, a campaign pitch, or anything with a
real narrative arc across multiple beats.

### Step 1: Creative brief (before writing any prompt)

Fill this out first — every line should visibly affect what ends up on screen. A vague tone
word like "quiet confidence" needs to be translated into concrete camera/performance/sound
choices, not left as an adjective.

```
Brand: [name + category]
Product: [specific product or feature]
Target audience: [one-sentence description]
Tone: [cinematic / punchy / emotional / playful / clinical / luxury / etc.]
Campaign hook: [single message the viewer should remember]
CTA: [what the viewer should do next]
Deliverable: [duration]-second [aspect ratio] concept [with/without audio]
```

Show the campaign hook through action in the visuals — don't rely on unsupported on-screen
text claims to carry it.

### Research the product (every product, before the prompt)

The user asked for this as a habit: look for anything that could be used in the frames, not only ingredients. Pictures often leave things out, and the website usually holds the detail that makes a film belong to one product.

**What to look for**

| Look for | It can become |
|---|---|
| Ingredients, scent notes, flavours | The opening detail, the ingredient shot, props in the last shot |
| Texture, colour, thickness, finish | A drop, pour, swipe or foam that behaves like the real one |
| How and when it is used | The action, the hour and the light |
| The place, story or meaning of the name | The set |
| Patterns, emblems, embossing, colours on the pack and box | Matching shapes, shadows, palette |
| Materials and craft: brass, clay, wood, cloth | Surfaces and vessels |
| Other products in the range | A shared look, or something to stay different from |
| What the product does when handled | The hero sound |

Choose for the one idea. Two or three finds used well are better than ten in one film. Offer the rest to the user as spare ideas.

#### Steps for ingredients

1. **Read the pictures.** List every fruit, flower, leaf, root, grain and spice in all the pictures sent. If one is unclear, say what it looks like and do not guess.
2. **Search the brand's own website** for the exact product name and size. Open the product page and take the key ingredients or scent notes. Brands with a page per country may list different things, so check more than one.
3. **If the page names none,** look at the same scent or range in another product, such as the perfume or the gift set, and say that the source is a sister product. If nothing is found, ask for a photo of the back of the pack. Never fill the gap from memory.
4. **Make a short list:** ingredient, in the picture, on the page, source link.
5. **Choose.** Keep everything in the brand's picture. Add the key ingredients from the page. Up to about six kinds stay clear in one shot (test 4). If there are more, keep the ones named first and tell the user which were left out.
6. **Say what each one looks like**, so the model draws the right thing: "fresh turmeric root, cut open, bright orange inside", not "turmeric". Search for what an unfamiliar plant looks like.
7. **Give each one a place** in the ingredient shot and in the last shot, below the label. The hero ingredient can also open the film.
8. **Tell the user** where each came from, with links, and point out any mismatch.

**Limits**
- Plants beside a pack read as its contents. If something is only in the advert picture, say so, and suggest checking the list on the pack before a paid advert.
- Take facts and names from the website, not claims. Words such as "brightens" or "reduces dark spots" stay out of the film unless they are approved.
- Website photos are for learning what belongs there. Use the user's own product photo as the reference.

**Two examples, checked 29 December 2026**

| Product | In the brand's pictures | On the brand's site | What the prompt used |
|---|---|---|---|
| Mirissa body spray | Pineapple, mango, frangipani, leaves that look like aloe, petals that look like water lily | [This spray, UK page](https://spaceylon.co.uk/products/mirissa-body-spray-200ml): aloe vera, mango, pineapple. [Perfume in the same scent](https://lk.spaceylon.com/products/mirissa-eau-de-perfume-50ml): also water lily and jasmine | All six. Frangipani was marked as picture only |
| True Turmeric serum | Turmeric root and powder, coconut, rice stalks, lemon | [Sri Lankan page](https://lk.spaceylon.com/products/true-turmeric-vitamin-c-glow-renewing-treatment-serum-30ml): turmeric, rosehip, pineapple, marigold; non-sticky; used at night. [UK page, full list](https://spaceylon.co.uk/products/true-turmeric-vitamin-c-glow-renewing-treatment-serum-30ml-copy): also lemon peel oil and rice bran oil. No coconut, and no pineapple in the full list | Everything in the pictures, plus marigold. Coconut is picture only. Spare idea: evening light, because it is a night serum |

### Step 2: Plan reference assets

Give every reference one named job (see the reference-role system in
`prompt-formulas.md`):

- **Product reference** — protects shape, material, label placement, color
- **Style reference** — defines lighting, palette, set design, or lens character
- **Motion reference** — demonstrates a camera route, gesture, reveal, or transition

Contradictory references (e.g. two style images pulling in different lighting directions)
create conflicts the model can't resolve — pick one per role.

**Keep the reference set small.** Even if a platform allows many references, treat that as a
ceiling, not a target. A few purposeful assets (a couple of product angles, one lighting
reference, one motion reference) beat a crowded, redundant board. Drop any asset whose role
can't be named in one phrase.

**When to add a "white-model"/blocking reference:** for scenes with several people, a precise
camera orbit, foreground crossings, or an exact final composition — use a simple spatial
blocking diagram (subject positions, depth layers, eyelines, camera path) so the generation
model has unambiguous staging to follow, separate from the product/style references that
control appearance.

### Step 3: Write the timed prompt

Structure: **subject + scene + camera movement + style/tone + audio direction + output
intent**, then layer in explicit timing and preservation rules. Break anything over ~10
seconds into timestamped beats — never leave timing implicit in a multi-beat piece.

**Example shape (adapt duration/beats to the brief):**
```
[Unofficial spec concept / campaign concept] for [the product, referencing the uploaded
image]. [One-line scene setup].
0-[X]s: [beat 1 — hook/detail], [audio cue].
[X]-[Y]s: [beat 2 — main action/product in use], [audio cue].
[Y]-[Z]s: [beat 3 — payoff/reveal], [audio cue].
[Z]-[end]s: [closing beat — packshot/hero hold], [final audio note]; hold [X]s.
[Tone/production register]; [restrictions — no invented logo changes, no text, etc.]
```

Common errors to avoid: leaving tone as an abstract word without naming the shot/speed/
lighting/sound that expresses it; omitting time ranges (this hides what actually matters
most in the beat); trying to change the product, actor, environment, camera, and style all
within a single beat — assign one visible job to each beat instead.

### Step 4: Generate, review, iterate

**First-pass review — check for:**
- Does the idea/hook land in the opening?
- Does each beat visibly serve the brief?
- Does the product stay recognizable throughout?
- Do audio accents match visible action (if audio is used)?
- Can the final frame hold a CTA?

When something's wrong, identify the *first* failed beat specifically — don't just note "make
it better." Trace the failure to the reference or prompt segment responsible (product image
for geometry drift, motion reference for a weak camera path, timing for a rushed close) and
revise only that one variable before regenerating.

**Cost/iteration discipline:** prove the hook at the lowest practical duration/resolution
first, then expand the approved structure to full length/quality. Don't run full-length,
full-resolution generations while still testing the core idea.

### 30-second ad structures

For the method and length use `production-methods.md`. For joining short clips, with credits, use `long-films.md`.

Pick one narrative arc and map it onto the timed-beat prompt above:

**Problem → Solution → Product Reveal**
`0-6s` visible friction/problem → `6-20s` product in action → `20-26s` payoff →
`26-30s` packshot. Best for DTC/functional products — demonstrate value before the closing
claim.

**Cinematic Open → Brand Moment → Emotional Close**
Atmospheric opening → product/service revealed by ~8s → one memorable movement developed
through ~24s → resolves on an emotional final image. Best for automotive, travel, fashion,
lifestyle.

**Hook Statement → Proof → CTA**
Open with one audience problem/hook → show 2-3 concrete outcomes/proof points → finish with a
direct call to action. Best for SaaS, apps, service products.

### Spec-ad ethics & labeling

Spec work (a self-initiated concept for a brand that hasn't commissioned it) is common in
portfolios but must not imply endorsement or official status:

- Label it clearly: "Unofficial spec concept" or "Concept — not an official ad."
- Never present it as commissioned or distribute it as if it were an official brand asset.
- Don't copy protected campaign copy or exact existing ad creative.
- Respect trademarks and the rights of any source assets used.
- When sharing/publishing, briefly explain the brief, the creator's role, and that AI
  supported production — this reads as demonstrating judgment, not just generation access.

---

## Senior direction: what an experienced eye decides before the prompt

Read this when choosing camera, lens, light, colour, rhythm or sound, when judging a draft, or when
asked why something looks cheap. It is written as decisions, not theory.

It rests on several thousand product videos viewed as still frames, plus a smaller set checked from first to
last frame for movement. Section 15 says exactly how many stand behind each area and where the evidence is thin.
In the graded part, the speed, brightness and colour strength of good and weak films were nearly the same.
**What separated them was one clear idea.** So decide the idea first, then the craft.

### Contents

1. Five decisions before any prompt
2. What makes a frame attractive
3. Lens and distance
4. Camera height, angle and movement
5. Light by material
6. Colour and gradients
7. Flow: why one shot should lead to the next
8. Sound decisions
9. What suits which product
10. Cheap or premium: side by side
11. Judging a draft in 60 seconds
12. Notes on the user's two films
13. How products behave on camera in AI clips
14. Direction rules from 1,560 product-only brand films
15. How many videos stand behind each area

### 1. Five decisions before any prompt

1. **What is the one picture people will remember?** Build that shot first. The rest exists to deserve it.
2. **What does the material do best?** Chocolate snaps and folds. Glass glows. Leather creases. Foam rises. Film that.
3. **Where is the dark?** Light only looks expensive next to shadow. Decide what stays unlit.
4. **What is the only colour?** Let one colour belong to the product and keep it out of the set, or fill the whole set with it. Not halfway.
5. **What will you leave out?** Name two attractive things you decided not to show.

### 2. What makes a frame attractive

- **One hero, clear in half a second.** Squint: if two things compete, remove one.
- **Empty space with a purpose.** A third of the frame holding food and two thirds of calm wall looks more costly than a full table. Space also holds the title.
- **Depth in three layers.** Something soft in front, the hero sharp, something soft behind. A leaf edge or glass rim in front is enough.
- **A contact shadow.** Without it the product looks pasted. Ask for "a tight soft shadow directly under the product".
- **One living thing.** Steam, one drop, moving light, a flame. A frame with nothing alive is a photo. A frame with four is noise.
- **Evidence of touch.** A finger pressing, crumbs, a crease. Perfect surfaces look like computer images.
- **Cropped on purpose.** Either the whole pack with air around it, or so close that it is texture. The half-cropped pack is the most common beginner frame.

### 3. Lens and distance

Models respond to lens words as a look, not as real optics. Use one or two, with the distance.

| Ask for | It gives | Use for | Avoid for |
|---|---|---|---|
| 100 mm macro, shallow focus | Texture, wet edges, calm background | Food, skin, stitching, gears | Showing what the product is |
| 85 mm, medium distance | True shape, flattering, quiet | Bottles, packs, faces | Small rooms |
| 50 mm | Natural eye | Hands, tables, rituals | Drama |
| 35 mm, low and near | Presence, place around the product | Shoes, cars, street | Label shots: edges bend |
| 24 mm or wider, very near | Playful, big front | Snacks, youth brands | Luxury, straight bottles |
| Probe lens, one shot only | Travel through or between things | A signature shot in a glass, a bowl, a box | Every shot: it becomes a trick |

For a pack hero keep the camera level with the middle of the label and use a longer lens. Vertical lines stay vertical.

### 4. Camera height, angle and movement

**Height is meaning.** Low makes it important. Level makes it honest. Above makes it organised. Very low, at the surface, makes it a landscape.

| Angle | Best use |
|---|---|
| Table height, macro | Drops, pours, landings |
| Straight top view | Steps, arranging, range, anything done by hands. Lock the camera |
| 45 degrees | Plates and bowls: shows top and side together |
| Level front | The label and the final hold |
| Low, looking up | Shoes, bags, bottles as monuments |
| Floor level | Vacuums, rugs, robot cleaners, tyres |
| From inside the box, fridge, jar or bag | A natural reason to look out at the buyer |

**Movement needs a reason.** Before writing a move, finish the sentence "the camera moves because...".

- **Lock it** when hands, liquid, steam or a falling object do the work. Two movements at once cancel each other.
- **Push in** when the feeling grows. Slow enough that nobody notices.
- **Pull out** only when something better is waiting outside the frame. A pull out to nothing, or to a smaller product, is a loss.
- **Slide** past a near object to feel depth. Know the exact frame where it will stop.
- **Follow** the hand, the thread of oil or the steam. This is the most natural move in food and drink.
- **Tilt down** a tall bottle to discover it. Tilt up a person or building.
- **Orbit** almost never with a label, unless back and side photos are supplied.
- **Move the light instead.** For a readable pack this beats every camera move.

### 5. Light by material

First ask where the light comes from, then how large it is, then what stays black.

| Material | Light | Words to use |
|---|---|---|
| Clear or coloured glass, oil, drinks | From behind or low behind, brighter than the front | "backlit, the liquid glows, dark edges define the glass" |
| Dark glass, black pack | Long thin strips on both edges | "two narrow rim lights trace the edges, front almost dark" |
| Matte pouch, paper box | One large soft side light | "large soft key from upper left, gentle falloff" |
| Foil, metal, watch | A large soft source that moves, plus something black to reflect | "broad soft reflection glides across, black gaps between highlights" |
| Chocolate, cream, sauce | Soft side or back light at a low angle | "low side light, glossy ridges, soft shadow in every fold" |
| Bread, fabric, knit | Hard light raking across the surface | "hard raking light from the side, every fibre visible" |
| Steam, smoke, spray | From behind, on a dark background | "backlit steam against near black" |
| Skin | Large soft window, a little to the side | "soft window light, real pores, no smoothing" |
| White product | Grey fall-off behind, never white on white | "white product on pale grey, soft shadow edge" |
| Leather | Side light and a few drops of water | "side light, fine grain, beads of water" |
| Silver, diamonds | Black next to the stone, small moving points of light | "dark surround, small sharp sparkles one after another" |

- **One main light.** A second light only draws the edge.
- Say which side. Then keep it on that side in every shot of the chapter.
- Hard sun is not cheap. Hard sun with clean shadows on a plain wall is one of the strongest food and drink looks. Mixed lamps in a kitchen are the cheap one.
- Never ask for beams, flares and glow together.

### 6. Colour and gradients

**Three colours are enough:** one large and quiet, one for the product, one small accent under a tenth of the frame.

| Plan | How | Works for |
|---|---|---|
| **The only colour** | Grey, black or stone world, product in colour | Strong pack colours, sport, sauces |
| **Tone on tone** | Set in the pack colour, lighter and darker | Beauty, milkshakes, sweets. Needs one darker edge so the pack does not melt away |
| **Opposites** | Orange on blue, red on green-grey, yellow on violet-grey | Fresh drinks, citrus, sport |
| **Dark plus one warm** | Near black with amber or gold | Spirits, coffee, chocolate, watches |
| **Cold to warm** | Changes once, when the product acts | Tea, food, comfort, home |

**Gradients that look expensive**
- Go from the product's own colour to a darker version of it, not to another hue.
- Put the bright part behind the shoulder of the product, not in the centre of the frame.
- Keep it wide and slow. A tight round glow behind a pack looks like a template.
- Let the bottom edge fall darker than the top, so the product has weight.
- In words: "seamless background, deep navy, slightly lighter behind the product's shoulder, falling to near black at the corners, fine film grain". The grain also hides banding.

**Watch for**
- Brown food on blue plates under cold light looks dead. Put brown food on black, wood, cream or green.
- White on white loses the edge. Black on black needs a rim.
- Always name the liquid's colour, in the last shot too. Models turn cola into water.
- A liquid or cloth in the brand colour can stand in for the brand between pack shots.

### 7. Flow: why one shot should lead to the next

The viewer should never ask "where am I?" and always ask "what happens now?".

1. **Pass something on.** Each shot hands the next a direction, shape, colour, sound or question. If it hands over nothing, the order is wrong.
2. **Change size clearly.** Macro to wide is a cut. Medium to slightly closer medium is a mistake.
3. **Keep the eye in place.** If the hero leaves shot one at the left third, start shot two there.
4. **Cause before effect.** Cap opens, so mist rises, so the glass fills. Broken order feels false even when each shot is beautiful.
5. **Whole or part, then the other.** Detail, whole, movement suits clothes. Texture, whole, use suits packs. Tool, action, result suits food.
6. **Tension and release.** Quiet before the burst. The calm is what makes the burst large.
7. **One change of light in the film.** It marks the moment that matters.
8. **End slower than you began.** The last shot is the longest and stillest.

Flow breaks when: the light changes side, the liquid level jumps, a style appears once and never returns, text covers the action, the pace is equal from start to end, or the ending cuts to a logo card from another world.

### 8. Sound decisions

Full guide in `SKILL.md`. The senior choices are:
- Choose the sound that makes someone want the product, and protect it with silence.
- If the picture is busy, thin the music. If the picture is still, the sound may move.
- The last sound should be softer than people expect.

### 9. What suits which product

| Product | Lead with | Suits | Does not suit |
|---|---|---|---|
| **Chocolate, sweets** | Snap, fold, press, drip | Dark or one-colour set, low side light, slow liquid | Neon, crowds, melted pack, cold light |
| **Bakery, snacks** | Tear, crumble, pull | Hard sun or warm lamp, pack beside open food | Tiny pack in a wide scene, giant food worlds without texture |
| **Hot food, spice** | Steam, sizzle, glaze | Dark set, back light, raw to finished | Blue light, raw meat, used plates, busy cloths |
| **Cold drinks** | Frost, tab, pour, first ice sound | Hard sun or backlight, fruit behind the can | Fruit over the logo, invented screens, wrong liquid colour |
| **Tea, coffee** | Steam, milk clouds, one hand | Slow shots of 2 s or more, dark wood, window light | Fast cuts, light beams from the cup |
| **Spirits, wine** | Edge light, slow pour | Black, one lamp, few elements | Party montage, sparkles |
| **Skincare, spa** | Drop, ripple, texture on skin | Stone, water, one plant, real skin | Smoke plus bubbles plus ribbons together, medical lightning, healing claims |
| **Makeup** | The change on one face or lip | Same framing before and after, colour owned by the product | Changing models, many swatches with moving text |
| **Fragrance** | Light through glass, a place, fabric | Two or three shots, long hold | Hearts, sparkles, stacks of effects |
| **Watches, jewellery** | One moving reflection, one macro | Dark or stone surface, one piece | Melting or rebuilding dials, piles of watches, turning faces |
| **Phones, audio, devices** | One edge, one claim | Black or pale grey, inspection order | Holograms, unreadable screens, blank glowing displays |
| **Apps, services** | One need, one tap, one result | Real screen enlarged, before and after in the same place | Brains, robots, floating charts, full screen recordings |
| **Bags, leather** | Hand on grain, clasp | Same-family background, water beads, low slow push | Breaking or bursting the bag, dirty streets |
| **Shoes** | Low angle, step, sole | One step through several places, dust or water | Silhouette only, colour changing between shots |
| **Clothes** | Cloth moving, detail then whole | Dull streets for pale clothes, sun behind sheer cloth | Dark scenes for dark clothes, heads or hems cropped off |
| **Cars** | Parts in one light, then whole | One place, one weather, two colours | Several cars, paint changing colour, cold neon rooms |
| **Furniture, home** | Light through the day, touch | Fixed camera while the room builds, start empty | Rooms already full, items vanishing at the end |
| **Cleaning, appliances** | Proof from one fixed view | Low camera, before and after, one cause for each effect | Magic disappearing, white flashes hiding the change |
| **Mattress, bedding** | Hand or weight sinking in, side edge | Low side light over the quilting, layers in true order | Health claims, invented coils, bright white on white |
| **Lamps, switches** | The room before and after the click | Fixed camera, dusk, product seen last | Glare into the lens, brightness claims |
| **Tools, cables, hardware** | One real job, cut end or edge | Dark set, narrow edge light, familiar object for size | Invented inner parts, sparks for no reason |
| **Incense, home scent** | One thread of smoke, backlit | Stone or wood, one leaf, night glow if real | Thick fog, several plants, glowing magic |

**When a person is needed:** if scale, fit, taste or a skill cannot be understood without one. Use a hand before a face, and a face before a crowd.
Otherwise leave people out: faces win the eye from the product and carry the highest risk of errors.

### 10. Cheap or premium: side by side

| Looks cheap | Looks premium |
|---|---|
| Sparkles, hearts and particles around the pack | One narrow highlight moving across it |
| Splash crossing the label | Splash behind, label untouched |
| Everything lit | Half in shadow |
| Fast orbit | Still product, moving light |
| Neon on a black grid | One warm lamp on dark stone |
| Several products and several ideas | One product, one act |
| Fake small text and invented slogans | No text, or two true words added in the edit |
| Loud whoosh on each cut | One close real sound, then silence |
| Product tiny in a beautiful place | The place seen in the product's reflection |
| Ends on a face, a party or a black logo card | Ends on the pack in the same light as the film |

### 11. Judging a draft in 60 seconds

1. **First frame:** would you stop? Is there a stray photo, border or word?
2. **Mute it:** can you tell what is sold?
3. **Freeze three random frames:** would any of them work as a poster?
4. **Pack check:** first pack frame next to the last. Same shape, cap, label, colour?
5. **Name the idea in five words.** If you need more, there are two ideas.
6. **Find the weakest shot and remove it.** If the film improves, look for the next one.

Then give **one** correction per round, in this order: idea, product accuracy, order, light, movement, colour, sound.

Grade it honestly:
- **A, use it:** clear idea, exact pack, one strong picture.
- **B, keep a part:** say which seconds are good and rebuild the rest around them.
- **C, learn and drop:** say the one reason, and which product it might suit instead.

### 12. Notes on the user's two films

**White chocolate buttons, 9 s, wide.** Strong: a dark blue set that makes ivory glow, light rising on the pouch, soft liquid joins.
Change: it ends on the pour. Finish on the still pouch for 2 to 3 s, with buttons at the base. Add one hard sound, the snap, against all the softness.

**Blue spa bottle, 10 s, tall.** Strong: the sunset pool hero, and the blue liquid that belongs to the bottle's own colour.
Change: ribbons, stone, light ring, smoke, bubbles and pool are six ideas in nine shots. Keep the blue liquid and the pool, remove the ring, smoke and bubbles, and give the last shot 3 s.

Both are developed into longer films in `long-films.md`.

### 13. How products behave on camera in AI clips

Checked on 120 AI clips with no person in them, made from shop photos with Sora, Veo 2, Veo 3.1 and Vidu, seven frames each.
A = usable, B = keep a part, C = learn and drop. These are not Google Flow tests, so use them to choose the first try.

| Move | Clips | A / B / C | What happened | Use it when |
|---|---|---|---|---|
| Push in | 13 | 7 / 4 / 2 | Shape and label mostly held. Weak ones pushed until the pack was cropped | Default. Name the final framing |
| Camera locked | 10 | 1 / 6 / 3 | Accurate, but dull if nothing else moves | Light, liquid, a hand or a falling item moves instead |
| Slide | 9 | 3 / 3 / 3 | Good if it ends on the best view | A long shape, or something near to slide past |
| Pull out | 9 | 3 / 3 / 3 | Good when the whole object is the surprise | Detail first, whole second |
| Orbit | 8 | 2 / 4 / 2 | Swings further than asked, turns the label away | Side and back photos exist, or a last frame is fixed |
| Product turns | 48 | 11 / 22 / 15 | Fine for a quarter turn. After that it invents a back | Bulky things: shoes, luggage. Turn towards the hero view and stop |
| Tilt | 21 | 2 / 9 / 10 | Leaves the best part behind and invents what the photo did not show | Tall products, foot to top, both ends in the photo |

A second check of 43 clips from five video models agreed: a gentle push held the product's shape in all 15 coffee clips, while a
"slow 30 degree orbit" lost or turned the label in about 6 of 14.

**Rules from the clips**
1. **Start from a finished picture.** Whole product in frame, final set, final shape (9:16 or 16:9). What the photo crops, the model invents. A square photo can leave bars.
2. **End on the best view.** Write the last frame before the first. Many weak clips began on the hero view and drifted to a stem, a side or an empty road.
3. **A quarter turn is enough.** Flat things such as watches, brooches and phones must never pass their edge: a second face appears.
4. **Bold marks survive, small print does not.** Large high-contrast logos mostly held. Small text on curved sides broke.
5. **Name the true colour and ask for neutral light.** Warm light turned dark brown into tan and pale mint into bright green.
6. **Cap the light.** "Highlights never clip." When light kept rising, silver and stones burned to white.
7. **Avoid plain white.** 86 clips on pure white scored 14 A, 34 B, 38 C. Grey, stone, dark and colour did better. Use pale grey with a contact shadow.
8. **Dark product, dark set** needs an edge light, or a brighter patch of wall behind it.
9. **No dissolve in the last second.** A half-gone product makes a poor ending.
10. **Trim the start.** Some clips flash the reference photo for up to 1.5 s.
11. **Move one thing.** Push plus one passing glint was the safest attractive clip.

**When hands or a person appear** (70 clips)
- Hands doing something: 42 clips, 22 A, 15 B, 5 C. Bend, press, open, point, zip and step worked best.
- A person talking to camera: 11 clips, 0 A, 2 B, 9 C. The product became small.
- Crop to hands or waist, plain quiet clothes, no face. Film shoes from the knee down.

**From 69 finished AI commercials with no person:** the strong ones used one cause that explained the product: smoke drawn into a hood,
parts joining into a car, a cloud becoming ice cream. A locked frame was enough for builds (12 of 20 locked films graded A).
The weak ones changed the car between shots, made the product smaller each time, or ended on an empty place.

### 14. Direction rules from 1,560 product-only brand films

These are habits of 131 brand channels, seen in three stills per film. They show what brands choose, not what sells most.

| Area | Most used | Then |
|---|---|---|
| Camera | Eye level 690 | Close macro 373, top view 196, three-quarter from above 136, graphic 99, low 66 |
| Place | Real place 629 | Coloured studio 340, pale studio 284, dark studio 187, built world 103, graphic 17 |
| Light | Soft 801 | Dark with edge light 219, warm 218, hard shadow 179, flat 91, back light 52 |
| Main device | The product alone 446 | Hand action 314, words 153, character or animation 116, match or before and after 114, parts or making 106, swap in place 102, liquid, smoke or fire 99, demonstration 57, scale trick 53 |
| Colour | 924 films keep 80% or more of their colour in two neighbouring hues | |

**By category**

| Category | Films | Habit worth copying |
|---|---|---|
| Watches, jewellery | 354 | Dial or stone macro, hero angle, then the piece small in space |
| Food, drink | 308 | Real place or coloured studio, soft light, a hand or liquid acting |
| Cars | 241 | The car alone in a real place. Low angle in 51 |
| Tech, home | 231 | Eye level, soft or edge light, one demonstration |
| Beauty | 222 | Eye level, macro and top view. Hard shadow in 46, a hand in 75 |
| Shoes | 64 | Eye level or top view on a pale ground. Small group, so only a hint |

**Shots**
- Give each shot a different truth: whole shape, then edge, then material.
- Comparing colours or flavours? Lock camera, size and light. Only the variant changes.
- Top view for sets, recipes and patterns. Low view for cars, shoes and cans that must feel large.

**Light**
- Three states of light can tell the story alone: day, edge, glow in the dark.
- On white, one long hard shadow can be the whole set. Cold side light on snow lifts warm metal and stones.
- Amber glass: light it from behind and make the liquid the only strong colour.

**Colour and set**
- Take the set from the product's own colour, one shade lighter or darker.
- Let an ingredient hand its colour over: close on the fruit, then the pack on that same colour.
- Bring the colour first, the product second. For a season, change colour before adding props.
- Build the set from the brand's own shape or the product's own material. Put words behind or above the pack, never over the label.

**Effects**
- An effect must explain something: flame follows the weave, lines show vibration.
- The clearest food burst is impact, ingredients, product again.
- Move the world and keep the product still: snow past a car, ripples behind a necklace.
- Miniature worlds suit AI because the odd scale is the joke. Keep the product full size and still.

**From a written study of 37 reels** (read, not viewed by us; the author watched muted)
- When an effect does the moving, lock the camera in front. Pour, opening, growth or melting is enough movement.
- A late reveal needs a promise: the outline, container, machine or colour must be there from the first second.
- Give each material its own light: caramel see-through, chocolate glossy, nuts and crumbs dull and rough, cream broad and soft.
- Repeat one physical detail across a cut, such as the same drop on fruit and on glass.
- Let the bare, unlabelled product rotate. For the labelled pack, cut between front and three-quarter pictures.
- Pour behind or beside the pack. If it must touch, only the cap or the base.
- An ingredient on screen can read as a promise. Confirm it is in the formula first.

**From a second written study, 167 portfolio films** (read, not viewed by us; mostly single stills, watched muted)
- Make contact visible. A step, pour, cut or press must touch something and change it. Loose particles prove nothing.
- Keep the world grey and let one brand colour enter it. This also makes giant or impossible scenes believable.
- Impossible size works only with an ordinary camera: level horizon, true shadow, something passing in front.
- Go inside only through the exact outer shape, show parts the maker confirmed, then close it again.
- Posts, beams and door frames passing close to the lens are natural wipes in a moving shot.
- A thin graphic ring where a foot or tool lands can mark one impact. One or two per film.

**What looked weak:** the same view three times, badges crowding the pack, the product arriving late, teasers too dark for a phone,
many panels with no hero, recipes where the brand appears only at the end.

### 15. How many videos stand behind each area

| Area | Videos | How they were checked |
|---|---|---|
| Ideas and grading | 1,259 graded or sorted: 937 earlier and 322 in the movement check | Stills, one lesson written for each |
| Camera angle, place, light, device | 1,560 product-only brand films | Three stills each, one main tag per area |
| Colour | The same 1,560 | Hue measured by a script from the stills |
| Camera movement and first and last frame | 322 clips, plus 43 from a public model test | Seven to ten frames from start to end |
| Effects: liquid, smoke, fire, matches, parts, swaps | 421 of the 1,560 | Three stills each |
| Cut speed and shot length | 282 AI ads | Every frame read by a script |
| Sound | 258 AI ads | Loudness and timing measured by a script. Nobody listened. Tone advice comes from published sound research |
| Films with a creator or presenter | 1,204 brand videos (creator, presenter, brand film or real use) and 133 clips | Stills. Lighter study, because product-only films come first |
| Written study of 37 Instagram reels, supplied by the user | 37 read, 0 viewed | Text only. The author sampled muted video every 2 to 4 seconds. More than half come from one AI creator, mostly unpaid concept films |
| Second written study: 167 portfolio films, supplied by the user | 167 read, 0 viewed | Text only. Its author sampled moving video for 26, one or a few stills for 130, and only a listing for 11. All muted |
| Third written study: 278 portfolio references, supplied by the user | 278 read, 0 viewed | Text only. Its author saw a still or part of a clip for 67 and only a title for 143 |
| Fourth written study: 103 product films and references, supplied by the user | 103 read, 0 viewed | Text only. Its author sampled 2 in playback, had a maker's description for most, and marked 18 as weak leads. No sound heard |
| Fifth written study: 150 product films and references, supplied by the user | 150 read, 0 viewed | Text only. Its author sampled 4 in a player and had written descriptions for most. 24 are AI or part AI; most of the rest are 3D work. No sound heard |
| Sixth written study: building films from short clips, supplied by the user | 0 new, 0 viewed | Text only. 12 production cases, several from the earlier studies. No Flow test |
| Seventh written study: finishing, claims and testing, supplied by the user | 0 new, 0 viewed | Text only. Written cases and one artificial compression test. No Flow test |
| Production methods | About 40 sources read | Google's pages, makers' accounts and two research papers. No method was tested by us |
| TikTok and Instagram posts viewed | 0 | Both sites bar this kind of automated viewing. Social advice comes from published guidance |

**How far to trust it**
- 48 films were tagged twice without seeing the first tag. Place and light matched 38 times, device 30, camera angle 29. Trust the big patterns, not small gaps.
- Brand films lean to large companies and holiday campaigns. The numbers show common choices, not sales results.
- Grades are one reviewer's judgement. Groups under about 20 clips are hints.
- Nothing here has been test-run in Google Flow yet. When a Flow result disagrees with this file, believe the Flow result and note it.

---

## Material events: one action, a locked product, one true sound

Read this when the product has a touch, break, pour, click or shine worth a whole film, when the product or set changes between clips, when choosing the sound plan,
or for strategies 255 to 263.

Built from a written study of 103 product films and references, supplied by the user. We read it; we did not watch the films. Its author sampled two of them in playback,
used the maker's own description for most, and heard no sound. The sound and timing advice is therefore direction, not measurement. Nothing here has been test-run in Google Flow.

### Contents

1. One material event can carry the film
2. The lock sheet: product and world
3. Four checks for any effect
4. Choose the sound plan by name
5. How each material should sound
6. Openings that are not empty
7. Real screens, labels and logos
8. When a draft is wrong, change the smallest thing
9. Strategies 255 to 263
10. Ready example: strategy 255, wafer

### 1. One material event can carry the film

Ask: **which one sound would a buyer recognise with their eyes closed?** The event that makes that sound is often the film.

- The first picture already holds the tension: the crack has started, the cap is about to seat, the drop is about to fall. No empty scene first.
- The middle goes inside the event. Show two materials behaving differently: a stiff shell and a stretchy filling, matte wood and clear glass.
- The end is the whole product, still. Stillness lets the eye remember the shape.
- Nothing else happens. No second effect, no added fire or smoke.

Write it as a verb and a part only this product has: "crack the wafer", "seat the cap", "trace the seam", "open the hinge". If the same line would sell a perfume, a shoe and a laptop, start again.

| Feeling wanted | Event | Pace | Usual mistake |
|---|---|---|---|
| Rare | Light finds one sharp edge | Slow, still end | Plain black and gold |
| Refreshing | One splash, tab or drop | Quick, then a rest | Can lost in liquid |
| Tempting | Break, cut or pour that shows the inside | Pause just before | Food looks like plastic |
| Precise | One part closes or lines up | Short, dry | Invented glowing parts |
| Calm | One small move on one line | Slow, even | Nothing to see |
| Playful | One shape or colour surprises | Rhythm of near and far | Too many graphics |
| Well made | Low light crosses grain or stitch | Detail to whole | Fake workshop story |

### 2. The lock sheet: product and world

Fill this in once, before the first prompt. Use the same words in every clip.

| | Lock | Watch closely, because it slips first |
|---|---|---|
| **Product** | Shape, size, cap, colour, material, label | Small print, base, seams, number of products, fill level, sole pattern, stone count, clock hands |
| **World** | One stand or table, wall, light side, colours, size next to the product | Column spacing, stone tone, horizon, shadow direction |

- **The set is an asset too.** Make one approved still of the empty set, then a wide and a closer view of the same place. Otherwise each clip invents a new "elegant room".
- **Keep the two apart:** one reference image for the product, one for the set. Give each one job, so they do not melt together.
- Write "unknown" for any side you have no photo of, and never show it.
- Shoes need side, sole, front, back and one material close-up before any change of angle.
- For real products, write the true colour of parts that warm light changes, such as a cream sole.

This sheet says what must not change. The handover sheet in `concept-and-continuity.md`, section 5, says what does change from shot to shot. Use both for films of three or more shots.

### 3. Four checks for any effect

1. **Cause.** What starts it? A drop, a lid, a hand, a light. No cause, no effect.
2. **Path.** Does it have a clear shape and direction, echoing a line on the product?
3. **Weight.** Syrup stretches, dust settles, mist fades, a cap stops.
4. **Rest.** When does it leave? The label needs quiet time after it.

A quick test: show the draft muted for two seconds on a phone. If someone says "a black bottle with a silver cap and dew", good. If they say "glowing lines", the effect has won.

### 4. Choose the sound plan by name

Decide one of these before writing the audio lines. Do not add music out of habit.

| Plan | Use when | Write in the prompt |
|---|---|---|
| **Product sounds only** | The break, click or fizz is the idea | "No music. Only [sound], close and dry, and quiet room tone." |
| **Air and product sounds** | Calm, luxury, craft | "Quiet [place] air throughout, [sound] at 3s. No music." |
| **Soft music and product sounds** | Most social ads | The usual music, effects and ending lines |
| **Planned silence** | One big reveal | "Everything stops for half a second before [event]." |

- Name the sound's start, peak and tail: "a dry snap at 3s, small crumbs after, then quiet".
- With product sounds only, everything rides on one moment. If the generated sound misses it, replace that one sound in the editor.
- The film must still make sense muted.

### 5. How each material should sound

| Material | Ask for | Leave out |
|---|---|---|
| Wafer, chocolate shell | Short dry snap, grainy crumbs after | Boom |
| Cold can | Small ice ticks, one tab, fizz that runs into the next shot | Harsh hiss all the way |
| Thick cream | Soft, round, very quiet pull | Wet squelch |
| Glass and cap | One fine touch with a short ring | Sparkle bells; a sound for each reflection |
| Leather, cloth | Dry fibre rub, soft stretch | Footsteps when no foot lands |
| Watch, device | One small exact click | Motor sounds it does not make |
| Ring, chain | Soft padded landing, tiny metal ring | Constant twinkle |
| Water | Quick start, full middle, last few drops | One flat roar |
| Product set down | A landing that fits its weight, then a stop | Bass drop, or any landing sound if it floats |

Let the tail of one sound cross a hard cut. It joins two very different pictures.

### 6. Openings that are not empty

All of these show the product, or a part only it has, in the first second.

- **About to happen:** cap above the neck, drop above the rim, seam just opening.
- **Riddle of size:** a texture close enough to puzzle but clear enough to name. Go wider before it confuses.
- **Still product, moving light or water around it.** Works with one front photo.
- **The ending first:** the hero picture, then how it earned it, then back.
- **One fast entry, then a full stop.**

Drop openings of empty rooms, scenery, title cards, or explosions that have nothing to do with the product.

### 7. Real screens, labels and logos

- Never ask the model for a real app screen or device display. Film or record the true one and lay it over the shot in an editor. Behind a finger or edge, mask it so the shadow stays right.
- Ask for a clean picture without words, with a calm empty area. Add the true logo and text there.
- An invented brand may have an invented screen. A client's product may not.
- A story factory or fantasy process is fine if nobody could take it as the real one. Show a real process only with the maker's facts.

### 8. When a draft is wrong, change the smallest thing

**Keep the cuts, change the look.** If the order of shots works but the clips look like different films, do not rewrite the idea. Hold the shot list and remake the set and light as one.

| You see | Change only this |
|---|---|
| Looks costly, sells nothing | Bring the pack earlier; make the end readable |
| Everything moves | Lock the camera, or split into two shots |
| Black product vanishes in black | Add a reflected strip and a slightly lighter wall |
| Food like plastic | Real food photo; matte shell and shiny syrup described apart; a few small flaws |
| Product floats | Name the surface, the contact shadow and the reflection |
| Glass seems to breathe | Hold the liquid still; move only the light |
| Colour of the pack shifts | Name the pack colour first, then the set colours in a separate line |
| Rooms differ between clips | Approve one set still, reuse it |
| Texture flickers | Shorter clip, less detail in motion |
| Every film feels the same | Go back to section 1 and choose the verb again |

**Try the movement cheaply first.** Before making the full film, make the one difficult movement alone at 360p. If the crack, pour or closure fails there, change the idea, not the resolution.

### 9. Strategies 255 to 263

Same format as the other lists. `1` = works as one shot, `+` = needs cuts. The last mark says what the study's author had: `v` part of the moving film, `t` only the maker's own description.
Learn the idea, never copy the film.

255. **One crack, whole film** `+` The first picture is a break already starting; go inside it, see soft against hard, then the product is whole and still. No music. *Chocolate, ice cream, wafers, biscuits.* `v` S: one dry break, a soft pull, silence. Needs a real photo of the inside.
256. **Borrow the light, not the place** `1` Take one surface quality from another world, such as the shifting colour inside a sea shell, and let only that light travel over the product. No shells, no sea. *Bags, phone cases, cosmetics, scent.* `t` S: soft air, one long tone.
257. **The shape picks the set** `+` The product already looks like something: a chess piece, a tower, a pebble. Space plain objects around it as that world would, then clear them for the hero. *Bottles, lamps, speakers.* `t` S: one weighted set-down, quiet room.
258. **It leaves and comes home** `1` One thin trace of scent, steam or colour leaves the product, the room answers it with light or leaves, then all settles behind the still product. *Perfume, candles, tea.* `t` S: soft breath out, room tone, one glass touch.
259. **One ribbon, then the lid** `+` A dark, still can; one bright ribbon of its drink curves behind it along the line of the logo. Cut to the lid from above, then the label. *Canned and bottled drinks.* `v` S: thin liquid sweep, one tab, fizz tail. Only one colour is bright.
260. **Print meets liquid** `+` Flat outlines and dots move like a printed poster around a real-looking can. A flat circle becomes a real slice of fruit in the same spot. *Young drinks, sweets, gum.* `t` S: short pops, then one real splash. Three colours at most.
261. **Three panels, one room** `+` The styled room, then three tall panels with three patterns or finishes close up, then the full set together. *Cushions, tiles, fabric, paint, ranges.* `t` S: cloth rub on each panel. Build the panels in an editor.
262. **The glint that loops** `1` Start very near an edge, follow one glint out to the bottle on wet stone, and end as the same glint returns to that edge. *Perfume, spirits, serum.* `t` S: even room tone from first to last frame. Use the same still for the first and last frame if the model allows it.
263. **Clear the table as you come closer** `+` Start with a dressed table. Each nearer shot has fewer things in it, until only the product and one tool for size are left. *Balm, cream, make-up, stationery.* `t` S: the room grows quieter with each cut.

| Need | Try |
|---|---|
| Safest with one front photo | 256, 258 |
| No music | 255, 262 |
| Several colours or patterns | 260, 261 |
| Drinks | 259, 260 |
| Small product | 263 |

### 10. Ready example: strategy 255, wafer (Omni, 10 s, 9:16)

Not test-run yet. Add a true photo of the broken wafer as @Inside. Without one, leave out the second and third shots and use strategy 256 instead.

```
10-second crisp wafer film, 9:16, 4 shots with clean cuts.
@Wafer is the exact product: same shape, pattern and colour in every shot. @Inside shows its true layers; never add or change layers. @Pack is the exact packet, label upright and sharp. Use the images only as reference; never show the reference photos themselves.
Look: cream stone table, pale warm wall, bright morning light from the left at a low angle, so every ridge has a small shadow. Palette: cream, toasted gold, the packet's own colour.
[0-2s] Very close side view: the wafer lies on the table, a thin crack already starting across its ridged surface. Locked camera.
[2-4.5s] Same angle, a little closer: the wafer breaks once into two halves, so a few dry crumbs fall and settle on the stone. Brief slow motion at the break.
[4.5-7s] Macro of the broken edge: thin crisp layers and smooth filling, light sliding slowly across them from the left. Very slow push-in.
[7-10s] Front view: one whole wafer in front of @Pack, both still on the same table, soft contact shadows, almost still to the last frame.
No music. Sound effects: a tiny dry tick at 0.5s, near silence, one clean crisp snap at 3s, light crumbs on stone, then quiet room tone. Close, dry and natural.
Ending: quiet room tone holds to the last frame.
No dialogue, no on-screen text, no people, no hands, no melted chocolate, no extra packets, no other logos, nothing crosses the label.
```

---

## Product rules and ranges: what the product may do, and films for a whole family

Read this when the product has moving parts or a state that can change (cap, hinge, hands, laces), when one film must become a set for several flavours, colours or products,
when planning a teaser, when deciding whether a good-looking draft must be rejected, or for strategies 264 to 278.

Built from a written study of 150 new product films and references, supplied by the user. We read it; we did not watch the films. Its author sampled four of them in a player,
plus one from an earlier volume, and used written descriptions for the rest. Only 24 of the 150 are AI or part AI. Most are 3D or filmed work, so they teach ideas and craft, not what an AI model can hold.
No sound was heard, and nothing here has been test-run in Google Flow.

### Contents

1. Write what the product may do
2. True feature, visible sign, sound
3. When must the viewer know what?
4. Reject first, then score
5. A family of products
6. Two products in one film
7. Teaser and launch
8. When the shape is hard for AI
9. Fitting sound to a finished clip
10. Strategies 264 to 278
11. Ready example: strategy 264, bath oil
12. Two Gemini reveals, looked at closely
13. Ready example: strategy 278, serum bottle

### 1. Write what the product may do

A product is an actor with a short list of allowed moves. Choose the move from this list before writing shots, then add one line to the prompt: "[Product] only [move]; everything else on it stays fixed."

| Product | May do | Must never change | AI often does this instead |
|---|---|---|---|
| Can | Stand, gather dew, sit beside a pour, be already open | Height, rim, tab, artwork | Two tabs, new letters |
| Perfume, glass | Stand still while light moves; cap on, then cap off after a cut | Glass thickness, cap size, liquid level | Melting glass, moving liquid line |
| Tube, jar | Stand; lid on or off; cream shown in its own shot | Outline, lid, label | Cream like water, a second lid |
| Headphones | Turn at the true hinge, cushion presses in | Two cups, band, ports, left and right | Extra hinges, bending metal |
| Watch | Light crosses it; crown or bracelet moves if you have footage | Time shown, marks, crown side | Dancing numbers |
| Shoe | Stand, one press of the sole | Tread, lace path, logo | Rubber body, new laces |
| Bag, case | One clasp, zip or handle | Stitches, zip count, corners | Straps that vanish |
| Packed food | Open or closed, one break | Number of pieces, true layers | New fillings |
| Appliance | Its real door, lid or light | Buttons, handle, screen | Invented parts and displays |

- **Hard parts turn only at their joints.** Write "rigid metal, no bending". Soft parts press in and come back.
- **Change of state = a cut.** Show cap on, cut, cap off. This is safer than asking the model to remove it.
- If you do not know how a part moves, keep the film on the outside of the product.
- **Check neighbours.** Put the last frame of one shot beside the first frame of the next: liquid level, cap, shadow side, label.
- When the packaging changes, throw out every old reference picture, not only the hero.

### 2. True feature, visible sign, sound

| True feature | Show | Hear |
|---|---|---|
| Thick | One slow fold that holds its shape | Low, slow, no splash |
| Light liquid | A thin film that settles quickly | One small high drop |
| Fizzy | Fine bubbles climbing the glass | Close fine fizz, ice tick |
| Soft | A crease easing out, a press that recovers | Matte rub |
| Exact | One part closing on its seam | Small dry click |
| See-through | Light crossing real inner parts, edges still visible | Thin glass or plastic touch |
| Quiet | Almost nothing moves | Room only |
| Clean | White pack on pale grey with a clear edge | Dry, tidy sounds |

Only use features the maker can support. Water running off cloth looks like a promise of waterproofing.
**Premium does not have to be dark.** Pale grey, soft shadow and true matte black next to gloss can look just as costly, and it is easier to read on a phone.

### 3. When must the viewer know what?

- **By 1 s:** what kind of thing this is. A cap, seam or grip is enough.
- **By 3 s:** the one reason to care.
- **At the end:** exactly which product and brand.

In each shot, decide what comes first for the eye: product, effect, words or place. Only one can win.
The product does not have to be in the centre. Centre feels calm and grand. To one side leaves room for a gesture or a few words. Diagonal feels lively, so follow it with a straight shot.

### 4. Reject first, then score

**Any one of these means remake or repair, however beautiful the clip:**
wrong logo or letters · changed shape · wrong number of products or parts · invented screen or part · a claim nobody can support · a person in a no-person film · label unreadable at the end.

Then score 0 to 4: known early · true to the photo · one clear idea · believable material · framing · movement · joins · sound fits picture · final hold · readable on a phone.
Keep the scores separate. A high total never saves a wrong logo.

**"No text" is not a guarantee.** One documented AI drink film asked for a plain can and got large invented letters down its side. So:

1. Treat every generated letter as wrong until checked.
2. Give the model the real pack photo, or keep lettering out of the close-ups: show the rim, tab, dew or edge.
3. Replace the last picture with the real pack photo if there is any doubt.
4. Do not lay a flat logo over a curved, moving can. Keep that shot still, or use the real photo.

### 5. A family of products

Make one film properly, get it approved, then make the others from it.

| Same in every film | Changes in each film |
|---|---|
| Opening shape and place in frame | The product and its label |
| Set, light side, camera height, size | One true fact or ingredient |
| Order of shots and length | How its material behaves |
| Final picture and sound ending | One accent colour, one sound |

- Glossy, matte and clear finishes may each need a small light change. Note it in the sheet.
- For films that show a place, give each product its own room in the same building.
- Make a slow version and a stronger version from the same pictures. Test which one people prefer.
- Lines of products merge easily in AI. Make each still alone and join them in an editor.
- Count the products in the last frame.

### 6. Two products in one film

- Same place, colours and light. Different stance: one upright, one leaning.
- Give each liquid its own thickness. A thick wash moves more slowly than a scent.
- **Never ask one bottle to turn into another in a single shot.** Make each reveal alone, then join them on a matching glint or liquid curve.
- Place their bases on one line and leave clear space between the labels.

### 7. Teaser and launch

- **A teaser hides exactly one thing:** the name, the shape or the colour. Everything else should be honest and clear.
- The clue must belong to the product: its see-through shell, its curve, its lid. Not smoke in the dark.
- Make the launch film from the same set and light, so the two feel like one story.
- A teaser may leave the whole product out. An ordinary advert should not.

### 8. When the shape is hard for AI

Watch hands, chain links, lace paths and stacked layers often go wrong. In order of effort:

1. **Photograph it at the exact angle** you want and use that as the first frame.
2. **Rough layout first.** Set simple blocks in a free 3D program such as Blender, or toys on a table, at the camera angle you want. Turn that picture into a finished still, then add one movement. An angle is easier to hold from a picture than from words.
3. **Film the real product** on a phone, and use AI only to clean the light and background. Ask it to change nothing on the product.
4. For shoes, photograph the sole as carefully as the side.

### 9. Fitting sound to a finished clip

Listen and look for four points: when the action can first be seen, when it is strongest, when it ends, and when the room is quiet again.

- A knock or click belongs on the contact itself.
- A rush of air or a pour starts slightly before the strongest moment and fades after it.
- A moving reflection has no sound of its own. Leave it silent or use a soft music note.
- Move the sound to fit the picture. Do not cut the product shot short to reach a beat.

### 10. Strategies 264 to 278

Same format as the other lists. `1` = works as one shot, `+` = needs cuts. The last mark says what the study's author had: `v` part of the moving film, `t` only a written description.
Learn the idea, never copy the film. `H` = hard for AI; test that movement alone first.

264. **One drop, many drops** `1` One large bead of oil breaks into many small ones, then they slowly gather into one again beside the pack. *Bath oil, serum, two-part skincare.* `t` `H` S: soft low shake, tiny beads, quiet. Only if the product looks like this when shaken.
265. **Hard light, soft landing** `+` A harsh white beam stands for the problem; the bottle comes down and petals or soft cloth catch it. *Sun care, sensitive skin, baby care.* `t` S: dry thin air, then a soft rustle. A picture of care, not proof.
266. **Fuzz beside gloss** `1` The camera travels close over something rough or furry from the theme, then meets the smooth shining pack. *Sport or season editions, hair gloss, polish.* `t` S: dry fibre, then one clean glass note.
267. **The next cap** `+` A ribbon of liquid metal or colour leaves the first pack and settles as the lid of the next product. *Refills, sets, recycled packs.* `t` `H` S: low flow, one firm set-down. Make the two packs in separate shots; claim recycling only if true.
268. **The peel is the wrapper** `1` Real-looking fruit skin curls back along one seam and the pack is inside, clean and upright. *Citrus washes, juice, sweets.* `t` S: one slow peel, a small drop. Only a true ingredient.
269. **The living photograph** `1` A still picture in which only one soft thing moves: fur, a cushion sinking, steam. *Body care, candles, sleep, winter posts.* `t` S: warm room, cloth. Easy to loop.
270. **Paper world, real product** `+` Trees, waves or rooms cut from paper unfold around a real-looking pack; its own artwork gives the shapes. *Gifts, festivals, whisky, tea, coffee.* `t` S: folds, one ribbon slide. Everything is paper except the product.
271. **Feel the difference** `+` Two versions shown at the same angle, size and light, each making its one small move: soft key, clicky key. *Keyboards, pens, brushes, mattresses.* `t` S: the two true sounds, nothing else.
272. **One press wakes it** `+` The real button lights, light runs round the edge, the working part moves, the whole product stands lit. *Speakers, lamps, kitchen machines.* `t` S: click, low rise, one pulse. Use the true order of lights.
273. **The packshot that misbehaves** `+` It looks like an ordinary studio product photo, then the product does one small impossible thing and is a photo again. *Watches, tools, plain products.* `t` S: studio hush, one tick, hush.
274. **Only the material** `+` A teaser showing just the see-through shell, grain or colour of a new version, never the whole product. *New colours, limited editions.* `t` S: one thin tone, cut to silence. Follow it with a full film.
275. **The place rebuilds itself** `1` The product stays fixed while small scenes fold and reshape around it for each need. *Storage, bags, furniture, folding goods.* `t` `H` S: soft blocks and slides. In an editor this is safer as matched cuts.
276. **Two liquids, one world** `+` Ice and amber liquid close up, the first bottle upright in thin splashes, the second leaning in slow thick ones, same light throughout. *Scent with body wash, tea with honey, sets of two.* `v` S: ice touch, quick liquid, slow liquid.

277 and 278 come from two Gemini-made clips the user sent, viewed as stills (section 12), not from the written study.

277. **Part, turn, whole** `1` Start close on the working part seen from its thin side, let the product turn slowly until its best face meets the lens, then pull back to the whole product upright and still. It hangs in its own material: ink beads for a pen, seeds for an oil. *Pens, watches, tools, lipstick, jewellery.* S: low held tone, one soft swell as the whole product appears, long fade. Needs true photos of the side and the front.
278. **Weightless, then it lands** `+` The product hangs tilted among still drops; wet body macro; cap macro; one drop falls and rings spread; cut on the rings to the product upright, sinking gently onto the same surface as the last drops clear. *Serum, perfume, drinks, spa bottles.* S: quiet air, one round drop exactly on contact, soft landing, silence.

| Need | Try |
|---|---|
| Safest with one front photo | 269, 273 |
| Several products | 267, 270, 276 |
| New version or launch | 266, 274 |
| Mechanism or feel | 271, 272 |
| Calm loop | 264, 269 |

### 11. Ready example: strategy 264, bath oil (Omni, 10 s, 9:16)

Not test-run yet. Make the first shot alone at 360p before the whole film. If the beads do not gather, end that shot on the small beads.

```
10-second calm bath oil film, 9:16, 4 shots with clean cuts.
@Bottle is the exact product: same glass, cap, colour, liquid level and label in every shot, label upright and sharp. @Bottle never moves or bends. Use it only as reference; never show the reference photo itself.
Look: pale grey stone, soft daylight from the left, a lighter wall behind so the edge of the glass is clear. Palette: pale grey, soft gold, the bottle's own colour.
[0-2.5s] Close side view of a shallow clear bowl of water: one large golden oil bead floats in the centre, @Bottle soft but easy to recognise behind it. The water trembles once, so the bead breaks into many small beads. Locked camera.
[2.5-5s] Macro from above: the small golden beads drift slowly over pale stone seen through the water. Locked camera.
[5-7s] Same close side view: the beads slide together and join into one round bead, slow and smooth. Locked camera.
[7-10s] Front view: @Bottle stands beside the still bowl, one golden bead resting in the water, very slow push-in, almost still to the last frame.
No music. Sound effects: one soft low water shake at 1s, tiny round drops until 4s, a single smooth drop at 6.5s, then quiet bathroom air. Close and natural.
Ending: quiet air holds to the last frame.
No dialogue, no on-screen text, no people, no hands, no extra bottles, no other logos, nothing crosses the label.
```

### 12. Two Gemini reveals, looked at closely

Two 10-second clips with the Gemini mark. Every frame was checked for cuts and 40 stills of each were viewed. Sound was measured, not heard. The prompts behind them are not known.

| | Fountain pen, 9:16 | Serum bottle, 16:9 |
|---|---|---|
| Edit | One dissolve at about 2 s, then one slow turn and pull-back | Hard cuts at 1.5, 3.4, 5.5 and 7.4 s |
| Last hold | About 2.5 s, product whole and upright | About 2.5 s, product settles onto glass |
| Colours | Black, gold, one deep blue | Silver grey and gold |
| Sound | Low bed, swell near 7.3 s as the whole pen appears, fade to nothing | What looks like a voice at 1.5 to 4 s and 7 to 9 s, a drop at the moment of contact |

**Copy this**
- **Float only what belongs to the product.** Ink for a pen, water for a serum. The effect then explains the product.
- **Three depths.** Soft drops near the lens, sharp product, small drops behind. One large blurred bead passing in front gives depth without moving the camera.
- **The effect thins out for the ending.** Many large drops at the start, few small ones in the hold. The product gets the quiet.
- **One bright colour** against black and gold, or none at all.
- **Tilted while it floats, upright when it matters.** Straightening up is what makes the last shot feel like an arrival.
- **Rings carry the cut.** They spread in one shot and are still fading under the product in the next.

**Fix this**
| Seen | Write instead |
|---|---|
| Pen lost its grip section, moved its bands and dropped its clip while it turned | Turn a quarter at most, with side and front photos. List the parts: "one clip, three gold bands, same order in every frame" |
| A bead crossed the nib just as the shape changed | It hides the fault for a moment, not after. Check the frames on both sides of any crossing |
| Bottle span and showed a blank back in the first second | "The label stays towards the camera; it only sways a few degrees" |
| A second bottle appeared behind the macro | "Only one bottle exists" |
| The drop fell from the base of a closed bottle | Let it run off the outside of the glass, or fall from above the frame |
| Small print was nonsense, even in the still ending | Put the real pack photo over the hold in an editor |

### 13. Ready example: strategy 278, serum bottle (Omni, 10 s, 16:9 or 9:16)

Not test-run yet.

```
10-second luxury serum film, 16:9, 5 shots with clean cuts.
@Bottle is the exact product: same glass, cap, colour, liquid level and label in every shot. Only one bottle exists. Its label always stays towards the camera. Use @Bottle only as reference; never show the reference photo itself.
Look: dark glass table, plain silver-grey wall with a soft pale glow behind the bottle, thin edge light on both sides. Palette: silver grey, clear water, the cap's own colour. Macro lens, shallow focus.
[0-1.5s] Wide: the bottle hangs in the air, tilted a little to the left, among still round water drops, some large and soft near the lens. It sways only a few degrees. Locked camera.
[1.5-3.5s] Macro of the glass body covered in fine droplets; one droplet runs down the outside. Very slow slide right.
[3.5-5.5s] Macro of the cap and collar, one narrow highlight travels across the metal, soft drops behind. Locked camera.
[5.5-7.5s] Low close view of the table: one drop falls from above the frame, touches the thin water on the glass at 6 seconds, and clean rings spread. The bottle is not in this shot. Slow motion.
[7.5-10s] Front view: the bottle, now upright and centred, sinks the last centimetre onto the table as the rings fade under it. The remaining drops thin out. Still from 8.5 seconds to the last frame.
Music: one warm low pad at 60 BPM, no drums, no melody, falls away at 5.5 seconds, returns as one held note at 7.5 seconds.
Sound effects: quiet studio air, one round close water drop at 6s, a soft glass touch at 8.3s.
Ending: the note fades into silence.
No voice, no dialogue, no on-screen text, no people, no second bottle, no other logos, nothing crosses the label.
```

---

## Camera & Motion Library

General rule: **one primary camera move per short beat.** Stacking orbit + zoom + shake in a
single 2-3 second segment is the most common cause of a chaotic, unconvincing generation.
Save multiple distinct moves for separate hard-cut beats.

### Camera movement library

| Move | Phrasing | Best for |
|---|---|---|
| Locked-off | "Camera: locked-off tripod shot. The camera remains still while the subject moves." | Product stability tests, food, UGC hooks, simple validation |
| Slow push-in | "Camera: slow push-in from a medium shot to a close-up." | Product reveals, emotional beats, cinematic detail |
| Dolly left/right | "Camera: slow left-to-right dolly with subtle background parallax." | Product ads, interiors, fashion, real estate, travel |
| Orbit | "Camera: smooth [X]-degree orbit around the subject, ending in a hero angle." | Only with side and back photos or a fixed last frame. AI clips often turn too far and lose the label |
| Handheld-but-smooth | "Camera: handheld but smooth, natural creator-style movement." | UGC ads, TikTok/Reels, direct-to-camera |
| Crane upward | "Camera: slow crane upward, revealing the larger environment." | Cinematic scenes, travel, real estate, music video |
| Macro close-up | "Camera: macro close-up with shallow depth of field, focused on [specific texture/detail]." | Beauty, food, luxury product detail |
| Combined orbit+push | "Camera orbits [X]° around the subject from [angle A] toward [angle B] while pushing in from [distance] to [distance], both moves completing together at [timestamp]." | Studio reveal openers needing a single, precise, describable compound move |

**Label-safe order of choice:** slow push-in, small slide, or a locked camera with moving light. State where the move
stops. Evidence by move is in `senior-direction.md`, section 13.

### Motion library (phrase the *rule*, not just the effect)

**Product motion (default):**
"The product remains rigid and physically accurate. Only the camera, highlight reflections,
and background parallax move."

**Steam/atmosphere:**
"Soft steam rises slowly. Dust or mist particles drift through the light. Background stays
stable."

**Fabric:**
"Fabric moves gently in the wind/motion while the body, face, and outfit details stay
stable."

**Character/model:**
"The subject turns slowly toward the camera and gives one natural expression change — no
more than one distinct gesture per beat."

**Environmental:**
"Leaves/light rays/fog shift gently. Camera glides smoothly. No chaotic environmental
motion."

**UI (app/tech products):**
"Abstract UI elements slide smoothly into place without readable text. The device itself
remains stable and realistic."

**Food:**
"Steam rises naturally, sauce/glaze glistens subtly, the food's structure remains realistic
and stable — no unnatural melting or morphing."

**Liquid/VFX impact (beverage, FMCG):**
"[Substance] sweeps/erupts around the product with realistic viscosity and inertia — curls
around the product without ever covering the logo — then settles naturally with physically
accurate droplets and reflections."

**Audio-driven:**
"Visual motion follows the rhythm of the audio reference. Camera movement stays smooth and
does not pulse aggressively on every beat."

### Lighting & physics vocabulary

Specific, technical lighting language reads as more "directed" and produces more controlled
results than adjectives like "beautiful" or "amazing." Useful building blocks:

- **Specular behavior:** "a hard cool-white specular line travels along [edge], the [object]'s
  only bright element, spilling faint warm bounce onto [surface]"
- **Rim/backlight:** "soft rim light separating the [subject] silhouette from the backdrop"
- **Key ramp:** "a large diffused key ramps from 0% to 100% over [X]s; the backdrop lifts from
  black through mid-grey to a lit gradient"
- **Color temperature:** state it in Kelvin when precision matters (e.g. "6500K cool blue-white"
  vs. "3200K warm tungsten")
- **Raking light (macro/texture):** "soft raking key from camera-left across the macro
  surface, bringing [material] up as visible texture, with gentle fill holding shadow detail"
- **Contact shadow / weight:** "the [object] holds real mass: the contact shadow stays tight
  and directly underneath; [material] flexes naturally at points of contact/pressure"
- **Reflection control:** "clean specular behavior: a tight bright line along [edge], broad
  soft sheen across [surface], no glare on [element that must stay legible, e.g. a label]"

### Prompt length guidance

**Short prompts work best when:** a strong source image already exists, the task is simple,
motion is the main instruction, testing at low cost.

**Longer, fully-specified prompts work best when:** generating from text only (no source
image), style/setting matter a lot, multiple beats or hard cuts are involved, audio is part
of the output, mood/pacing need precise control.

---

## Prompt Formulas & Structure

### Motion-first principle (read this first)

For **text-to-video** (no source image), describe the full scene — subject, action,
environment, style.

For **image-to-video** (a source image/reference exists), describe *motion only*. The image
already carries composition, color, subject, and style. Re-describing the whole image wastes
prompt space and can conflict with what's actually in the reference.

Bad (image-to-video): *"A beautiful product on a table, cinematic, high quality, realistic,
premium, amazing."*

Better (image-to-video): *"Using the uploaded product image as the exact visual anchor,
create a 7-second vertical video. Preserve the product shape, color, label placement and
camera angle. Camera: slow dolly left with a gentle push-in at the end. Motion: soft
highlight sweep across the product, subtle background parallax, no product deformation.
Lighting remains consistent with the source image."*

---

### Universal quick formula (text-to-video)

Use this as a baseline for any single-clip prompt, then layer in mode-specific detail from
`modes.md` and camera/motion language from `camera-and-motion.md`:

```
Create a [duration]-second [aspect ratio] video of [subject] doing [specific action] in
[environment].
Camera: [shot type, movement, framing].
Lighting: [direction and mood].
Style: [visual style / production register].
Motion: [what moves, what stays stable, speed].
Audio: [ambient sound / foley / music mood — or "silent"].
Final beat: [the exact closing frame/hold].
Restrictions: [see negative-prompts-and-qa.md].
```

### Image-to-video formula

```
Using the uploaded [product/character/artwork] image as the exact visual reference, create a
[duration]-second [aspect ratio] video.
Preserve [shape, color, label placement, proportions, logo, composition — be specific].
Camera: [one primary movement].
Motion: [subject motion / scene motion / background motion — camera and light move, product
stays rigid unless motion is the explicit point].
Lighting: [preserve source lighting, or state the change].
Audio: [sound direction, or "silent"].
Final beat: [exact closing frame].
Restrictions: [see negative-prompts-and-qa.md].
```

### Multi-shot / timed-beat formula

For anything with hard cuts or multiple distinct phases, make timing explicit rather than
implied. Never leave cut points ambiguous:

```
Total length [X] seconds. HARD CUT at [t1], [t2], [t3]... FOV/optics set per segment with no
drift mid-segment.

[t0]-[t1] — [beat name]: [camera move]. [lighting]. [action]. [what's in frame].
[t1] HARD CUT
[t1]-[t2] — [beat name]: ...
...
Final beat ([last segment]): [exact closing composition/hold].

Physics: [contact shadows, weight, material behavior — state explicitly for anything with
mass or liquid].
Style: [production register].
Restrictions: [see negative-prompts-and-qa.md].
```

---

### Reference-role system

When more than one reference asset (image, video, or audio) is involved, label each one's
job explicitly. Unlabeled references get remixed unpredictably by the model — this is one of
the most common causes of a generation going wrong when multiple inputs are used.

```
@image1 = product identity reference. Preserve exact shape, color, label placement, logo.
@image2 = style/lighting reference. Use only its color grade and lighting mood, not its
composition or subject.
@image3 = character/model reference. Preserve face, hairstyle, outfit.
@video1 = camera movement reference. Use only its pacing and camera path, not its subject.
@audio1 = pacing/mood reference. Sync visual motion to its rhythm if audio sync is supported.
```

State roles even when there's only one reference, if the product image is the anchor:
*"Use the uploaded image as the exact product reference and opening frame."*

### The "final beat" rule

Every prompt — single-shot or multi-beat — needs an explicit final beat: what the very last
held frame looks like. Prompts that end on an implied or vague action tend to drift or lose
composure in the last moment. State it as its own line, e.g.:

*"Final beat: product centered in a clean hero frame, light sweep settles, backdrop holds
steady."*

---

### Parameter checklist (use to self-check completeness)

Before finalizing any prompt, confirm it specifies:

- [ ] **Subject** — exact product/character, tied to a reference if one exists
- [ ] **Action** — one clear action per beat
- [ ] **Environment** — where, with a few concrete visual anchors (not just "studio")
- [ ] **Camera** — shot type + one primary movement per beat
- [ ] **Lighting** — direction, color temperature or mood, key/rim/fill as relevant
- [ ] **Style** — production register (e.g. "luxury cinematic," "FMCG commercial," "UGC
      creator-style," "premium food photography") — avoid vague words like "amazing" alone
- [ ] **Motion rules** — what moves vs. what stays rigid
- [ ] **Audio** — ambient/foley/music direction, or explicitly "silent"
- [ ] **Duration** — in seconds
- [ ] **Aspect ratio / resolution** — matched to the platform (9:16 vertical social, 16:9
      landscape/TV, 4:5 for feed posts)
- [ ] **Final beat** — explicit closing hold
- [ ] **Restrictions** — negative-constraint block

#### Style presets (useful vocabulary for the "style" line)
Cinematic Realism · Documentary · Commercial · Social Media · Product Demo · Brand Story ·
Educational · Artistic · Music Video

#### Production levels (useful for calibrating polish)
Amateur (natural imperfections) → Professional (polished) → Cinematic (high-end) →
Broadcast (broadcast-ready) → Master (flawless/award-level)

#### Audio types (when the platform supports native audio)
- **Dialogue** — conversation, narration, spoken hooks
- **SFX** — product interaction sounds, foley, environmental effects
- **Ambient** — background atmosphere, room tone, music mood

Only include audio direction if the target platform/model supports audio generation —
otherwise mark the piece silent rather than describing sound that won't render.

---

## Long films: joining short clips into one film

Read this when the film is longer than one generation (about 15 s). Choose the length and method first with `production-methods.md`: the 30, 45 and 60 s plans here are examples, not targets.
It covers planning, joining,
colour, sound, credits, checks, and two complete films ready to paste.

**The one idea to hold on to:** a long ad is not a long clip. It is many short, good shots that
share one product, one light, one palette and one sound bed. The joins disappear because the
world stays the same, not because the clips were stretched.

**How sure we are.** Shot timing below was measured by script on 17 multi-shot product films of
24 to 60 s. The workflow comes from published accounts by people who make AI ads (sources at the end).
The long films here have not been test-run in Google Flow yet. Our own tests are single 10 s films, see `flow-test-results.md`. Treat the first draft as a test.

### Contents

1. Flow limits that shape the plan
2. Choose a route
3. The workflow, step by step
4. What holds a long film together
5. Beat plans: 30, 45 and 60 s
6. Joins: cut, extend or bridge
7. Colour and light match
8. Sound over the whole film
9. Credit budget
10. Quality gate
11. Full film A: white chocolate, 30 s, 16:9
12. Full film B: blue spa bottle, 45 s, 9:16
13. Fixes for common long-film faults

### 1. Flow limits that shape the plan (checked 24 December 2026)

| | Omni Flash 1.2 | Veo 3.1 Lite |
|---|---|---|
| Clip length | 3 to 10 s free, 3 to 15 s on paid plans | 4, 6 or 8 s |
| Product references (ingredients) | Yes | Only at 8 s |
| First and last frame | Yes, on the web | Yes |
| Edit a clip in words | Yes, up to 10 s at a time (15 s paid), 3 turns | No |
| Extend | Paid plans, web only, 3 to 10 s more, up to 3 image references | No |
| Credits | 360p: 1 per second. 720p: 3 per second. Seconds 11 to 15 cost double | 10 per clip (5 on Ultra) |

- Everyone gets 50 free credits a day and they do not roll over.
- After a clip is extended, insert, remove and camera edits no longer work on it. Do edits first, extend last.
- Scenebuilder orders clips, trims both ends, previews and downloads the joined film.
- A paused frame can be saved and reused as an ingredient, first frame or last frame.
- A newer Flow agent can plan and build multi-shot videos up to 60 s in one conversation. In December 2026 it is
  in early access for some Ultra subscribers only. If the user has it, give it the same shot list, look block and references from this guide.

These limits change often. Ask the user to look at the prompt box if something does not match.

### 2. Choose a route

| Route | How | Choose it when |
|---|---|---|
| **A. Blocks** (default) | Each 8 to 10 s generation holds 3 or 4 timed shots. Join 3 to 6 blocks | Free plan, drinks, food, beauty, most product films |
| **B. Shot by shot** | One 3 to 5 s generation per shot, trimmed to its best 1.5 to 3 s | The label must be perfect, or a hard action needs many tries |
| **C. One long take** | One clip, then extend once or twice | One slow action truly needs the time: a pour, sunset, slow push |

Mix them. A sensible film is blocks for texture and action, plus one separate clip for the final
pack shot, because that shot is the one that must not fail.

### 3. The workflow, step by step

1. **One sentence.** Write what the viewer should remember. If it needs "and", cut it.
2. **Shot list by hand**, before any generation: number, seconds, size, angle, event, sound. Read it aloud with a timer.
3. **Look block.** Three or four sentences for set, light, white balance, palette and lens. Paste them word for word into every prompt.
4. **Product references.** Clean front photo plus back, side and label close-up if the film shows them. Use the same files every time.
5. **Storyboard.** Make a grid of 6 to 9 frames, pick the good ones, then make each picked frame as its own full-size still in the final aspect ratio.
6. **Image lock.** Approve every still before any motion. Fixing a still is cheap. Fixing a video is not.
   Lay the stills side by side: could they come from one shoot on one day? If one looks foreign, remake it.
7. **Draft at 360p.** Two takes per block, more for hands and liquid.
8. **Rough cut in Scenebuilder** with drafts. Judge order, rhythm and joins, not beauty. Drop what does not earn its place.
9. **Final versions** of only the shots still in the cut. A 720p run is a new roll, not the same clip sharper, so check it again. On a paid plan, upscaling the approved 360p draft keeps the take.
10. **Finish** in an editor: trim, colour match, one music track, logo and text, loudness.
11. **Quality gate** (section 10), then export a clean version with no text as well.

Expect to throw most clips away. Published ratios run from about 3 to 27 generations per kept shot.
Tell the user this at the start, so a failed take feels normal.

When something is wrong, send it back to the right step:

| What is wrong | Go back to |
|---|---|
| Speed, small movement, clip starts badly | The clip: trim it or edit it |
| Wrong action or angle | The prompt for that shot |
| Wrong product, set, light or colour | The still image. Do not try to repair it with motion words |

### 4. What holds a long film together

Pick **one** thread and write it into every shot. These come from films that worked.

| Thread | Example seen | Good for |
|---|---|---|
| One colour in every shot | Pink kit against grey rain for 28 s and 19 shots | Fashion, sport, any strong pack colour |
| One vessel, new act each shot | A burrata bowl filled over 11 shots in 26 s, angle almost fixed | Food, drinks, skincare rituals |
| One material world | Everything in clay, or everything in cut paper | Apps, services, festive films |
| One light on black, new act each shot | Bar drinks, 47 s, 14 shots, small warm lamps | Spirits, coffee, chocolate |
| A guide through doors | A host walks set to set, each door opens the next | Cars, ranges, long brand films |
| One claim proved by every picture | "Thin" shown as side view, door slit, light line | Technology |
| Same place, before and after | Same window seat, alone and later together | Apps, wellness, home |
| Light growing through the film | Dark start, warm middle, full light on the pack | Luxury, spa, fragrance |

If the thread cannot be named in five words, the film will feel like several ads.

### 5. Beat plans

Measured middle values from 17 films of 24 to 60 s: **16 shots, 1.8 s per shot, 2.6 s for the first shot.**
So a long film should open slower than a 10 s ad, run quick in the middle, and hold at the end.
Slow, fast, slow.

#### 30 s: 12 shots, one idea

| Time | Beat | Shots | What it does |
|---|---|---|---|
| 0 to 3 | Hook | 1 | One event in close-up. Pack or its clearest colour visible by second 3 for social |
| 3 to 10 | Material | 3 | What it is made of: macro, texture, light |
| 10 to 20 | Action | 4 | Pour, break, open, press. Each shot adds something new |
| 20 to 25 | Peak | 2 | The strongest picture, short slow motion |
| 25 to 30 | Pack | 2 | Arrival, then a still, readable hold of 3 s |

#### 45 s: 16 shots, one idea and one turn

| Time | Beat | Shots |
|---|---|---|
| 0 to 4 | Hook, calm and strange | 1 |
| 4 to 13 | World: the place, light and material | 3 |
| 13 to 22 | Product arrives, details inspected | 4 |
| 22 to 32 | Ritual: the product used or its ingredient at work | 4 |
| 32 to 38 | Turn: light, colour or scale changes once | 2 |
| 38 to 45 | Pack: arrival and hold of 4 s | 2 |

#### 60 s: 21 shots, three small chapters

| Time | Beat | Shots |
|---|---|---|
| 0 to 4 | Hook | 1 |
| 4 to 18 | Chapter 1, origin or problem | 5 |
| 18 to 20 | Breath: one quiet shot, almost no sound | 1 |
| 20 to 36 | Chapter 2, craft or use | 7 |
| 36 to 38 | Breath: the opening object returns | 1 |
| 38 to 52 | Chapter 3, reward | 4 |
| 52 to 60 | Pack: arrival, then a hold of 5 s | 2 |

**Rules for the middle, where long films die**
- Every shot must change something: size, state, place in the process, or light. If a shot can be removed and nothing is lost, remove it.
- Never two shots of the same size and angle in a row, unless the fixed angle is the idea.
- Something new every 8 to 10 s: the first pour, the first hand, the first full pack, the light change.
- Show the product at least once in each third of the film.
- The breath is what makes 60 s watchable. Do not fill it.

Make the 60 s film so that a 30, a 15 and a 6 s version can be cut from it. The hook, the peak and the pack are the 6 s version.

### 6. Joins: cut, extend or bridge

**Cut by default.** A cut to a new size or angle hides small differences in the pack, the table
and the light. A long extension shows every one of them, because each extension starts from the
last frame and the errors add up.

| Join | How to make it | Use when |
|---|---|---|
| **Cut on size** | Wide to macro or back. Change size clearly, not slightly | Most joins |
| **Cut on action** | End clip 1 mid-movement, start clip 2 with the same movement from closer | Pour, hand, lid |
| **Cut on shape** | Round to round, same place in frame: bowl to button, ripple to cap | One or two hero joins |
| **Through dark or texture** | End pushing into shadow, liquid or cloth. Start coming out of it | Changing set or chapter |
| **First and last frame bridge** | Give Omni the last frame of A and the first frame of B, 3 to 4 s | A change the viewer should see happen |
| **Extend** | Describe only how the same action goes on. Repeat the look block, attach the pack photo | The same shot needs more time |

- For a new clip, start from the approved still or the clean product photo. Use a saved last frame only when it is sharp. A soft last frame makes a soft film.
- Before accepting a join, put the last and first frames next to each other and check five things: **direction, size, light, speed, product shape.**
- Keep the direction of travel. If liquid falls left to right, the next shot should not reverse it without a reason.
- Match speed. Slow motion straight into real time needs a hard event (a snap or a landing) to cover it.
- Check states: how full the bowl is, whether the cap is on, how many pieces lie on the table.
- Trim the first few frames of each clip. Models often start frozen or flash the reference photo.
- Use at most two kinds of join in one film, plus one special one.
- **One long take with close shots cut in:** make one calm main shot, cut to a macro or two, then return to a *later* moment of the main shot. It feels like one unbroken action, and the cuts hide any join.
- Decide how each clip ends: **stop** for the pack, **carry on** when the next clip continues the movement, **impact** when the next shot shows the result. Slow starts and slow ends on every clip make the film stutter.

### 7. Colour and light match

- Name the white balance in numbers in every prompt, such as "fixed white balance 5000K". Warm films can use 4000K. Do not mix within a chapter.
- Name one main light and its side. "One soft key light from upper left" in every prompt.
- Avoid "dreamy", "magical" and "magic hour". They let the model change the colour as it likes. Say "low sun from the right, 4000K".
- Two 5 s clips drift less than one 10 s clip. If colour moves inside a clip, use the first half.
- Stay with one model across the film where possible. If two are used, put each in its own chapter.
- In the editor, choose the pack shot as the reference frame. Match every other clip to it: white first, then black level, then colour strength. Add one light film look over the whole timeline at the end, not one per clip.
- The pack colour is the judge. If the pack is right in every shot, small set differences are forgiven.

### 8. Sound over the whole film

- Ask every clip for **"sound effects and room tone only, no music"**. Music made inside clips restarts at each join and shouts that the film is stitched.
- Choose the music before the final cut. Then place cuts on its beats. 60 BPM gives a beat each second, 80 BPM one every 0.75 s.
- One track over the full length. In a 60 s film it needs its own shape: sparse, grow, drop, resolve.
- Lay one continuous room tone under everything. It glues joins better than any transition.
- Let some sounds start half a second **before** their picture. The pour heard under the previous shot pulls the viewer over the cut.
- Three hero sounds at most in 30 s. The best one gets silence around it.
- Go almost silent for half a second before the pack arrives, then one low soft note.

### 9. Credit budget

Costs from section 1. Drafts at 360p, finals at 720p, clips of 10 s or less.

| Film | Blocks | Drafts, 2 takes | Finals, 2 takes | Total | Days on the free 50 a day |
|---|---|---|---|---|---|
| 30 s | 3 of 10 s | 60 | 180 | **240** | 6, see the note below |
| 45 s | 5 of 9 s | 90 | 270 | **360** | 10 |
| 60 s | 6 of 10 s | 120 | 360 | **480** | 12 |

- A 10 s final costs 30 credits, so 50 free credits buy **one 10 s final and two 10 s drafts per day**. Six finals for the 30 s film therefore take six days, and the drafts fit in the same days.
- **Cheapest way, from test 5:** a 360p take can be the final one. The 30 s film above is then 30 credits a take, not 90. On a paid plan, upscale the chosen takes.
- To save: use one final take where the first is good, and use Veo 3.1 Lite (10 credits, 8 s) for the locked pack shot.
- Avoid seconds 11 to 15 at 720p. They cost 6 each. Two shorter clips are cheaper and drift less.
- Stills made in Flow come from a separate daily image allowance, so do as much thinking as possible in stills.

### 10. Quality gate

Watch three times: once without sound, once with sound only, once on a phone.

- [ ] The pack is identical in every shot: shape, cap, colour, label
- [ ] The label is readable in the last shot for 3 s or more, and nothing moves in front of it
- [ ] Someone who has not seen it can say what is sold and one thing about it
- [ ] Each join passes direction, size, light, speed and product shape
- [ ] Light comes from the same side within each chapter
- [ ] Fill levels, pieces and props agree across cuts
- [ ] Hands have five fingers, liquid has weight, nothing floats without a reason
- [ ] No stray words, borders or reference photos in any frame, first frames included
- [ ] Music never restarts, room tone never drops out
- [ ] No shot could be removed without loss
- [ ] Real claims only, and the AI label set if the platform asks for it

One failed shot is replaced or removed. Do not keep a weak shot because it was expensive.

### 11. Full film A: white chocolate, 30 s, 16:9

**Idea:** white chocolate is the only light in a dark blue room. **Thread:** ivory on midnight blue.
**Why it is built this way:** the user's own 9 s film has the dark blue set and the light rising on the pouch, which are worth
keeping. It ended on the pour. This one ends on a steady pouch.
**Settings:** Omni Flash 1.2, 16:9, 10 s per block, `@Pouch` attached to every block.

**Block 1 of 3**

```
10-second premium chocolate film, 16:9, 4 shots with clean cuts.
@Pouch is the exact product: same pouch shape, colours and label. Use @Pouch only as reference; never show the reference photo itself. The chocolate is ivory white in every shot.
Look: midnight blue table and seamless midnight blue background that falls to near black at the edges. One soft key light from upper left, one thin cool rim light from behind. Fixed white balance 5000K. Palette: midnight blue, ivory, a touch of soft gold. Macro lens, shallow focus.
[0-3s] Macro at table height: one ivory chocolate button drops onto the dark blue table, bounces once and settles in sharp focus. Locked camera.
[3-5s] Extreme macro: light slides slowly across the smooth rounded edge of the button. Locked camera.
[5-7.5s] Medium shot: the standing pouch is a dark outline, then the key light rises on it and the label becomes clear. Slow push-in.
[7.5-10s] Top view: a loose ring of ivory buttons on the blue table with a clean empty space in the middle. Very slow push down.
Sound effects: one small solid tap at 0.5s, soft low air as the light rises at 5s. Quiet room tone throughout.
No music, no dialogue, no on-screen text, no dark chocolate, no other brands, no label changes, no camera shake.
```

**Block 2 of 3**

```
10-second premium chocolate film, 16:9, 4 shots with clean cuts.
@Pouch is the exact product: same pouch shape, colours and label. Use @Pouch only as reference; never show the reference photo itself. The chocolate is ivory white in every shot.
Look: midnight blue table and seamless midnight blue background that falls to near black at the edges. One soft key light from upper left, one thin cool rim light from behind. Fixed white balance 5000K. Palette: midnight blue, ivory, a touch of soft gold. Macro lens, shallow focus.
[0-2s] Top view: a plain clear glass bowl slides into the centre of the frame and stops. Locked camera.
[2-5.5s] Side macro at bowl height: thick melted white chocolate pours into the glass bowl from above, folding over itself in slow heavy ribbons, lit from behind so the edge of the stream glows. The pouch stands upright and softly out of focus behind the bowl. Locked camera.
[5.5-7.5s] Extreme macro: the last thread thins, falls and leaves a slow ring on the smooth surface. Locked camera.
[7.5-10s] Close shot: two clean fingers press one button into the smooth chocolate, lift it, and one drop falls back. Slow motion on the drop.
Sound effects: glass sliding on stone at 0s, thick silky pour from 2s to 5.5s, one round soft drop at 9s. Quiet room tone throughout.
No music, no dialogue, no on-screen text, no dark chocolate, no other brands, no label changes, no extra hands, no camera shake.
```

**Block 3 of 3**

```
10-second premium chocolate film, 16:9, 4 shots with clean cuts.
@Pouch is the exact product: same pouch shape, colours and label in every shot, label sharp and facing camera. Use @Pouch only as reference; never show the reference photo itself. The chocolate is ivory white in every shot.
Look: midnight blue table and seamless midnight blue background that falls to near black at the edges. One soft key light from upper left, one thin cool rim light from behind. Fixed white balance 5000K. Palette: midnight blue, ivory, a touch of soft gold. Macro lens, shallow focus.
[0-2s] Eye-level macro: two clean hands snap a thick ivory chocolate piece in two, tiny crumbs fall in slow motion. Locked camera.
[2-5s] Wide shot: ivory buttons fall in slow motion behind and beside the standing pouch and land on the table. None cross the label. Locked camera.
[5-7s] Low macro along the table: the last button rolls in, tips over and rests against the base of the pouch. Locked camera.
[7-10s] Front view: the pouch stands centred and upright with a few buttons at its base, clean dark space on both sides. One soft narrow highlight crosses it once, then everything is still to the last frame. Very slow push-in.
Sound effects: one crisp dry snap at 0.5s with silence around it, soft taps of landing buttons from 3s, one small roll and tap at 6s, then only room tone.
No music, no dialogue, no on-screen text, no dark chocolate, no other brands, no label changes, no camera shake.
```

**Assembly:** blocks 1, 2, 3. The join from block 1 to 2 is a match in the same top view: the bowl enters the empty space that block 1 left.
If the two table views do not match, cut from the pouch to the bowl and drop the ring shot. The join from block 2 to 3 is a cut from soft drop to hard snap.
**Music over all 30 s** (Lyria or a licensed track): `Instrumental only, 30 seconds, 60 BPM, low cello and soft felt piano, sparse and warm. One note at a time until 10s, fuller from 10s to 20s, silence from 26.5s to 27s, then one deep soft note that rings out to 30s.`
**Added in the editor:** brand line on the empty side from 28 s, if wanted.

### 12. Full film B: blue spa bottle, 45 s, 9:16

**Idea:** still water wakes the bottle, and the day ends around it. **Thread:** one blue, one stone, one sun moving lower.
**Why it is built this way:** the user's own film has a strong sunset pool shot but uses ribbons, light ring, smoke, bubbles and
several sets in 10 s. This keeps the blue liquid and the pool and drops the rest.
**Settings:** Omni Flash 1.2, 9:16, 9 s per block, `@Bottle` attached to blocks 2, 4 and 5 only.
Blocks 1 and 3 have no bottle in them, so leave the photo out or the model will try to show it.

The look block is the same in all five, except the sun line, which moves once on purpose in block 4.

**Block 1 of 5**

```
9-second luxury spa film, 9:16, 3 shots with clean cuts.
Look: honey travertine stone and shallow clear water, one quiet courtyard. One soft sun from the right, moving water light on the wall. Fixed white balance 5000K. Palette: deep blue, honey stone, soft gold. Macro lens, shallow focus.
[0-4s] Macro: one deep blue drop falls into still water, a clean ring spreads and a soft blue cloud opens below the surface. Locked camera.
[4-6.5s] Wide: the ring of light travels across the pool towards a stone wall. Slow tilt up.
[6.5-9s] Close: moving water light plays over rough honey stone. Locked camera.
Sound effects: one round water drop at 0.5s with a long tail, soft ripple, quiet courtyard air throughout.
No music, no dialogue, no on-screen text, no people, no bottles or packaging, no smoke, no bubbles.
```

**Block 2 of 5**

```
9-second luxury spa film, 9:16, 3 shots with clean cuts.
@Bottle is the exact product: same glass, cap, colour and label in every shot, label upright, sharp and facing camera. Use @Bottle only as reference; never show the reference photo or a white background.
Look: honey travertine stone and shallow clear water, one quiet courtyard. One soft sun from the right, moving water light on the wall. Fixed white balance 5000K. Palette: deep blue, honey stone, soft gold. Macro lens, shallow focus.
[0-4s] Medium: the bottle stands on a low stone plinth in shade, then sunlight slides across the wall and reaches it, and the blue glass glows from behind. Slow push-in.
[4-6.5s] Macro of the glass shoulder and cap, water light gliding across the edge. Very slow slide right.
[6.5-9s] Macro of the label, still and sharp, one soft narrow highlight passing beside it. Locked camera.
Sound effects: soft water lapping, one delicate glass tone at 4s, quiet courtyard air throughout.
No music, no dialogue, no on-screen text, no people, no extra bottles, no label changes, no smoke, no bubbles.
```

**Block 3 of 5**

```
9-second luxury spa film, 9:16, 4 shots with clean cuts.
Look: honey travertine stone and shallow clear water, one quiet courtyard. One soft sun from the right, moving water light on the wall. Fixed white balance 5000K. Palette: deep blue, honey stone, soft gold. Macro lens, shallow focus.
[0-2s] Macro: a small piece of golden frankincense resin rests on wet stone, sun shining through it. Locked camera.
[2-4.5s] Macro: a thin thread of clear golden oil runs slowly down the stone and passes the resin. Slow tilt down with the oil.
[4.5-7s] Close: the oil thread ends in one drop that hangs, stretches and falls. Locked camera, slow motion.
[7-9s] Top view: the drop lands in the still blue water and one clean ring spreads. Locked camera.
Sound effects: silky quiet oil from 2s, one round drop at 7s with a long tail, quiet courtyard air throughout.
No music, no dialogue, no on-screen text, no people, no bottles or packaging, no smoke, no bubbles.
```

**Block 4 of 5**

```
9-second luxury spa film, 9:16, 4 shots with clean cuts.
@Bottle is the exact product: same glass, cap, colour and label in every shot, label upright and facing camera. Use @Bottle only as reference; never show the reference photo or a white background.
Look: honey travertine stone and shallow clear water, one quiet courtyard. Low late sun from the right, long shadows, moving water light on the wall. Fixed white balance 5000K. Palette: deep blue, honey stone, soft gold. Macro lens, shallow focus.
[0-2.5s] Wide: long shadows stretch across the courtyard floor and the pool turns gold at its far edge. Locked camera.
[2.5-4.5s] Low angle at water height: the bottle on its plinth at the edge of the pool, its reflection complete below it. Locked camera.
[4.5-6.5s] Macro: one bead of water slides slowly down the blue glass beside the label, never over it. Locked camera.
[6.5-9s] Close: a sheer cream cloth moves in the wind and passes in front of the lens until it fills the frame. Locked camera.
Sound effects: warm evening air, soft water, one light cloth movement at 7s.
No music, no dialogue, no on-screen text, no people, no extra bottles, no label changes, no smoke, no bubbles.
```

**Block 5 of 5**

```
9-second luxury spa film, 9:16, 2 shots with one clean cut.
@Bottle is the exact product: same glass, cap, colour and label in every shot, label upright, sharp and facing camera. Use @Bottle only as reference; never show the reference photo or a white background.
Look: honey travertine stone and shallow clear water, one quiet courtyard. Low late sun from the right, long shadows, moving water light on the wall. Fixed white balance 5000K. Palette: deep blue, honey stone, soft gold. Macro lens, shallow focus.
[0-4s] A sheer cream cloth clears the lens and reveals the bottle standing in the shallow pool, low sun behind it, blue glass glowing. Slow push-in.
[4-9s] Front view: the bottle centred with calm empty space above it, one last ring of water settles at its base, then everything is still to the last frame. Very slow push-in, almost locked.
Sound effects: cloth clearing at 0s, soft water, one small bell at 5s with a long tail, then quiet evening air.
No music, no dialogue, no on-screen text, no people, no extra bottles, no label changes, no smoke, no bubbles.
```

**Assembly:** 1 to 2 is a cut on the moving light. 2 to 3 is a cut on size, label to resin. 3 to 4 starts the evening, so let the water ring fade under the first second.
4 to 5 is hidden by the cloth. Use the bottle photo or approved still for block 5, not the last frame of block 4.
**Music over all 45 s:** `Instrumental only, 45 seconds, 60 BPM, warm soft pad and one bamboo flute phrase, no drums. Almost nothing until 9s, flute enters at 9s, a little fuller from 18s to 36s, drops to one held pad at 38s, resolves and fades to silence at 45s.`
**Short versions:** 10 s = block 1 shot 1, block 2 shot 1, block 5 shot 2, each trimmed. For TikTok, open on block 2 shot 1 so the bottle is seen by second 3.

### 13. Fixes for common long-film faults

| Seen | Why | Fix |
|---|---|---|
| Feels like five ads | No thread, or the look block was reworded | Paste the same look block, name one thread, remake the foreign stills |
| Pack slowly changes | Extended from last frames | Start again from the clean photo at each cut |
| Colour turns warmer along the film | Drift adds up, or mood words | Fixed white balance, shorter clips, match to the pack shot |
| Boring at 15 s | Shots repeat the same size or state | Cut one third, add one change of state or a breath |
| Joins feel like jumps | Size changed only slightly | Change size clearly, or cut on action |
| Sound gives away the joins | Music inside clips | Effects only in clips, one track and one room tone over all |
| Looks rich, sells nothing | Pack late or only at the end | One pack moment in each third |
| Each block has its own small ending | Every prompt ended with a hold | Only the last block holds. Others end mid-movement or on an open space |

### Sources

- Flow models and limits: https://support.google.com/flow/answer/16352836 and https://support.google.com/flow/answer/16935718
- Flow credits: https://www.creativeainews.com/articles/gemini-omni-1-2-flash-flow-credits-2026/
- Flow agent, early access: https://www.aiposthub.com/en/how-to-use-google-flow-s-new-agent-a-first-look-at-60-second-multi-shot-videos-the-ultra-threshold-and-partial-edits-en-f4cbaa/
- Same light block in every still, text added later: https://www.capcut.com/create/ai-video-ad-running
- Keeping a product consistent, using only the good part of a take: https://magichour.ai/blog/how-to-keep-products-consistent-in-ai-videos
- Read by the earlier study session, not re-read for this version: dreamdrive.ai (longer videos in Flow), 1stdecember.com (image lock and review levels), imastudio.com (Kestos ad), absolutelyai.com.au (Kalshi ad), queststudio.io (Scenebuilder continuity), aitoolsguidebook.com (extend drift and colour)
- Measured timing and threads: the project's own notes in `research/ad-videos/` in the repository

---

## Flow test results: what our prompts really gave

Read this before writing any Google Flow prompt, and whenever the user shares a video made from one. It is the only guide built on our own prompts, so where it disagrees with another guide, follow this one.

**How sure we are.** Six tests so far, ten films. A fault seen once is a warning. **[2]** marks what two tests showed: treat it as a rule. The prompt for test 3 was not supplied, so it shows results, not which words caused them. Videos are checked as stills and sound is measured, not heard.

### Contents

1. Rules from the tests
2. How to review a returned video
3. Tests so far
4. Stay bold: the label is not an excuse
5. How to work with the user: lessons from the process

### 1. Rules from the tests

**Worked, keep doing it**
- Timed shots with clean cuts. In tests 1 and 2, seven of eight cuts landed within 0.05 s of the written times, the other 0.08 s early. In tests 4 and 5 all ten were within 0.13 s. **[2]**
- "The same in every shot that shows the bottle" for props. Fruit, flowers, bowl and rock stayed in place. **[2]**
- "The bottle never moves, bends or floats", with a slow push-in. The body, artwork and main title held in every shot. **[2]**
- Describing the outline, the pattern and the label panel in full. All three came back right in test 2.
- A last shot of 3 s with one quiet movement away from the product.
- Naming the closing low note. It lands exactly on the last cut. **[2]**
- Naming the spray sound. The spray sounded when it was seen, at about 5.6 s, not at the written 5 s. The same in test 4. **[2]**
- A full description of a clear cap, collar and ring, with "it is on in every shot that shows the top". All right in every shot of test 4.
- "Its frames are wider than this film: recompose every shot as a full tall picture", for a storyboard of another shape. No stretching, no bars, and the grid never showed (test 4).
- Listing the ingredients by name and place in the ingredient shot. All six appeared in test 4, five of six kinds in test 5.
- "The label is printed straight onto the glass. It has no border, no frame, no panel, no added lines." The whole printed label came back right (test 5).
- "The collar never turns", with the part that faces the front named (test 5).
- Naming what a liquid is not: "not brown, not clear oil, not honey" (test 5).

**The plan the user liked most (test 3), use it as the first choice for a short product film**
1. The product is in the first frame, soft behind a close detail that belongs to it, such as its flower. No scenery first.
2. The same small thing moves on to the pack: a drop on the petal, then a drop on the artwork.
3. The label alone, almost as wide as the frame, with one light crossing it.
4. The effect, such as mist, meets the ingredient.
5. The whole product, large and still, about 70% of the height or more.

**Use it as a skeleton, not a mould.** Tests 5 and 6 repeated it almost shot for shot, and the films began to look alike. Change at least two of its shots every time, see section 4.

Every shot has a different size. Two or three colours, all from the pack. Bright notes on the cuts, a sound for each visible event, a long fade.

**Did not work, write it differently**

| We wrote | We got | Write instead |
|---|---|---|
| "Clear cap on", "patterned gold collar"; "short matte black round cap" **[2]** | A small wrong cap, an invented lattice, a missing gold ring; a flip-top lid with a notch in place of a plain screw cap | Describe the top of the pack from the photo, part by part, from the top down: how wide the cap is against the body, what is smooth, what is embossed. Then name what is not there. **The cap always gets its own sentence:** shape, width, surface, lettering, how it opens, what it is not |
| "Macro of" a part that is tiny in the photo | A beautiful, invented part | Aim close shots only at parts the photo shows large and sharp |
| "Foam fills the whole frame" from a low angle | Sea, horizon and sky stayed in view, so the reveal was only a cut | Look straight down, "no horizon, no sky", and say when the frame is fully white |
| "The foam draws back and reveals the bottle" | The water came in | Start the shot with the water already leaving: "from the first frame, the water slides away from the rock" |
| "Sun from behind", and separately "soft neutral light on the label" | Flat, even front light. The liquid did not glow | Put the sun in the picture: "the sun is visible just behind the bottle's right edge, the liquid is the brightest thing in the frame". Mention front light only as "a faint fill" |
| "Macro of" a part, with no edges named **[2]** | A medium close-up with cap, shoulder and half the label | Name what touches each edge: "the gold band crosses the top of the frame, the brand name fills the rest from side to side" |
| "One burst of fine mist" | Half a second of empty sky, then separate water drops, some of them grey | "A soft cloud, like breath in cold air, no separate drops, already in frame at the first instant" |
| "Two thirds of the frame height" | A little over half in test 1, right in test 2 | To be safe, name the gaps: "the cap almost touches the top of the frame, the rock only just shows at the bottom" |
| Silence for half a second before the last note **[2]** | No gap | Do not rely on it. Cut the gap in an editor |
| Two front views of the whole product **[2]** | Nearly the same picture twice | Make the earlier one a part, a low angle or an edge |
| "Slowly rubbing, so the cream turns into dense foam" in 2 s | Spread cream, a few bubbles | Start half begun: "from the first frame there are already small bubbles", then describe the end: "a thick, airy layer standing above the fingers by 6.5 seconds" |
| Smoke "far behind" the product | It rose from the product's corner | Give it a source and a side: "only from the bowl at the far left. The air behind the product is clear" |
| Hands in two shots | The palm changed direction, a stray hand at the edge | Write which way the fingers point, and "nothing else in frame" |
| A close shot of the artwork (test 3) | The gold label vanished and a lifelike orchid was printed in its place | Keep a landmark: "the top edge of the gold label crosses the lower third of the frame", then "no new flowers or pictures on the pack" |
| The top of the bottle in more than one shot (test 3) | Clear cap missing in the first, on in the last | "Clear cap on" in every shot that shows the top |
| "Yellow ornamental frame" for a plain yellow line, with no artwork named in the close shots (test 4) | A scrollwork border, a new label layout and no leaves, in two shots, although photo and board were right | Describe the line: "one thin plain yellow line with notched corners, no scrolls". Then in every pack close-up: "the printed green leaves are visible around it, exactly as in @Bottle" |
| Water lily asked for in the last shot (test 4) | Missing, with frangipani in its place | Give each ingredient its own place, and check that the board shows it there |
| "One golden drop is already sliding down" and "one thick drop is already touching the stone" (test 5) | A second drop fell from above, and a thread of serum hung in the air | "Only one drop exists. Nothing falls from above. The drop is already resting there, with no stream and no thread in the air" |
| An ingredient at the side of a wide board frame (test 5) | Missing in the tall film | On the board and in the prompt: "all stand close together in the middle, none touches the sides of the frame" |
| "Soft cloud, like breath in cold air" that "curls over" the fruit (test 4) | Thick swirling smoke that hid the pineapple | "Thin, even, see-through mist, no swirls, no smoke" |
| The whole bottle in the last shot, seven label lines, at 360p (test 6, four films) | Brand name readable, the two smallest lines broken every time | Let the label close-up carry the words. Accept soft tiny lines in the wide shot, or lay the real pack photo over it in an editor |
| A Flow edit to repair the last shot (test 6) | An invented gold band with the brand name on it | Do not edit a pack. Make that shot again, or leave it |
| "The label fills 70 percent of the frame width", close ending (test 6) | A close label at last, but SPA CEYLON printed twice with a made-up line between | If you try it again, add "each line appears once, seven lines only, label not stretched". Not tested yet |
| A close last picture on the storyboard, and "never pull back" (test 6) | The whole bottle, with a slow pull back | A board guides, it does not fix a framing. For an exact framing, start that shot from its own picture in Frames mode. Not tested yet with a close label |
| Warm light on mist against black (test 3) | Beige mist with specks like dust | "Fine white mist, cool light on it, no specks, no dust" |

**The photo decides.** An adjective is an order: write only what is true of the photo. Test 4 showed it again: one wrong word, "ornamental", probably beat a correct photo and a correct storyboard. Give one clean, large, plain photo as the product. An advert picture with fruit and splashes is for mood only.

**Small print.** Test 6 set the limit at 360p: a label about 80% of the frame width came back right, one of 25 to 35% lost its two smallest lines. Thin brand lettering about 20 pixels high broke. The same words about 50 pixels high, in the close shot, were clean, and the bold title was fine everywhere. In test 2, white letters on a plain blue panel stayed right at only 11 pixels. Test 3 did the same on a plain gold panel. **Thin letters over a busy picture are the risk, not small letters alone. [2]** On such packs give the brand name one close shot, make the hero larger, and lay the real pack photo over the last shot if every word must be right.

**Ingredients.** List every fruit, flower, leaf and spice in the brand's picture, search the brand's website for the rest and for anything else worth filming, and show them all in the ingredient shot and the last shot. Steps are in `spec-ad-workflow.md`. The user asked for this as a standing rule after pineapple was left out of the first storyboard in test 4.

**Resolution and cost.** The first four films were made at 720p, 30 credits for 10 s. Test 5 was made at **360p for 10 credits** and was usable without upscaling, with all printed lines readable. Start there. On a paid plan Flow's upscale to 1080p is listed as free for clips of 10 s or less and keeps the same take. We have not tested the upscale yet, nor thin letters over a busy picture at 360p.

**Storyboard first (M2), three tests.** Good for ideas: missing ingredients were added in one free picture edit. Order and set were followed. It did not protect the label in close shots in test 4. In test 5, with exact label words, everything printed was right. So the label words must be as exact as in a one-prompt film. Test 6 taught how to work with boards:
- Ask for a wide 16:9 board, three pictures across and two down.
- Look at every picture and tell the user what is wrong, in words. Then give a **short prompt that changes only the wrong picture**: "Change only the last picture. Keep the other five exactly the same."
- If the same fault comes back twice, start a fresh board **without** attaching the old one. The old board carries its fault along.
- Explain every picture in words. "Copy the attached picture" does not work every time.
- Do not repair a board for ever. After two tries, make the film and learn from it.
- Before generating, open each attached picture. Boards with nearly the same name get mixed up, and one was attached twice.

**Loudness.** The clip measured -20 LUFS with its highest peak at -6.5 dBTP, quiet next to other online films. The second film was quieter still, -23.4, the third -19.7 the fourth -19.6, the fifth -19.5 and the five films of test 6 between -18.3 and -19.8. Aim near -14 and keep the highest peak below -1 dBTP. Measure the stereo file itself: a mono copy read 3 dB too low.

**First seconds.** Two seconds of lovely sea with no product is a weak start for an advert. Begin with the product, or a detail only it has.

### 2. How to review a returned video

**What is being tested: the first output of the first prompt.** The user is not revising films for now. Do not offer edit or remake prompts unless asked. Do not edit, upscale or join the user's film yourself: give the prompt, and the user generates. Turn each fault into better wording in section 1 and the faults table, so the next product's first prompt comes out better.

1. Ask for the prompt, the real product photo, and the model and settings if they are missing. Do not judge the product without the photo: a wrong cap can be the same in every shot.
2. Find the cuts and set them beside the written times.
3. For each shot, list what was asked, what is there, and what is extra. Check first frame, middle and last frame.
4. Put the film beside the real photo at the same size. Check cap, collar, rings, shoulder, colour, fill level, label and number of products.
5. Check the light: where is the sun or lamp, and does the product obey it?
6. Check the sound times against the picture.
7. Name what worked first, because the next prompt must keep it.
8. Trace each fault to the words that caused it. Only if the user asks to repair the film, sort each fault: fix in an editor, fix with one Flow edit, or remake. Then change only the lines that caused it. Try an edit first when the film is good and one thing is wrong; remake when light, movement and shape are all wrong. Do not repeat wording that already failed.
9. Write a full report in the `our-tests` folder of the GitHub repository: what was made and from what, what went well, errors by weight and cause, lessons. Then update section 1 here and the faults table in `SKILL.md`, and move a rule up or down if the new test agrees or disagrees.

### 3. Tests so far

| Test | Product | Verdict | Biggest lesson |
|---|---|---|---|
| 1, 29 December 2026 | Orange body spray on a beach, 10 s, 9:16 | Timing, props and title good. Cap and collar not the real ones, light flat | Describe the pack from the photo, part by part |
| 2, 29 December 2026 | Men's face wash tube on dark stone, 10 s, 9:16 | Close to ready. Label, shape and mood right, cap wrong, foam weak | The cap needs its own sentence |
| 3, 29 December 2026 | Orchid Rose body spray, dark purple studio, 10 s, 9:16 | Best so far. Cap, collar and label right. One artwork shot invented, clear cap missing once | Go straight to the product, every shot its own size |
| 4, 29 December 2026 | Mirissa body spray, hidden beach, 10 s, 9:16, from a storyboard | Best opening and ingredients. Cap right throughout, label invented for 3 s | A correct board does not protect the label. Never call a plain line ornamental |
| 5, 29 December 2026 | True Turmeric serum on dark timber, 10 s, 9:16, from a storyboard, **360p** | Best so far and usable as it is. Label, cap and collar right. A second drop, one flower missing once | 360p for 10 credits can be the final film. Say what the label does not have |
| 6, 29 December 2026 | Kandyan Rose body spray by a garden pond, five films of 10 s, 9:16, 360p | Label close-up right in all five. Small letters in the last shot never fully right. An edit invented parts | Never let the label make the film dull. Change the idea, not only the wording |

Full reports with pictures, prompts and the next prompt to try are in the `our-tests` folder on GitHub. They are not in the zip.

### 4. Stay bold: the label is not an excuse

Dulaj's rule after test 6: a label that breaks is a technical problem. **It is never a reason for safe, ordinary shots.** Changing the last shot may not solve it either. So solve the words in one place, and direct the rest freely.

**Where the words live**
1. One close-up of the label, large, front on, still. It was right in all five films of test 6.
2. Everywhere else the label only has to look like the label. Tiny lines may be soft.
3. If every word must be right in the last picture, the real pack photo goes over it in an editor. Tell the user, and do not spend more takes on it.

**Rules for bold shots**
- Every film needs one shot the viewer has not seen in our other films. Name it to the user when you hand over the prompt.
- Change at least two shots of the usual plan (flower, collar, label, base, ingredients, hero).
- Give each shot an idea, not only a size: a match, a reflection, a shadow, a reveal, a change of scale, an ingredient that acts.
- Take the idea from this product: its story, pattern, colour, liquid, sound. If it would fit any bottle, look again.
- Offer the bold version first. Mention its risk in one line, and do not water it down.
- True pack, real physics and the product as hero still hold.

**Ideas to start from, none tested in Flow yet**

| Idea | For example |
|---|---|
| Real thing becomes print | A rose turns and cuts to the printed flower, same size and place |
| Light drawn by the product | Sun through coloured glass throws a moving pattern on stone |
| Reflection first | The pack is sharp in still water, one ripple breaks it, the camera tilts up to the real one |
| Straight down | The pack lies in a tray while ingredients are laid around it one by one |
| Shadow first | The outline of the pack slides over a wall before the pack is seen |
| Inside view | Looking out through the coloured liquid at the garden |
| The effect as actor | Fine spray, lit from behind, drifts through a flower and leaves drops on it |
| Change of scale | A landscape of petals turns out to lie at the foot of the bottle |

### 5. How to work with the user: lessons from the process

From 27 rounds over six tests. The full history is `our-process.md` in the `our-tests` folder on GitHub, not in the zip.

| What went wrong in our work | Do this |
|---|---|
| One shot repaired again and again | Two tries with the same fault, then change the idea or the method |
| A cause was named before it was checked, and was wrong | Check attachments, settings and cost first. Say what is a guess |
| The AI edited, upscaled or prepared films nobody asked for | Give prompts. The user generates |
| A whole new board for one wrong picture | A short prompt that changes only that picture |
| Long explanations before the prompt | Prompt first, notes after |
| Credits spent on a full film to test one shot | Test that shot alone, 3 seconds at 360p |
| Generating without looking | Open every attached picture, read the cost, compare it with the balance |
| The user's setup was blamed | Ask what was used, and expect the model to be the cause |
| A rule written too narrowly | Ask what the rule is for, then write it that wide |
| The exact prompt was not kept | Save it beside the film on the same day |

After every round, write down: what was asked, what was done, what came out, what went wrong, the lesson. The lesson is the part that matters.

---

## Restrictions, Known Failure Modes & QA

### Always include a restrictions block

Never finalize a prompt without a negative-constraint line matched to the product category.
Pick from (and add to) the categories below.

**General (include in almost every prompt):**
```
no text, no logos, no flicker, no extra objects, no warped geometry, no unstable camera,
no chaotic motion, no broken reflections
```

**Product (physical goods, packaging):**
```
no logo distortion, no fake label text, no changed packaging, no warped product shape,
no extra products, no duplicate products, no broken reflections
```

**People / UGC / model pairing:**
```
no face distortion, no extra people, no distorted hands, no unnatural mouth movement,
no identity change, no extra limbs, no fake claims, no readable fake label text
```

**Food:**
```
no fake ingredients, no distorted food, no extra fingers, no unnatural steam on cold items,
no unnatural melting, no random background food items
```

**Fashion / apparel:**
```
no face distortion, no warped hands, no broken fabric, no extra people,
no changed outfit/garment details
```

**Real estate / architecture (if used for lifestyle/context shots):**
```
no warped windows, no distorted walls, no impossible geometry, no changing room layout,
no floating furniture
```

**Audio (if the platform supports native audio):**
```
no distorted voice, no mismatched lip sync, no random unrelated music, no noisy dialogue,
no unrelated sound effects
```

**Illustration/style-transfer specific:**
```
no style drift mid-image, no added characters not in the source, no altered proportions
```

---

### Known failure modes (observed in real generations — actively guard against these)

These aren't theoretical — they show up consistently in actual output:

- **Logo/wordmark hallucination on macro shots.** Extreme close-ups on branded text/logos are
  the single highest-risk shot type — the model often garbles letterforms into
  near-but-wrong text (e.g. a brand name rendered as gibberish). Mitigate by: naming the exact
  text verbatim in the prompt, keeping brand-text macro shots brief, and adding "reproduce
  text exactly and legibly, do not invent or alter it" as an explicit instruction wherever
  a product sheet or reference includes printed/embroidered text.
- **Label/text warping on extreme angles.** Top-down, extreme-macro, or highly reflective
  angles (bottle caps, curved glass) are prone to warping label text even when the rest of
  the product holds up. Consider whether the shot really needs that exact angle, or whether a
  slightly less extreme angle preserves legibility while keeping the same energy.
- **Over-stacked camera motion.** Combining orbit + zoom + handheld shake in one segment reads
  as chaotic rather than dynamic. Isolate to one primary move per beat.
- **Vague style words producing generic output.** "Cinematic," "premium," "amazing" alone
  don't give the model enough to work with — pair them with concrete camera/lighting/material
  language from `camera-and-motion.md`.
- **Reference remix when multiple assets are uploaded without roles.** If 2+ reference images
  are given without stating what each one controls, expect identity/style/background bleed
  between them. Always use the reference-role system in `prompt-formulas.md`.
- **Drifting/unresolved endings.** Prompts without an explicit final beat tend to end on an
  ambiguous or unsatisfying frame. Always state the closing hold.
- **Invented product.** Anything the photo crops or hides gets made up: a second watch face, extra
  leaves, a back logo. Show the whole product, stop turns at a quarter, never tilt past the photo.
- **Colour drift under warm light.** Name the exact colour, add "neutral light on the product".
- **Burned highlights.** Rising light turns metal and stones white. Write "highlights never clip".
- **Reference flash.** The source photo or a white frame shows at the start. Trim up to 1.5 s.
- **Shrinking hero.** The product gets smaller or leaves the frame. State its size in the last frame.

---

### Pre-publish QA checklist

Before considering a generation finished, check:

- [ ] Subject/product consistency across all shots
- [ ] Product shape accuracy (no drift from the reference)
- [ ] Logo and label legibility and accuracy
- [ ] Faces, hands, fingers (if any people are present) — highest-risk elements
- [ ] Motion smoothness and camera stability
- [ ] No flicker
- [ ] Lighting continuity across cuts
- [ ] Geometry/background integrity (no warping)
- [ ] Audio sync, if audio is present
- [ ] Correct aspect ratio and platform-safe cropping
- [ ] Final frame holds cleanly (would work as a packshot/CTA frame)
- [ ] Every change has a visible cause, and steps happen in the real order
- [ ] Passes the comment test in `audience-feedback.md`, section 9
- [ ] No trademark/copyright risk beyond what the user intends (see spec-ad ethics notes if
      this is speculative/portfolio work, not an authorized brand asset)

### Common mistakes to avoid when writing the prompt

1. **Redescribing the whole source image** instead of just describing motion (image-to-video).
2. **Asking for too many actions** in one short beat — one clear action per beat.
3. **Too much camera movement** — a slow push-in usually beats a spinning, zooming, shaking
   camera.
4. **Forgetting aspect ratio** — a horizontal-framed prompt won't reframe correctly for a
   vertical platform without deliberate planning.
5. **Asking the model to render exact small on-screen text/typography** repeatedly — if exact
   text matters, plan to add it in post-production rather than fighting for it inside the
   generation.
6. **No QA pass before publishing** — never ship without checking the list above.
7. **Uploading multiple references with no stated roles.**
8. **No final beat specified.**

### Debugging an existing bad generation

When reviewing a generation that isn't working, isolate the failure to a specific cause
before rewriting:
- Product geometry/logo drifted → the **product reference image** needs to be cleaner/more
  explicit, not the whole prompt rewritten.
- Camera path felt wrong/weak → revise only the **camera phrasing** for that beat.
- A beat felt rushed or the ending felt unresolved → revise only the **timing/final beat**.

Change one variable at a time and re-test. This isolates the real fix instead of guessing at
a full rewrite.

---

## Finishing and testing: from good clips to a film you can publish

Read this when the clips are made and the film must be finished: a claim to check, a real label or screen to lay over a shot, clips to match in colour, sound to balance,
a file to export, or two versions to compare. Read section 1 earlier, before writing the prompt, when the film promises something.

Built mainly from a written study supplied by the user, which we read and compared with the rest of the skill. We also opened six of its sources, listed at the end.
Nothing here has been test-run on a Google Flow clip.

### Contents

1. What must be true, and what may be invented
2. How exact must the product picture be?
3. Repair, remake or replace?
4. Laying the real label, pack or screen over a shot
5. Colour, in the right order
6. Sound in separate tracks
7. Export without spoiling it
8. Ask fresh viewers
9. Compare two versions fairly
10. Last check before posting

### 1. What must be true, and what may be invented

Decide who is in charge of each part before writing the prompt.

| Part of the film | Comes from | May the AI invent it? |
|---|---|---|
| Product shape, label, colour, number of parts | Product photos, real footage or a true 3D model | No |
| How the product works, and its result | Real footage or the maker's facts | No |
| Shadow and reflection on the product | The light in the set | Yes, if it fits the light |
| Room, sky, water, dream world | Your idea | Yes |
| Price, offer, logo, words | The editor, from approved text | No |
| Music and effects | The editor or the model | Yes, unless the sound is sold as the product's own |

**An AI clip is never proof.** It can show an idea of "waterproof". It cannot show that this bag is waterproof.

For each promise, fill one line before making the film:

| Promise | Proof you hold | How to show it | What the picture must not suggest |
|---|---|---|---|
| "Holds 500 ml" | Printed on the pack | Real pack, number added in the editor | A larger bottle beside a small hand |
| "Water resistant" | Maker's rating | Real clip of light rain | Diving under water |
| "Soft" | Real sample | Real macro of a press that recovers | Healing or a health result |
| "Smells of jasmine" | Ingredient list | Jasmine near the bottle, clearly a mood | Flowers growing inside it |

- No proof means no promise. Sell the look or the feeling instead.
- **Watch for a mood picture that reads as a promise.** Ice around a cream can say "cools the skin". Ask someone what they think it promises. If they name something untrue, change the picture. Small print does not mend it.
- In the United States, the FTC says an advertiser needs proof before the ad runs, for what the ad suggests as well as what it says. Other countries have their own rules.
- Keep a small note: where each photo, font, track and clip came from, and whether you may use it in an ad. A film made for a brand that did not order it is labelled as a concept.

### 2. How exact must the product picture be?

Start with the simplest source that can do the job. Move only the difficult shot up a step, not the whole film.

| Step | What you have | Safe to show |
|---|---|---|
| 1 | One sharp front photo | Front view, moving light, small push-in |
| 2 | Front, back, side, 45 degrees, top, label close-up | Several views joined by cuts, a small turn |
| 3 | Real photo or phone clip of the product in the shot | Exact label, true material, real use |
| 4 | A true 3D model | Full turns, parts opening, the inside |

**Before the first prompt, write down:** current pack version, size, which sides you have, matt or gloss, what opens, what is inside.
Then choose **five marks to check** in every clip. For a bottle: height against width, cap against body, shoulder curve, label edges, liquid level.
Marks are faster and stricter than "does it look right?".

**Photographing shiny things.** Shiny products show the room, not only the lamp. Give them something good to reflect: a large white card for a long clean edge, a black card beside it for shape. Chrome needs both.

### 3. Repair, remake or replace?

| Fault | Do this |
|---|---|
| Small mark, dust or bump away from the product | Repair in the editor, or crop slightly |
| Label wrong, but the pack shape is right and nearly still | Lay the real label over it (section 4) |
| Pack shape bends or changes | Remake. A true label on a wrong body is still wrong |
| Fault only in the last second | Trim, if the action is already complete |
| Liquid, hand or steam crosses the bad label | Remake with a clear front, or cut to a real pack shot |
| Third failed try at the same movement | Change the method or the idea |
| Wrong result or false use shown | Remove the shot |

**Count the true price:** credits for one try times the tries you expect. A shot that needs six tries at 30 credits costs 180.
Make the shot most likely to fail first, and spend on finals only after it works.

### 4. Laying the real label, pack or screen over a shot

Laying a whole pack over an empty scene is method M9 in `production-methods.md`. This part is for a label or screen on a product already in the clip.

**Suits:** a flat box, card, book, phone or laptop with a locked camera or a slow push. **Does not suit:** a turning bottle, soft bag, or anything with hands in front.

1. Check the body of the product first, with the five marks.
2. Ask the model for a blank label area or a dark screen. It is easier to cover than wrong letters.
3. Pin the real artwork to the four corners and follow them through the shot. Four corners work only on a flat face. A curved label needs a tool that bends the picture round the shape, or a real photo of the pack.
4. Anything that passes in front needs its own mask.
5. Lower the contrast a little, then add the light and shine of the shot above the artwork, or it looks like a sticker.
6. Match the sharpness, movement blur and grain of the clip.
7. Watch at quarter speed. Look only at the edges, then only at the letters.

**Seven checks for anything added to a shot**

- [ ] Same camera height and angle
- [ ] Touches the surface, with a dark thin shadow right under it
- [ ] Lit from the same side, same warm or cool tone
- [ ] Reflection moves when the light or camera moves
- [ ] No bright or dark line round the edge
- [ ] Same grain and softness as the background
- [ ] Focus fits its distance

**Clear glass:** a cut-out of a glass bottle keeps its old background inside the glass. Photograph it in front of a background like the new scene, or make the still with the bottle in place.

### 5. Colour, in the right order

Three different things are called colour: the **true product colour**, the **mood**, and the **technical level** of the file. Protect them in this order.

1. Repair each clip: brightness, then white balance.
2. Match it to the shots beside it. Pack shot first, as in `long-films.md`, section 7.
3. Add one mood to the whole film.
4. Compare the pack with the real product or its photo in daylight. If the mood changed it, reduce the mood on the pack.
5. Add words and logo last, so the mood does not tint them.

| You see | Likely cause | Try |
|---|---|---|
| Stripes in a smooth background | Too few steps of tone, or strong file compression | A little fine grain, a gentler gradient, a larger export |
| White areas with no detail | Highlights lost in the clip | Remake with softer light. Darkening gives only grey |
| Glowing outline | Sharpening too strong, or a poor cut-out | Less sharpening, tighter mask |
| White pack turns cream or blue | Mood laid over everything | Protect the pack |
| Dark film disappears on a phone | Judged on a bright screen in a dark room | Lift the pack and its edge, keep the wall dark |

- Colour presets marked "Log to Rec.709" are for camera files recorded in log. On normal AI clips they make harsh contrast and false colour.
- Export normal colour (SDR, Rec. 709). Switching HDR on does not add light that the clip never had.

### 6. Sound in separate tracks

Keep five tracks: music, room tone, product sounds, low accents, voice if there is one. Separate tracks let you repair one sound without losing the rest.

**Build a hero sound in four parts:** a hint before (air, a small slide), the hit (click, snap), the body (what it is made of), the tail (the room, then quiet).
For a jar lid: a soft turn, a dull click, short thick glass, half a second of room.

- **It does not have to be the real source.** In one chocolate campaign, a real bar was broken for the snap, but stones made the almond crunch and thick juice made the caramel. This is normal for mood. When the sound itself is the promise, such as "quiet motor", record the real product.
- **Slow motion needs lower sound.** The same team lowered the pitch as the picture slowed, then brought it back.
- Clip sound has a hiss, voice or wrong music? Mute the clip and rebuild it. Do not hide it under louder music.
- **Loudness.** Measure and adjust the finished mix, not each track. About -14 LUFS is a common starting point for online films, not a rule of every platform. If a client or platform gives a number, use that.
- **Listen three times:** phone speaker, earphones, then with the sound joined into one channel (mono). If the hero sound becomes thin in mono, use a simpler version of it.
- Play the film muted. The idea must still be clear. Any spoken words need captions checked by a person.

### 7. Export without spoiling it

Keep three things: the **original clips** as downloaded, the **editing project**, and the **finished files**. Make every version from the project. Never download a posted film and export it again, because each round loses detail.

**Starting settings:** MP4, H.264, the same frame rate as the clips, 1080 × 1920 for vertical, sound AAC at 48 kHz. For upload to YouTube, Google suggests 8 Mbps for 1080p at 24 to 30 frames a second. Check the current page of the platform you post to.

- Flow clips at 720p can be placed in a 1080p film, but they gain no real detail. Never trust letters that an upscaler made sharper: it may have invented them. Lay the real text over them at full size.
- Do not mix frame rates without a reason. A 24-frame clip in a 30-frame film can stutter in slow moves.

**What small files damage first:** smooth dark backgrounds, small words in strong red or blue, hundreds of drops, thin moving glints, fine cloth.
Fewer drops, larger letters and calmer backgrounds survive better. Plan for this in the prompt.

The study's author compressed one artificial test picture. The strongest setting made the file about eight times smaller than the lightest, while a common quality score moved only from 0.986 to 0.968.
So a good score or a small file says little about the label. **Look at the label yourself.**

**Versions:** build the short one again from the shots, with its own opening and its own ending. Cutting the end off a long film removes the pack.

### 8. Ask fresh viewers

Show the film once, on a phone, to 5 to 8 people who have not seen it. Ask in this order and write their exact words:

1. What was it for?
2. What do you remember?
3. What does the film say the product does?
4. Was anything strange or hard to believe?
5. What brand was it?

- Do not ask "Does it look premium?". People agree to be kind.
- Question 3 finds false promises. Question 4 finds AI faults you no longer see.
- Two people with the same confusion is reason enough to look again. Eight people cannot tell you how many will buy.

### 9. Compare two versions fairly

Write one sentence first: "If we change [one thing], then [one number] should rise, because [reason]."

| Question | Change only | Read |
|---|---|---|
| Does an earlier pack help? | When the pack appears | Share who watch 2 and 6 seconds, brand remembered |
| Texture or finished product first? | The first shot | 2-second views divided by impressions |
| Is the longer film worth it? | The length, same story | Average seconds watched, clicks. Not percent finished |
| Do words help? | Words on screen | Muted understanding, clicks |

- Run both at the same time, to the same kind of audience, with the same caption, offer and money. TikTok's own split test allows one changed thing per test.
- First tests of a new product should compare quite different ideas (`social-versions.md`, section 3). Use this section once an idea is working.
- **Know what is counted.** On TikTok a 2-second view excludes replays, while average play time includes them. Compare the same number on the same platform.
- **A longer film always finishes less often.** Compare seconds watched.
- A drop at second 4 shows where people left, not why. Look at the shot, guess one reason, test it.
- Many views on another brand's film do not prove that its style sells. Money, fame and timing are hidden.
- Keep a line for each test: date, film, what changed, result, what to do next. Write "not clear" when it is not clear.

### 10. Last check before posting

Look at the **exported file** on a phone, not the editing window. Use the quality gate in `long-films.md`, section 10, or the checklist in `negative-prompts-and-qa.md` for the film itself. Then:

- [ ] The five marks match the real product in every shot
- [ ] Every promise has its proof, and nobody read a false one
- [ ] Price, offer, size and pack version are correct today
- [ ] Added labels do not slide, and their edges are clean
- [ ] Pack colour matches the real one
- [ ] Clear when muted, and hero sound heard on a phone speaker
- [ ] First and last frame are right: no black flash, no cut tail of sound
- [ ] You may use every photo, font and track in an ad
- [ ] AI label set where the platform asks for it
- [ ] Original clips and project are saved

If the pack design changes later, every film that shows the old one must be checked again, short versions and covers too.

### Sources we opened

- [YouTube, recommended upload settings](https://support.google.com/youtube/answer/1722171?hl=en-gb)
- [TikTok, video play measures](https://ads.tiktok.com/resources/help/article/video-play) and [split test variables](https://ads.tiktok.com/resources/help/article/split-testing-variables?lang=en)
- [FTC, advertising questions for small business](https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business)
- [Gray Spark, sound for a chocolate campaign](https://gray-spark.com/2023/10/21/case-study-britannia/)
- [Null, 3D film for a juice carton](https://nullstation.co/journal/null-juice-3d-product-commercial-case-study/): eight versions of light and colour were compared before the final mood was chosen

---

## What viewers say, and what to change

Read this when choosing an idea, before posting, or when the user asks how to make AI product films more trusted.
Based on comments from Reddit, TikTok, Bluesky and Hacker News, plus YouTube, X and Instagram comments quoted in articles.
Counts, sources and limits are in `research/viewer-comments/findings.md` in the repository.

**How far to trust it.** Comments show what bothers or delights people who write. They are not sales results. Strong AI ads have also scored
well in ad tests while comments were angry. Items marked *Proposal* are our ideas built on the comments. Nothing here was test-run in Google Flow by us.

### 1. The seven complaints, and the fix

| What people say | Why it hurts | What to do |
|---|---|---|
| "If it's so great, why use AI to advertise it?" | A fake-looking ad makes the product look fake | Show the real product doing its real job once, filmed or photographed |
| "Looks cheap" | Cheap ad is read as cheap product | Fewer shots, one set, correct small details, a real ending |
| "Random scenes", "cool shots with no story" | Nothing to follow or remember | One event with a cause and a result. Say it in five words before prompting |
| "They all look the same" | Default look: glossy, golden, floating | Choose one odd, specific thing: place, material, rule or joke that belongs to this brand |
| "It changed in every shot" | Inconsistency is the fastest giveaway | One reference sheet, compare frames to the photo, cut instead of turning |
| "That voice", "that AI music" | Voice and song are noticed at once | Real product sounds. No generated voice or song with words by default |
| "They forgot to say what it is" | Film is watched, brand is lost | Pack or name early, and again in the last frame |

### 2. The order-of-events check

Viewers catch wrong cause and effect more than soft focus. They pointed out coffee beans leaving a grinder and turning to powder in the air,
coffee pouring into a cup that already had latte art, a brush head turning by itself, a handle that jumped, hair that shone where nobody combed.

Before generating, write the real process as a line: *beans, grinder, grounds, press, pour, crema*. Then check the draft:
- [ ] Every change has something on screen that causes it
- [ ] Nothing appears finished before the step that makes it
- [ ] Parts turn, click and open the way the real product does
- [ ] Liquid level, bite marks, crumbs and wet areas agree from shot to shot
- [ ] Broken glass, crumbs, foam and food look like that material, not like plastic
- [ ] Screens, timers, units and numbers are true, or removed

### 3. Too perfect is now a warning sign

People doubt real films that look too clean, and some brands now publish how the film was made. For everyday goods, leave in:
- one natural irregularity: a crooked crumb, a drip, a crease in the cloth, uneven froth
- light that belongs to a real place, with a normal exposure
- one shot that lasts long enough to inspect, 3 s or more, with no cut

Luxury and openly imaginary worlds can stay perfect. Never add a flaw to the product or label itself.

### 4. Use AI for the world, real pictures for the proof

This was the most repeated practical advice from shop owners and makers.

| Use Flow for | Use a real photo or phone clip for |
|---|---|
| Mood, seasons, places, impossible scale | Label, ingredients, small text |
| Hook and transitions | How it works, fits, cleans, lasts |
| Trying ten ideas cheaply | The product page and menu |
| Background behind a cut-out of the real pack | Results on skin, hair, stains, food size |

**Hybrid film** (*Proposal*): 2 s AI hook, 4 s real close-up of the product working, 3 s AI world, real pack still for the hold. Match white balance, light direction and grain in the editor.

### 5. Answer the question under the video

On 13,726 TikTok product videos, buyers' written questions fell mostly into these groups (keyword counts, approximate):

| Question | Comments | Put the answer |
|---|---|---|
| Where can I get it, link | 8,289 | Last line of caption, pinned comment |
| How much | 6,175 | Caption or end card, added in the editor |
| Which one, what is it called | 2,234 | Pack hold, caption |
| Does it work on or with this | 1,638 | A second film showing that exact case |
| What size, will it fit | 1,431 | Next to a familiar object or in a hand |
| How long does it last | 843 | Real test only |
| Can you show it doing this | 617 | The next film |
| How do I clean it | 342 | One real clip |

Buyer questions often come weeks later, so pin the answer and check old posts. The best next film is the most asked question.

### 6. What people praise and ask for

- The whole process, start to finish, without cuts
- The hard case: bulky, wet, dark, old, thick. After the wash, fully dry, next day
- The close result: the cut edge, the inside, the sole, the seam
- The ending they were promised: the finished dish, the happy customer
- Honest humour and openly absurd ideas. A daft idea played straight was forgiven for being AI
- Visible craft: drawings, hands, models, how it was made
- Many ways to use or style the same item
- Films that do not feel like ads

### 7. Where AI needs the most care

- **Handmade, ethical, natural or heritage brands:** AI looks like a contradiction. Lead with real hands and real makers. Use AI only for openly drawn or imagined parts.
- **Remade nostalgia and family emotion:** the largest backlash. Prefer a new small idea to a remake of a loved film.
- **Words like real, honest, authentic, handmade** over AI pictures: do not use them.
- **AI people as customers, or invented reviews:** never.
- **Copying a famous show, film or character:** one start-up's AI spoof brought far more sign-ups, then a rights holder had it removed from YouTube. Take the format, such as a mock office comedy, and invent everything else.
- **Food:** make the picture match the portion that is sold. Avoid extra-sharp texture and plastic shine.
- **Labels:** say it is AI where the platform or law asks. One study found that telling people reduced clicks by 31.5%, but hiding it breaks rules and trust. Put the label in the app's own setting or a small line, not as the headline. Never remove or crop Google's mark.

### 8. Better ways to work in Google Flow

Tips from tutorials, maker discussions and Google's own pages. *Reported* means someone else tested or claimed it.

**Before generating**
1. **Script, shot list, stills, then video.** Makers who shared a full method nearly all worked in this order.
2. **Make a product board you have checked:** front, side, back, label macro. Leave out any side you have no photo of. Compare each draft with it.
3. **Start from a finished still** with the product already placed in the scene. Loose ingredients let the pack drift more.
4. **Add a sharp label close-up as its own ingredient** and write: "The product is one rigid object. Its label reads exactly '[NAME]'. Hands, cloth and hair never touch the label." *Reported* in one motion-transfer test: about 34% less bottle movement and 22% less label movement. Text like "50ML" still blurred.
5. **Set shape, length, model and number of outputs in the settings, not in words.** Set outputs to one. Check model and credits again before each run, because they can change.
6. **Ask the Flow agent to plan first:** "Do not generate any media yet. List the shots." Keep confirm-before-generating on.

**Prompting**
7. Say what each picture controls: "Picture 1: product only. Picture 2: light and place only."
8. Add two plain lines at the end: `Continuity: [what stays the same]` and `Do not invent: [logos, words, parts, people]`.
9. One camera move per shot, with a start and an end position. Name the angle, or Omni may choose its own.
10. If timed shots come out muddled, run the same prompt once with the times removed and "then" between events. Guides disagree on which works better, so keep the winner for that product.
11. If lens terms do nothing, describe the scene and action in plain words instead.
12. Describe what you want to see before listing what you do not want.

**Saving credits**
13. **Draft at 360p, upscale the winner.** Our test 5 was usable at 360p even without the upscale. Google lists upscaling clips of 10 s or less to 720p or 1080p as free on paid plans. A 10 s clip is then 10 credits, not 30. Judge the label after upscaling: soft letters in the draft may stay wrong, so remake at 720p if they do.
14. **Test the hardest shot first.** If the pour, hand or turn fails, change the idea before paying for the easy shots.
15. **Plan three to five tries for each usable shot**, as makers report. Budget the last shot first, because quality often fell when credits ran out.
16. Edits cost the same per second as new clips. Change one thing and list what stays. After two misses, stop editing: make a new still and run it again.
17. Do inserts, removals and camera edits before extending a clip.

**Joining**
18. Plan all clips before making the first. Repeat the exact set, light and white-balance words. End each clip on a calm pose.
19. If one clip must continue another, save a sharp paused frame and use that. Do not use the blurred last frame. New clips from the original still remain the safer method.
20. Keep clips under about 5 s where the pack moves. Cut on action. Name files 01-hook, 02-detail before joining, and match colour in the editor.
21. **Real pack over AI scene:** make a 5 s scene with a locked camera and one background movement, then lay a cut-out of the real pack over it with a soft shadow where it touches. It works while the pack stays still.
22. If one model keeps failing a shot, try that shot in the other one. Veo 3.1 Lite takes a first and last frame, which suits a controlled change.

23. **A new angle in the same world:** ask for the same scene from another angle, save a sharp frame, and use it as the start of the next shot. Only for sides of the product you have a photo of.
24. **Moving parts to lay over a film:** make a first and a last still on one flat, bright colour, animate between them, then remove the colour in the editor. *Reported* by a maker using Flow with Veo.
25. Do not count on Extend for a longer story. A Flow user found the joined parts did not hold together.

**Checking**
26. Save 5 to 8 frames and compare each with the product photo: label, cap, count of parts, colour, numbers. Then watch once on a phone.

### 9. The comment test, before posting

Read the film as a stranger would, and write the worst five comments. Fix or answer each.

- [ ] Would someone ask "is this real?" If yes, where is the real proof?
- [ ] Could the logo be swapped for another brand with nothing lost? If yes, the idea is too general
- [ ] Can a stranger say what it is and what it does after one viewing?
- [ ] Can anyone name a step that is physically wrong?
- [ ] Is the delivered product the same as the one shown?
- [ ] Are price, place, size and use answered nearby?
- [ ] With sound on, is there a voice or song that sounds generated?
- [ ] Is there one second worth telling a friend about?

### 10. Strategies from the comments (229 to 240)

*Proposals built on what people asked for.* `1` means one clip, `+` means several. Numbers 208 to 228 are reserved for a separate set of ideas.

229. **One take proof** `+` Real phone clip, no cuts, the product does its whole job, framed by an AI opening and pack hold. *Tools, cleaning, kitchen.* S: only the real sound of the job.
230. **You asked** `+` A viewer's question as text added in the editor, then the answer shown in one real shot. *Anything with repeat questions.* S: one tap, then the product.
231. **Worst case first** `+` Start with the hardest use: thickest cloth, burnt pan, darkest room. Use real footage for the result. *Appliances, tools, bags.* S: strain, release, quiet.
232. **The day after** `+` Same frame twice: new, then after washing, drying or a week. Both must be real. *Clothes, shoes, bedding.* S: water, then still air.
233. **Real macro, impossible world** `+` A real close-up of the product, cut on the same shape to a huge AI landscape made of its material. *Chocolate, cream, coffee, fabric.* S: one close sound grows into wide air.
234. **Openly impossible** `1` A world nobody could mistake for real, with exact product and ordinary light: a lighthouse whose lamp is the jar. *Honey, lamps, perfume.* S: real sea, one low horn.
235. **Honest crumb** `1` A perfect set, then one small natural mess happens and stays. *Bakery, snacks, sauces.* S: crumb landing, soft room.
236. **Order of making** `+` Real steps in the true order, each caused by the one before, no person needed. *Coffee, tea, chocolate, soap.* S: one sound for each step, none repeated.
237. **Everyday ruler** `1` The product stands beside a coin, key, cup or book, camera level, then a slow push-in. *Small goods, bags, jars.* S: soft set-down.
238. **Season swap, pack stays** `+` Locked frame and a real pack cut-out; only the background changes from rain to sun to lights. *Drinks, skincare, gifts.* S: weather changes, one steady note.
239. **Straight-faced nonsense** `+` One absurd product fact shown as a serious old commercial, one joke, then the pack. *Snacks, pet goods, household.* S: old jingle without words, abrupt stop.
240. **How it was made** `+` The finished shot, then the pencil sketch, stills and product photo behind it, then the finished shot again. *Handmade, design, launches.* S: pencil, paper, one clean note.

#### Ready example: strategy 236, coffee, 10 s, 9:16

```
10-second product film, 9:16, 5 shots with clean cuts.
@Coffee is the exact pack: same shape, colours and label in every shot, label facing camera and sharp. Use @Coffee only as reference; never show the reference photo itself.
Look: worn oak counter, plain cream wall, soft morning window light from the left, slightly uneven and natural. Palette: oak, cream, dark brown. Everyday kitchen, not a studio.
[0-1.5s] Macro: whole roasted beans drop into an open steel grinder and rattle to a stop. Locked camera.
[1.5-3.5s] Close: dry brown grounds, already ground, fall from the grinder outlet into a steel cup and form a small uneven heap. A few grains land on the oak and stay there. Locked camera.
[3.5-5.5s] Close side view: hot water pours onto the grounds in a glass dripper, the grounds swell and a few bubbles rise. Slow push-in.
[5.5-7.5s] Low angle: clear dark coffee drips into a plain empty white cup, the level rising slowly. Locked camera.
[7.5-10s] @Coffee stands upright beside the filled cup, label to camera, thin steam behind the pack, the same few grains on the oak. Almost still to the last frame.
Sound effects: beans rattling at 0s, soft fall of grounds at 1.5s, water at 3.5s, slow drips at 5.5s, quiet kitchen at 7.5s. No music.
Continuity: same counter, wall, light and pack in every shot.
Do not invent: no extra words, logos, machines or people. Beans never turn to powder in the air. No latte art. Nothing touches the label.
```

---

## Social versions: TikTok, Instagram, Shorts and creator-style ads

Read this when the film will be posted, when the user wants captions, covers, carousels or a test plan,
or when a person should appear in the ad.

**Evidence.** Platform rules and numbers come from published guidance and reports (sources at the end). No TikTok or
Instagram post was watched for this guide. Items marked *Proposal* are reasoned suggestions, not proven results.

### 1. From the master film to the versions

Make one clean master with no text. Cut the versions from it.

| | TikTok | Instagram Reel | YouTube Short |
|---|---|---|---|
| Shape | 9:16, 720p or higher | 9:16, cover safe when cropped to the profile grid | 9:16 |
| Opening | Product or promise within 3 s | A question or a picture that raises one | The strongest picture first |
| Feel | Less polished is accepted, sound matters | Polished is fine, first frame matters | Works with product-only films |
| Text | Added in the editor, inside the safe area, off the pack | Same, short | Same |
| Close | One clear action | A question that is easy to answer | Pack hold, then loop |

*Proposal:* generate vertical films as vertical. Do not crop a wide one: the pack becomes small or loses its edges.

**The first three seconds.** The calm 10 s film order (mood, detail, pack) is wrong for a feed. Move one frame with the pack
or its clearest part to the front, then go back to the build. Three openings that need no person:
1. The peak of the action: the snap, the pour, the tab.
2. The product in the wrong place or wrong container.
3. Extreme macro with the name arriving by second 3.

**Safe area** (*Proposal*, check in the app): keep the label and any words inside the middle of the frame. Leave the top eighth, the bottom quarter
and the right edge free of anything that must be read, because buttons and captions sit there.

**Loop:** end on a frame that could be the frame before the first one. A finished pour back to an empty glass makes a natural loop.

### 2. The posting pack

Hand these over with every social film:

1. **Cover:** a still, not a random frame. Pack or peak moment, 3 to 5 words added in the editor, readable at thumb size.
2. **Caption:** first line says the benefit or asks the question. Write words people search for. One or two hashtags.
3. **One action:** shop, save, comment or follow. Only one.
4. **AI label:** see section 4.
5. **Alt text:** one plain sentence.

Caption shape:
```
[Question or benefit in under 10 words]
[One true detail: ingredient, size, how to use]
[One action]
#[category] #[brand]
```

**Carousel** (*Proposal*), when details matter more than mood: 1 hero with a question, 2 close texture, 3 inside or ingredients, 4 how to use, 5 size in a hand,
6 pack and action. Same light and background on all slides. The film earns attention and the carousel answers the questions.

**Pinned comment:** answer where to buy, price, size and what it works with. These are the questions buyers write most. Details in `audience-feedback.md`, section 5.

### 3. Test plan

Test different **ideas**, not small edits. TikTok suggests 3 to 5 clearly different creatives in one ad group.

| Version | Changes | Keep the same |
|---|---|---|
| A | Texture or sound opening | Offer, length, caption |
| B | Wrong place or trick opening | Offer, length, caption |
| C | Hand or creator opening | Offer, length, caption |

Read in this order: did they stop (3-second hold), did they stay (average watch time), did they care (saves, shares), did they act (clicks).
Change one part at a time after that. Do not judge on a few hundred views.

**Series** beat single posts for a small brand (*Proposal*): one set, one camera position, one rule, a new flavour or moment each time.
Film one set and make many: the same shot list with a new word, colour or ingredient.

### 4. AI labels and honesty

- **Instagram:** realistic AI content that could pass as real needs a disclosure, under a rule reported on 2 December 2026. Unlabelled posts can lose reach. Clearly stylised work is exempt. The report does not name product films, so labelling realistic ones is the careful reading.
- **TikTok:** label realistic AI scenes. Ads have an "AI-generated content" switch, and unlabelled AI ads can be refused or limited.
- Check the current rule in the app before posting. Rules also differ by country.
- The product must look and work as it really does. A brand pulled an AI-changed bike ad because parts were wrong or missing.
- Never show a result (skin, health, cleaning, food size) that the real product does not give. Film the real thing for proof shots.
- A label does not save a cheap-looking film. The idea and the pack accuracy do.

### 5. With a creator: the second type of ad

Use a person when trust, fit, taste or skill is the message. The product-only film stays the default.

| Beat | Seconds | What is on screen |
|---|---|---|
| Stop | 0 to 2 | Product near the lens or the problem in one look |
| Show | 2 to 5 | Pack held still, label to camera, at chest height |
| Prove | 5 to 10 | Macro of use: drop on skin, sole bending, bite, swatch |
| React | 10 to 12 | One small honest change of face |
| Point | 12 to 15 | One action, then the pack alone |

**What worked in the study**
- A clean product-only frame in the middle of a creator clip resets attention.
- Clothes chosen from the pack colour, on a plain background.
- Food kept large in the lower half of the frame while the person talks.
- Reviews that show bend, fit, walk and texture, not only opinions.
- Reaching to a shelf and bringing the product to the lens: a natural reason for the close-up.
- A complete short ad in four beats: bottle, drop on hand, spread, point.

**What failed**
- The person talks all the time and the product is never used.
- The pack arrives after half the film. Show it by second 3.
- Mirrored labels in selfie view. Ask for "label reads correctly, not mirrored".
- Garbled captions made by the model over hands and pack.
- A start image in a different shape from the film, which leaves bars at the sides.

**Prompt lines for a believable person:** one person, one place, one gesture per shot, window light, phone at arm's length, small natural movement, real skin,
plain clothes in [pack colour family], hands holding the pack from the sides and never over the label.

**Honesty:** an AI person must not claim to have used the product or give a personal result. Use the person to demonstrate, and keep reviews for real customers.

#### Ready example: spa bottle, creator version, 10 s, 9:16

```
10-second natural phone-style beauty video, 9:16, 4 shots with clean cuts.
@Bottle is the exact product: same glass, cap, colour and label in every shot, label reads correctly and is never mirrored. Use @Bottle only as reference; never show the reference photo.
One adult woman in a plain cream linen shirt, same face, hair and clothes in every shot. Quiet stone bathroom, soft window light from the left, fixed white balance 5000K. Real skin with pores.
[0-2.5s] Close: she lifts the blue bottle towards the lens until the label fills half the frame. Slight natural hand movement.
[2.5-5.5s] Macro: one clear drop falls on the back of her hand and she spreads it with one finger, leaving a soft shine. Locked camera.
[5.5-7.5s] Medium: she presses both palms gently to her cheeks, eyes closed, one slow breath.
[7.5-10s] The bottle stands alone on the stone shelf, label to camera, window light moving slightly, still to the last frame.
Sound effects: glass touching stone at 7.5s, one soft drop at 3s, quiet room tone. No music.
No dialogue, no on-screen text, no extra people, no extra fingers, no other products, no label changes.
```

### Sources

- TikTok creative advice: https://ads.tiktok.com/help/article/creative-best-practices
- Instagram benchmarks and captions: https://www.socialinsider.io/instagram-benchmarks and https://www.emarketer.com/content/carousels-questions-drive-instagram-engagement
- Instagram AI rule: https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/
- TikTok AI rule: https://blog.hootsuite.com/ai-disclosure-policy-for-tiktok/
- Pulled AI ad: https://novoads.ai/en/blog/bad-ai-ads
- Creator lessons: the project's own graded notes in `research/ad-videos/` in the repository

---

## Strategy library (14 to 136)

Modes 1 to 13 are in `modes.md`. Strategies 137 to 228 are in `strategies-137-to-228.md`.

Drawn from what worked on screen in the study of 282 AI ads; the sound lines are directions based on sound-design research. Format: what happens and how it is shot. *Best for.* S: sound. `1` = works as one shot, `+` = needs cuts. Combine at most one opening, one middle idea and one ending.

#### Openings: win the first second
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

#### Studio hero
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

#### Food and drink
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

#### Beauty, spa and fragrance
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

#### Technology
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

#### Fashion, shoes, jewellery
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

#### Story and concept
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

#### Words, logo and endings
128. **Word per beat** `+` One short word with one product pose, then the full line. *Watches, sport.* S: dry beat, stop on the last word.
129. **Copy beside the product** `1` Product on one third, two short lines fade in on the empty side. *Every clean ending.* S: held note, no extra effect on the text.
130. **Letters you can touch** `1` Giant 3D letters or the brand spelled in the product itself. 1 to 5 letters. *Snacks, launches.* S: pieces landing in tempo.
131. **Particles to logo** `1` Dust, sparks or liquid gather into metal. Best from a logo image as last frame. *Stings.* S: gathering air, one lock tone.
132. **Paper tear to line** `1` Bright scene tears away to a quiet cream card. *Sport, lifestyle.* S: real paper rip, then nothing.
133. **Shape to logo** `+` Moon, wheel or cup matches the round mark. *Round logos.* S: one note held across the cut.
134. **Pure texture** `+` No music. Close hands, wrap, pour, snap. *Chocolate, soap, stationery.* S: everything close, dry and unhurried.
135. **Doodled sounds** `+` White hand-drawn words such as "pop" over real unboxing. *Playful snacks.* S: real sound exactly with each word.
136. **Cut to a new material** `1` A blade passes and the same shape is now glass, wood or cake. *Teasers, loops.* S: each cut sounds like its material.

---

## Strategies 137 to 228

More ideas, continuing `strategies-14-to-136.md` (14 to 136). They come from the best graded videos of the later study.
Same format: what happens and how it is shot. *Best for.* S: sound. `1` = works as one shot, `+` = needs cuts.
Most need no person. Combine at most one opening, one middle and one ending. None has been test-run in Google Flow yet.

#### Openings and reveals

137. **From behind something near** `1` Camera slides out from behind a curtain, chair or leaf and finds the product. *Furniture, spa, perfume.* S: room tone opens up as the view clears.
138. **The door is the curtain** `+` Fridge, lift, cupboard or gift box opens and its own light shows the product. *Drinks, food, fashion.* S: real latch, seal or slide, then quiet.
139. **Through the gap** `+` Product seen only through a narrow opening that is closing or opening. *Cars, watches, launches.* S: thin muffled sound that widens.
140. **Line of light, then full light** `1` A thin seam of light draws a box or doorway, walls part, product stands lit. *Cars, devices, shoes.* S: one rising tone, soft low note at full light.
141. **Long calm, short burst** `1` Nothing moves for half the clip, then the cap pops or fruit bursts, then calm. *Drinks, snacks.* S: near silence, one pop, fizz tail.
142. **Dark, light, closer** `1` Black frame, one light wakes on the product, slow push to the end. *Shoes, tech, bottles.* S: soft swell, no hit.
143. **Angle hides, angle reveals** `+` Shoot the product from an angle where it cannot be recognised, then stand it upright or turn to front. *Shoes, tools, packs.* S: small mystery note, solid placement sound.
144. **It stands itself up** `1` Product lies flat, rises, opens or extends by itself, then holds. *Luggage, folding goods, laptops, lamps.* S: real hinge, click, stop.

#### Studio hero

145. **Three truths** `+` Three locked shots: whole shape, thin profile, material macro. *Almost anything.* S: one tone per truth, forming a chord.
146. **The pack is a window** `+` The outline of the bottle or box becomes a frame and each scene plays inside it. *Drinks, food, travel.* S: one bed, each world adds one sound.
147. **Fill the space** `1` Start with a clearly empty place in a set, then the product slides into it. *Bowls, packs, cosmetics.* S: slide and stop.
148. **Only the light acts** `1` Product and camera locked while the light moves through a day or changes colour once. *Glass, home, watches.* S: slow air change, one note per state.
149. **Edge to full** `+` Black with one edge light, second edge, then full front light on the pack. *Dark bottles, tech, cologne.* S: low pulse, resolve on the label.
150. **Edge, shape, name, detail** `+` Rim-lit contour, half shape, huge crop of the name, cap or stitch, then whole. *Beer, spirits, tools.* S: dry close touches, sparse bass.
151. **Pictures thrown on it** `1` A place or pattern is projected onto the product in a dark studio, then goes off. *Cars, white packs, sneakers.* S: projector hum, sudden quiet.
152. **World from its own shape** `+` The cap, handle or logo shape becomes the sea, hills or building around it. *Fragrance, design objects.* S: place sound that shrinks to the glass.
153. **Pattern, one change** `1` A tidy repeated pattern from above, then one piece moves, opens or changes colour. *Sweets, eggs, cosmetics, tablets.* S: steady ticks, one different.
154. **Grid, turn, ring** `1` The whole range in a grid, all turn together, then form a circle around the hero. *Flavours, shades.* S: soft unison clicks.
155. **Swap in place** `+` Same frame, light and size; only the flavour, colour or dial changes on each cut. *Ranges, watches, phone cases.* S: same sound at a new pitch each time.
156. **One finished, one being made** `1` A finished drink or dish stands beside the one being built, so the goal is always visible. *Recipes, drinks.* S: kitchen sounds only.
157. **Over the top into colour** `1` Camera climbs over the can or lid until its colour fills the frame, which becomes the end card. *Cans, tins, boxes.* S: air pass, one clean note.
158. **It rests on its own sole** `1` One part of the product supports the other and shows two sides at once: shoe on its upturned sole, lid against jar. *Shoes, jars.* S: one contact sound.

#### Food and drink

159. **One bowl, new act** `+` Same vessel and nearly the same angle, one new ingredient or action per shot. Best base for 25 to 60 s. *Salads, desserts, noodles, drinks.* S: each act has its own sound.
160. **Empty to feast** `1` Bare table from above, items slide in one by one until it is full. *Restaurants, ranges, festivals.* S: plates landing in tempo.
161. **Falling thread** `1` Tall frame, two thirds empty, a thin line of honey, caramel or oil falls to the food at the bottom. *Honey, syrup, sauces, 9:16.* S: near silence, soft landing.
162. **Ride the liquid** `1` Camera follows the oil down: spoon, thread, jar. *Oils, syrup, serum.* S: one falling tone.
163. **Hold it to the light** `+` A thin slice of fruit, fish or meat lifted in front of a light so it glows. *Fresh food, jams, soap.* S: thin wet knife, quiet.
164. **Not what it seems** `1` A knife cuts an ordinary object and the inside is the product. One surprise, plain set. *Cakes, sweets, novelty.* S: exact cut, small pause.
165. **Tilted jar** `1` Jar lies at an angle so the lens sees in while the contents fall or fill. *Cereal, spice, nuts, tea.* S: dry pouring from close.
166. **Hands leave** `1` A hand places the last leaf, crumb or spoon and goes out of frame. Stillness is the ending. *Fine food, bakery.* S: one tiny touch, room tone.
167. **Milk clouds** `1` Milk or cream falls into a dark clear drink, slow clouds, light from behind, no camera move. *Coffee, tea.* S: soft pour, hush.
168. **Tiny event** `1` A stack or bottle in stillness and one small act: candle lit, sugar falls, ribbon pulled. *Gifts, cakes, festivals.* S: that one act.
169. **Take one away** `1` A full tray or grid, a hand takes a piece, the gap stays. *Snacks, bath, packs of many.* S: paper or glass lift.
170. **Heat, cut, toss, glaze, plate, bite** `+` The full appetite chain in close shots of about half a second, same warm light in all. *Hot food.* S: each action on the beat.
171. **Wipe to ready** `1` Water is poured, a card or cloth in the brand colour crosses the frame, the food is done. *Instant food, cleaning.* S: swish, steam.

#### Beauty, home and proof

172. **Soaks in** `1` One drop lands on towel, skin or wood and disappears. The benefit in one shot. *Towels, oils, balm.* S: soft drop, nothing after.
173. **Filled in one take** `1` Empty jar turns, cream fills it in one swirl, lid settles. *Cream, balm, food tubs.* S: thick low swirl, gentle lid.
174. **Sun through the bottle** `1` Clear oil or perfume in hard sun, its coloured shadow moves slowly on the wall. *Oil, perfume, juice.* S: warm air, one insect or leaf sound.
175. **Same liquid, same curve** `+` Oil thread cuts to hair, silk or metal with the same colour and curve in the same place. *Hair, fabric, chocolate.* S: one sound continues over the cut.
176. **Hand swap** `1` An orange, flower or leaf in a hand becomes the bottle in the same hand, at the closest point. *Juice, soap, scent.* S: small rub, soft tone.
177. **Flower on water** `1` A flower lands in a bowl of still water, rings settle, product beside it. *Gentle skincare, tea.* S: tiny touch, long tail.
178. **Same tripod, later** `+` Before and after from exactly the same place, light and size. *Cleaning, repair, plants, storage.* S: dull room, then open air. Real results only.
179. **Still point of the change** `1` The box stays in the same place while the room or shop builds around it. The coloured item lands last. *Furniture, gifts, shops.* S: landings in order, last one softest.
180. **Down where it works** `1` Camera at floor, sink or shelf level, at the height of the product's job. *Vacuums, rugs, tyres, cleaners.* S: the real motor or wheel, close.

#### Fashion, story and long films

181. **One step, many places** `+` The same footstep or skirt turn continues while the place changes on each cut. *Shoes, dresses, bags.* S: steps never miss the beat.
182. **People and product share one material** `+` Gold dust, ink or clay forms the person, then the product, then both. *Jewellery, watches, fragrance.* S: fine grain sound, one low chord.
183. **One thing planted everywhere** `+` One colour, number or small shape hides in every scene and is explained by the pack at the end. *Delivery, offers, long films.* S: two notes each time it appears.
184. **Serious tension, small answer** `+` Filmed like a thriller, the reveal at about 70% is a simple useful product. *Kitchen goods, home, snacks.* S: ticking, stop, one ordinary sound.

#### Still product, clever world

185. **Still product, moving world** `1` The product is locked in place while snow, water, cloth or shadows move past it. Safest lively shot. *Cars, jewellery, bottles, shoes.* S: the weather or water, close and soft.
186. **Miniature crew** `1` Tiny workers polish, climb or build around the full-size product, which never moves. *Watches, cakes, shoes, tools.* S: tiny tools, one large soft thud.
187. **Wrong place** `+` The product does its ordinary job somewhere it should not be: space, a museum, the sea bed. Hand only. *Tools, snacks, phones.* S: the place first, then the ordinary click.
188. **Wrong container** `1` A familiar box, shell, egg or ring case opens and the product is inside. *Earbuds, sweets, perfume.* S: the container's real sound, short pause.
189. **Written in its own material** `1` One shape or word of one to four letters forms in cocoa, crumbs, foam or thread. Add exact prices in the edit. *Food, beauty, craft.* S: grains landing, one brush.
190. **The claim is an obstacle** `+` The problem stands in the way as a real thing, and the benefit removes it. Only claims that are true. *Storage, cleaning, delivery.* S: pressure, release, open air.
191. **Material becomes product** `1` Same frame: sand, metal, leather or fruit first, the finished product last, in the same place and size. *Watches, shoes, juice.* S: raw texture, one clean set-down.
192. **Follow the cause** `1` Camera travels with smoke, steam or air until it reaches the product that acts on it. *Hoods, fans, purifiers, ovens.* S: air pulled in, then quiet.
193. **Hidden shape, whole last** `+` Macros of texture, pour and bite; the full shape is shown only in the final top view. *Cakes, pancakes, shoes, bags.* S: wet close sounds, one low note on the whole.
194. **Signature ending** `+` Every film in a series closes on the same angle, light and sound, whatever came before. *Any brand making several films.* S: the same two notes every time.

**One set, many films.** Light one set, keep the camera locked, then change only the flavour, colour or benefit. Combine 155 with 194 and one approved still gives a month of posts.

#### One event, one payoff

From a written study of 37 Instagram reels, supplied by the user. Learn the structure, never copy the film.

195. **Drawn outline fills** `1` A pencil or sand outline of the bottle fills with its own liquid and turns into real glass. The shape is known early, so the late reveal works. *Juice, perfume, serum.* S: pencil scratch, thick pour, one glass note.
196. **Nature hides the change** `1` A wave, cloth, fog or falling petals cross the frame; the real product is there when they leave. *Sun care, spa, fragrance.* S: one long wash, then calm.
197. **Matching case, one opening** `1` A shell, fruit or flower that shares the pack's colour opens once and frames the product. Gloved hands or none. *Beauty, jewellery, cream.* S: small seam crack, quiet hinge, soft tone.
198. **The machine makes it** `+` Fruit or a chosen flavour goes in, one button, lever or light ring works, the product comes out. The brand sits on the machine from the start. *Ranges, lip colour, snacks.* S: button, hum, drawer, small landing.
199. **Torn strip range** `+` Pack stays centred, a torn paper band across the scene shows its flavour texture. Only the band and the shade change. Keep the band off the label. *Lip tint, tea, sweets.* S: one paper rip per shade.
200. **Four textures behind** `+` One still bottle in front, four quiet moving textures behind, then all clear to one hero. Lay the panels in an editor. *Subtle scent, linen, skincare.* S: cloth, water, spray, one soft note.
201. **Dessert pedestal** `1` Pancakes or cream stack up, the product lands on top, one thick pour runs beside it. *Sweet scents, gloss, syrup.* S: soft landings, low pour, stop.
202. **Tailor's order** `+` Whole garment on an invisible form, logo stitch, button, seam, collar, cuff, back, whole again. Needs a back photo. *Shirts, jackets, bags.* S: cloth brush, dry tick on each cut.
203. **Flavour chapters** `+` Bare product, topping, bite, pack. Repeat shorter for each flavour, then all packs together on the same brand colour. *Ice cream, bars, drinks.* S: same rhythm, new texture each time.
204. **Melt and take** `1` Product stands inside clear ice, water runs down, the ice thins, a hand lifts it out to the lens. *Lip care, drinks, summer launches.* S: small ice cracks, water, wet lift.
205. **Same drop, new skin** `+` A drop runs down a fruit or leaf; on the cut the same drop runs down the bottle. Match place, size and light. *Fragrance, juice, serum.* S: one drop sound carried over the cut.
206. **Dispense, texture, use, pack** `+` A bead at the nozzle, a spatula swipe, one touch on skin, then the pack in the same colour world. *Cream, balm, gloss.* S: tiny press, thick glide, soft set-down.
207. **Planted, grown, opened** `+` Seed, water, stem, bud, bloom, and the product inside. Plant pot already in the pack colour. *Botanical scent, tea, skincare.* S: soil, water, slow swell, one clear note.

**Make the change with two stills.** For 195, 196, 197, 204 and 207, make the start and end pictures first with the same camera, set and light.
Use them as first and last frame, one change per clip, and keep 2 s of the end picture still. Google announced start and end frames for Omni in
August 2026, but its feature table names them only for Veo 3.1 Lite, so check the prompt box. If your model has no end frame, cut to the
finished still while the wave, pour or petals cover the frame. Leave the label out of the change and show it only on the real product picture.

#### Real world, ritual and hidden parts

From a second written study of 167 portfolio films, supplied by the user. We read it; we did not watch the films. The mark says what its author saw:
`m` a few moving moments, `s` one still picture, `i` a title or description only. Sound lines are directions; the author watched muted. Learn the idea, never copy the film.

208. **Prize machine** `+` Pack sits behind glass as the prize: coin drops, claw or coil moves, pack lands in the tray, label up. *Gift boxes, sweets, launches.* `m` S: coin, small motor, one soft drop.
209. **Museum piece** `1` An everyday pack in a glass case, quiet stone hall, daylight from above, slow push. *Everyday products that want respect.* `s` S: large quiet room, one far footstep, low note.
210. **Laser vault** `1` Pack under a glass dome in a dark room, thin red lines cross it and switch off one by one. *Limited editions, jewellery.* `s` S: low hum, a click for each line, air as the dome lifts.
211. **Impossible size, ordinary camera** `1` Giant pack in a real street or on a truck, filmed like a phone clip: level horizon, true shadow, something passing in front. *Launches, city shops.* `s` S: plain street sound only, no music until the end.
212. **It pours out** `1` Lift, bus doors or a car boot opens and packs slide out by weight, then one stops upright facing the lens. *Offers, gift season.* `s` S: door, cardboard tumbling, one last tap.
213. **Colour takes the street** `+` Grey street; bench, awning, flowers and door turn to the pack colour one at a time, pack last. *Strong brand colour.* `m` S: one soft note per object, chord on the pack.
214. **Treated like a champion** `+` A quick expert crew serves the product as if it were a racing car or a star: gloved hands, tools, done. *Skincare kits, shoes, tools.* `m` S: exact clicks in tempo, sudden quiet.
215. **No gravity** `1` The product and its small parts hang still in a pale cabin, turning a few degrees, one light. *Light, soft or airy products.* `m` S: hollow quiet, slow breath of air, tiny touches.
216. **Benefit you can break** `+` The feeling becomes an object: a cooling pillow set in clear ice, one tap, it cracks, the pillow is out and dry. *Cooling, protection, freshness.* `s` S: ice tap, clean crack, soft fabric. The benefit must be true.
217. **Inside is a landscape** `+` Camera runs low over coils, fibres or foam as if they were hills, then rises to the finished surface. *Mattresses, filters, fabric.* `m` S: elastic low tones, then soft cloth.
218. **Layers lift, layers land** `1` Product opens into clean floating layers in the right order, short pause, closes from bottom to top. *Mattresses, cables, soles, panels.* `s` S: one soft landing per layer. Draw only parts the maker confirms.
219. **Dull thing, sculpture first** `+` Tape, wire or hose fills the frame as a slow glossy spiral, then pull back to the normal roll. *Hardware, packaging, cables.* `s` S: stretch and slide, plain set-down.
220. **The room is the proof** `1` Lamp, blind or paint is judged by what it does: dark room, switch, light follows the wall line, product seen last. *Lights, switches, curtains, paint.* `s` S: switch click, room tone warms.
221. **One room, two jobs** `+` Same tripod: wall panel, then the table folds out, then dinner on it. *Folding and space-saving goods.* `s` S: hinge, latch, cup on wood.
222. **Known object beside it** `1` Put something everyone knows next to the new device, then let them work together. *New gadgets, small tools.* `s` S: the known object's sound, then the device's click.
223. **Path through the parts** `1` A ribbon or shelf line leads the eye past every attachment to the main tool. *Kits with accessories.* `s` S: one small snap per part.
224. **Print meets the real thing** `+` The rose on the shirt cuts to a real rose in the same place and size, then the whole garment. *Printed clothes, patterned packs, ceramics.* `s` S: cloth, stem, one plucked note.
225. **Nature as the stand** `1` Ring on a lily petal, bottle on a leaf, earrings on folded paper of one colour. One support, much empty space. *Jewellery, small luxury.* `m` S: near silence, one small bright touch.
226. **Old hands, new bottle** `+` Ritual first: clay jug, warm oil or flower water, brass bowl, petals. The modern bottle then stands in the same place and light. *Perfume, spa oil, tea, incense.* `s` S: clay on wood, slow pour, one bell, quiet. Show only the maker's real ingredients.
227. **Warm burst, cool pack** `+` Ingredient explodes in its own warm colour; the pack appears on the opposite cool colour, so it separates at once. *Cheese, spice, snacks, powder.* `m` S: dry puff and grains, silence, solid landing.
228. **Pixel to picture** `1` Start on a few glowing dots, pull back until they become the whole screen in a real place. *Displays, signs, LED shops.* `i` S: faint electric tick growing into the place.

**Try first with one front photo:** 209, 215, 225, 226. **Need real drawings or inside photos:** 217, 218. **Need two stills, same camera:** 213, 220, 221, 224.
**Easy to get wrong:** smiling cartoon packs. They read as a children's show and bend the label. Use them only for a playful brand.

##### One-go example for 226: spa or perfume bottle (Omni, 10 s, 9:16)

Not test-run yet.

```
10-second quiet luxury film, 9:16, 5 shots with clean cuts.
@Bottle is the exact product: same glass, cap, colour and label whenever it appears, label upright and sharp. Use @Bottle only as reference; never show the reference photo itself.
Look: one dark wood table, late window light from the left, near-black room behind. Palette: bronze, deep red, the bottle's own colour. Macro lens, shallow focus.
[0-1.5s] Macro: a clay jug tips and a thin golden stream of oil begins to fall. Locked camera.
[1.5-3.5s] The stream lands in a hammered brass bowl, slow rings spread, one dark red petal floats. Top view, locked.
[3.5-5.5s] Close side view: two hands set the jug down beside the bowl and leave the frame. A thread of steam rises.
[5.5-7.5s] Same table, same light: @Bottle stands where the jug stood, one narrow highlight travels up its glass edge. Very slow push-in.
[7.5-10s] Front view, @Bottle centred, bowl soft behind it, petals still, almost no movement to the last frame.
Music: 60 BPM, one bamboo flute phrase over a low warm pad, no drums, stops at 7 seconds.
Sound effects: clay touching wood, thick slow pour from 0.5s, one drop at 3s, one small brass bell at 7.5s with a long tail. Close and natural.
Ending: the bell fades into quiet room tone.
No dialogue, no on-screen text, no faces, no extra bottles, nothing crosses the label.
```

### Quick picks

| Need | Try |
|---|---|
| Safest with one front photo | 142, 147, 148, 149, 185 |
| 9:16 with room for words | 161, 166, 168 |
| A range of flavours or colours | 154, 155, 169, 199, 203 |
| One magical reveal | 188, 195, 196, 197, 204 |
| Glass, oil or perfume | 162, 167, 174, 195, 205 |
| Something funny without a person | 144, 164, 184, 186, 188 |
| Base for a 30 to 60 s film | 145, 159, 160, 183, 193, 198, 203 |
| A dull product | 144, 178, 180, 184, 209, 219 |
| Something hidden inside | 217, 218 |
| Lights, tools, mattresses, furniture | 216 to 223 |
| Sri Lankan or Ayurvedic ritual | 226 |
| Social surprise with no person | 208, 211, 212, 213 |

**Swaps and builds need stills first.** For 154, 155, 176, 178, 179 and 191, make both end pictures as stills in the same frame, then use them as first and last frame.
Do not ask for the change in words only.
