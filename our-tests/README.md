# Our own tests

**The most important evidence here.** These films were made in Google Flow from this skill's own prompts. Everything in [research](../research/README.md) comes from other people's films. Where the two disagree, follow this folder.

| Test | Product | Film | Verdict | Biggest lesson |
|---|---|---|---|---|
| [1](test-01-orange-body-spray/report.md) | Orange body spray, beach at sunset | 10 s, 9:16 | Timing good, cap and collar wrong | Describe the pack from the photo, part by part |
| [2](test-02-mens-face-wash/report.md) | Men's face wash tube on dark stone | 10 s, 9:16 | Close to ready. Label perfect, cap wrong | The cap needs its own sentence |
| [3](test-03-orchid-rose-body-spray/report.md) | Orchid Rose body spray, dark purple studio | 10 s, 9:16 | **Best so far, the user's favourite.** Cap and label right, one close shot invented | Go straight to the product, and give every shot its own size |
| [4](test-04-mirissa-body-spray/report.md) | Mirissa body spray, hidden beach. **First storyboard film** | 10 s, 9:16 | Best opening and ingredients, cap right throughout. Label invented for 3 seconds | A correct storyboard does not protect the label. The words must be exact too |
| [5](test-05-true-turmeric-serum/report.md) | True Turmeric serum on dark timber, from a storyboard. **First 360p film** | 10 s, 9:16 | **Best result so far, for 10 credits.** Label, cap and collar right, usable as it is | Start at 360p. Say what the label does not have |
| [6](test-06-kandyan-rose-body-spray/report.md) | Kandyan Rose body spray by a garden pond. **Five films of one product** | 5 films of 10 s, 9:16, 360p | Label close-up right every time, small letters in the last shot never fully right. Stopped there | Never let the label make the film dull. Protect the words in one shot, be bold in the rest |

**How we got there:** [our process](our-process.md) tells the whole back and forth, round by round: what was asked, what was done, what went wrong, and the lesson.

## A cheaper way, found in test 5

Make the film at **360p for 10 credits**, not 720p for 30. Test 5 was good enough to use without upscaling. On a paid plan, Flow's upscale to 1080p is listed as free for clips of 10 s or less. That step is not tested yet.

## What the tests agree on

- **Flow often swaps the cap for a common one.** Seen in tests 1 and 2. Test 3 got a detailed cap and collar right, but left the clear cap off in one shot. Test 4, with the cap described in full, got it right in every shot, and so did test 5. In test 6 a Flow edit replaced the collar with an invented gold band.
- **Close shots of the pack are where artwork gets invented.** Seen in tests 3 and 4.
- **Large letters on a plain panel hold.** Seen in tests 2, 3 and 5, in test 5 even at 360p. **Test 6 shows the limit:** at 360p the two smallest of seven lines broke whenever the whole bottle was in view.
- **Films come out quiet**, from -18.3 to -23.4 LUFS. Seen in all six tests.
- **An ingredient can go missing** although it was asked for. Seen in tests 4 and 5.
- In tests 1 and 2, cut times, props and the closing note can be trusted. In test 4 the cut times held, but one ingredient was missing from the last shot.
- In tests 1 and 2, "macro" without named edges came back as a medium shot.
- In tests 1 and 2, two front views of the whole product came back as the same picture. Test 3 used five different sizes and avoided it.
- In tests 1 and 2, a written half second of silence was ignored.

One result is a warning. Two that agree are a rule. The rules, ready to use while writing prompts, are in the [Flow test results guide](../ai-product-marketing/references/flow-test-results.md).

## What every test folder holds

The aim is a good first output from the first prompt, so from test 4 on there is no edit or next prompt unless one is asked for. The lessons go into the skill instead.

| File | Contents |
|---|---|
| `report.md` | What was made and from what, what went well, errors by weight with their likely cause, shot by shot, lessons |
| `prompt-used.md` | The exact prompt, unchanged |
| `next-prompt.md` | The corrected prompt and whether it has been run |
| `edit-prompt.md` | An edit to try on the finished film, when one fault can be fixed alone |
| `images/` | The real product pictures, storyboards if any, stills of the film, and both side by side |
| `film-small-copy.mp4` | A small copy of the film. Test 5 holds the original, `film-original-360p.mp4`. Test 6 has a `films/` folder with five |

## To add a test

Send the film, the prompt and the real product pictures. The model and settings used in Flow help too. Name the folder with the next number. Add the rounds to [our process](our-process.md) as well. When a next prompt is run, it becomes a new test that links back to the old one.
