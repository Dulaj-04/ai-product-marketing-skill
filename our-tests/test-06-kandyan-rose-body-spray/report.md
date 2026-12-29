# Test 6: Kandyan Rose body spray by a garden pond, five films of one product

**Beautiful shots, but the last picture was never fully right.** The label close-up was right in all five films. The small letters in the last shot were not right in any of them. Dulaj stopped the test here.

![The five films, one picture from each shot](images/five-films.jpg)

| | |
|---|---|
| **Made** | 29 December 2026, Google Flow |
| **Films** | Five, each 10 s, 9:16, 360 by 640, 24 frames a second. [Film 4 is the best, original file](films/film-4-original-360p.mp4). Small copies: [1](films/film-1-small-copy.mp4), [2](films/film-2-edit-small-copy.mp4), [3](films/film-3-small-copy.mp4), [5](films/film-5-small-copy.mp4) |
| **Prompts** | [What was used, as far as it was kept](prompt-used.md) |
| **Pictures** | [Bottle on white](images/photo-1-white.jpg), [advert](images/photo-2-advert.jpg), [label close](images/photo-3-label.jpg), and a [tall picture made in Flow](images/tall-picture-made-in-flow.jpg) |
| **Flow model and settings** | Omni Flash 1.2, 360p, free plan, not upscaled |
| **Verdict** | Film 4 is usable for a phone post. For a paid advert the last shot needs the real pack photo |
| **Checked by** | Cuts found by scene change, stills of every shot, last shot and label enlarged beside the real label. Sound measured, not heard |

## The five films

| Film | What changed | Last shot |
|---|---|---|
| 1 | First storyboard | Small lines broken. The thin gold ring is weak |
| 2 | Flow edit of film 1, to repair the last shot | **Worse.** A tall gold band reading SPA CEYLON was invented and the collar was lost |
| 3 | New storyboard. A storyboard went in twice and the tall picture was left out by mistake | Bottle right, small lines still broken |
| 4 | New prompt and a storyboard with a **close** last picture | Flow ignored the close picture and showed the whole bottle. Five lines readable, the two smallest broken |
| 5 | The close ending written again. Shots 1 to 5 are almost identical to film 4, so it was probably an edit of it | Close at last, and even the smallest lines are readable. But SPA CEYLON is **printed twice** with a made-up line between, and the bottle looks short |

There was also a 3-second test in Frames mode, with the tall picture as both first and last frame. The small lines were already broken in the first frame. The clip stayed in Flow, so it is not in this folder.

![The five last shots](images/last-shots.jpg)

## The label

![Real label, close shot, and two last shots](images/label.jpg)

| Label width in the frame | Result at 360p |
|---|---|
| About 80% (3 to 4.5 s, film 4) | All seven lines right. The close-up was right in all five films |
| About 55% (last shot, film 5) | All seven real lines readable, but extra lines were invented |
| About 25 to 35% (last shots, films 1 to 4) | Brand name readable. The two smallest lines always broken |

**Why it happens.** The model draws the letters again in every frame, and the video is compressed while it is made. Small thin letters are lost first. It is not only the number of pixels: the same tall picture, simply made smaller to 360p, stayed readable.

**What this does not prove.** Coming closer made the letters readable and brought a new fault. Dulaj does not think that changing the shot will solve the problem, and nothing here shows that it does.

## What it did well

- The opening rose with the bottle soft behind it, in every film.
- The clear cap, gold collar with flower emblems and magenta pattern, in every close shot.
- Film 4: the first label is properly blurred, with no false letters.
- Settings written inside the prompt, with "These are settings, not words to show", never appeared on screen.
- Cuts within 0.17 s of the written times in all five films.

## Errors

| Weight | Error | Likely cause |
|---|---|---|
| Large | Small letters broken in the last shot, films 1 to 4 | Label too small in the frame for the model |
| Large | Edits invented parts of the pack: a gold band, then a doubled brand name | An edit redraws the pack. Seen in film 2, and in film 5 if that was an edit |
| Medium | Close last picture on the board ignored in film 4 | Probably the full-bottle photo and the cap-to-base description pulled it back. A board guides, it does not fix the framing |
| Medium | **All five films have the same six shots** | We changed the last shot again and again, and never the idea |
| Small | Pull back asked not to happen, happened in films 4 and 5 | "Never pull back" was not obeyed |
| Small | Yellow flower cut at the edge, films 3 to 5. Black berries added, film 4 | Flower stood at the side of the board. The berries were never excluded |
| Small | Quiet: -18.3 to -19.8 LUFS | The same in all six tests |

## The storyboards

| Films 1 and 2 | Film 3 | Films 4 and 5 |
|---|---|---|
| ![Board 1](images/storyboard-1-film-1.jpg) | ![Board 2](images/storyboard-2-film-3.jpg) | ![Board 3](images/storyboard-3-films-4-and-5.jpg) |

Between them came boards with faults: two pictures joined into one tall bottle, and a pond picture with no product.

![Boards that failed](images/boards-that-failed.jpg)

- With the faulty board attached, the same fault came back. A **fresh** board without the old one worked.
- A wide 16:9 board, three pictures across and two down, was the steadiest shape.
- "Change only the last picture" worked better than asking for the whole board again.

## Lessons

1. **Never let the label make the film dull.** Protect the words in one shot. Every other shot is free to be bold.
2. **Change the idea, not only the wording.** After two failed takes with the same fault, stop repairing that shot.
3. **The brand's words belong in the label close-up.** In a wide shot the tiny lines may be soft. If every word must be right there, lay the real pack photo over it in an editor.
4. **Do not use a Flow edit to repair a pack.** It invents.
5. **A storyboard does not fix the size of a shot.** If a framing must be exact, start that shot from its own picture in Frames mode. We have not tested this with a close label.
6. **Open every attached picture before generating.** Two boards with nearly the same name were mixed up here.

## Bolder shots for the next try, none tested

- A real rose turns slowly and cuts to the printed flower on the glass, same size and place.
- Low sun through the pink bottle throws a moving pink pattern onto the wet granite. Only the light is seen, then the bottle.
- The bottle's reflection lies sharp in the still pond. One ripple breaks it, and the camera tilts up to the real one.
- Straight down: the bottle lies in a brass tray while roses are laid around it one by one.
- A fine spray, lit from behind, drifts through a rose and leaves tiny drops on its petals.
