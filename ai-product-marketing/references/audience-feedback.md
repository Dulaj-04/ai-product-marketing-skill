# What viewers say, and what to change

Read this when choosing an idea, before posting, or when the user asks how to make AI product films more trusted.
Based on comments from Reddit, TikTok, Bluesky and Hacker News, plus YouTube, X and Instagram comments quoted in articles.
Counts, sources and limits are in `research/viewer-comments/findings.md` in the repository.

**How far to trust it.** Comments show what bothers or delights people who write. They are not sales results. Strong AI ads have also scored
well in ad tests while comments were angry. Items marked *Proposal* are our ideas built on the comments. Nothing here was test-run in Google Flow by us.

## 1. The seven complaints, and the fix

| What people say | Why it hurts | What to do |
|---|---|---|
| "If it's so great, why use AI to advertise it?" | A fake-looking ad makes the product look fake | Show the real product doing its real job once, filmed or photographed |
| "Looks cheap" | Cheap ad is read as cheap product | Fewer shots, one set, correct small details, a real ending |
| "Random scenes", "cool shots with no story" | Nothing to follow or remember | One event with a cause and a result. Say it in five words before prompting |
| "They all look the same" | Default look: glossy, golden, floating | Choose one odd, specific thing: place, material, rule or joke that belongs to this brand |
| "It changed in every shot" | Inconsistency is the fastest giveaway | One reference sheet, compare frames to the photo, cut instead of turning |
| "That voice", "that AI music" | Voice and song are noticed at once | Real product sounds. No generated voice or song with words by default |
| "They forgot to say what it is" | Film is watched, brand is lost | Pack or name early, and again in the last frame |

## 2. The order-of-events check

Viewers catch wrong cause and effect more than soft focus. They pointed out coffee beans leaving a grinder and turning to powder in the air,
coffee pouring into a cup that already had latte art, a brush head turning by itself, a handle that jumped, hair that shone where nobody combed.

Before generating, write the real process as a line: *beans, grinder, grounds, press, pour, crema*. Then check the draft:
- [ ] Every change has something on screen that causes it
- [ ] Nothing appears finished before the step that makes it
- [ ] Parts turn, click and open the way the real product does
- [ ] Liquid level, bite marks, crumbs and wet areas agree from shot to shot
- [ ] Broken glass, crumbs, foam and food look like that material, not like plastic
- [ ] Screens, timers, units and numbers are true, or removed

## 3. Too perfect is now a warning sign

People doubt real films that look too clean, and some brands now publish how the film was made. For everyday goods, leave in:
- one natural irregularity: a crooked crumb, a drip, a crease in the cloth, uneven froth
- light that belongs to a real place, with a normal exposure
- one shot that lasts long enough to inspect, 3 s or more, with no cut

Luxury and openly imaginary worlds can stay perfect. Never add a flaw to the product or label itself.

## 4. Use AI for the world, real pictures for the proof

This was the most repeated practical advice from shop owners and makers.

| Use Flow for | Use a real photo or phone clip for |
|---|---|
| Mood, seasons, places, impossible scale | Label, ingredients, small text |
| Hook and transitions | How it works, fits, cleans, lasts |
| Trying ten ideas cheaply | The product page and menu |
| Background behind a cut-out of the real pack | Results on skin, hair, stains, food size |

**Hybrid film** (*Proposal*): 2 s AI hook, 4 s real close-up of the product working, 3 s AI world, real pack still for the hold. Match white balance, light direction and grain in the editor.

## 5. Answer the question under the video

On 13,726 TikTok product videos, buyers' written questions fell mostly into these groups (keyword counts, approximate):

| Question | Comments | Put the answer |
|---|---|---|
| Where can I get it, link | 8,289 | Last line of caption, pinned comment |
| How much | 6,175 | Caption or end card, added in the editor |
| Which one, what is it called | 2,234 | Pack hold, caption |
| Does it work on or with this | 1,638 | A second film showing that exact case |
| What size, will it fit | 1,431 | Next to a familiar object or in a hand |
| How long does it last | 843 | Real test only |
| Can you show it doing this | 617 | The next film |
| How do I clean it | 342 | One real clip |

Buyer questions often come weeks later, so pin the answer and check old posts. The best next film is the most asked question.

## 6. What people praise and ask for

- The whole process, start to finish, without cuts
- The hard case: bulky, wet, dark, old, thick. After the wash, fully dry, next day
- The close result: the cut edge, the inside, the sole, the seam
- The ending they were promised: the finished dish, the happy customer
- Honest humour and openly absurd ideas. A daft idea played straight was forgiven for being AI
- Visible craft: drawings, hands, models, how it was made
- Many ways to use or style the same item
- Films that do not feel like ads

