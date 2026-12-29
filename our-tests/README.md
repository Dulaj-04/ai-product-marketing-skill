# Our own tests

**The most important evidence here.** These films were made in Google Flow from this skill's own prompts. Everything in [research](../research/README.md) comes from other people's films. Where the two disagree, follow this folder.

| Test | Product | Film | Verdict | Biggest lesson |
|---|---|---|---|---|
| [1](test-01-orange-body-spray/report.md) | Orange body spray, beach at sunset | 10 s, 9:16 | Timing good, cap and collar wrong | Describe the pack from the photo, part by part |
| [2](test-02-mens-face-wash/report.md) | Men's face wash tube on dark stone | 10 s, 9:16 | Close to ready. Label perfect, cap wrong | The cap needs its own sentence |
| [3](test-03-orchid-rose-body-spray/report.md) | Orchid Rose body spray, dark purple studio | 10 s, 9:16 | **Best so far, the user's favourite.** Cap and label right, one close shot invented | Go straight to the product, and give every shot its own size |

## What the tests agree on

- **Flow often swaps the cap for a common one.** Seen in tests 1 and 2. Test 3 got a detailed cap and collar right, but left the clear cap off in one shot.
- **Letters on a plain panel hold**, even at about 11 pixels. Seen in tests 2 and 3.
- **Films come out quiet**, from -19.7 to -23.4 LUFS. Seen in all three.
- In tests 1 and 2, cut times, props and the closing note can be trusted.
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
| `images/` | The real product pictures, stills of the film, and both side by side |
| `film-small-copy.mp4` | A small copy of the film |

## To add a test

Send the film, the prompt and the real product pictures. The model and settings used in Flow help too. Name the folder with the next number. When a next prompt is run, it becomes a new test that links back to the old one.
