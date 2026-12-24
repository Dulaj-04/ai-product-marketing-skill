# Creative Modes for AI Product Commercials

Each mode below is a distinct creative/structural direction. Pick one (or combine two) based
on product category and goal — don't default to the same mode for every request. Modes
describe *look and structure*; pair them with a narrative arc from `spec-ad-workflow.md` when
building anything longer than ~10 seconds.

---

## 1. Studio Reveal + Macro + Context Shot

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

## 2. Liquid Formation / Signature Opener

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

## 3. Multi-Angle Product Sheet → Video Pipeline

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

## 4. Storyboard Compression (Panel Grid → Single Prompt)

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

## 5. Problem → Solution → Reveal (Functional Demo)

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

## 6. Overhead Flat-Lay Macro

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

## 7. Source-Material Transformation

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

## 8. Multi-Shot VFX Formula (Macro → Reveal → Impact → Orbit → Slow-Mo → Hero)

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

## 9. Model + Product Pairing (Editorial)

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

## 10. Gimmick / Franchise Device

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

## 11. Illustration / Style Transfer

**What it is:** Turning a real product photo into a stylized illustration treatment
(papercut, claymation, anime, watercolor, etc.) rather than photoreal cinematography.

**Best for:** Children's brands, storybook/craft aesthetics, seasonal or campaign-specific
stylization.

**Structure:** Usually a single still image, not a video. Describe the target medium's
physical characteristics precisely (paper layer depth and cut edges for papercut; brush
texture and pigment pooling for watercolor) rather than just naming the style.

---

## 12. UGC-Style Creator Video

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

## 13. Spec Ad (Full Campaign Concept)

**What it is:** A complete, portfolio-grade concept commercial (typically up to 30 seconds)
built from a proper creative brief, not just a prompt — used to pitch an idea or demonstrate
directorial judgment rather than to promote a specific real launch.

**When to use:** The user wants a full campaign piece, a portfolio/pitch piece, or explicitly
asks for something longer/more complete than a single reveal clip.

**See `spec-ad-workflow.md` for the full process** — brief template, reference planning,
30-second structures, and labeling/ethics requirements specific to spec work.