## 7. Where AI needs the most care

- **Handmade, ethical, natural or heritage brands:** AI looks like a contradiction. Lead with real hands and real makers. Use AI only for openly drawn or imagined parts.
- **Remade nostalgia and family emotion:** the largest backlash. Prefer a new small idea to a remake of a loved film.
- **Words like real, honest, authentic, handmade** over AI pictures: do not use them.
- **AI people as customers, or invented reviews:** never.
- **Copying a famous show, film or character:** one start-up's AI spoof brought far more sign-ups, then a rights holder had it removed from YouTube. Take the format, such as a mock office comedy, and invent everything else.
- **Food:** make the picture match the portion that is sold. Avoid extra-sharp texture and plastic shine.
- **Labels:** say it is AI where the platform or law asks. One study found that telling people reduced clicks by 31.5%, but hiding it breaks rules and trust. Put the label in the app's own setting or a small line, not as the headline. Never remove or crop Google's mark.

## 8. Better ways to work in Google Flow

Tips from tutorials, maker discussions and Google's own pages. *Reported* means someone else tested or claimed it.

**Before generating**
1. **Script, shot list, stills, then video.** Makers who shared a full method nearly all worked in this order.
2. **Make a product board you have checked:** front, side, back, label macro. Leave out any side you have no photo of. Compare each draft with it.
3. **Start from a finished still** with the product already placed in the scene. Loose ingredients let the pack drift more.
4. **Add a sharp label close-up as its own ingredient** and write: "The product is one rigid object. Its label reads exactly '[NAME]'. Hands, cloth and hair never touch the label." *Reported* in one motion-transfer test: about 34% less bottle movement and 22% less label movement. Text like "50ML" still blurred.
5. **Set shape, length, model and number of outputs in the settings, not in words.** Set outputs to one. Check model and credits again before each run, because they can change.
6. **Ask the Flow agent to plan first:** "Do not generate any media yet. List the shots." Keep confirm-before-generating on.

**Prompting**
7. Say what each picture controls: "Picture 1: product only. Picture 2: light and place only."
8. Add two plain lines at the end: `Continuity: [what stays the same]` and `Do not invent: [logos, words, parts, people]`.
9. One camera move per shot, with a start and an end position. Name the angle, or Omni may choose its own.
10. If timed shots come out muddled, run the same prompt once with the times removed and "then" between events. Guides disagree on which works better, so keep the winner for that product.
11. If lens terms do nothing, describe the scene and action in plain words instead.
12. Describe what you want to see before listing what you do not want.

**Saving credits**
13. **Draft at 360p, upscale the winner.** Our test 5 was usable at 360p even without the upscale. Google lists upscaling clips of 10 s or less to 720p or 1080p as free on paid plans. A 10 s clip is then 10 credits, not 30. Judge the label after upscaling: soft letters in the draft may stay wrong, so remake at 720p if they do.
14. **Test the hardest shot first.** If the pour, hand or turn fails, change the idea before paying for the easy shots.
15. **Plan three to five tries for each usable shot**, as makers report. Budget the last shot first, because quality often fell when credits ran out.
16. Edits cost the same per second as new clips. Change one thing and list what stays. After two misses, stop editing: make a new still and run it again.
17. Do inserts, removals and camera edits before extending a clip.

**Joining**
18. Plan all clips before making the first. Repeat the exact set, light and white-balance words. End each clip on a calm pose.
19. If one clip must continue another, save a sharp paused frame and use that. Do not use the blurred last frame. New clips from the original still remain the safer method.
20. Keep clips under about 5 s where the pack moves. Cut on action. Name files 01-hook, 02-detail before joining, and match colour in the editor.
21. **Real pack over AI scene:** make a 5 s scene with a locked camera and one background movement, then lay a cut-out of the real pack over it with a soft shadow where it touches. It works while the pack stays still.
22. If one model keeps failing a shot, try that shot in the other one. Veo 3.1 Lite takes a first and last frame, which suits a controlled change.

23. **A new angle in the same world:** ask for the same scene from another angle, save a sharp frame, and use it as the start of the next shot. Only for sides of the product you have a photo of.
24. **Moving parts to lay over a film:** make a first and a last still on one flat, bright colour, animate between them, then remove the colour in the editor. *Reported* by a maker using Flow with Veo.
25. Do not count on Extend for a longer story. A Flow user found the joined parts did not hold together.

