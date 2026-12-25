# Spec Ad / Full Campaign Workflow

Use this when the user wants a complete concept commercial (typically up to ~30 seconds)
rather than a single reveal clip — a portfolio piece, a campaign pitch, or anything with a
real narrative arc across multiple beats.

## Step 1: Creative brief (before writing any prompt)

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

## Step 2: Plan reference assets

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

## Step 3: Write the timed prompt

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

## Step 4: Generate, review, iterate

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

## 30-second ad structures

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

## Spec-ad ethics & labeling

Spec work (a self-initiated concept for a brand that hasn't commissioned it) is common in
portfolios but must not imply endorsement or official status:

- Label it clearly: "Unofficial spec concept" or "Concept — not an official ad."
- Never present it as commissioned or distribute it as if it were an official brand asset.
- Don't copy protected campaign copy or exact existing ad creative.
- Respect trademarks and the rights of any source assets used.
- When sharing/publishing, briefly explain the brief, the creator's role, and that AI
  supported production — this reads as demonstrating judgment, not just generation access.
