# Restrictions, Known Failure Modes & QA

## Always include a restrictions block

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

## Known failure modes (observed in real generations — actively guard against these)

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

## Pre-publish QA checklist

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

## Common mistakes to avoid when writing the prompt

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

## Debugging an existing bad generation

When reviewing a generation that isn't working, isolate the failure to a specific cause
before rewriting:
- Product geometry/logo drifted → the **product reference image** needs to be cleaner/more
  explicit, not the whole prompt rewritten.
- Camera path felt wrong/weak → revise only the **camera phrasing** for that beat.
- A beat felt rushed or the ending felt unresolved → revise only the **timing/final beat**.

Change one variable at a time and re-test. This isolates the real fix instead of guessing at
a full rewrite.
