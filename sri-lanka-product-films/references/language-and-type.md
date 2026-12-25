# Sinhala, Tamil and English: writing, fonts and text on screen

Checked 25 December 2026. Letters after a fact show how sure we are: **A** official source, **B** newspaper, university or cultural source, **C** weak or commercial source, **D** general knowledge or our own advice, not checked, so never state it as fact, **T** tested by us in software, not by a native reader.

## 1. The main rule: never let the picture or video tool write Sinhala or Tamil

- Google's own page lists the languages its picture models handle best. **Neither Sinhala nor Tamil is on it.** For Gemini 3 Pro Image and later, the list is English, Arabic, German, Spanish, French, Hindi, Indonesian, Italian, Japanese, Korean, Portuguese, Russian, Ukrainian, Vietnamese and Chinese. **A** ([Google Cloud](https://docs.cloud.google.com/gemini/platform/models/capabilities/gemini-image-generation-limitations))
- So generate every picture with a clean empty space and add the words afterwards in an editor. If a real pack carries Sinhala or Tamil, use a real photo of the pack as the reference, keep it still or slow, and compare every letter with the real pack.
- Ask for "no text, no letters, no signs" in the prompt, and check shop signs, buses and packets in the background for false letters.

## 2. How the text breaks, and how to spot it

Both scripts need software that joins and reorders letters. Without it the letters are all there but in the wrong shape. We ran the same line both ways (**T**).

| Script | Correct | What broken text looks like |
|---|---|---|
| Sinhala | ශ්‍රී as one joined shape | A separate ර with a small mark floating above it |
| Sinhala | කො with the first part in front of ක | The front part appears after the letter |
| Tamil | பொ, கொ, கை | The front part sits after the letter, or a dot or gap appears |

