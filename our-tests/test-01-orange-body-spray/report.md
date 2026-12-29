# Test 1: orange body spray on a beach

![The film, one picture every half second](images/film-every-half-second.jpg)

| | |
|---|---|
| **Made** | 29 December 2026, Google Flow |
| **Film** | 10 s, 9:16, 720 by 1280, 24 frames a second. [Small copy](film-small-copy.mp4) |
| **Prompt** | [The exact prompt](prompt-used.md), written with this skill |
| **Pictures given** | [Plain white photo](images/reference-1-white.png), 331 by 593 pixels, and [an advert picture](images/reference-2-advert.png), 487 by 605 |
| **Flow model and settings** | Not recorded. Ask next time |
| **Verdict** | Good timing and a tidy film. **Not usable as a client film, because the cap and collar are not the real ones** |
| **Checked by** | Every frame for cuts, 40 stills, label and cap enlarged beside the real photo. Sound measured, not heard |

## What was given, what came out, what is different

![The two photos given to Flow and the film](images/given-and-made.jpg)

| Part | Real bottle | Flow's bottle | Match |
|---|---|---|---|
| Clear cap | Tall and straight, about 95% of the bottle's width, covers spray head and collar | Small, about 45% of the width, covers the nozzle only | **No** |
| Collar | Smooth gold, one row of small flower emblems | Lattice pattern all over | **No** |
| Gold band | Flat, as wide as the bottle, right above the orange body | Missing | **No** |
| Top of the orange body | Straight up to the band | Sloping shoulder and short neck | **No** |
| Brand name and small lines | Readable | Broken in the last shot, brand name clean in the close shot | **Partly** |
| Main title, frame, flowers, barcode | | The same to the eye | Yes |
| Body shape and colour | Tall, straight, bright orange | The same shape, a little browner in the evening light | Yes |

![The small text, real and made](images/small-text.jpg)

## What it did well

- All four cuts landed within 0.05 s of the written times.
- Rock, pineapple and blossoms stayed the same in every bottle shot.
- Bottle upright and still, one bottle only. Body shape, artwork, frame and main title match the photo.
- The last 3 s are calm, with only water moving.
- The spray sound comes when the spray is seen, about 5.6 s. The low note lands on the last cut.

## Errors

![The real bottle beside the film](images/real-against-flow.jpg)

| Weight | Error | Likely cause |
|---|---|---|
| **Serious** | **Wrong cap.** The real clear cap is almost as wide as the bottle (about 95%) and covers the whole spray head. Flow made a small cap over the nozzle only | The prompt said just "clear cap on". It is pale and hard to see in both pictures |
| **Serious** | **Wrong collar.** The real one is smooth with a few small flower emblems. Flow covered it in a lattice | Our prompt said "patterned gold collar" and asked for a macro of it |
| **Serious** | **Ring gone, shoulder added.** The real body meets a flat gold ring as wide as the bottle. Flow removed it and drew a sloping orange shoulder | Never described |
| **Serious** | Thin lettering broken in the last shot: the brand name and the lines under "Body Spray" | About 20 pixels high in the film, and small in the photos too |
| Medium | The liquid does not glow. Light is flat and from the front | "Sun behind" and "neutral light on the label" pulled against each other |
| Medium | Foam never fills the frame, and the water comes in instead of drawing back | A low angle always keeps the horizon |
| Medium | First 2 s show no product | Our plan |
| Medium | Mist looks like splashed drops, after half a second of empty sky | "Burst" and "droplet" |
| Small | Bottle is a little over half the frame height, not two thirds. Pineapple cut by the edge | A share of the frame is a loose instruction |
| Small | No silence before the last note. Film is quiet at -20 LUFS, highest peak -6.5 dBTP | Fix in an editor |

The barcode at the left edge is **not** an error. It is on the real bottle.

## Shot by shot

| Time | Asked | Got |
|---|---|---|
| 0-2 s | Wave foam fills the frame | Good real water, frame never filled |
| 2-4 s | Foam draws back, bottle glowing | Scene right, water comes in, no glow |
| 4-5 s | Macro of the collar | Medium close-up of a collar the product does not have |
| 5-7 s | Golden mist across the sun | Best light in the film, drops too large |
| 7-10 s | Large still hero | Calm and clear, too small, thin letters broken |

## Lessons

1. **Look at the product photo before writing the prompt, and describe the top of the pack from the top down.** Width of the cap against the body, what is smooth, what is embossed, what sits on what.
2. **An adjective is an order.** "Patterned" gave us a pattern. Use only words that are true of the photo.
3. **Never aim a macro at a part the photo shows only a few pixels wide.** The model invents the detail, and it can look beautiful and be wrong.
4. **Use one clean, large photo as the product.** The advert picture also carried fruit, splashes and a different light. Use such a picture only for mood.
5. Put the sun in the picture instead of naming its direction.
6. Name the edges of the frame instead of a share of it.
7. Start with the product.
8. **Checking a film only against itself is not enough.** Our first review praised this collar, because it was the same in every shot. The real photo showed it was wrong.

## So it does not happen again

These are now steps in the skill, not only notes here.

| Mistake | What the skill must do now |
|---|---|
| Cap and collar described from memory in four words | Study the photo and write the pack description part by part before any shot. No photo, no final prompt |
| A word that was not true of the photo | Check each describing word against the photo |
| Close shot of a tiny part | Aim close shots only at parts that are large and sharp in the photo |
| Sun "from behind" with front light | Put the light source in the picture |
| "Fills the frame", "two thirds" | Name what touches each edge |
| No product in the first seconds | Open on the product or a part only it has |
| Judged without the real photo | Compare part by part with the photo before giving a verdict |

## A second review

Another AI agent reviewed the same film. We checked its claims against the film and the photos.

| Its claim | Our check |
|---|---|
| Cap, collar and gold band are wrong | Agrees with ours |
| Small text is scrambled in the last shot | Agrees. Lay the real label over 7 to 10 s |
| Foam never fills the frame | Agrees |
| Loudness is about -20 LUFS | **It was right, we were wrong.** We had measured a mono copy, which read -23 |
| Fix the cap with one edit before remaking | Adopted. It keeps a film that is otherwise good |
| Fix the reveal with a second edit | Not adopted. It repeats "the foam covers the whole frame" from the same low angle, which already failed, and it asks an edit for new movement |
| If remaking, keep a macro of the collar | Not adopted. The collar is about 85 pixels wide in the photo, too small to copy closely |

It did not mention the flat light or the drops in the mist.

## Next

1. [The cap edit](edit-prompt.md), one or two tries.
2. If the cap is right: lay the real label over the last shot, trim about the first second, raise the sound by 5 dB.
3. If the cap is still wrong: remake.


The remake uses [the corrected prompt](next-prompt.md). If the thin lettering or cap still fails, lay the real photo over the last shot, as in the finishing and testing guide.
