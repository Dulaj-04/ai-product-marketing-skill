# Camera & Motion Library

General rule: **one primary camera move per short beat.** Stacking orbit + zoom + shake in a
single 2-3 second segment is the most common cause of a chaotic, unconvincing generation.
Save multiple distinct moves for separate hard-cut beats.

## Camera movement library

| Move | Phrasing | Best for |
|---|---|---|
| Locked-off | "Camera: locked-off tripod shot. The camera remains still while the subject moves." | Product stability tests, food, UGC hooks, simple validation |
| Slow push-in | "Camera: slow push-in from a medium shot to a close-up." | Product reveals, emotional beats, cinematic detail |
| Dolly left/right | "Camera: slow left-to-right dolly with subtle background parallax." | Product ads, interiors, fashion, real estate, travel |
| Orbit | "Camera: smooth [X]-degree orbit around the subject, ending in a hero angle." | Only with side and back photos or a fixed last frame. AI clips often turn too far and lose the label |
| Handheld-but-smooth | "Camera: handheld but smooth, natural creator-style movement." | UGC ads, TikTok/Reels, direct-to-camera |
| Crane upward | "Camera: slow crane upward, revealing the larger environment." | Cinematic scenes, travel, real estate, music video |
| Macro close-up | "Camera: macro close-up with shallow depth of field, focused on [specific texture/detail]." | Beauty, food, luxury product detail |
| Combined orbit+push | "Camera orbits [X]° around the subject from [angle A] toward [angle B] while pushing in from [distance] to [distance], both moves completing together at [timestamp]." | Studio reveal openers needing a single, precise, describable compound move |

**Label-safe order of choice:** slow push-in, small slide, or a locked camera with moving light. State where the move
stops. Evidence by move is in `senior-direction.md`, section 13.

## Motion library (phrase the *rule*, not just the effect)

**Product motion (default):**
"The product remains rigid and physically accurate. Only the camera, highlight reflections,
and background parallax move."

**Steam/atmosphere:**
"Soft steam rises slowly. Dust or mist particles drift through the light. Background stays
stable."

**Fabric:**
"Fabric moves gently in the wind/motion while the body, face, and outfit details stay
stable."

**Character/model:**
"The subject turns slowly toward the camera and gives one natural expression change — no
more than one distinct gesture per beat."

**Environmental:**
"Leaves/light rays/fog shift gently. Camera glides smoothly. No chaotic environmental
motion."

**UI (app/tech products):**
"Abstract UI elements slide smoothly into place without readable text. The device itself
remains stable and realistic."

**Food:**
"Steam rises naturally, sauce/glaze glistens subtly, the food's structure remains realistic
and stable — no unnatural melting or morphing."

**Liquid/VFX impact (beverage, FMCG):**
"[Substance] sweeps/erupts around the product with realistic viscosity and inertia — curls
around the product without ever covering the logo — then settles naturally with physically
accurate droplets and reflections."

**Audio-driven:**
"Visual motion follows the rhythm of the audio reference. Camera movement stays smooth and
does not pulse aggressively on every beat."

## Lighting & physics vocabulary

Specific, technical lighting language reads as more "directed" and produces more controlled
results than adjectives like "beautiful" or "amazing." Useful building blocks:

- **Specular behavior:** "a hard cool-white specular line travels along [edge], the [object]'s
  only bright element, spilling faint warm bounce onto [surface]"
- **Rim/backlight:** "soft rim light separating the [subject] silhouette from the backdrop"
- **Key ramp:** "a large diffused key ramps from 0% to 100% over [X]s; the backdrop lifts from
  black through mid-grey to a lit gradient"
- **Color temperature:** state it in Kelvin when precision matters (e.g. "6500K cool blue-white"
  vs. "3200K warm tungsten")
- **Raking light (macro/texture):** "soft raking key from camera-left across the macro
  surface, bringing [material] up as visible texture, with gentle fill holding shadow detail"
- **Contact shadow / weight:** "the [object] holds real mass: the contact shadow stays tight
  and directly underneath; [material] flexes naturally at points of contact/pressure"
- **Reflection control:** "clean specular behavior: a tight bright line along [edge], broad
  soft sheen across [surface], no glare on [element that must stay legible, e.g. a label]"

## Prompt length guidance

**Short prompts work best when:** a strong source image already exists, the task is simple,
motion is the main instruction, testing at low cost.

**Longer, fully-specified prompts work best when:** generating from text only (no source
image), style/setting matter a lot, multiple beats or hard cuts are involved, audio is part
of the output, mood/pacing need precise control.
