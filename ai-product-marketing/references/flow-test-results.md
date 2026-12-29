# Flow test results: what our prompts really gave

Read this before writing any Google Flow prompt, and whenever the user shares a video made from one. It is the only guide built on our own prompts, so where it disagrees with another guide, follow this one.

**How sure we are.** One test so far. A fault seen once is a warning, not a law. Videos are checked as stills and sound is measured, not heard.

## Contents

1. Rules from the tests
2. How to review a returned video
3. Tests so far

## 1. Rules from the tests

**Worked, keep doing it**
- Timed shots with clean cuts. All four cuts landed within 0.05 s of the written times.
- "The same in every shot that shows the bottle" for props. Fruit, flowers and rock stayed in place.
- "The bottle never moves, bends or floats", with a slow push-in. The body, artwork and main title held in every shot.
- A last shot of 3 s with one quiet movement away from the product.
- Naming the spray sound and the closing low note. Both appear, the note exactly on the last cut. The spray sounded when it was seen, at about 5.6 s, not at the written 5 s.

**Did not work, write it differently**

| We wrote | We got | Write instead |
|---|---|---|
| "Clear cap on", "patterned gold collar" | A small wrong cap, an invented lattice, a missing gold ring | Describe the top of the pack from the photo, part by part, from the top down: how wide the cap is against the body, what is smooth, what is embossed. Then name what is not there |
| "Macro of" a part that is tiny in the photo | A beautiful, invented part | Aim close shots only at parts the photo shows large and sharp |
| "Foam fills the whole frame" from a low angle | Sea, horizon and sky stayed in view, so the reveal was only a cut | Look straight down, "no horizon, no sky", and say when the frame is fully white |
| "The foam draws back and reveals the bottle" | The water came in | Start the shot with the water already leaving: "from the first frame, the water slides away from the rock" |
| "Sun from behind", and separately "soft neutral light on the label" | Flat, even front light. The liquid did not glow | Put the sun in the picture: "the sun is visible just behind the bottle's right edge, the liquid is the brightest thing in the frame". Mention front light only as "a faint fill" |
| "Macro of" a part, with no edges named | A medium close-up with cap, shoulder and half the label | Name what touches each edge: "the gold band crosses the top of the frame, the brand name fills the rest from side to side" |
| "One burst of fine mist" | Half a second of empty sky, then separate water drops, some of them grey | "A soft cloud, like breath in cold air, no separate drops, already in frame at the first instant" |
| "Two thirds of the frame height" | A little over half | Name the gaps: "the cap almost touches the top of the frame, the rock only just shows at the bottom" |
| Silence for half a second before the last note | No gap at all | Do not rely on it. Cut the gap in an editor |

**The photo decides.** An adjective is an order: write only what is true of the photo. Give one clean, large, plain photo as the product. An advert picture with fruit and splashes is for mood only.

**Small print.** Thin brand lettering about 20 pixels high broke. The same words about 50 pixels high, in the close shot, were clean, and the bold title was fine everywhere. So give the brand name one close shot, make the hero larger, and lay the real pack photo over the last shot if every word must be right.

**Loudness.** The clip measured -20 LUFS with its highest peak at -6.5 dBTP, quiet next to other online films. About 5 dB more is safe. Measure the stereo file itself: a mono copy read 3 dB too low.

**First seconds.** Two seconds of lovely sea with no product is a weak start for an advert. Begin with the product, or a detail only it has.

## 2. How to review a returned video

1. Ask for the prompt, the real product photo, and the model and settings if they are missing. Do not judge the product without the photo: a wrong cap can be the same in every shot.
2. Find the cuts and set them beside the written times.
3. For each shot, list what was asked, what is there, and what is extra. Check first frame, middle and last frame.
4. Put the film beside the real photo at the same size. Check cap, collar, rings, shoulder, colour, fill level, label and number of products.
5. Check the light: where is the sun or lamp, and does the product obey it?
6. Check the sound times against the picture.
7. Name what worked first, because the next prompt must keep it.
8. Sort each fault: fix in an editor, fix with one Flow edit, or remake. Then change only the lines that caused it. Try an edit first when the film is good and one thing is wrong; remake when light, movement and shape are all wrong. Do not repeat wording that already failed.
9. Write a full report in the `our-tests` folder of the GitHub repository: what was made and from what, what went well, errors by weight and cause, lessons, next prompt. Then update section 1 here, and move a rule up or down if the new test agrees or disagrees.

## 3. Tests so far

| Test | Product | Verdict | Biggest lesson |
|---|---|---|---|
| 1, 29 December 2026 | Orange body spray on a beach, 10 s, 9:16 | Timing, props and title good. Cap and collar not the real ones, light flat | Describe the pack from the photo, part by part |

Full reports with pictures, prompts and the next prompt to try are in the `our-tests` folder on GitHub. They are not in the zip.
