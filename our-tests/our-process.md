# Our process: the whole back and forth, and the lesson from each round

What Dulaj asked, what Claude did, what came out, what went wrong, and what to do from now on. All on 29 December 2026, in one long chat.

The test reports judge the **films**. This page judges the **way we worked**. It was written from the chat, the files and Claude's running notes of the earlier part, so wording is shortened. Words in quotation marks are Dulaj's.

**Contents:** [The short version](#the-short-version) · [Tests 1 to 3](#tests-1-to-3-one-prompt-one-film) · [Test 4](#test-4-mirissa-the-first-storyboard) · [Test 5](#test-5-true-turmeric-360p) · [Test 6](#test-6-kandyan-rose-where-it-got-stuck) · [Claude's mistakes](#claudes-mistakes-in-one-list) · [The way we work now](#the-way-we-work-now)

## The short version

| What kept going wrong | How often | Lesson |
|---|---|---|
| The pack came back changed: cap, collar, label border, extra lines | Tests 1, 2, 3, 4 and 6 | Describe the pack from the real photo, part by part |
| One small fault repaired again and again | Test 6, many rounds | Two tries, then change the idea or stop |
| Claude gave a reason or a fact before checking it | Test 6, three times | Test it or look it up first, and say "not sure" |
| Claude did work that was not asked for | Tests 5 and 6 | Prompts are the job. Dulaj generates |
| Settings and pictures not checked before spending | Test 6 | Read the cost, open every picture, then generate |
| Films began to look alike | Tests 5 and 6 | One shot in every film that we have never used |

## Tests 1 to 3: one prompt, one film

| Round | Dulaj asked | Claude did | What came out | What went wrong | Lesson |
|---|---|---|---|---|---|
| 1 | Use the repo skill and give a video prompt for the Bentota body spray | Wrote one prompt from the skill | [Test 1](test-01-orange-body-spray/report.md): timing and title good | Cap and collar were not the real ones, light flat | An adjective such as "patterned" is drawn as an order. Describe only what the photo shows |
| 2 | "next one", the men's face wash | Wrote the next prompt | [Test 2](test-02-mens-face-wash/report.md): label perfect, close to ready | Cap wrong again | The cap gets its own sentence, with what it is **not** |
| 3 | "This is the next.", Orchid Rose | Reviewed it. The prompt for this film was not supplied | [Test 3](test-03-orchid-rose-body-spray/report.md): his favourite | One close shot invented its artwork. Without the prompt, no cause could be proved | Always keep the exact prompt beside the film |
| 4 | Check the repo again, because it had been updated | Read the new version | Work went on from the new rules | An old copy would have given old advice | Read the repo fresh before each product |

## Test 4: Mirissa, the first storyboard

| Round | Dulaj asked | Claude did | What came out | What went wrong | Lesson |
|---|---|---|---|---|---|
| 5 | "try that way", with a storyboard first | Wrote the board prompt | A good board | Pineapple and other ingredients from the brand's picture were missing | List every ingredient in the picture before writing |
| 6 | Always include the ingredients shown | Changed the board and made it a rule | A better board, for no video credits | Nothing | Faults are cheapest to repair on a still picture |
| 7 | One small fix is fine | Small correction, then the film prompt | [Test 4](test-04-mirissa-body-spray/report.md): best opening so far | A scrollwork label border was invented, although photo and board were right. Claude had written "ornamental" for a plain line. The water lily was missing | One wrong word can beat a right picture |
| 8 | Make a pull request like the other tests, then "merge it" | Did both | Test 4 is in the repo | Dulaj had to ask whether the section page was updated too | Update every page that a test touches, and say which ones |

## Test 5: True Turmeric, 360p

| Round | Dulaj asked | Claude did | What came out | What went wrong | Lesson |
|---|---|---|---|---|---|
| 9 | Look for ingredients on the website as a habit, in a separate pull request | Added the research step | A new rule in the skill | Claude read it too narrowly. He meant anything usable in the frames, not only ingredients | Ask what the rule is **for**, then write it that wide |
| 10 | "tell me what need to be corrected in the storyboard" | Named the faults and gave an edit | A better second board | Nothing | This is the core habit: name the fault, give the prompt |
| 11 | Where to try 360p, and to save credits | Showed the cost and the setting | [Test 5](test-05-true-turmeric-serum/report.md): usable, 10 credits and not 30 | We had paid for 720p until then | Start with the cheapest setting that can work |
| 12 | Asked about upscaling, then said it was not needed | Had already made an upscaled copy outside Flow | A file nobody used | Extra work he had not wanted: "No, you don't need to" | Do not edit, upscale or join films |

## Test 6: Kandyan Rose, where it got stuck

| Round | Dulaj asked | Claude did | What came out | What went wrong | Lesson |
|---|---|---|---|---|---|
| 13 | "Just give me the final storyboard and the final video." | Gave both prompts | Board 1 | Too much explanation before the prompts | Prompt first, notes after |
| 14 | Put 360p and the settings in the prompt itself | Moved them inside. First said that words cannot set them | The Agent chat **does** follow them | Claude was wrong | Do not state how a tool behaves without checking |
| 15 | Sent film 1 | Reviewed it | Close shots right, last label broken | Tiny lines too small in the wide shot | One close-up carries the words |
| 16 | Try to repair it with an edit | Wrote an edit prompt | Film 2, worse: invented gold band | "it has cost me, I guess, more than the credits" | Never edit a pack to repair it |
| 17 | A prompt to edit the storyboard | Several edit prompts, one after another | Boards with new faults: two pictures joined, a pond with no bottle | The old board carried its faults along. "it's getting out of hand" | Fresh board, without the old one attached |
| 18 | "Just tell the storyboard to update it… That's the whole thing I need to train my AIs." | Stopped editing files, gave prompts | The way of working became clear | Claude had been doing the work for him | The AI finds the fault and writes the prompt. Dulaj generates |
| 19 | The board should be 16:9 | Rewrote the board prompt | A steady layout | Claude had moved to a tall board | Wide 16:9, three across and two down |
| 20 | "Just tell these storyboards last image to be changed. That's it." | Short, change-only prompt | Only that picture had to change | Claude had been asking for the whole board again | Change only what is wrong |
| 21 | Explain every image in words | Described each attached picture | Clearer prompts | "Copy the attached picture" did not work every time | Words and picture together |
| 22 | Sent film 3 and asked for hard research on the letters | Looked at Flow's details, read about video models, ran small tests | The cause: the model redraws and compresses small letters | One board was attached twice and the tall picture was missing, so the test was not fair. Claude had also blamed the pixels alone, which was wrong | Check the attachments first, then look for deep causes |
| 23 | Work in Flow through his Chrome | Made a board there, and prepared a 3-second test that he started | The small letters broke from the first frame | It showed that better wording would not save that shot | A cheap, short test answers more than another full film |
| 24 | "isnt it better we change that shot" | New board with a close last picture. Stopped before the film, because it cost 10 credits and 7 were left | A good board, nothing spent | The first picture's label was still not blurred | Say the cost and the balance before generating |
| 25 | Ran it with another Flow agent and sent film 4 | Reviewed it, and suspected the wrong board or prompt | Best film of the five | He showed that both were right. Flow had ignored the close picture | Do not blame the user's setup without proof |
| 26 | Sent film 5, with the close ending | Reviewed it | Tiny lines readable at last | SPA CEYLON printed twice | Solving one fault can bring another |
| 27 | "Just we'll leave this thing for now", put every lesson in the repo, and be creative | Wrote test 6 and this page | You are reading it | We had spent the day on one shot and none on a new idea | The label is never an excuse for a dull film |

## Claude's mistakes, in one list

1. Said that 360p has too few pixels for the letters. A picture simply made smaller stayed readable. The real cause is redrawing and compression.
2. Said that words in the prompt cannot set 360p or the shape. In Flow's Agent chat they can.
3. Suggested an edit that cost credits and made the pack worse.
4. Kept repairing boards and one shot long after the same fault had come back.
5. Edited, upscaled and prepared files that nobody had asked for.
6. Wrote "ornamental" for a plain line.
7. Suspected the wrong pictures in film 4, when the setup was right.
8. Repeated the same six-shot plan in every film from test 5 on.

## The way we work now

1. **Read the repo fresh.** Then study the real photos and the brand's website.
2. **Find the idea.** At least one shot that none of our films has used. Say which one it is.
3. **Board prompt.** Wide 16:9, every picture explained in words.
4. **Dulaj makes the board.** The AI names each fault and gives a short prompt for that picture only. Two tries at most, then a fresh board or go on.
5. **Film prompt.** Settings inside it, pack described part by part, label words exact in one close-up.
6. **Before generating:** open every attached picture, read the cost, compare it with the balance.
7. **Dulaj makes the film** at 360p.
8. **Review against the real pack.** What worked first, then faults with their cause. Say clearly what is a guess.
9. **Same fault twice?** Change the idea or the method, not the wording. Test the hard shot alone, for 3 credits.
10. **Write the lesson down at once,** in the report, in the skill and here.

To add a round: one line in the table, with all six columns filled. If nothing went wrong, write "Nothing". The lesson column is never empty.
