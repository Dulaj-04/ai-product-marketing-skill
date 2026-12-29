# Test 2: men's face wash on dark stone

![The film, one picture every half second](images/film-every-half-second.jpg)

| | |
|---|---|
| **Made** | 29 December 2026, Google Flow |
| **Film** | 10 s, 9:16, 720 by 1280, 24 frames a second. [Small copy](film-small-copy.mp4) |
| **Prompt** | [The exact prompt](prompt-used.md). It does not yet use the rules from test 1 |
| **Pictures** | Five real photos, 500 to 790 pixels high: [1](images/photo-1.png), [2](images/photo-2.png), [3](images/photo-3.png), [4](images/photo-4.png), [5](images/photo-5.png). Which ones went into Flow is not recorded |
| **Flow model and settings** | Not recorded |
| **Verdict** | **Much stronger than test 1, and close to ready.** The label is right down to the smallest line. The cap must be fixed first |
| **Checked by** | Every frame for cuts, 40 stills, tube, label and cap enlarged beside the real photos. Sound measured, not heard |

## What was given, what came out, what is different

![The real tube beside the film](images/real-against-flow.jpg)

| Part | Real tube | Flow's tube | Match |
|---|---|---|---|
| Tube shape and crimped top | Wide flat top, narrows down | The same | Yes |
| Black diamond pattern | Four-petal ornament in diamonds | The same to the eye | Yes |
| Label | Logo, six lines, thin border | Every line readable and correct, also "150ml e 5.07fl.oz" | Yes |
| Blue | Between the bright and the pale photo | Natural, a little dim at the end | Yes |
| **Cap** | Plain round cylinder with raised "SPA CEYLON" around it. Photo 4 shows it screws off | **A flip-top lid with a thumb notch, no lettering** | **No** |

![The label, real and made](images/label.jpg)

![The cap, real and made](images/cap.jpg)

## What it did well

- The label. White letters on a plain blue panel stayed correct even at about 11 pixels high.
- The mood: dark stone, brass, warm light, true blue. It looks like a luxury film, and the product is the brightest colour.
- Product on screen from the first frame, soft behind the resin, then sharp in the next shot.
- The cream is thick and folds as real cream does. Hands look natural.
- Cuts at 2, 3.5 and 5 s exactly, the last at 6.92 instead of 7.
- The highlight crosses the tube as asked. The tube fills about 61% of the height at 7 s and 70% at the end.
- Small crackles under the resin shot, a clear landing at 4.1 s, and the closing note on the last cut.

## Errors

![Key shots](images/key-shots.jpg)

| Weight | Error | Likely cause |
|---|---|---|
| **Serious** | Wrong cap in every tube shot | The prompt said only "short matte black round cap". Flow filled the gap with the most common tube cap |
| Medium | Hardly any foam. The cream spreads like lotion, with a few bubbles late | Two seconds is short, "slowly" worked against it, and the shot began with plain cream |
| Medium | Shots 2 and 5 are almost the same picture | Both ask for a front view of the whole tube. The same happened in test 1 |
| Medium | In the last shot the smoke rises from behind the tube's top corner, as if the tube smokes | "Far behind it" puts smoke behind the product |
| Small | First shot is a medium view of bowl and tube, not a macro | No edges named. The same happened in test 1 |
| Small | The palm points right in one shot and left in the next | Direction not written |
| Small | A bit of another hand at the top right as the cream falls, and smoke in the hand shots | Nothing said where the cream comes from |
| Small | Only a few water beads. No clear water drop at 2 s | Small details late in a sentence |
| Small | No true silence before the last note, only a quieter second. Film is quiet at -23.4 LUFS, highest peak -10.8 dBTP | Fix in an editor: about 9 dB more is safe |

## Shot by shot

| Time | Asked | Got |
|---|---|---|
| 0-2 s | Macro of resin, smoke, tube soft behind | Lovely opening, wider than asked |
| 2-3.5 s | Full tube, water beads, moving highlight | Label perfect, highlight right, few beads, wrong cap |
| 3.5-5 s | Ribbon of cream onto a palm | The best shot. Stray hand at the edge |
| 5-7 s | Cream becomes dense foam | Natural hands, almost no foam |
| 7-10 s | Large still hero | Calm, sharp, right size. Wrong cap, smoke behind the tube |

## Lessons

1. **Confirmed by two tests: any part of the pack the prompt does not describe is replaced by a common one.** Both times it was the cap. Describe what is plain about it as well, and name the usual wrong version: "no flip-top, no thumb notch".
2. **A full shape description works.** This prompt described the tube's outline, pattern and label panel, and all three came back right.
3. **Plain ground keeps small letters.** White on flat blue held at 11 pixels. Thin gold over flowers broke at 20 in test 1.
4. **Two front views of the whole product are one shot too many.** Make the earlier one a part, a low angle or an edge.
5. **A change needs a head start.** If something must build up in two seconds, let it be half begun in the first frame and say what it looks like at the end.
6. Say where smoke rises from, and keep the air behind the product clear.
7. Write which way hands point, and what may enter from the frame edge.

## So it does not happen again

| Mistake | What the skill must do now |
|---|---|
| Cap left to chance, for the second time | The cap or closure gets its own sentence in every prompt: shape, width, surface, lettering, how it opens, and what it is not |
| Two alike shots | Before sending, compare the framing of all product shots. No two may match |
| Foam that never came | Start a change half begun and describe its end state |
| Smoke behind the product | Give smoke a source and a side of the frame |

## Next

1. [The cap edit](edit-prompt.md), one or two tries.
2. If the cap is right, raise the sound by about 9 dB. The film can then be used, with weak foam as its one soft spot.
3. If the cap stays wrong, or the foam matters, remake with [the next prompt](next-prompt.md).
