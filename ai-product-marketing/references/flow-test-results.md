# Flow test results: what our prompts really gave

Read this before writing any Google Flow prompt, and whenever the user shares a video made from one. It is the only guide built on our own prompts, so where it disagrees with another guide, follow this one.

**How sure we are.** One test so far. A fault seen once is a warning, not a law. Videos are checked as stills and sound is measured, not heard.

## Contents

1. Rules from the tests
2. How to review a returned video
3. Test 1: orange body spray on a beach
4. Test 1, corrected prompt

## 1. Rules from the tests

**Worked, keep doing it**
- Timed shots with clean cuts. All four cuts landed within 0.05 s of the written times.
- "The same in every shot that shows the bottle" for props. Fruit, flowers and rock stayed in place.
- "The bottle never moves, bends or floats", with a slow push-in. The shape and main title held in every shot.
- A last shot of 3 s with one quiet movement away from the product.
- Naming the spray sound and the closing low note. Both appear, the note exactly on the last cut. The spray sounded when it was seen, at about 5.6 s, not at the written 5 s.

**Did not work, write it differently**

| We wrote | We got | Write instead |
|---|---|---|
| "Foam fills the whole frame" from a low angle | Sea, horizon and sky stayed in view, so the reveal was only a cut | Look straight down, "no horizon, no sky", and say when the frame is fully white |
| "The foam draws back and reveals the bottle" | The water came in | Start the shot with the water already leaving: "from the first frame, the water slides away from the rock" |
| "Sun from behind", and separately "soft neutral light on the label" | Flat, even front light. The liquid did not glow | Put the sun in the picture: "the sun is visible just behind the bottle's right edge, the liquid is the brightest thing in the frame". Mention front light only as "a faint fill" |
| "Macro of the collar" | A medium close-up with cap, shoulder and half the label | Name the edges: "the collar fills the frame from side to side, no label visible" |
| "One burst of fine mist" | Half a second of empty sky, then separate water drops, some of them grey | "A soft cloud, like breath in cold air, no separate drops, already in frame at the first instant" |
| "Two thirds of the frame height" | A little over half | Name the gaps: "the cap almost touches the top of the frame, the rock only just shows at the bottom" |
| Silence for half a second before the last note | No gap at all | Do not rely on it. Cut the gap in an editor |

**Small print.** Thin brand lettering about 20 pixels high broke. The same words about 50 pixels high, in the close shot, were clean, and the bold title was fine everywhere. So give the brand name one close shot, make the hero larger, and lay the real pack photo over the last shot if every word must be right.

**Loudness.** The clip measured -23 LUFS, quiet next to other online films. Raise it when finishing.

**First seconds.** Two seconds of lovely sea with no product is a weak start for an advert. Begin with the product, or a detail only it has.

## 2. How to review a returned video

1. Ask for the prompt and the product photo if they are missing. Without the photo, the label can only be compared between shots.
2. Find the cuts and set them beside the written times.
3. For each shot, list what was asked, what is there, and what is extra. Check first frame, middle and last frame.
4. Enlarge the label in every shot. Check cap, collar, colour, fill level, number of products.
5. Check the light: where is the sun or lamp, and does the product obey it?
6. Check the sound times against the picture.
7. Name what worked first, because the next prompt must keep it.
8. Sort each fault: fix in an editor, fix with one Flow edit, or remake. Then change only the lines that caused it.
9. Add the result here, and move a rule up or down if the new test agrees or disagrees.

## 3. Test 1: orange body spray on a beach

29 December 2026. Google Flow, 10 s, 9:16, 720p. Prompt written with this skill, product photo not seen by us.

| Time | Asked | Result |
|---|---|---|
| 0-2 s | Wave foam fills the frame | Good real water. Frame never filled, no product |
| 2-4 s | Foam draws back, bottle glowing | Bottle, rock and props right. Water comes in, no glow |
| 4-5 s | Macro of the gold collar | Beautiful pattern and clean brand name, but not a macro. The highlight hardly moves |
| 5-7 s | Fine golden mist across the sun | Best light in the film. Empty start, drops too large, and nothing links it to the bottle |
| 7-10 s | Large still hero | Calm, upright, title clear. Too small, thin lettering broken, pineapple cut by the edge |

**As a whole:** correct and tidy, but closer to a catalogue than a luxury film. The sun is only in the one shot without the bottle, and shots 2 and 5 are nearly the same picture.

## 4. Test 1, corrected prompt

Not test-run yet. It keeps the cuts, the rock, the props and the ending. It moves the sun behind the bottle, opens on the product and replaces the collar shot with a stronger close-up.

```
10-second premium fragrance film, 9:16, 5 shots with clean cuts.
@Bottle is the exact product: same slim translucent orange bottle, gold collar and gold spray head, clear cap on, same tropical flower artwork, and same gold and yellow lettering in every shot. Reproduce the label exactly and do not invent or alter any text. The label always faces the camera. Use @Bottle only as reference; never show the reference photo itself or a white background.
Look: a quiet Sri Lankan beach in the last minutes of sunset, calm sea, deep shadows. In every shot of the bottle, the low sun is visible just behind its right edge and shines through the orange liquid, so the liquid is the brightest thing in the frame and glows like amber. Only a faint soft fill on the label. The bottle stands on a low, flat, wet, dark rock. Two whole round pineapple slices lie to the left of its base and a few pink blossoms to the right, the same in every shot that shows them. Palette: burnt orange, gold, deep pink, dark wet stone. Shallow focus.
[0-2s] Very close on the top of the bottle: the patterned gold collar and the glowing orange shoulder fill the frame from side to side, no large label text visible. One water droplet runs slowly down the outside of the glass. Locked camera.
[2-3.5s] Camera looks straight down at wet sand, no horizon, no sky: a wave slides in from the top and its white foam covers the whole frame by 3 seconds. Locked camera.
[3.5-5.5s] Front view of the full bottle on the rock, small in a wide calm frame. From the first frame of this shot, thin water slides away from the rock and leaves it shining. Slow push-in.
[5.5-7s] Close view of the setting sun over the sea, no bottle: a soft cloud of perfume mist, like breath in cold air, is already entering from the left at the first instant and drifts across the sun, glowing gold, then fades. No separate water drops. Slow motion. Locked camera.
[7-10s] Front view, much closer than before: the bottle is centred and upright, the cap almost touches the top of the frame and the rock only just shows at the bottom. Label sharp. The sun's edge glows behind it. A thin sheet of water slides quietly past the rock. Very slow push-in, almost still to the last frame.
Physics: water has real weight and leaves the rock wet. The bottle never moves, bends or floats. Nothing crosses the label.
Music: 60 BPM, instrumental, warm soft pad, gentle nylon guitar and one short bamboo flute phrase, no drums, slowly rising until 6.5 seconds, then one soft low note at 7 seconds.
Sound effects: one tiny close water drop at 1s, a soft wave rushing in from 2s, foam fizzing as it slides away at 3.5s, one fine, crisp perfume spray at 5.5s with the music lowered, a quiet ripple at 8s. Close and natural.
Ending: the last note fades into calm sea air.
No dialogue, no added on-screen text, no people, no extra bottles, no other logos, no label changes, no large splashes, no visible light beams, no camera shake, no orbit.
```