**Why the joins vanish in Sinhala:** ශ්‍රී, ප්‍ර and ව්‍ය contain an invisible joining character (U+200D). Some apps, forms and copy-paste steps delete it. **A** ([Microsoft](https://learn.microsoft.com/en-us/typography/script-development/sinhala))
**The test word is ශ්‍රී ලංකා.** If it looks wrong, all the text is wrong.

**Which tools worked here (T):**
- A Chromium browser, so any page or graphic made in HTML: correct.
- ffmpeg `drawtext`, in a build with HarfBuzz: correct. Check with `ffmpeg -version` for `--enable-libharfbuzz`.
- Python Pillow with the Raqm layout engine: correct. With its basic layout: **broken**.
- Not tested: CapCut, Canva, Premiere, Photoshop, DaVinci. Adobe forums hold complaints about broken Sinhala ([example](https://community.adobe.com/questions-716/distortion-when-using-sinhala-fonts-in-pse-1209842)). In Adobe apps, try the World-Ready or South Asian text composer first. **D**

**The safe method:** set the words in a browser, export as a transparent PNG at twice the size, check it, then place the PNG in the video editor. The letters can't change after that.

**Old FM fonts.** Many Sri Lankan designers use FM Abhaya and similar fonts that store Sinhala as English key codes. It looks fine until the font is missing, then turns into nonsense such as "Y%S". Don't mix the two systems. Ask the client for Unicode text. **B/D**

## 3. Fonts

All of these are in Google's font library under the SIL Open Font Licence (**A**, read from each font's record in [google/fonts](https://github.com/google/fonts), 25 Dec 2026). The licence allows use in adverts, video and logos, including paid work, with no credit needed on screen. You can't sell the font files by themselves, and a changed version can't keep a reserved name.

We set a hard test line in each one (**T**).

### Sinhala

| Font | Look | Use it for | Test note |
|---|---|---|---|
| **Abhaya Libre** (5 weights) | Classic, high contrast, elegant | Spa, tea, jewellery, premium | Correct. Thin strokes vanish at small size, so use SemiBold or heavier on video |
| **Maname** | Traditional with character | Festival, craft, heritage | Correct. Tall, so allow more line space |
| **Noto Serif Sinhala** (100 to 900) | Calm and modern serif | Longer lines, captions | Correct. Wide word spaces; tighten them |
| **Noto Sans Sinhala** (100 to 900) | Neutral and very clear | Captions, prices, legal lines | Correct. Same wide spaces |
| **Yaldevi** (200 to 700) | Slim and modern | Titles, cosmetics, narrow spaces | Correct |
| **Gemunu Libre** (200 to 800) | Squared and compact | Bold offers, sport, tech | Correct. Not for premium beauty |
| **Stick No Bills** (200 to 800) | Stencil | Street food, youth | Correct. Titles only |
| **Hind Colombo** | Clean sans | Avoid | **Spaces between words disappeared** in the file from the library |

### Tamil

| Font | Look | Use it for | Test note |
|---|---|---|---|
| **Noto Serif Tamil** (100 to 900) | Formal serif | Premium, jewellery, tea | Correct |
| **Tiro Tamil** | Bookish and refined | Heritage, long lines | Correct |
| **Noto Sans Tamil** (100 to 900) | Neutral | Captions, prices | Correct |
| **Mukta Malar** (7 weights) | Friendly and clear | Everyday goods | Correct |
| **Hind Madurai** (5 weights) | Clean and modern | Cosmetics, apps | Correct |
| **Catamaran** (100 to 900) | Geometric | Modern titles | Correct, but டு has an unusual shape |
| **Anek Tamil** (100 to 800) | Modern display | Big titles | Correct, but இ is stylised; ask a reader |
| **Baloo Thambi 2** (400 to 800) | Round and playful | Snacks and sweets | Correct |
| **Kavivanar** | Slanted handwriting | Short accents | Correct |
| **Arima** (100 to 700) | Soft display | Titles | ஸ்ரீ shows as two letters, not the joined form |
| **Pavanam, Meera Inimai** | Plain | Not needed | Meera Inimai leaves out the middle dot |

"Correct" means the joins and order came out as expected to us. It does not replace a native reader.

### Pairs that match across all three languages

| Brand feel | Sinhala | Tamil | English |
|---|---|---|---|
| Quiet luxury | Abhaya Libre SemiBold | Noto Serif Tamil Medium | The Latin letters inside Abhaya Libre |
| Clean cosmetics | Yaldevi | Hind Madurai | Hind Madurai's Latin |
| Everyday food | Noto Sans Sinhala Bold | Mukta Malar Bold | Mukta Malar's Latin |
| Heritage craft | Maname | Tiro Tamil | Tiro Tamil's Latin |

These pairs are our suggestions from the specimens. **D**

## 4. Text on screen

Our working rules, not measured on viewers. **D**
- Set Sinhala about 10 to 15% larger than the English beside it, because its details are finer. Tamil words are long, so allow about a third more width.
- Line spacing of about 1.5 for Sinhala and 1.4 for Tamil. Marks above and below get cut off at normal English spacing.
- No letter spacing, no all-capitals idea, no fake bold or italic. Stretching or spacing breaks the joins.
- Animate whole words or lines, never letter by letter. A "typing" effect shows half-formed letters.
- One idea per card: up to 4 Sinhala words, 3 Tamil words or 5 English words, held for at least 2 seconds.
- Don't stack three languages on one shot. Make a separate cut for each, or give each its own card.
- When both languages share a frame, give them equal size and care. Small, late or careless Tamil is noticed.

## 5. Which language to use

- **Mixing English into Sinhala** is common in youth ads. In a small survey of 50 students at one university, mixed ads scored well for feeling urban (3.94 of 5) and memorable (3.92), but low for trust (2.42), and they weren't clearly more persuasive. Some Sinhala-stream students disliked them. **B, very small sample** ([study](https://fhss.niibs.lk/wp-content/uploads/2025/02/Influence-of-Code-mixed-Advertising-Language-on-Purchasing-Decisions-of-Youth.pdf))
- **Tamil adverts tend to avoid mixing.** An older study of one month of newspaper ads found they keep the Tamil purer, linked with identity. **B** ([University of Colombo](https://archive.cmb.ac.lk/items/0551990a-bd2c-48fd-93f4-4306af8e1b09)) So don't copy a Sinhala-English joke into Tamil. Write the Tamil version fresh.
- **Sri Lankan Tamil is not Indian Tamil.** Sounds, some verbs and many everyday words differ, and Jaffna, Batticaloa and hill-country speech differ from each other. **B** ([Wikipedia](https://en.wikipedia.org/wiki/Sri_Lankan_Tamil_dialects)) A Chennai voice sounds foreign. Use a Sri Lankan Tamil writer and voice.
- **Written and spoken Sinhala are different.** Written Sinhala on a card sounds stiff when read aloud. Use spoken style for voice-over and social cards, and written style for formal or legal lines. **D**
- **Suggested default. D**
  - Premium, spa, gems and export: English first, one short Sinhala or Tamil line.
  - Food, household and festival: Sinhala or Tamil first, as separate cuts.
  - Food packs must carry the common name in all three languages (see `rules-and-marks.md`).

## 6. Working order for a film

1. Write the line in English as an idea, not a slogan.
2. A native writer writes the Sinhala and the Tamil fresh. No machine translation in the final film.
3. Set in Unicode with a font from the list. Check ශ්‍රී and கொ.
4. Export as PNG and place over the picture.
5. A second native reader checks the finished video, not the script.
6. Save the approved text as a file, so nobody types it again.