**Checking**
26. Save 5 to 8 frames and compare each with the product photo: label, cap, count of parts, colour, numbers. Then watch once on a phone.

## 9. The comment test, before posting

Read the film as a stranger would, and write the worst five comments. Fix or answer each.

- [ ] Would someone ask "is this real?" If yes, where is the real proof?
- [ ] Could the logo be swapped for another brand with nothing lost? If yes, the idea is too general
- [ ] Can a stranger say what it is and what it does after one viewing?
- [ ] Can anyone name a step that is physically wrong?
- [ ] Is the delivered product the same as the one shown?
- [ ] Are price, place, size and use answered nearby?
- [ ] With sound on, is there a voice or song that sounds generated?
- [ ] Is there one second worth telling a friend about?

## 10. Strategies from the comments (229 to 240)

*Proposals built on what people asked for.* `1` means one clip, `+` means several. Numbers 208 to 228 are reserved for a separate set of ideas.

229. **One take proof** `+` Real phone clip, no cuts, the product does its whole job, framed by an AI opening and pack hold. *Tools, cleaning, kitchen.* S: only the real sound of the job.
230. **You asked** `+` A viewer's question as text added in the editor, then the answer shown in one real shot. *Anything with repeat questions.* S: one tap, then the product.
231. **Worst case first** `+` Start with the hardest use: thickest cloth, burnt pan, darkest room. Use real footage for the result. *Appliances, tools, bags.* S: strain, release, quiet.
232. **The day after** `+` Same frame twice: new, then after washing, drying or a week. Both must be real. *Clothes, shoes, bedding.* S: water, then still air.
233. **Real macro, impossible world** `+` A real close-up of the product, cut on the same shape to a huge AI landscape made of its material. *Chocolate, cream, coffee, fabric.* S: one close sound grows into wide air.
234. **Openly impossible** `1` A world nobody could mistake for real, with exact product and ordinary light: a lighthouse whose lamp is the jar. *Honey, lamps, perfume.* S: real sea, one low horn.
235. **Honest crumb** `1` A perfect set, then one small natural mess happens and stays. *Bakery, snacks, sauces.* S: crumb landing, soft room.
236. **Order of making** `+` Real steps in the true order, each caused by the one before, no person needed. *Coffee, tea, chocolate, soap.* S: one sound for each step, none repeated.
237. **Everyday ruler** `1` The product stands beside a coin, key, cup or book, camera level, then a slow push-in. *Small goods, bags, jars.* S: soft set-down.
238. **Season swap, pack stays** `+` Locked frame and a real pack cut-out; only the background changes from rain to sun to lights. *Drinks, skincare, gifts.* S: weather changes, one steady note.
239. **Straight-faced nonsense** `+` One absurd product fact shown as a serious old commercial, one joke, then the pack. *Snacks, pet goods, household.* S: old jingle without words, abrupt stop.
240. **How it was made** `+` The finished shot, then the pencil sketch, stills and product photo behind it, then the finished shot again. *Handmade, design, launches.* S: pencil, paper, one clean note.

### Ready example: strategy 236, coffee, 10 s, 9:16

```
10-second product film, 9:16, 5 shots with clean cuts.
@Coffee is the exact pack: same shape, colours and label in every shot, label facing camera and sharp. Use @Coffee only as reference; never show the reference photo itself.
Look: worn oak counter, plain cream wall, soft morning window light from the left, slightly uneven and natural. Palette: oak, cream, dark brown. Everyday kitchen, not a studio.
[0-1.5s] Macro: whole roasted beans drop into an open steel grinder and rattle to a stop. Locked camera.
[1.5-3.5s] Close: dry brown grounds, already ground, fall from the grinder outlet into a steel cup and form a small uneven heap. A few grains land on the oak and stay there. Locked camera.
[3.5-5.5s] Close side view: hot water pours onto the grounds in a glass dripper, the grounds swell and a few bubbles rise. Slow push-in.
[5.5-7.5s] Low angle: clear dark coffee drips into a plain empty white cup, the level rising slowly. Locked camera.
[7.5-10s] @Coffee stands upright beside the filled cup, label to camera, thin steam behind the pack, the same few grains on the oak. Almost still to the last frame.
Sound effects: beans rattling at 0s, soft fall of grounds at 1.5s, water at 3.5s, slow drips at 5.5s, quiet kitchen at 7.5s. No music.
Continuity: same counter, wall, light and pack in every shot.
Do not invent: no extra words, logos, machines or people. Beans never turn to powder in the air. No latte art. Nothing touches the label.
```
