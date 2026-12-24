# Prompt Formulas & Structure

## Motion-first principle (read this first)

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

## Universal quick formula (text-to-video)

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

## Image-to-video formula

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

## Multi-shot / timed-beat formula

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

## Reference-role system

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

## The "final beat" rule

Every prompt — single-shot or multi-beat — needs an explicit final beat: what the very last
held frame looks like. Prompts that end on an implied or vague action tend to drift or lose
composure in the last moment. State it as its own line, e.g.:

*"Final beat: product centered in a clean hero frame, light sweep settles, backdrop holds
steady."*

---

## Parameter checklist (use to self-check completeness)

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

### Style presets (useful vocabulary for the "style" line)
Cinematic Realism · Documentary · Commercial · Social Media · Product Demo · Brand Story ·
Educational · Artistic · Music Video

### Production levels (useful for calibrating polish)
Amateur (natural imperfections) → Professional (polished) → Cinematic (high-end) →
Broadcast (broadcast-ready) → Master (flawless/award-level)

### Audio types (when the platform supports native audio)
- **Dialogue** — conversation, narration, spoken hooks
- **SFX** — product interaction sounds, foley, environmental effects
- **Ambient** — background atmosphere, room tone, music mood

Only include audio direction if the target platform/model supports audio generation —
otherwise mark the piece silent rather than describing sound that won't render.
