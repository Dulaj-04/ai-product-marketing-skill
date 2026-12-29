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

## Research the product (every product, before the prompt)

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

### Steps for ingredients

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
