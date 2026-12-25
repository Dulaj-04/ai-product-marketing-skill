> Written study supplied by the user, 25 December 2026. Reading material only: the skill files are the ones to follow.

# AI Product Marketing — Volume 6: Frame continuity, shot chaining, and long-film production

**Research date:** 25 December 2026 (Asia/Colombo)  
**Scope:** premium, product-led ads, principally for physical products; Google Flow as the generation environment, conventional editing as the assembly environment.  
**Core problem:** Your Flow generation is approximately 10 seconds. How can a 10-second unit become an intentional 10–40-second commercial while preserving visual continuity, physics, brand accuracy and sonic rhythm? 30–40 seconds is the normal longer-ad range; 45 and 60 seconds are exceptional worked examples, not default targets. Do not exceed one minute within this brief.

> **Read this as a production manual, not a list of prompts.** This volume combines current official Flow documentation, published AI production workflows, established editing methods, previously sampled visual references and original creative-director guidance. No paid Flow generations were performed for this volume; examples, timecodes, prompt text and shot diagrams are original production plans, not footage observations. The local frame arithmetic test in §12 was actually executed. No source soundtrack was independently heard or reconstructed. Case descriptions are labeled by evidence type. This is a focused process addition to the earlier reference volumes, not a claim of hundreds more fully watched reels.

## Contents

1. [Creative doctrine and decision tree](#1-creative-doctrine-and-decision-tree)
2. [What Flow actually supports, and how to manage timing inside Flow](#2-what-flow-actually-supports)
3. [Continuity science: position, motion, identity and time](#3-continuity-science)
4. [The frame and reference asset system](#4-the-frame-and-reference-asset-system)
5. [Eight production workflows](#5-eight-production-workflows)
6. [Transitions and hard-cut grammar](#6-transitions-and-hard-cut-grammar)
7. [The edit: frames, handles, conform and grading](#7-the-edit)
8. [Sound continuity and premium sonic direction](#8-sound-continuity)
9. [Three complete commercial blueprints](#9-three-complete-commercial-blueprints) (30s typical; 45/60s exceptional longer demonstrations)
10. [AI generation prompt modules](#10-ai-generation-prompt-modules)
11. [Professional production cases and transferable lessons](#11-professional-production-cases)
12. [Verification protocol and local frame test](#12-verification-protocol)
13. [Failure recovery and experiments](#13-failure-recovery-and-experiments)
14. [Pasteable agent skill module and delivery checklists](#14-agent-skill-module)
15. [Production methods, timing comparisons, and recommended workflow](#15-production-methods-timing-comparisons-and-recommended-workflow)
16. [Sources and evidence limits](#16-sources-and-evidence-limits)

---

## 1. Creative doctrine and decision tree

### 1.1 The important distinction

An **ad length** is not a **generation length**. A 30-second output does not require a single 30-second generation, just as a traditional film does not require the camera to run for the entire edit. The limiting 10 seconds is an opportunity to create high-quality *source material*, not a requirement to keep every generated frame.

Professional continuity means the viewer perceives intent and a unified world, not that there are no cuts. A commercial can be flowing with six hard cuts; it can also feel broken with a single 30-second orbit. A high-quality ad is driven by product logic, hierarchy, causality and anticipation.

The film owns the shot plan. The shot plan owns the frames. Frames guide each generation. The editor owns the final rhythm. Never let a generator's default duration or spontaneous transition dictate the whole story.

**Primary rule:** generate only the amount of action needed for one intelligible beat. Edit the strongest interval. Use the unused frames as handles. Return to approved product truth whenever needed. Never accept a new design simply because the movement looks good.

### 1.2 What a premium product film is doing

| Stage | Viewer question | Picture grammar | Motion grammar | Sound grammar |
|---|---|---|---|---|
| Hook | What is this, and why look closer? | Shape, unusual detail, high contrast; product cue early | One clean directional change | A small distinctive product-related texture or transient |
| Establish | What is the actual object? | Reliable silhouette, color, scale and recognizable detail | Controlled settling or orbit | Stable room or material bed |
| Demonstrate | What is distinctive? | Real physical feature, material or function | One readable cause and consequence | Physically motivated Foley |
| Intensify | Why does it feel desirable? | Meaningful scale, light, surface, texture | Greatest change, only if tied to the product | Strongest timed accent, not constant impacts |
| Resolve | What should I remember? | Accurate fully readable hero and optional concise benefit | Reduce motion, hold identity | Decay, space, controlled finish |
| Close | What should I do next? | Optional separately composited brand/CTA | One subtle graphic motion or still | Quiet, deliberate exit |

Do not require every stage to be a separate shot. A single camera move can establish and demonstrate; a cut can establish an entire new perspective in one frame. Product benefit should emerge from physical evidence rather than decorative effects, unsupported claims or invented packaging.

### 1.3 Continuity is a set of different contracts

- **Identity continuity:** identical SKU, real geometry, typography, material and functional details. This is mandatory except where a deliberate SKU change is explicitly communicated.
- **State continuity:** cap open/closed, liquid level, wetness, droplets, component assembly, orientation, illumination status and damage. A new shot starts at the appropriate story state.
- **Spatial continuity:** consistent screen direction, relative position, relationship to the set and light, or a motivated spatial change.
- **Kinematic continuity:** for an uninterrupted action, position, movement direction, speed, rotation and physical response agree across the join.
- **Editorial continuity:** a new angle can be completely different, but attention, action, composition, palette and purpose transport the viewer naturally.
- **Temporal continuity:** time may compress in an ad, but a jump requires a visual reason. Never accidentally reset a pour or reattach a cap that was just removed.
- **Sonic continuity:** one coherent acoustic world, intentionally timed material events, no mysterious changes in the background and no duplicate attacks at each seam.
- **Brand continuity:** the same visual voice, typography hierarchy, treatment of logo, palette and premium restraint. A different lighting setup may still be brand-consistent.

### 1.4 Choose the join before generating

```mermaid
flowchart TD
    A[Plan next shot] --> B{Must camera/action appear uninterrupted?}
    B -->|Yes| C{Native compatible extension available?}
    C -->|Yes| D[Extend approved take; inspect full output]
    C -->|No| E[Approved shared anchor + motion continuation + seam QC]
    B -->|No| F{What carries attention?}
    F -->|Same event| G[Cut on action between independent shots]
    F -->|Same shape or direction| H[Graphic or motion match cut]
    F -->|Major world change| I[Motivated bridge or deliberate hard cut]
    F -->|Reveal complete| J[Approved hero and editorial lockup]
    D --> K{Identity and actual seam pass?}
    E --> K
    G --> K
    H --> K
    I --> K
    J --> K
    K -->|Yes| L[Edit, grade, design sound, final QC]
    K -->|No| M[Correct anchor, regenerate or redesign join]
    M --> A
```

**Decision:** If the story benefits from an obvious new angle, cut. If a seamless single-shot illusion matters, plan both boundary frames and the overlapping *motion state*. If the next world is deliberately different, use a meaningful transition, not arbitrary particle noise. If the product is wrong, never hide the error in a fast edit and call it resolved.

---

## 2. What Flow actually supports

### 2.1 The 10-second premise: verified model differences

Google Flow's official [model and feature documentation](https://support.google.com/flow/answer/16352836?hl=en), consulted in this research, distinguishes Google AI subscription status and model. As documented on the research date:

| Model or mode | Documented duration/control | Production consequence |
|---|---|---|
| Omni Flash 1.2, without Google AI subscription | 3–10 seconds | This directly fits the user's reported practical ceiling. |
| Omni Flash 1.2, with eligible Google AI Plus/Pro/Ultra subscription | 3–15 seconds | A longer source may be possible, but don't redesign the work around a feature you cannot access. |
| Omni Flash 1.2 Extend | Extension interval 3–10 seconds on eligible Google AI plans; web; up to three image references | Good candidate for a truly continuous action, if present in the user's account. |
| Veo 3.1 Lite | 4, 6 or 8 seconds for frame-conditioned generation; ingredients 8 seconds | Not a 10-second model; documentation does not list Extend support for Lite. |
| Frames mode | Model-specific first-frame / first-and-last-frame options | Control an opening and, where offered, the planned endpoint. |
| Ingredients mode | Reference conditioning, subject to the selected model | Use stable product references for independent angles and scenes. |

These are documentation claims, not a test of the user's current interface. Models, plan eligibility, regions, credits and features can change. Google AI subscription status is not a ChatGPT subscription. Confirm the model, duration, aspect ratio and available buttons before planning a particular workflow. If the interface only lets you generate 10 seconds and does not show Extend, the manual methods in this file still work. If source clips are shorter, design a smaller usable beat and more deliberate cuts.

**Do not confuse Flow, Gemini's consumer video experience and Vertex AI API.** Their duration limits and feature surfaces differ. The [October 2025 Google Veo/Flow launch article](https://blog.google/innovation-and-ai/products/veo-updates-flow/) historically described a Veo extension mechanism conditioned on the ending second and a longer narrative being assembled. That is useful precedent, not a promise that current Omni Flash has the same internal mechanism. Do not infer an undocumented conditioning window, exact deterministic endpoint or unlimited extensions.

### 2.2 Practical web workflow from Google Help

Use [Create videos in Flow](https://support.google.com/flow/answer/16353334) and [Edit and assemble videos in Flow](https://support.google.com/flow/answer/16935718?co=Desktop&hl=en) as current UI references.

- Select a supported model and output format. Before generating, decide whether the shot is text-driven, image/frames-driven or reference-driven.
- Where the Frames mode permits it, bring in the desired starting image and optionally an ending image. Describe **the physical movement connecting the two**, not merely the two still images.
- Open a selected video to inspect the actual take. At an approved time, pause and use the frame-saving action if available. The saved frame can be reused as a starting frame, ending frame or image reference depending on the available mode.
- If the take is a genuinely continuous action and Extend is enabled, use the extension control, choose the additional duration and describe the continuation. Use supported reference slots to reinforce identity when appropriate.
- Treat saved variants and history as separate versions; keep the approved original. Official help notes that other edit modes can be unavailable for an extended video. Do not depend on later insert/remove or camera adjustment being present for that version.
- Add clips to a scene using the applicable menu, rearrange them, trim ends, preview and download. This is convenient for rough assembly.
- For frame-accurate final edits, complex audio, masks, color management, captions and actual distribution versions, export the approved assets and edit in a capable NLE (nonlinear editor).

### 2.3 What not to assume

- A first-frame condition does not guarantee the entire product remains correct.
- First and last images do not guarantee every intermediate frame remains plausible.
- A prompt saying “seamless” is not verification of a seam.
- Saving a frame does not automatically save the motion vector, depth information, lens state, lighting rig or velocity.
- Use the duration the interface actually reports; an export may include original footage plus extension or a different timeline range. Inspect the file before concatenation.
- Source clip audio, where generated, may use inconsistent ambience or timing. It is an optional layer, not the master timeline.
- The label rendered by a model is not approved artwork, even if it looks plausible in a thumbnail.
- If two anchors require very complicated physics, multiple hard-to-control events or an extreme camera transform in one short clip, divide the event and cut.

### 2.4 Inside Flow: exact operational plan for the normal 30-second ad

This is a recommended implementation of the documented controls, not a live test of the user's account. First decide an edit, not a pile of generated clips.

1. **Project setup:** open one project for the product/campaign and name it clearly. Set 9:16 for Reels when appropriate, model and available generation duration. Retain all product reference images in this project (and an external master backup). Keep the product truth and world style distinct. Name or organize approved assets so the intended reference can be identified rather than accidentally using an arbitrary generation.
2. **Scene cards before motion:** create an ordered scene list: S01_Hook, S02_Hero, S03_Proof, S04_Climax, S05_End. Design one still or a compatible start/end pair for each card. Keep the 30-second still animatic outside the generator if the interface cannot time stills precisely.
3. **Generate independent scene footage:** choose Video → Frames for planned frame inputs, or Video → Ingredients for supported truth/world references. Add the appropriate assets and describe the action between frames. Use the selected duration (typically up to 10 seconds in this user's workflow); shorter supported durations may save unnecessary material, but prefer enough trim margin for the desired edited length. For a genuinely continuous next scene, save the actual preceding frame as the new first reference; use Extend if your subscription/model supports it. Recheck each shot before proceeding.
4. **Choose actual take:** open each generation, play it, inspect all important product details and candidate motion region. Pause on the actual usable endpoint and save it to the project if needed. For exact frame index use the exported original or a conformed copy. If a prior version is preferred, save that historical version into the project before assembling. Do not mix multiple wrong takes to hide identity errors.
5. **Scenebuilder:** use the clip's More → Add to Scene control, place approved clips in storyboard order, drag to rearrange, adjust the clip's head/tail handles to retain the intended interval, preview the whole sequence. The rough sequence should now match the target timing, not the raw generation duration.
6. **If the seam fails:** return to the specific generation and correct it; when appropriate create an independently designed matching angle or cut on action. Do not regenerate all five clips unnecessarily. Swap out the rejected take in the scene. Exact UI names and features vary with model/device; use the documented controls when available.
7. **Finalization:** download the scene for review. Export the individual accepted clips too if full quality/handles or a frame-accurate external edit is needed. Flow's documented Scenebuilder handles ordering, trimming, preview and downloading. This is not evidence of a full professional multitrack audio, dissolves, grading or compositing toolset. Use an editor for exact cuts, audio layering, overlays, color match, final 9:16 safe-area check and export if needed.

**Example target:** 30 seconds from five scene cards with 8 / 3 / 4 / 8 / 7 seconds of edited picture. Five 10-second sources leave 20 seconds of aggregate unused source footage before overlaps, retakes or changes. Each retained interval needs intentional selection; the 8-second shots have less margin than the 3–4-second shots. Do not just put five full clips in Scenebuilder and call the 50-second result complete.

### 2.5 Managing duration in Flow vs managing the edit

A generation request produces source. A Flow scene is a sequence of selected sources. A final advertising deliverable is a timed story. Those three durations may differ. Use the scene builder as the editable rough sequence. Maintain an external shot log with precise intended cut frames and verify the final export duration when the platform's trimming precision is insufficient. A 30-second story can use 3×10s on a tight budget, 4×10s trimmed to useful durations, or 5×10s cut to varied lengths. Choose based on actual actions and necessary handles, not a universal formula.

---

## 3. Continuity science

### 3.1 A matching image is only half a solution

Consider a bottle moving right. Its last visible position in clip A is the same as its first position in clip B. Yet in B the bottle briefly stops, then accelerates or turns left. A viewer sees a hitch despite the identical boundary pose.

Use these useful animation concepts:

- **C0-style visual continuity:** the value of the observable pose matches. The object, edges, position, orientation, reflections and background have no abrupt unexplained jump.
- **C1-style motion continuity:** the direction and apparent rate of change at the boundary also agree. The adjacent frames advance naturally in the same trajectory.
- **Acceleration/easing:** motion should not suddenly change its curvature or speed unless the story establishes an impact, braking force, intentional camera snap or mechanism. A nearly identical single frame cannot prove acceleration continuity.

They are conceptual analogues from mathematics and animation; not a guarantee that an AI video can be measured as a differentiable function. Assess a window of frames, not a still.

For a normalized object center use x = center_x / frame_width, y = center_y / frame_height. Track apparent scale using silhouette height / frame_height. Compare adjacent pose changes over three to six frames. If the last few outgoing positions are 0.48, 0.49, 0.50, the natural next positions might be 0.51, 0.52, 0.53, subject to the planned easing. A first incoming frame at 0.50 (same pose) may be repeated; a first frame at 0.51 with compatible rotation may produce a better edit. Checking x and y alone does not establish label or reflections are correct.

### 3.2 The boundary window

For each candidate join, identify:

| Item | Meaning |
|---|---|
| A_tail | Last 8–12 usable frames of outgoing clip A at target project frame rate |
| A_anchor | Approved actual source frame considered for reuse |
| B_head | First 8–12 usable frames of incoming clip B |
| B_anchor | Intended or actual incoming frame; may be A_anchor |
| Boundary intent | Continuous, action match, graphic match, occlusion, editorial cut, deliberate temporal jump |
| Motion signature | Screen-direction vector, angular direction, approximate speed, scale change and easing |
| State check | Cap, liquid, components, damage, operating state, set |
| Audio seam | Whether ambience, Foley or tonal layer crosses, ends or begins |
| Result | Pass, trim, regrade, small transform, regenerate, bridge or cut |

Look at the tails and heads together at full speed, at reduced speed, and frame by frame. A single beautiful image at the seam is insufficient if B drifts 0.3 seconds later. Check the middle and end of the entire take too.

### 3.3 Motion-phase matching

A spinning can might be in an exact same angle on two frames but rotating in opposite directions. An orbit has both camera position and target angle; a product can rotate while the camera remains still. These are visually different even with similar pose.

| Motion | Must preserve for continuous seam | Common failure | Remedy |
|---|---|---|---|
| Turntable rotation | axis, angular direction, approximate angular step and camera | rotation restarts, mirrored label, side changes | choose genuine matching phase, condition B on same clockwise/counterclockwise movement as viewed from specified perspective |
| Dolly-in | apparent product size trend, parallax, perspective and focal plane | sudden digital zoom or perspective flattening | constrain camera path, compare foreground and rear objects, cut if angle change is intentional |
| Pour | flow origin, stream shape, direction, gravity, liquid amount | stream teleports, cap reappears, glass level falls | preserve state, isolate pour in one take or cut to material detail |
| Splash | position of fluid mass, direction, impact surface | implausible new droplets or splash reverses | one causal beat per generation; edit during occlusion or cut to aftermath |
| Cap/closure | hinge or thread axis, part orientation, contact timing | cap shape/position changes | use physically accurate separate cap-off reference and single mechanism shot |
| Macro rack focus | focal plane progression and actual visible detail | random breathing, unexplained text distortion | separate focus and object movement, use more stable focal plan |
| Light sweep | direction, time, width and shape of highlight | highlight reset, light jumps to opposite side | maintain light story, cut on bright edge only when designed |
| Part explosion | part count, orientation, constraints, assembly sequence | newly invented component or swapped parts | use CAD/product diagram and actual part geometry; use 3D if technical accuracy requires it |

### 3.4 Designing intentional visual discontinuity

A new camera angle need not begin on the previous exact frame. A strong match can be based on a repeated circle, diagonal, surface color, gesture, or product silhouette in the same attention region. A viewer accepts a distinct view because it provides information. Do not try to make all shots look as if a single camera physically traveled through one impossible journey.

For common physical-product commercials, a modular sequence of 4–10 coherent angles is usually a controllable production strategy. If the aesthetic demands a one-shot spectacle, constrain it to a small number of related actions in one set, with a continuous trajectory. “More seamless” is not synonymous with “more premium.”

### 3.5 Composition and screen-space handoff

Use normalized coordinates across outputs rather than guessing pixel positions:

- Anchor the product's face in a clear attention zone; center or thirds depending on intended layout.
- If the next shot changes scale, preserve the most salient shape or line within roughly the same attention zone when appropriate.
- Keep the screen direction consistent across angle changes unless the cut explicitly reorients the world.
- Preserve the label orientation when the brand needs recognition.
- For a vertical 9:16 edit, assume potential platform UI overlays at the top and bottom; inspect the actual platform preview and version-specific safe areas instead of relying on a universal percentage.
- Negative space for overlays is a planned composition decision. Do not add captions because an editing preset has a template.

---

## 4. The frame and reference asset system

### 4.1 Four kinds of images, four responsibilities

| Type | Purpose | Creation | Reuse policy |
|---|---|---|---|
| **Truth reference (T)** | Product must look like the actual SKU | User-supplied product photographs, CAD/render, approved artwork | Reuse for all shots; do not overwrite with AI variants |
| **World reference (W)** | Brand visual system: set, palette, light, textures | Approved mood/studio frame, lighting reference, art direction | Reuse across compatible shots; distinguish real product reference from mood |
| **Design anchor (D)** | A planned pose/composition at a specific story state | Designed from T and W; approved before final video | Start/end for frames mode when supported; not every image is suitable for exact continuity |
| **Actual handoff anchor (H)** | An image from an accepted generated take at an exact source frame/time | Save or extract from actual footage | May become next start for continuous action, only if it passes fidelity gate |

The error is using the last generated frame as the new truth reference. Every generation may slightly distort the product. After several chains those distortions can become major. Keep the true asset locked. Use actual end frames as handoffs, not new canon. A useful workflow heuristic is to review against the master after every join and intentionally return to clean design anchors after two or three chained shots; it is not a measured universal limit.

### 4.2 Build a visual continuity bible

- **Identity:** SKU code, version, actual product dimensions/proportions, front/rear/left/right/three-quarter/top/bottom views (whatever supplied and relevant), authorized label artwork, legible details, packaging variant, color reference, materials and finish.
- **Mechanism:** validated moving parts and allowed states. Identify false visual features to avoid. If no technical drawing is available, do not fabricate internal components or functional claims.
- **World:** one chosen stage, horizon/pedestal, material surfaces, background treatment, reference palette, shadows, atmosphere, approved prop families, forbidden clutter.
- **Lighting:** key direction, broadness, relative fill, edge light, background brightness and color temperature *as creative targets*, not fabricated camera settings. Keep a reference still for critical reflection patterns on glass and metal.
- **Camera:** frame ratio; target height, angle and lens character; depth of field and horizon; movement path and screen direction; intent for how much product is visible. Approximate focal length is a planning parameter, not evidence of actual virtual optics.
- **Color:** specify neutral reference and target palette; document whether tint is lighting, product pigment or liquid color. Never change SKU color to make a seam smoother.
- **Motion:** product's resting axis and permitted motion; camera path; desired direction and easing; list of physically valid cause-and-effect events.
- **Typography:** approved logo files, type family, sizes and hierarchy, key claims/copy, brand lockup; prepare editorial overlays rather than trusting model-generated spelling.
- **Sound:** product material signatures, environment, density pattern, desired silence, optional original/licensed music tone; avoid multiple unrelated audio beds.
- **Output:** delivery 9:16 or 16:9, resolution, nominal timeline frame rate, durations, captions or no captions, end-card length, distribution platform.

### 4.3 Directory and naming

Use a predictable system even for a small film. Never overwrite accepted sources.

```text
campaign_slug/
  00_brief/
    brief.md
    product_truth_and_constraints.md
    creative_direction.md
  01_truth/
    T01_front.png
    T02_back.png
    T03_threequarter.png
    T04_cap_off.png
    label_approved.svg
  02_world/
    W01_stage_master.png
    W02_macro_lighting.png
    palette.md
  03_anchors/
    planned/D_S01_IN_v01.png
    planned/D_S01_OUT_v02.png
    actual/H_S01_T03_F0210.png
    contact_sheets/
  04_generations/
    S01_T01_raw.mp4
    S01_T02_raw.mp4
    S01_T03_raw.mp4
    S02_T01_raw.mp4
  05_edit/
    animatic/
    timeline/
    conformed/
    seam_tests/
  06_sound/
    ambience/
    original_foley/
    licensed_or_original_music/
    mix/
  07_delivery/
    campaign_30s_9x16_v01.mp4
  continuity_manifest.yaml
  shot_log.csv
  seam_log.csv
```

Use the actual 0-based source frame index after frame-rate conform where appropriate; keep a separate original timestamp if the source is variable-rate. Record the take, not only the shot ID. Always keep the raw source. Do not name an unapproved image APPROVED simply because it came from a reference generator.

### 4.4 Sample continuity manifest

This is original example data, not measured values or an existing product.

```yaml
project: fictional_fragrance_launch
truth_id: T01-T04
frame_rate: 30                  # chosen timeline fps; inspect source fps separately
aspect: "9:16"
world: W01
product:
  sku: FRG001
  body: clear rectangular bottle, rounded shoulders
  closure: charcoal cylindrical cap
  label: approved artwork composited in post when needed
  liquid: pale amber, fill below shoulder
  approved_states: [closed, cap_removed]
  prohibited: [new_logo, extra_port, changing_bottle_shape, incorrect_fill]
lighting:
  key: large soft source camera-left
  edge: narrow warm highlight camera-right
  backdrop: amber-black gradient
shots:
  - id: S01
    goal: silhouette reveal
    boundary_in: D_S01_IN_v01
    boundary_out_planned: D_S01_OUT_v01
    accepted_take: S01_T03
    handoff_if_required: H_S01_T03_F0210
    state_in: closed
    state_out: closed
    camera: slow lateral move right
    motion_out: rightward, decelerating gently
    reference_set: [T01, T03, W01]
    seam_to_next: graphic_match_to_bevel
    source_conform_in_frame: 30
    source_conform_out_exclusive: 180
  - id: S02
    goal: macro bevel
    state_in: closed
    state_out: closed
    start: D_S02_IN_v01
    end: D_S02_OUT_v01
    parent_handoff: null          # independent setup, not a forced chain
    reference_set: [T01, T03, W01]
    seam_from_previous: graphic_match_to_bevel
    camera: slow macro move right
quality:
  identity: required
  authorized_label: required
  continuity_log: required
  audio_master_timeline: required
```

In this example the optional H_S01_T03_F0210 is outside the selected interval ending at exclusive frame 180. It is **only a candidate** for a different continuous edit and must not be fed into S02 expecting the selected cut to match. This distinction is deliberate: candidate handoff anchors and actual final cut frames are not the same thing.

### 4.5 Anchor graph: not just a folder of images

```text
                T01..Tn  (product truth, never overwritten)
                    |
                W01..Wn  (approved world)
              /     |     \
          D01       D02    D03    (independent planned shots)
           |         |      |
         take A    take B  take C
           |
        H_A (actual usable frame from A)
           |
         A_ext or B_cont (continuous child; still checked against T)
           |
           +-- return to D03/T when a new angle is needed
```

An agent should be able to explain the relationship for every shot. A linear chain is useful for uninterrupted movement; a hub-and-spoke graph is more robust for multi-angle marketing. Most successful plans combine both: small chains inside one movement, independent modules between movements, master reset at final hero.

### 4.6 Prepare paired frames carefully

1. Approve the hero product still and all relevant truth views before animation.
2. Choose a path for the shot. Sketch the opening and intended end, including spatial relationship, angle, scale and product state.
3. Derive each pair from the same world; do not independently generate two beautiful stills from unrelated prompts.
4. Compare images side by side: geometry, lens character, label direction, key-light direction, background perspective and physically possible state transition.
5. Make reference slots count. When roles allow, favor the correct product view, the desired world or specific endpoint; don't flood the model with competing styles or SKUs.
6. Specify a single physically intelligible operation between them. The start and end should constrain that operation, not encourage teleporting from one visual world to another.
7. Generate multiple takes as needed, inspect them, record chosen source handles, and extract an **actual** endpoint if continuation depends on it.
8. Test incoming clip against both the actual endpoint and the master. Return to an approved independent setup if it fails.

Use a clean approved reference with no platform UI, progress bar, thumbnail overlay or video-player screenshot artifacts. If extraction is necessary, use a lossless frame from the actual video instead of a photographed screen; retain native orientation and aspect. Do not unnecessarily resize or add sharpening to a boundary image.

## 5. Eight production workflows

### Method 1 — Native extension: one continuous scene

**Use when:** the same bottle, camera, set and single causal movement must continue; Flow supports the extension mode for the active model/account.

1. Make a candidate first clip of at most 10 seconds. Use an approved starting composition. Ask for a movement that can continue beyond the clip, not a completed commercial that stops at the last frame.
2. Select a take whose end is valid and whose motion is coherent. If it fades to black, mutates, changes light direction or stops unintentionally, reselect or regenerate.
3. Extend that take using the official UI. In the prompt refer to continuing the already established physical motion. If supported, attach the relevant true asset reference. Keep composition, set and camera path coherent.
4. Inspect the actual extension transition and all new frames. Review original vs extended versions. Determine exactly what duration and original material are included in the output. Do not place the original clip followed by a full extended clip if the latter already contains the original.
5. Repeat only as needed, recheck product and motion each time, and keep an editor-friendly version. If drift increases, use an independent clean shot or cut rather than multiplying errors.

**Example:** first clip gently rotates the perfume bottle while a broad reflection travels across its glass. Next extension continues the same rotation from the actual end pose at approximately the same rate, then decelerates. A later cut to a separately designed hero ends the sequence.

**Benefit:** potentially easier continuation of the temporal world than a manually matched still.  
**Risk:** cumulative product drift, uncertain internal conditioning, unsupported controls, duplicate original footage, overly slow narrative.  
**Acceptance:** the actual output, not the word “extend,” passes identity and motion gates.

A theoretical 10 + 10 + 10 = 30 seconds of new contiguous material does not guarantee a specific Flow export length or model limit. Inspect actual duration and whether previously generated frames are included. If only 10-second sources are available and no extend option, use Method 2 or 3.

### Method 2 — Shared actual endpoint: A → B → C

**Use when:** a same-world, near-uninterrupted shot is desired, but native extension is unavailable.

```text
A raw:  [handle][validated motion ........ A*][optional tail]
                                              |
                                  extract actual A* frame
                                              |
B raw:                           [A*][motion continuation ........ B*]
                                     ^ remove repeated pose only if appropriate
                                                                  |
                                                        next actual handoff
```

1. Generate A with a stable action and adequate duration.
2. Scrub for the best *usable* frame. Do not automatically choose A's final file frame. A final frame may contain a generated fade, accidental mutation or a settled zero-velocity state. Choose the frame at the actual handoff phase.
3. Note at least the preceding six frames. Record the actual product state and direction/speed. Export the selected lossless frame (or Flow's frame-save function). Keep the preceding and optional trailing context for edit analysis.
4. Put that actual frame into B's supported beginning-frame control. If an ending control also exists and the pair is compatible, specify the planned next endpoint. Retain ground-truth references where the selected mode supports them.
5. Prompt B's action as continuation, including direction and rate relative to A's observed tail; no “introduction,” no second reveal, no sudden acceleration. Ask for the existing world and a single movement.
6. At assembly, locate A* and determine B's actual first usable moving frame. If B begins with a true duplicate pose, keep only one duplicate unless a momentary hold is intentional. If B contains several stationary frames, decide whether trimming is valid or B needs regeneration.
7. Compare the motion window. If velocity, reflections or product state disagree, reselect A* or generate a corrected B. If the angle change is useful, redesign as an editorial cut rather than pretending the seam is invisible.

**Important:** if A is retained through the exact A* source frame (inclusive), define its source out point as A* + 1 (exclusive). B begins at the first appropriate following motion frame; this may be frame 1 instead of 0 if frame 0 is identical. For independent editorial cuts, don't remove a frame blindly merely because a similar composition appears.

**Where it fails:** complex splashes, reflective rotating bottles, letters changing during movement, high-angular-velocity camera paths, or a generator repeatedly starting its motion from rest. A single frame cannot encode the prior movement. The remedy may be moving the join to a calmer phase or changing the workflow, not adding optical flow.

### Method 3 — Paired planned anchors: storyboard graph

**Use when:** each section has a different shot size or action, but all must look like the same product family and world; useful for most premium ads.

1. Storyboard the whole film, including every shot's opening and intended endpoint. Create a timed still animatic first.
2. Make all D_IN/D_OUT pairs from a common product truth set, not from random previously generated end frames.
3. Choose compatibility: if two frames need different sets, use two independent shot families; a model should not magically reconfigure the set.
4. Feed the pair to a compatible first/last-frame generator. Prompt the movement, lighting, physics and endpoint.
5. Review intermediate frames. If a clip nails both endpoints but morphs halfway, reject or simplify. Confirm whether endpoints appear exactly as provided or are approximate.
6. Edit the accepted source interval, not necessarily the intended design pair. If a true seamless linkage is desired, choose actual A* and validate B as Method 2.
7. Use the next approved pair for a fresh camera perspective. On every fresh setup preserve the master SKU, finish and creative direction.

**Benefit:** clearer global planning, independent corrections, manageable retakes and lower drift.  
**Risk:** anchors are visually attractive but physically incompatible; generator interpolates shape rather than animating camera.  
**Best for:** 15–90 second product stories with 4–12 modular shots, optional CGI inserts, repeatable campaign updates.

### Method 4 — Master-reference independent montage

**Use when:** many shots share product identity but the required view changes substantially: macro texture, wider hero, overhead arrangement, exploded view or feature demonstration.

- Every shot uses the appropriate original SKU view or render.
- World palette and visual language are consistent; if the lighting changes, motivate it as a new setup and match product color.
- Give each shot a separate action and composition. No attempt to force each end to be physically equal to the next start.
- Match eyeline-equivalent **object attention**, dominant shape, motion direction or narrative consequence. Cut on a visible highlight, fold, ripple or material detail.
- Finish from a deliberately approved hero, not the last frame inherited from several generations.

This method is often the safest for high-end product marketing. Accuracy of several independent views matters more than simulating an impossible single camera. For dense detail shots use a truthful reference appropriate to that side; a cropped frontal image alone does not establish backside topology.

### Method 5 — Previsualization motion guide and conventional hybrid

**Use when:** timing needs to be exact, product shape must be architecturally accurate, the camera travels through complex space, or multiple clips must share practical spatial geometry.

- Build a rough 3D blockout from user-approved geometry; use simple solid objects, camera, lights and keyframed motion. A photo-based animatic with controlled pan/scale is a lighter alternative.
- Time every shot and position independently before generative output.
- Export guide images at planned start/end and key points. Render a guide video if the chosen generation model explicitly accepts motion/video references. Do **not** assume Flow accepts guide video in every mode.
- Use compatible reference capabilities; otherwise take stills directly from the blockout. If real accuracy is non-negotiable, use the actual 3D product render in the finished composite and AI only for background/atmosphere or other noncritical elements.
- Keep one edit decision list for previsualization and final output. Replace rough sources with accepted clips, then make documented editorial revisions.
- Composite authorized logos or UI displays from approved materials. Reflections and shadows must still match; a flat pasted graphic may need tracking and perspective correction.

This borrows established VFX planning, not a requirement to own expensive 3D software. A rectangle animatic plus correct product photography can identify a timing problem before credits are spent.

### Method 6 — Editorial bridge and motivated occlusion

**Use when:** adjacent clips cannot match literally, but there is a common physical or graphic element.

- Choose a bridge that belongs to the product's world: a dark bottle flank crossing the frame, brushed metal reflection, a fabric fold, a liquid ribbon, a shadow or a large foreground fragment.
- Generate clip A to end as that object hides the part of the scene that would be discontinuous. Generate B independently beginning with a matching shape/color/direction partially obscuring the frame, then reveal its new state.
- Align the outgoing and incoming occlusion trajectories. Cut at the most completely masked moment, validate brightness and movement, and preserve the underlying product identity.
- Where useful, create a composited mask or wipe from real foreground movement rather than asking AI to reconstruct a complex transition in one generation.
- Prefer a hard concealed cut over a prolonged crossfade that produces two product silhouettes.

A bridge is not a magic escape from bad design. If two different perfume bottles appear after a dark wipe, the product is still wrong. Bridges should reveal a new piece of information or a motivated change in scale/state.

### Method 7 — One master take, multiple inserts

**Use when:** a long sequence should feel centered around one continuing hero action, but detailed shots require new generations.

- Create a strong main take (e.g., one controlled product rotation).
- Plan a cutaway to one or two independently generated macro inserts or features while the main action would be continuing offscreen.
- Return to a later time within the master take rather than restarting the rotation from the beginning. If the main take is not long enough, use an approved new master state or a valid extension, keeping the same physical logic.
- Track how much narrative time passed, not just source duration. A slow motion insert can be a deliberate time expansion, while a cut to an alternate angle can be simultaneous.
- Audio ambience or a single continuing material event can carry the master action across inserts.

Typical example: 0–3 hero silhouette rotates; 3–7 macro cap knurl; 7–10 return to hero at a later rotation phase. The continuity impression comes from an intentional return, not from literally adjoining frame pixels.

### Method 8 — Modular campaign assembly with a dependable end card

**Use when:** required outputs include 6, 10, 15, 30, 45 and 60-second versions, aspect ratios and languages.

1. Create modules with distinct communicative functions: hook, hero proof, detail, demonstration, climax and lockup.
2. Record which modules can be moved independently and which require stateful ordering. “Sealed cap → cap-off pour” cannot be reversed without a narrative reason.
3. Define an approved hero + logo graphic composition for each output ratio. If no reliable hero video take is available, use the accurate supplied still with restrained editorial motion; maintain legibility.
4. Build full and cutdown timelines from the same local assets. Rebalance subject visibility and timing for each format. Never just truncate a longer film before it reaches its payoff.
5. Build a common sonic palette, then remix for each duration. Keep the single product recognition event and the ending clear.

This is the commercial production answer to scaling length. More time allows more meaningful feature beats, not more random movements.

### 5.9 Method selection matrix

| Method | Seam meaning | Exact shared frame needed? | Main advantage | Main vulnerability |
|---|---|---|---|---|
| Native Extend | same uninterrupted action | handled by workflow, verify actual boundary | continuous context | feature access and drift |
| Manual actual-frame chain | same uninterrupted action | often yes, or adjacent pose | accessible with Frames mode | velocity reset |
| Paired storyboard | intentionally designed movement | within pair, not every intershot seam | art direction and planned motion | interpolated morphs |
| Independent montage | new angles in one product world | no | fidelity and editability | random-looking shot sequence |
| 3D/guide hybrid | planned path, exact object when rendered | reference-based | repeatability and spatial control | more prep, compatible tool requirements |
| Occlusion/bridge | concealed cut | matching foreground, not all pixels | motivated scale/world change | gimmick or bad product behind wipe |
| Master + inserts | return to ongoing action | no | editorial narrative time | incorrect return phase |
| Modular campaign | coherent story across edits | no | easy duration/ratio versions | unresolved state order |

---

## 6. Transitions and hard-cut grammar

**Source concept:** Adobe's [match-cut overview](https://www.adobe.com/creativecloud/video/post-production/cuts-in-film/match-cut.html) and [continuity editing overview](https://www.adobe.com/creativecloud/video/hub/ideas/what-is-continuity-editing-in-film.html) describe connecting shots by shared visual ideas/action and maintaining comprehensible screen relations. The following product-oriented construction is original synthesis.

### 6.1 Transition vocabulary

| Transition | How to design outgoing / incoming frames | Best use | Premium restraint / danger |
|---|---|---|---|
| Straight cut | End on an understood detail; begin with a revealing new view | product → real feature | invisible editorial effort; no need for decorative effects |
| Cut on action | End during the meaningful movement, incoming angle continues same phase | closure, pour, rotation | do not replay an impact twice or skip the contact event |
| Graphic match | align one shape, highlight, circle, diagonal or texture at same attention area | dial → circular macro, cap rim → specular edge | shape link carries story; don't morph unrelated products |
| Directional match | outgoing vector and incoming vector agree; camera feels motivated | lateral surface scan | a motion vector reversal is noticeable even if color matches |
| Occlusion cut | foreground crosses or darkness consumes frame; same movement opens B | macro → wide, studio → context | keep genuine spatial intent, don't mask inaccurate product |
| Reflection/light wipe | broad natural highlight covers transition; match brightness trajectory | gloss/metal/glass | avoid white flash on every shot and unreadable label |
| Whip/pan cut | camera blur near seam, both shots share directional blur | energetic sports/tech | no mandatory whip; blur cannot establish product truth |
| Material bridge | fluid, cream, fabric, ice, dust or light motivates connection | benefit or ingredient story | must be physically/narratively related; no generic smoke filler |
| J-cut | incoming audio starts before new image | anticipation or material transition | align semantic sound with upcoming action |
| L-cut | outgoing audio persists beyond image change | impact decay, continuing pour | do not accidentally imply a different wrong material or repeated event |
| Deliberate dissolve | brief overlap signals passage/time/soft chapter change | atmosphere, before/after chapter | two overlapping labels/objects look like a mistake |
| Hard reset | explicit new composition and quieter pacing | hero after climax | product and brand must still be accurate |
| Seamless loop | last motion continues into start, not just identical still | short product loop | maintain cyclic physics; do not reverse spills or shatters without deliberate abstraction |

### 6.2 Source handles for transitions

For a 10-second generation, avoid requiring the very first and very last frames to be the final edited ones. An example design target:

- 0–1 s: entry handle and stable initiation
- 1–7 s: main useful product action and chosen edit interval
- 7–9 s: resolving movement or optional continuation for next shot
- 9–10 s: tail margin

This is a planning template, not a claim Flow obeys it exactly. Use actual footage. If the important action is delayed to 8 seconds, adjust or regenerate rather than forcing an incorrect cut.

A transition may need source frames outside the chosen interval. Adobe's [clip handles guidance](https://helpx.adobe.com/uk/premiere/desktop/add-video-effects/apply-video-transitions/video-transitions-using-clip-handles.html) explains why extra source frames are required for transitions that span a cut. Without handles an editor may repeat endpoints or shorten the transition. A planned 10-frame centered dissolve might require approximately five unused frames on each side, depending on software alignment and settings. For hard cuts, handles help choose the best motion phase but aren't necessary for the cut itself.

### 6.3 Easing at boundaries

A product settling into a hero pose can ease toward zero velocity. A film segment intended to continue into another clip should instead have compatible boundary motion. The prompt “slow start and slow end” in every clip is a trap: it creates a repeating acceleration-stop cycle that makes a supposedly continuous orbit feel robotic.

Choose one of three motion endings explicitly:

- **Stop:** intentional settle, stable hero, time for legibility.
- **Carry:** non-zero motion, stable rate/direction compatible with next segment.
- **Impact:** change in speed/direction justified by contact/force; next shot represents its consequence.

### 6.4 A transition is also a semantic handoff

A product logo → metal reflection → precision machining is communicative. A product logo → arbitrary blue galaxy → exploding rocks may look impressive but does not necessarily establish product value. Every transition answers, “Why this beat next?” If that question has no clear answer, remove or replace it.

Use black only where the interruption is part of the story. Accidental one-frame black gaps, false fades, inappropriate motion blur and unexpected bright flashes are quality errors. Do not use dissolves to conceal a sudden change of product model.

---

## 7. The edit

### 7.1 Standardize the project before cutting

1. Choose intended delivery ratio and frame rate. A common design choice for new social ads is 25 or 30 fps; a 24 fps project can also be appropriate. The choice depends on source motion, platform and delivery requirements. Do not assume all Flow clips are delivered in any particular frame rate.
2. Inspect each export with the NLE/media inspector or tools such as ffprobe. Record codec, original resolution, duration, audio stream, timing, and frame-rate behavior. Variable-frame-rate timing needs special care; use actual timestamps or conform once to a constant-frame-rate edit copy while retaining source originals.
3. Avoid multiple generations of compressive re-encoding. Keep full-quality source files, edit proxies when appropriate, grade once and export final deliverables at the desired specification.
4. If different resolutions or aspects appear, intentionally reframe. Do not stretch the object. Evaluate logo size and safe areas for all crops.
5. Preserve metadata and source identity. If you create a conformed 30fps edit copy, frame 210 in that copy may not be original frame 210 in a 24fps source; record which file and coordinate system is being used.

Illustrative metadata command for a user-owned/generated file:

```bash
ffprobe -v error -show_entries stream=index,codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,time_base,duration,nb_frames -show_entries format=duration -of json S01_T03_raw.mp4
```

Note: metadata fields can be unavailable, estimated, or differ from actual decoded counts. Use NLE frame count or ffprobe counting when exact frame duration matters.

For an already-conformed constant-rate edit copy, extracting 0-based frame 210 losslessly:

```bash
ffmpeg -i S01_T03_edit30.mp4 -vf "select=eq(n\\,210)" -frames:v 1 H_S01_T03_F0210.png
```

This selects a decoded frame index, not an arbitrary rounded timestamp. Verify the output, file orientation and index. Never extract from a video you do not have authorization to access. These are visual frame-management examples, not music download/manipulation instructions.

### 7.2 Frame math and edit decision list

At 30 fps:

- 1 frame = 33.333… ms.
- 300 frames = 10 seconds.
- 900 frames = 30 seconds.
- 1,350 frames = 45 seconds.
- 1,800 frames = 60 seconds.

At 24 fps, 1 frame = 41.666… ms, 30 seconds = 720 frames. At 25 fps, 1 frame = 40 ms, 30 seconds = 750 frames. At fractional rates use the actual rational rate and appropriate timecode convention rather than treating 29.97 as exactly 30. Timecode and elapsed time are related but not universally identical. “Every millisecond” is not a physically meaningful independent visual observation rate for such footage; describe frame-level changes and use audio sample timing when appropriate.

Use inclusive in, exclusive out: selected length = out − in. A clip cut from frame 30 through frame 179 is represented [30,180), 150 frames = 5 seconds at 30 fps. A cut point at timeline 150 means the next shot begins on frame 150; the outgoing visible last frame is 149.

Here are suggested EDL fields:

```csv
shot,take,source_file,source_fps,project_fps,src_in,src_out_excl,timeline_in,timeline_out_excl,join_type,approved_anchor,state,notes
S01,T03,S01_T03_edit30.mp4,30,30,30,180,0,150,graphic_match,D_S01_OUT_v01,closed,keep real bevel
S02,T02,S02_T02_edit30.mp4,30,30,30,210,150,330,hard_cut,D_S02_OUT_v01,closed,macro detail
```

Values are illustrative. Distinguish visually intended anchors from actual frames and note any speed effects. When a shot has been retimed, source-range length need not equal timeline length. A transition overlap may change the relation between total source-used length and final timeline length. Measure the finished timeline, not sums of generation durations. In the blueprints below there is no video overlap unless explicitly described.

### 7.3 Four-pass edit method

**Pass 1: story first.** Rough animatic at target duration. Does a person unfamiliar with the product understand the category, hero, one real feature/benefit and brand? If the answer is no, do not spend the next pass polishing transitions.

**Pass 2: action and frame joins.** Pick source intervals by actual movement. Use beat markers and the seam log. Try a straight cut before an effect. Evaluate in motion at intended speed. Recheck first, mid and last frames.

**Pass 3: visual match and graphics.** Grade one shot against the next with the approved product-color reference. Fix exposure, white balance, contrast and selective hue for plausible continuity. Track graphic overlays if necessary. Check actual logo and label at viewing size. If the object geometry or light direction is fundamentally inconsistent, color grading cannot repair it.

**Pass 4: sound and final quality.** Create a continuous acoustic environment, position timed Foley, resolve ending, and watch both silent and with sound. Deliver distribution variants with consistent framing and actual export-duration verification.

### 7.4 Color and light consistency

Do not judge only from a screenshot or from a display on automatic brightness. In an appropriate NLE use reference stills and available scopes alongside visual review (waveform for luminance, RGB parade for channel balance, vectorscope for chroma). Think in terms of perceptual consistency, not identical histograms.

- If A ends with a large soft light reflected on the left and B begins under a narrow hard light on the right, decide whether that is an intentional independent setup. For a continuous seam regenerate or relight rather than forcing it.
- Avoid changes in material identity: grey matte polymer becoming glossy black glass, brushed metal losing its grain, translucent liquid becoming opaque paint.
- Match background color and black floor when appropriate. Preserve contrast so a dark product does not disappear.
- Keep primary brand colors aligned to supplied approved art; do not use numeric colors from random web images as product truth.
- Highlight reflections move with camera and surface orientation. A pasted fixed reflection can signal the fake geometry even if color matches.
- The label should retain appropriate perspective, texture and reflection. Replacing it with flat text may be useful as an editorial end card; when placed on the product itself, proper surface tracking/compositing and actual artwork are required.

### 7.5 Retime with restraint

A slight speed adjustment can align two compatible motions, provided a careful frame-by-frame check passes. Time interpolation modes in an editor include frame duplication/sampling, blending, and optical-flow estimation (see Adobe's [time interpolation reference](https://helpx.adobe.com/nz/premiere/desktop/edit-projects/change-clip-speed/apply-time-interpolation-methods-to-adjust-clip-speed.html)). Optical flow estimates motion; it does not know actual product geometry. It may introduce warped logos, double edges, distorted droplets, smeared reflections or impossible in-between parts.

Start with no retime. Test modest adjustments, compare at normal speed and frame by frame. Larger speed changes, motion reversal or missing frames in a complex macro may be better solved by a fresh take, a purposefully different shot angle or 3D source. Reverse playback only for motion that is actually reversible or a deliberately surreal effect; don't present an un-pour or reassembled shattered product as realistic physics unless the storytelling explicitly intends that stylization.

### 7.6 Captions and graphic continuity

Captions are not mandatory for product-only films. Silent viewing must still allow recognition and basic comprehension. Add copy where it gives information the imagery cannot: a truthful product name, verified feature, campaign statement, required disclosure or necessary CTA. Keep it concise and designed into the frame. If no voiceover, captions should not be a redundant description of all visible action.

Use editorial typography, not model-generated text embedded into every generation. Match any text animation to the same rhythm, anchor position and typographic hierarchy. Avoid a new font, size or arbitrary card at each 10-second boundary. A product shot without text can be the correct choice.

---

## 8. Sound continuity

**Research limitation:** sound recommendations here are original. Written studio acknowledgements are labeled as such. No specific protected source music is reproduced, transcribed or fetched; no source sound was independently heard in this new research.

### 8.1 The continuous sound-world method

Generate/select visuals first, establish an edit and then construct the audio as a timeline in its own right. Audio continuity is especially effective at hiding *editorial cuts*, not at making broken product geometry acceptable.

Layers:

1. **Environment:** continuous light studio room, subtle mechanical space, wind, air, low natural texture or intentionally near silence. It ties the places together when appropriate.
2. **Movement Foley:** object-specific friction, cap thread, sprayer click, fabric tension, metal contact, airflow, water pour or believable material detail.
3. **Material events:** individual attacks and tails synchronized to actual visual contact, release, rupture or settling. Distinguish thin water, thick cream, dry powder, stiff metal and soft fabric.
4. **Designed transitions:** original subtle airy movement, filtered texture or accent when the picture motivates it. Use sparingly.
5. **Optional music:** original or appropriately licensed, selected for pace, tonality and space. It is not required for a premium ad.
6. **Voice and captions:** optional; do not force them into a product-only aesthetic. Avoid unsupported claims. If spoken copy is used, preserve intelligibility and deliberate pauses.

### 8.2 Why separate clips often sound fragmented

AI may create a different “room” in each clip. Raw clips can have arbitrary starting/ending sound, unrelated music, cut-off decays or duplicate Foley attacks. Simply butting their audio together at picture boundaries may produce clicks, abruptly changing hiss, or a 30-second montage of separate 10-second sonic intros. Do not assume a source audio track exists or has an appropriate license. Use user-provided/authorized or original sound materials only.

- Isolate acceptable event Foley from variable room sound if technically possible and authorized.
- Build one continuous bed across the commercial, varying intentionally with chapters rather than generation edges.
- Align key events to the visual frame of contact. Audition by ear and use waveform markers; exact audio sample timing can be much finer than video frames.
- A short gain fade can avoid a discontinuity click on a cut waveform. Longer overlaps suit ambience; tailor by ear rather than forcing every cut to the same fade.
- If one impact is shown in two camera angles, it is generally still one impact sound.
- Use a single end accent or quiet resolution. Do not restart music or repeatedly add a bass hit at each shot.
- Keep original Foley clean and spacious; premium often means one convincing sound in the foreground rather than many layers at high volume.

### 8.3 J and L cuts for product films

Adobe documents these split edits in [J-cut and L-cut guidance](https://helpx.adobe.com/premiere/desktop/edit-projects/trim-clips/perform-j-cuts-and-l-cuts.html). Original product applications:

| Transition | Picture | Sound | Effect |
|---|---|---|---|
| J-prelap | bottle silhouette, then macro mist | soft forthcoming air begins just before macro | viewer anticipates material change |
| L-tail | close-up click cuts to product hero | the click's short natural decay continues | a real single event ties angles together |
| Ambience bridge | macro → wide | same quiet studio layer persists | angles feel part of one set |
| Planned contrast | fluid climax → static hero | reduce density, keep small residual tail | luxurious release and readable brand |
| Silence-led cut | black/near-black detail → reveal | moment of near silence, then restrained event | creates expectation without generic whoosh |

Start these moves in the edit, not necessarily inside generated clips. Example at a cut at 5.000 s: a soft transport sound may start around 4.8 s, a meaningful physical snap may occur at 5.1 s if that is the actual contact frame. Those values are design examples, not timing requirements or source observations.

### 8.4 Sonic direction for categories

| Product | Original sound vocabulary | Avoid |
|---|---|---|
| Fine fragrance | fine atomizer, dry cap contact, light air, delicate glass/set resonance | giant explosions, water splash that implies wrong substance |
| Premium beverage | sealed tab's opening, thin stream, fine bubbles, glass contact | looping identical fizzy attack on every clip |
| Skincare | pump travel, quiet cream spread, smooth surface contact | thick liquid that sounds like breaking glass |
| Headphones or small tech | small tactile mechanical click, precise controlled movement, low clean air | fictitious electrical storms or sound implying unsupported feature |
| Coffee/chocolate | granular grind or dry crack, dense pour, soft physical contact | treating soft/viscous texture as metallic |
| Watch/jewelry | small true mechanism motion if appropriate, fabric/set contact, very sparse designed tone | constant ticking unless the actual product warrants it |
| Footwear | material flex, rubber contact, textile friction, controlled air | generic sports impacts disconnected from product action |

At the final export check peaks, loudness and balance against the actual destination specifications; don't blindly adopt a single web loudness number across all channels. Review on headphones and typical phone playback, including mono compatibility where relevant. The ad should still communicate visually when muted.

## 9. Three complete commercial blueprints

All three are original hypothetical plans, not reconstructions of a source film or actual generated results. Each assumes 10 seconds of source generation per moving take, a 30 fps conform, zero video overlap for the frame arithmetic, and a separately built final title where present. The source in/out values are planning targets to be replaced based on actual footage. Generate alternates only where needed. A still hold can be made from approved art rather than consuming a video-generation request.

### 9.1 30-second premium fragrance — glass, reflection and air

**Idea:** an object is revealed by how light travels through it. The air around the product becomes a sensory metaphor for fragrance. No people, hand or character; no health/longevity claims. The product's truth references show an upright clear rectangular bottle, a charcoal cap and pale amber liquid. Shoot it as sculpture rather than clutter. Use a warm amber-black world, a broad soft left key and slender right edge light. Glass refraction must be consistent with its shape. Feel: intimate, precise, restrained and warm.

**Source requirements:** 5 selected ten-second generations + one 2-second editorial hero; raw selected source total 50 seconds, final generated-video selected material 28 seconds plus 2 seconds hero. Other takes may increase cost and source footage. 900 timeline frames.

| Shot | Timeline seconds / frames [in,out) | Source frame target, 30 fps | Actual action and angle | Frame handoff |
|---|---|---|---|---|
| S01 | 0–5 / [0,150) | [30,180) | Near-black low three-quarter full silhouette, light reveals left edge as camera drifts right. Product becomes identifiable by the end of this beat. | D01_OUT focuses on diagonal glass bevel near center-left; next macro begins with same diagonal; cut, not literal position match. |
| S02 | 5–11 / [150,330) | [30,210) | Extreme macro of that real bevel, slow rightward lateral motion, controlled refraction and surface clarity. | D02_OUT is a bright broad diagonal; S03 begins on cap contour carrying the same light direction. |
| S03 | 11–17 / [330,510) | [30,210) | Medium macro on actual cap: a narrow highlight crosses textured surface. Small camera roll only if believable. Cap remains closed. | Cut from round top/edge to rounded glass/liquid contour; preserve closed state. |
| S04 | 17–23 / [510,690) | [30,210) | Three-quarter side angle showing glass and actual amber liquid. Controlled light movement, faint abstract air or mist behind bottle rather than impossible self-spray. | D04_OUT foreground glass flank or shadow moves right; S05 starts with a related dark edge then reveals upright bottle. |
| S05 | 23–28 / [690,840) | [30,180) | Stable wide hero, product facing viewer, motion gently settles. Accurate brand art visible or prepared for post. H05 candidate from final accepted hero pose. | If editorial still is genuinely the same pose, align to actual cut frame and retain slow-motion settling only if appropriate; otherwise intentional graphic lockup cut at 28s. |
| G06 | 28–30 / [840,900) | editorial still, 60 frames | Approved hero and clean brand/product name, optional one legitimate campaign line. | Purposefully held, not an accidental motion freeze. |

**Exact generation plan:** D01_IN and D01_OUT share the same stage and capped product. Repeat T01/T03/W01 for S02 with a validated macro reference; S03 uses a true cap image; S04 uses a side view and accurate liquid level; S05 returns to T01 and clean W01. The planned anchors are independent setups, so no need to continually use the final frame of S01 as S02's first frame. For a deliberate hidden join between S04 and S05, create comparable dark occluding edges and evaluate the actual frame motion. Otherwise use a controlled straight cut. Five clips × 10 sec = 50 sec selected raw generation; 5+6+6+6+5+2 = 30 sec final. The desired 10-second clips need not contain perfect six-second runs on first attempt.

**Sound cue sheet (original):**

| Time | Direction |
|---|---|
| 0–5 | a restrained airy/quiet studio bed begins; visual edge reveal may have a subtle surface-related accent, not a slam |
| 4.8–5.2 | small incoming glass or air texture anticipates macro; maintain bed across visual cut |
| 5–11 | close material space, very light dry/glass resonance; let viewer experience texture |
| 11–17 | slightly more focused tactile sound at cap highlight; no physical click if cap is never moved |
| 17–23 | thin drifting air behind glass, no fake liquid impact; reduce competing layers |
| 23–28 | movement and sound ease together, hero comes to rest |
| 28–30 | quiet editorial lockup, optional original small resolving texture if appropriate, end with clean natural decay |

**QC:** cap stays closed and correctly shaped throughout; liquid level stable; no invented typography; bottle width/shoulder shape correct; highlights physically consistent by setup; amber remains nuanced rather than fire-orange; final hero text readable. No need for a dissolving transition between every source clip. Brand recognition must come before final title.

### 9.2 45-second beverage — sealed can to refreshment and return

**Idea:** one coherent cold material story. Cool teal-blue environment with restrained complementary citrus/amber accents. Use one actual beverage can with approved art, actual opening mechanism and liquid color. A hero can starts sealed; later an open can appears after a deliberate edit, not a mysterious morph. Pour shown without hands through a feasible staged support/composite. If mechanism cannot be truthfully animated, cut directly from sealed detail to a clearly different opened product state; the viewer infers the omitted action. Do not hallucinate a person or unsupported ingredients.

Seven 10s motion sources (70s raw selected source), plus a four-second hero lockup. 1,350 frames total.

| Shot | Timeline s / frames | Source target | Visual/action intention | Join logic |
|---|---|---|---|---|
| S01 | 0–5 / [0,150) | [30,180) | Extreme condensation detail; a small highlight moves down actual cold can surface. | Same droplet/barrel curve into S02. |
| S02 | 5–10 / [150,300) | [30,180) | Medium three-quarter sealed can, crisp silhouette, teal stage. Actual label art. | Shape and story cut to opening. |
| S03 | 10–16 / [300,480) | [30,210) | Tight accurate tab/top setup; open state or a validated mechanism actuation. | End on unmistakably open top, use correctly timed sound; don't introduce duplicate pop in S04. |
| S04 | 16–22 / [480,660) | [30,210) | Macro angled pour begins; stream has a single plausible origin, open can or source off-frame. | Cut on action to S05, track continuous temporal phase and liquid state. |
| S05 | 22–28 / [660,840) | [30,210) | Low-angle glass detail; same visually consistent thin beverage stream entering and rising. | Stream resolves; cut to settled bubbles. |
| S06 | 28–34 / [840,1020) | [30,210) | Close detail of real carbonation or material effect if beverage has it; controlled backlight catches glass. | Bubbles/round highlight match can curve. |
| S07 | 34–41 / [1020,1230) | [30,240) | Wide hero, opened can and filled glass in coherent stage; slight settling camera. | Approved end composition or deliberate hero lockup. |
| G08 | 41–45 / [1230,1350) | 120 editorial frames | Clear pack and brand recognition, one truthful copy phrase if desired. | Held hero, no unnecessary motion. |

**Key continuity challenge:** S04 and S05 may look like the same pour from different angles. Since the angle changes, do not feed S04's last still into S05 and force it to morph into a new camera setup. Instead use independently designed paired anchors at comparable phases of the pour, maintain source and destination positions and glass fill level, and cut while the stream is passing an analogous location. If B restarts pouring into an empty glass, select a later part or regenerate. If exact physics is critical, create one actual 3D or practical pour and use AI only for noncritical environment as appropriate.

**Original audio:** 0–10 thin cold airy ambience and occasional faint droplet texture; 10–16 one accurately timed opening attack only if the act is visible; 16–28 one continuing liquid pour layer, with perspective variations rather than repeated starts, tail crosses angle cut; 28–34 fine carbonation if real; 34–45 sparse calm hero bed and end decay. No mandatory music. A real product shouldn't appear to operate in ways unsupported by its design.

**QC:** sealed → opened → pour → filled glass chronology, same can artwork and proportions, condensation behavior, true beverage appearance, no unapproved characters or text, physical relation of can/glass visually plausible. Product must not spontaneously become a different can after a splash.

### 9.3 60-second precision technology — product, detail, function, resolution

**Idea:** modular engineered-object story. Use fictional premium over-ear headphones, actual validated exterior reference geometry for the intended SKU and supplied material art. Pale neutral stage, soft key, controlled edge, matte materials with distinct texture. The film communicates design precision; actual feature claims must be supplied and verified. No people, ears or lifestyle montage. Do not invent an internal driver or exploded technical diagram if the correct model data is unavailable.

Ten 10-second moving takes (100s raw selected generation), plus three seconds editorial lockup. 1,800 frames.

| Shot | Timeline s / frames | Source target | Visual/action design | Link |
|---|---|---|---|---|
| S01 | 0–5 / [0,150) | [30,180) | Near edge-on silhouette against pale grey, slow orbit with broad soft shadow. | Arc shape. |
| S02 | 5–11 / [150,330) | [30,210) | Front three-quarter whole product; recognize geometry, consistent earcups and headband. | Graphic match earcup ellipse. |
| S03 | 11–17 / [330,510) | [30,210) | Macro padding seam, soft material response to light; no unrealistic deformation. | Surface-to-surface. |
| S04 | 17–23 / [510,690) | [30,210) | Macro outer shell, true perforations or markings; shallow controlled depth. | Directional light match. |
| S05 | 23–29 / [690,870) | [30,210) | Actual hinge detail; show real axis and small movement only if validated. | Cut on correct final orientation. |
| S06 | 29–35 / [870,1050) | [30,210) | Wider side view of same product, showing the completed orientation. | Keep state; if S05 had no actuation, S06 must not imply it occurred. |
| S07 | 35–41 / [1050,1230) | [30,210) | Actual verified control detail or clean second surface macro; no fictional UI. | Align shape or camera move. |
| S08 | 41–47 / [1230,1410) | [30,210) | Top-down controlled rotate or lighting scan; clear arc and symmetry. | Calm movement into hero chapter. |
| S09 | 47–53 / [1410,1590) | [30,210) | Rear three-quarter angle; alternate finish only if the same SKU appearance is verified. | Correct continuous or intentionally cut motion. |
| S10 | 53–57 / [1590,1710) | [30,150) | Crisp front hero with slow deliberate settle, generous copy space. | Hero to separately composited graphic. |
| G11 | 57–60 / [1710,1800) | 90 editorial frames | Approved product name, optional authorized feature/copy and brand art. | Legibility and quiet. |

The S05/S06 relationship is Method 3 plus cut-on-action: two separate shots from same truth geometry, coherent hinge state. For true same-camera continuity in S08/S09, generate a single animation or a native extension *instead of* planning an impossible camera teleport. For commercial clarity an intentional new angle is normally safer here.

**Original sound trajectory:** initial soft precise air; padding macro very low friction; small mechanical sound only if mechanism visibly moves; clean stable environment through the chapters; one characterful accent around the strongest verified feature; resolve quietly for final seven seconds. No fake sound suggesting an active feature that does not exist. One continuous acoustic identity across all frames, not ten separate sound intros.

**Cut-down strategy:** 30s: retain S01 short, S02, one surface detail, one verified feature, S10 and G11 with new durations. 15s: hook, full product, verified feature, hero. 6s: recognizable silhouette/feature and readable end card. These are new edits, not arbitrary amputations. Create a separate timeline and audio plan for each.

### 9.4 A same-camera 30-second illusion on a 10-second limit

If the real creative need is “it must look like one long take,” choose a short controlled continuous action rather than the above montage.

| Action | Potential source | Seam choice |
|---|---|---|
| 0–8s | A: slow orbit of one bottle, constant direction | choose usable actual A* near end of retained movement |
| 8–16s | B: same setup/rotation, condition on A* | trim a true repeated first pose if present, preserve velocity; inspect label every few frames |
| 16–24s | C: continuation, same set and orbit phase | native extension where supported or C conditioned on actual B* |
| 24–30s | D: final movement and deliberate 2s settle | slow down only near the actual end; keep brand and liquid state |

Four 10-second sources allow buffer. This is an edit target, not a tested four-clip result. At 30 fps the proposed segments contain 240+240+240+180 = 900 frames. If using native extension, total clip accounting depends on actual file assembly and supported limits. If manual chain failure persists, decide whether cutaways or separate same-world setups produce a more premium result than insisting on continuous orbit.

---

## 10. AI generation prompt modules

These are original templates. Replace placeholders with verified product truth and actual handoff observations; avoid pretending that the model accepts every control, duration or negative-prompt feature. Choose available reference inputs in the interface. Concise specific physical direction is preferable to a huge list of conflicting cinematic adjectives.

### 10.1 Paired anchors for an independent product shot

```text
Purpose: [one visual idea about the real product].
Reference identity: use only the supplied product and appropriate true view.
Maintain exact body proportions, closure, surface finish, packaging state and
authorized brand artwork; do not introduce new graphics or features.
Set: [world, background, physical surface, palette].
Lighting: [key direction/broadness], [edge/fill], same material response.
Start: supplied D_IN shows [pose, crop, state].
End: supplied D_OUT shows [compatible pose, state, same physical object].
Motion: [one camera/object/material action] along [direction and axis].
Use plausible continuous movement; [carry / settle / motivated impact] at end.
Shot size and focal character: [macro / medium / whole], [focus intent].
No people, hands, unrelated props, unapproved overlays or abrupt fades.
Keep the object and its actual details readable in motion.
Generate within available clip duration; do not add an unrelated intro/outro.
```

### 10.2 Manual continuation from actual frame

```text
Continue the same physical shot from the supplied actual frame H_[shot/take/frame].
The product is currently [orientation, cap/liquid/part state].
Observed outgoing motion: [screen direction], [rotation axis/direction],
[approximate apparent speed and easing], with [lighting/reflection movement].
Maintain the same SKU geometry, surface, scene arrangement, camera perspective,
palette, light direction and gravity.
Advance immediately from this existing motion; do not restart the reveal,
briefly stop without reason, reset the pose, reverse rotation or change scale
unmotivated. [Describe 1 compatible next action].
End with [carry on same trajectory / intentional gentle settle].
No new object, people, extra logo, transition effect or generated end card.
```

If A actually stopped and B is designed to restart, adjust the template; a planned stop may be correct. Do not describe contradictory instructions (e.g. move left and continue right).

### 10.3 Native Extend prompt

```text
Continue the existing shot and motion, retaining the same product and set.
The current camera is already [actual direction/path]; continue at a compatible
rate and keep the same relation of product to camera.
Maintain [critical product state and finish] and [key light/reflection].
The next part shows [one meaningful progression].
[Keep carrying motion for another extension OR gradually settle near end.]
Do not introduce a new opening, unrelated cut, fresh object or typography.
```

Use compatible reference image slots if present. Check actual export instead of assuming the endpoint is exact.

### 10.4 Match-cut independent shot

```text
A new [camera view] of the same product from the approved truth reference.
Opening attention anchor: [circle/diagonal/edge/highlight] at [screen zone],
visually relating to the previous shot but clearly a new scale or perspective.
Keep [product state], [palette and lighting family].
Show [single new detail or benefit]; movement [direction], modest and coherent.
End on a readable pose for the next planned cut; no generated transition.
```

### 10.5 Occlusion bridge

```text
Generate a plausible [foreground edge / shadow / material] associated with this
product, moving [direction] across the camera as the shot progresses.
The dark/bright edge briefly fills the important continuity area near the edit.
Keep actual product identity before/after it; one coherent direction and
surface response. No arbitrary flash, explosions or morphing packaging.
```

Create the incoming shot separately, with matching foreground direction and approximate color/shape, then compare the actual candidate cut frames. If the bridge does not fully hide the relevant jump, use an editorial cut.

### 10.6 Product heroic lockup

```text
One accurate [product] in [approved world], readable front or three-quarter.
Composition leaves intentional clear space for editorial typography if needed.
Restrained camera settle, stable product geometry, correct label and finish.
No new written copy, additional SKU, model-created logo, unwanted fade or
busy background motion. End with a calm stable pose and suitable hold.
```

### 10.7 Corrective prompt after a seam failure

```text
Revise this individual shot, not the whole film.
Rejected issue: [specific visible defect, actual source frame/time].
Required continuity: [product detail], [state], [direction and pose].
Use the approved original [T_ID] and compatible [D_ID or H_ID].
Simpler action: [reduce to one motion or shorter useful beat].
Preserve [world/light]. Do not introduce a replacement design or repeated intro.
The editor will use a [continuous / hard / match] cut at [planned action phase].
```

Never simply add “ultra-realistic, high quality, cinematic, seamless” as remediation. Diagnose what changed and control that variable. If the model cannot produce a truthful mechanism, use an approved render, practical insert or simpler demonstration.

## 11. Professional production cases

These are evidence-labeled, not invented frame-by-frame descriptions. Written sources establish a reported workflow; previously sampled picture observations are identified as such. Mixed/human-led cases below are used **only for their technical methods**, not as recommendations to introduce people into product-only work. The linked works are existing references, not assets to recreate.

### Case 1 — ANTIПА by 9g: plan endpoint pairs before motion

[Project case](https://map9g.com/en/cases/ai-antipa/) — previous volume V5, visual samples around 0, 8, 12 and 16 seconds plus production description.

**Evidence:** roughly 19-second vertical AI fragrance/product film. The studio's reported process included a seven-shot storyboard with separate starting and ending compositions. True product references and aesthetic direction served different roles. Earlier visual sampling supported the presence of a coherent warm-toned product world and final red monogram; a finger was present/planned in a source shot. Exact cut boundaries, fps, camera settings and soundtrack are not verified.

**Lesson:** anchor planning can support a film whose duration exceeds a single generation and whose shots differ in scale. Use true product references, distinguish cap-on/cap-off states, preplan each shot's endpoint, and keep a brand-compatible world. For the strict product-only workflow replace any hand-specific act with accurate product motion or an independent revealed state. Do not inherit the exact campaign design.

### Case 2 — Morax Carried: time the edit before generating

[Studio production case](https://www.moraxphotography.com/ai-product-ad-london) — written studio process; AI/hybrid with people, applicable editorial technique only.

**Evidence:** Morax describes blocking 27 shots in Blender across three planned motion sequences of 10, 12 and 10 seconds. It used catalogue product imagery plus character sheets and a camera/timing guide in a compatible Seedance workflow. A second take and macro retake raised generated material above the 30-second final edit. The studio used the same edit list for animatic and generated sources, and checked bag details against catalogue pictures. Their detailed edit includes very short panels and cuts. These timings are source-specific, not mandatory for premium product-only ads.

**Lesson:** a finished 30-second piece may contain fewer or far more than three scenes even when generation units are roughly 10 seconds. Direct only the material a particular shot requires; block out timing first; pull the best moments from different takes. Use product photography itself for an accurate pack/graphic view. Transfer the previsualization and EDL logic, not the people or aesthetic. Flow's supported inputs may differ from Seedance; use reference stills where motion-guide video is unsupported.

### Case 3 — OHMAI AI device, Liandan: master multi-angle reference

[Studio case](https://liandankeji.com/work/projects/p029/index.en.html) — written creator account; mixed human/product ad.

The studio reports using client drawings and renders to establish consistent views of a modular device across more than twenty shots, including checks and manual corrections to its blue clip, vents, logo and screen. Storyboards aligned visual and voice elements under a common shot numbering system.

**Lesson:** a chain of generated frames is not a substitute for a trustworthy product reference. A device has multiple physical viewpoints and details, not just generic appearance. Check each take against the master as well as the previous shot. When an accurate screen or brand mark is difficult, use supplied graphics with deliberate compositing; hand-correct trusted images where appropriate. A story involving people is outside the default niche, but the geometry/asset-management method is directly relevant.

### Case 4 — Pixel Studios, TVS Green: generate shots, reject drift, edit later

[Studio's process](https://www.pixel-studios.com/blog/tvs-green-ai-video-production-case-study/) — written production account, mixed/human campaign.

The studio emphasizes fidelity to a real fan, including silhouette and component-related details, reference-image generation prior to animation, deliberate review and repeated refinement of inconsistent shots. It describes combining dialogue, branding and video in a final edit with landscape and vertical outputs.

**Lesson:** animate a coherent set of product references. Do not keep a take whose blades, casing or logo change simply because the camera movement is good. Different shots can be regenerated without discarding all other accepted work. Plan output aspects and editorial text separately. Use product macro, functional proof and consistent state, not the human storyline.

### Case 5 — Superside: post-produce stills, then keyframe motion

[Production writeup](https://www.superside.com/blog/how-we-used-ai-for-our-campaign-video) — written company account, not a strict product-only source.

Superside describes a rough visual storyboard, cohesive world creation and correction of stills for color and light before making start/end variants. The team tried several video tools, iterated on individual shots and then constructed the edit and sound.

**Lesson:** establish style before video generation. Model comparisons and iterative shots are normal. Plan separate images as a pair, curate the in-between footage rather than trusting endpoint quality, and do the audio/pacing on one common edit. This does not establish support for those tools' features in current Flow.

### Case 6 — Teragrid citrus showcase: visually impressive is not sufficient

[Showcase](https://teragrid.studio/showcase/citrus-burst) — prior V5 live-player visual samples around 3s, 8s and 13s; developer reports a different video model and actual ~15.08s duration.

**Previously sampled picture:** orange/teal can-and-citrus imagery, glass pour and closing hero. Unintended can lettering and a visible hand were observed. No independent audio was heard; the page described a silent web edition.

**Lesson:** even a longer nominal generation containing multiple beats can produce fidelity failures. Define individual testable shots and avoid putting more actions into ten seconds than can be judged. Use authorized typography in post, not hallucinated brand markings. Plan the actual can-opening state; omit hand imagery in strict product-only use. This is not proof of Flow behavior.

### Case 7 — Frantic, Nuii: a causal progression anchored by stable geometry

[CGI project](https://www.wearefrantic.com/portfolio/nuii-ice-cream-cgi/) — previously sampled visual evidence near initial coating, around 7s, 9s and 13s; not generative AI.

A light ice-cream core, a dark coating, fracture, viscous amber interior material and eventual recognizable hero form one material narrative. The core and stick remain crucial spatial identity cues; interacting materials supply energy.

**Lesson:** design one evolving state. Use a clean master silhouette, specific coating/interior states and a physically intelligible progression. Break difficult simulation into independent shots or use 3D when actual material control matters. A fast cut to a hero can be more reliable than a model trying to reconstruct exact fragments. Sound proposals should distinguish dense liquid from dry fracture; source audio was not examined.

### Case 8 — Frantic, Sony XM6: long campaign assembled from modular detail

[CGI campaign](https://www.wearefrantic.com/portfolio/sony-xm6/) — V5 sampled visual evidence in a roughly minute-long player; studio identifies four nominal 15-second films.

Previously sampled views included exterior headphones, circular driver-like detail, close surface with brand overlay, hinge and a hero preview. Studio identifies material finishes and mechanical features. Exact component diagrams and timing are not established by a screenshot.

**Lesson:** one product can sustain multiple modules through meaningful distinctions in scale, feature and material rather than multiple new visual worlds. Use accurate exterior and authorized component references. Separate reusable short chapters; keep coherent brand light and geometry. Do not make generative technical claims without verified data.

### Case 9 — Frantic, Molton Brown: same light-world, distinct SKU truth

[CG animation](https://www.wearefrantic.com/portfolio/molton-brown-cg-animation/) — prior visual and written research.

Related products are presented with a shared warm material atmosphere. Separate pack reveals use each product's actual shape; warm liquid and highlights link their visual world. Prior picture sampling is not exact cut analysis.

**Lesson:** across SKUs, use independent approved product anchors rather than morphing product A into product B. Match highlights or viscosity as a thematic transition only when physically appropriate. The correct identity is more important than a seamless optical transformation.

### Case 10 — Gusto, Brew Watch: keep the asset accurate, let the world vary

[AI/hybrid workflow case](https://www.gusto.film/work/brew-watch-co-ai-generated-product-commercial) — prior project page research; includes mixed/human content.

Reported production integrates an accurate product asset with AI-generated visual material and human-led production/editing.

**Lesson:** when product geometry must withstand extreme macro and moving light, a trusted 3D product asset is a stronger accuracy anchor than a chain of recreated images. Choose a hybrid where necessary. AI can support world and exploratory motion, while the real pack remains a controlled element. No inference that every source shot is AI or that Flow can implement all production stages alone.

### Case 11 — Kérastase Gloss Absolu US Open: continuous camera logic

[Creator's work](https://mattiasperesini.com/work/kerastase-gloss-absolu-us-open/) — written description, CGI comparator.

**Lesson from the described camera-led approach:** continuity can be a controlled spatial path rather than a crossfade. Establish product/world relationships before a camera journeys through them. Use only a compatible camera path between anchors and keep transition objects physically present, then break or extend at suitable phases. Do not adopt the specific campaign artwork, product forms or sequence.

### Case 12 — First/end frame education and workflow precedent

- [Teragrid storyboard guide](https://teragrid.studio/guides/storyboard-to-video): plan feasible transitions between images, judge intermediate motion and use editorial scene changes when a single animation would be implausible.
- [Ruminate X first-frame/last-frame guide](https://www.ruminatex.com/guides/first-frame-last-frame-ai-video): treating endpoints as design approvals improves direction; does not guarantee the generated middle.
- [Nadaware Veo frame-to-video walkthrough](https://nadaware.com/generative-ai-with-googles-veo-3-1-frames-to-video/): creator documents the manual previous-clip endpoint approach; older UI and model specifics may differ.
- [Portray Media CureBay Google Veo case](https://portraymedia.com/veo-prompting-how-we-created-the-curebay-kavach-video-with-google-veo/): reported scene-based generation under short-clip timing constraints, followed by longer assembly. Human/dialogue-led, not the desired visual niche; illustrates segmentation, not product style.

### Synthesis of the case research

The recurring workflow is not “generate everything in one prompt, add fancy transitions.” It is **plan the duration and story; approve a master product/world; create a coherent set of shot anchors or a camera blockout; generate short controlled units; reject drift; edit using source handles; add independent visual and sonic finishing.** Some examples are conventional CGI and others are hybrid/AI. Their visual polish is instructive, but production capability must be verified in the actual model. These cases were chosen for specific workflow evidence, not counted as a new volume of fully viewed reels.

---

## 12. Verification protocol

### 12.1 Local numerical frame test — actual execution

I ran a small Python arithmetic test of synthetic frame positions at 30 fps. This is a deliberately simplified model of an advancing point, **not** an AI-generated video, camera simulation, or measured result on any referenced film. It isolates a continuity problem.

A contains positions 0..299 over 300 frames; normal continuation B contains 299..598 over 300 frames, i.e., it begins with the duplicated last A pose. A reversal version starts at 299 and moves backwards. An overlap version starts at 285.

| Actual test result | Output frames | Duration | Steps around join |
|---|---:|---:|---|
| A + B with repeated frame | 600 | 20.000 s | +1, +1, 0, +1, +1, +1 |
| A + B after removing one repeated start pose | 599 | 19.9667 s | +1, +1, +1, +1, +1, +1 |
| A + reverse B after removing duplicate | 599 | 19.9667 s | +1, +1, −1, −1, −1, −1 |
| A + B with genuine 15-frame overlap removed | 585 | 19.500 s | +1, +1, +1, +1, +1, +1 |

Reproducible simplified code:

```python
a = list(range(300))
b = list(range(299, 599))
reverse = list(range(299, -1, -1))
overlap = list(range(285, 585))
for label, frames in [
    ("repeat", a+b),
    ("trim repeat", a+b[1:]),
    ("reversal", a+reverse[1:]),
    ("remove overlap", a+overlap[15:]),
]:
    seam = 300
    window = frames[seam-3:seam+4]
    steps = [j-i for i,j in zip(window, window[1:])]
    print(label, len(frames), len(frames)/30, steps)
```

**Interpretation:** the duplicate frame caused a zero-motion step; removing it made the simulated constant-rate trajectory continuous. Removing a duplicate did not fix a reversal. Removing the entire known overlap fixed repeated time. Actual footage can have static intentional holds, noise, nonuniform motion, variable-rate timing or complex changes; this is a diagnostic illustration, not an automatic rule to remove one frame from every seam. Also, when you trim overlaps, your timeline gets shorter. Reserve handles or extend the final hero to reach a precise duration if appropriate, never pad with an unintended freeze.

The numerical sums for the §9 duration plans were also checked locally: 900, 1,350 and 1,800 frames respectively.

### 12.2 Multi-scale human/agent review — mandatory

| Inspection level | What to look at |
|---|---|
| Entire ad at intended speed | narrative flow, rhythm, perception of object identity, unintended visual gaps, repetition |
| Review with sound muted | clear product/feature, visual handoffs make sense independently |
| Review audio alone | continuous acoustic world, no clicks, duplicate hits, abrupt source music changes |
| Shot head/mid/tail | stable geometry, details, physical state, brand, color, framing |
| Join ±12 frames | direction, pace, pose, scale, reflections, occlusion, blackout, duplicate frames |
| 100% frame detail | actual labels, product seams, reflections, ghost shapes, hallucinated text, clipping |
| Typical mobile viewing size | focal clarity, legible labels/overlay, no UI overlap, proof and hero dwell |
| Actual exported file | duration, ratio, playback, audio sync, no missing media or graphics |

When possible, two adjacent takes should be inspected together in an editor. For a hard cut between independent new angles, a high pixel difference is expected and not inherently a defect. For a seamless join in a single set, a surprising pixel change may indicate a jump; nevertheless compression, light or fast motion can legitimately produce pixel differences. Optional motion tracking or frame metrics are guides, not pass criteria on their own.

### 12.3 Sample seam log

```csv
from,to,join,target_timeline_frame,out_take_frame,in_take_frame,identity,state,screen_direction,motion_phase,light,duplicate,sonic,result,action
S01,S02,graphic,150,S01_T03:179,S02_T02:30,pass,pass,pass,not_applicable,pass,no,bed_continuous,pass,none
S04,S05,continuous,510,S04_T01:209,S05_T01:0,pass,pass,pass,fail,pass,yes,one_pour,fail,trim_duplicate_then_check_velocity
```

The second row is illustrative and **not an observed failure** of real footage. A traceable seam log lets the agent know precisely what went wrong. Do not overwrite a failed version; keep the correct reference and a retake link.

### 12.4 Quality gate and score

**Hard fails** (must resolve; do not average away):

- Product is the wrong shape, SKU, label, color, finish or functional configuration.
- A false feature, unsupported claim, wrong mechanism or invented logo is displayed.
- A continuity seam resets the product state, direction or geometry without an intentional edit reason.
- A human/hand appears in strict product-only creative direction unless expressly authorized.
- Editorial text is wrong, clipped, unreadable, or brand art is unauthorized.
- Visible frame corruption, accidental black gap, unintended freeze, unacceptable audio click or repeated unrelated audio.
- Export duration/aspect differs materially from required delivery.
- The viewer cannot identify the product or actual supported selling point where required.

**Suggested reviewer rubric** (human/editorial scores; not a learned model or scientifically validated weights):

| Category | Weight |
|---|---:|
| Product truth, geometry and state | 25 |
| Story and timing | 20 |
| Boundary motion and purposeful transitions | 20 |
| Art direction, light, palette, material | 15 |
| Sound and silence | 10 |
| Brand/copy and export usability | 10 |

Require hard-gate pass, then use the weighted rubric to compare otherwise valid takes; target 85/100 or better as a starting internal policy. Do not claim the threshold predicts sales, viral performance or audience behavior. Record the reason for every subjective score and which frames were checked.

---

## 13. Failure recovery and experiments

### 13.1 Failure → corrective action

| Failure | Likely diagnosis | Preferred recovery |
|---|---|---|
| Bottles identical in pose but seam stutters | duplicated pose or incompatible velocity/easing | assess ±12 frames; adjust true duplicate/overlap; regenerate B with specific motion carry |
| Product gradually changes over long chain | recursive drift | reset from original truth + approved fresh anchor, then use independent cut |
| Glass highlight jumps | inconsistent lighting/angle | choose compatible actual frames or regenerate; grade only subtle differences |
| New shot restarts same action | prompts treated clips as separate introductions | revise as continuation or new independent detail, use valid state |
| Macro and wide shot feel unrelated | no common shape, attention or material | redesign storyboard, match geometric motif or use intentional new angle |
| Two labels seen during dissolve | overlapping distinct product shapes | use hard cut/occlusion or end-state hold |
| Shadows detach from product | generated set/geometry mismatch | use known product geometry and compatible render/composite or simpler motion |
| Product loses label during orbit | bad reference or model instability | use appropriate side references, lower camera complexity, approved graphic composite or CGI |
| Opening audio repeats at next angle | auto clip audio duplicated event | retain one correctly synchronized Foley event, cross ambient bed |
| Transition feels like slideshow | no motion or causal reason connecting ideas | revise shot intentions and real movement; cut out redundant hero repetitions |
| Too many credits spent | attempting complex action in one take; no preapproval | time animatic first, generate simpler units, select test candidate before final render |
| 30s film becomes 27.2s after trims | source length budget mistaken for final timeline | revise EDL, use another selected shot or intentional hero dwell; not random slow-down |

### 13.2 Experimental plan for the learning agent

No Google Flow experiment was executed here. Run this controlled test in the actual account if authorized, with a user-supplied product image or original fictional test product. Keep the same product, set, ratio, model, source durations and motion goal. Note any randomness and model-mode differences rather than implying deterministic identical inputs.

| Test | Variables | Result to record |
|---|---|---|
| A: two text-conditioned independent clips | text direction only, where appropriate | identity and visual relationship |
| B: two independent truth-reference clips | stable product views | label, silhouette, color, detail drift |
| C: A* → B first-frame handoff | actual frame with motion continuation prompt | repeated pose, velocity, same-world seam |
| D: planned first and last compatible images | pair constraints | endpoint plausibility and intermediate morphing |
| E: native extend if available | extension of approved A | actual duration/result composition, fidelity, seam motion |
| F: independent insert + match cut | designed visual motif and same world | whether viewer interprets as intentional |
| G: audio edit A/B | source per-clip audio vs original continuous bed and Foley | clicks, duplicated impacts, perceived cohesion |

**Control:** compare same final duration, comparable intended content, similar picture-quality expectations, and actual delivery ratios; do not compare an obviously unrelated world to a carefully styled one and claim it proves a mechanism. Use at least a few valid variations if budget permits. Log credits/iterations and manual cleanup time where visible; avoid extrapolating from one take. Judge blindly or with randomized ordering if possible. Report failures transparently.

---

## 14. Agent skill module

### 14.1 Default behavior — pasteable into the skill

```markdown
# Long-form product-ad continuity and timing

Primary niche: premium product-led physical-product films. Default to no people
or hands. Focus on truthful product identity, evidence, material behavior and
controlled frame-to-frame motion. Duration normally 10-second source units,
finished ads most commonly 10–40 seconds, rarely longer and never >60 seconds
without explicit direction.

Always distinguish source clip duration from scene duration and final edit length.
Choose a story/shot plan BEFORE generating video. Confirm model-specific input
and duration limits from the actual Flow interface; do not assume extension or
first+last support. Make a timed animatic from approved images.

Build an immutable product truth set (all useful views, real label/artwork,
physical states, verified features), a separate world reference, and planned
start/end anchor pairs. Keep accepted source frames indexed by shot, take and
frame/timestamp. A generated handoff frame is not new product truth.

Choose each boundary type:
- Same uninterrupted camera/motion: compatible extension if available;
  otherwise actual handoff frame + motion-state prompt + seam inspection.
- Different intentional angle: independent reference-driven shot; cut on action,
  shape, material or direction. No need for exact identical endpoint images.
- Major motivated change: appropriate bridge/occlusion or deliberate hard cut.
- Returning hero: use clean approved product truth, not accumulated drift.

Plan one meaningful physical action per source generation where possible.
Leave source handles, select only the best useful interval. Do not force all
10 seconds into the final film. Use an edit decision list in project frames.
Check product truth and story state at every shot, literal boundary motion
across actual frames when needed, and a single coherent sonic world.

Never hide incorrect SKU, invented logo, false functionality or broken physical
state behind blur or fast cuts. Reject and regenerate, use an accurate 3D/
practical insert when warranted, or redesign the shot. A beautiful frame is not
a valid product frame unless it passes identity.

Always final-review at normal speed, frame-by-frame around seams, muted,
with sound, and on intended aspect/mobile scale. Add editorial text from
approved copy/art instead of relying on generated text. Verify final duration,
aspect, audio sync and product accuracy after export.

Document what was actually observed, sourced or tested versus proposed.
```

### 14.2 Agent workflow checklist

- [ ] Read user brief, supplied product truth and actual duration requirement.
- [ ] Identify exact model and available Flow controls; confirm expected ratio.
- [ ] Define one product value/feature story, real SKU, mood and deliverable.
- [ ] Plan story beats and screen-time budget (separate from source generation duration).
- [ ] Draw storyboard/animatic and specify why each cut occurs.
- [ ] Approve truth images and worldview. Prepare compatible frames and state graph.
- [ ] Generate shots or extensions; retain raw takes and reliable anchors separately.
- [ ] Inspect complete takes and choose source range with useful handles.
- [ ] Use continuity log; test actual joint and resolve all hard fails.
- [ ] Assemble timeline; add audio and graphical copy independently as needed.
- [ ] Verify final export and package records for the next agent.

### 14.3 Recommended user handoff

Agent should deliver: a timed outline; list of planned shots, anchors, true product references and generation prompts; raw take inventory if actually generated; continuity/EDL records; sound cue sheet; final edit QC; explanation of unresolved limitations. A research-only task should deliver this plan and evidence, not imply clips were generated. During generation, disclose when a feature is not available, when inputs are missing, and when something is a creative design choice rather than a verified product fact.

## 15. Production methods, timing comparisons, and recommended workflow

This section directly answers the user's follow-up on **different ways professionals build AI product-marketing films**, and the final choice of scene lengths. It unifies the preceding chapters. It is a decision guide for the learning agent, not a prescription that every product deserves the exact same rhythm.

### 15.1 Research on short-form timing, with niche-specific adaptation

[TikTok's business video advertising guide](https://ads.tiktok.com/business/en/guides/video-advertising-guide) recommends 21–34 seconds for many ads; its [performance creative guidance](https://ads.tiktok.com/resources/help/article/creative-best-practices) recommends communicating value very early, making the first six seconds count and closing with a clear next step. [Meta's Reels lesson](https://secure.facebook.com/business/learn/video/reels-best-practices) highlights full-screen vertical presentation, audio and interface-safe composition.

These platform recommendations are general advertising guidance. Some of TikTok's other recommendations concern creators and casual UGC; those are **not** the niche requested here. Transfer the early value, structure, design for sound/vertical and safe-area principles, but retain professionally art-directed product-centric imagery. Neither platform establishes a universal winning scene duration or an optimal number of cuts for every premium commercial. The timing recommendations below are original creative-direction heuristics informed by the production cases and editing principles; test on the actual product and placement.

### 15.2 Distinguish the four clocks

| Clock | Example | Why it matters |
|---|---|---|
| Generation length | 10 seconds per Flow source request | technical/model budget |
| Shot length | 3 seconds of accepted moving footage | viewer-facing uninterrupted angle |
| Scene/beat length | 8 seconds to demonstrate a product feature, possibly 2–3 shots | conceptual/narrative budget |
| Finished ad length | 30 seconds total | final delivery requirement |

Do not confuse a scene with a shot or a source. “Three scenes of ten seconds” can be three story chapters, each containing multiple camera angles. It does not require exactly three uncut ten-second shots. Equally, a single 10-second shot can be effective if it shows one compelling action and establishes brand/product in time.

### 15.3 How to decide each shot's duration (not a fixed platform rule)

| Duration | Useful when | Avoid when |
|---|---|---|
| 0.3–1.5s | brief rhythmic texture, one simple matched silhouette/impact, transition insert; inspect at normal speed | detailed label, functional explanation or main hero needs comprehension |
| 1.5–3s | quick hook, single recognizable macro, visual bridge, simple action | the viewer would need extra time to understand a change |
| 3–5s | one feature/detail, clear medium angle, tactile emphasis | a slow complex physical process cannot be understood within it |
| 5–8s | intentional premium hero movement, meaningful material transformation, a complete simple demonstration | redundant orbit repeats without providing new visual information |
| 8–10s | designed continuous slow movement, sustained demonstration or near-one-take short ad | no story progression or result occurs until the end |
| >10s chapter | genuine continuous action via compatible Extend or multiple shots within one visual idea | length driven only by “use all the clips” |

A 10-second generation with an excellent 2.5-second insert is a successful source. A 10-second generation with six seconds of competent footage and four seconds of broken packaging is not a 10-second successful shot. The edit removes the broken parts **only if** the remaining story and product truth are complete. If the only strong product view is too brief, regenerate.

### 15.4 Direct comparison of the 30-second structures

| Structure | What it actually means | Best for | Limitation | Production direction |
|---|---|---|---|---|
| 10 + 10 + 10 = 30 | three equal finished shots or chapters | slow continuous product actions, very simple narrative | if three raw 10s clips are used in full, there is zero trim margin; every frame must pass | design three clear movements, or generate an extra source/hold for flexibility |
| 8 + 8 + 8 + 6 = 30 | four relatively long finished segments | premium slow reveal, detail, physical effect, hero | rhythm can become monotonous if each behaves alike | generate 4×10s when possible; 40s raw → 30s retained; 10s total trim/unused reserve |
| 8 + 3 + 4 + 8 + 7 = 30 | five mixed-duration shots | restrained cinematic marketing where a long hook/establish and material event need air, small details need only 3–4s | eight-second opening must show a meaningful product cue early; do not delay all value until second 8 | use 5×10s as maximum sources when needed; trim 20s nominal raw reserve |
| 3 + 5 + 4 + 7 + 6 + 5 = 30 | six varied shots | quicker social ad with legible hook, macro and demonstration | too many separate ideas can become fragmented | use independent approved anchor pairs; transitions must serve one story |
| 5 + 6 + 6 + 6 + 5 + 2 = 30 | five scenes plus a held editorial hero | sophisticated material-led story, readable ending | must show genuine feature not generic effects | §9.1 exact EDL; 50s selected raw moving footage + editorial still |
| 30s continuous illusion | one cinematic action with no obvious cut | truly valuable single action/path, restrained hero spectacle | highest motion/identity continuity burden and uncertain extension availability | use Method 1/2; plan source handles and multiple sections, compare actual exports |

**Reasoned recommendation:** for a typical 30-second premium product ad, begin with an 8 + 8 + 8 + 6 or a 3 + 5 + 4 + 7 + 6 + 5 structure, then adjust based on animatic. Choose **four** source units if there are four strong actions. Choose **five or six** source units if the product benefits from additional discrete details. Keep long shots for meaningful action, not filler. In a strict 3×10 budget, generate three well-planned chapters and accept that any necessary trims require a revised timeline, a validated hold, additional generation or a shorter finished film. A 30-second finished ad composed of three *trimmed* ten-second sources cannot remain 30 seconds without replacing the removed duration. Do the arithmetic before production.

### 15.5 Normal 10-, 15-, 20-, 30- and 40-second timing recipes

**All times are editable target shot/beat durations, not measurements from external videos.** Choose a few appropriate shots from one concept rather than exceeding the duration with unnecessary features.

| Final duration | Example edited shot lengths | Story timing | Suggested source strategy with 10s max |
|---|---|---|---|
| 10s single movement | 10 | product visible early → controlled demonstration → settle in last 2s | 1 excellent source, or extension/extra take if editing is needed |
| 10s short montage | 2 + 3 + 3 + 2 | hook, detail, hero movement, hold/lockup | 2–3 distinct source shots; last 2s can be an approved still or built into hero |
| 15s | 3 + 4 + 5 + 3 | hook, feature, meaningful transformation, hero | 3–4 sources with handles, or a compact single scene if visually valid |
| 20s | 3 + 5 + 7 + 5 | reveal, feature, demonstration, hero | 3–4 moving sources; separate lockup if needed |
| 30s | 8 + 8 + 8 + 6 | intro/establish, feature, proof/climax, hero | 4×10s, one valid scene per source; select 30s |
| 30s varied | 8 + 3 + 4 + 8 + 7 | reveal, macro 1, macro 2, demonstration, calm hero | 4–5 sources depending on whether useful details are independently obtainable |
| 30s cuts | 3 + 5 + 4 + 7 + 6 + 5 | opening hook, clear pack, tactile proof, principal effect, hero, lockup | 5–6 sources or 4–5 plus separate graphics |
| 40s | 4 + 6 + 7 + 7 + 8 + 8 | hook, establish, feature 1, feature 2, demonstration, composed close | 5–6 principal sources including/alongside the hero; 40s final, no more |
| 40s measured | 8 + 8 + 8 + 8 + 8 | five slow coherent beats of one concept | 5×10s with 10s nominal unused head/tail total |
| 45–60s exceptional | §9.2 and §9.3 | longer multi-feature or explicitly requested campaign | modular sources; avoid extending simple stories beyond normal 30–40s |

For a 10s film do not delay recognition for an 8-second abstract hook. For a 30–40s film an 8-second opening may include product discovery in first 3 seconds and a short establishment movement thereafter. The product does not have to be entirely shown at 0.0s, but it needs a meaningful, identifiable visual cue early. Use a final hero dwell with enough time to read the chosen copy; two to four seconds is a useful design starting point, not a requirement to hold a static card if the hero is already readable.

### 15.6 A fully explicit 30-second 8+8+8+6 Flow trim plan

At 30 fps; raw sources assumed exactly 300 frames each after conform; no overlap. This is an illustrative EDL, not observed footage.

| Flow generation | Retain source [in,out) | Timeline [in,out) | Shot function | Planned endpoint |
|---|---|---|---|---|
| G1 / 10s | [30,270) = 240 frames | [0,240) | hero silhouette and discovery, product cue within first 3s | correct product, moving highlight |
| G2 / 10s | [30,270) = 240 | [240,480) | material macro, same product, new angle | coherent directional/graphic match |
| G3 / 10s | [30,270) = 240 | [480,720) | principal demonstration, physical cause/result | real product state; motivated transition |
| G4 / 10s | [30,210) = 180 | [720,900) | hero return, calm settle, optional text in post | approved SKU/artwork, clean hold |

**Total** raw 1,200 frames, selected 900, remaining 300 = 10s. Set storyboard and design anchors for all four first. Generate G1, then inspect G1. If G2 is an independent macro, use its own prepared frame pair and master truth. If G2 is actually the continuation of G1 footage, generate from the selected actual G1 last visible frame (candidate frame 269, not original frame 299), then adjust B's source interval based on duplicate/motion review; in that case the illustrative [30,270) range may be wrong. Adjust the timeline and retake as necessary.

This example answers the common “3×8s + 6s” question. It preserves eight seconds where each action warrants it. It does not create four eight-second storyboards and then hope Flow's default duration matches the final edit.

For the mixed alternative 8+3+4+8+7, select e.g. [30,270), [60,150), [30,150), [30,270), [30,240) respectively for five ten-second **independent** sources. Their lengths are 240, 90, 120, 240, 210 = 900 frames. Timeline cuts at 8, 11, 15 and 23 seconds. This grants short details more flexibility, but use actual source constraints. Sound transitions align to these true timeline cuts, not the 10-second raw endpoints.

### 15.7 The family of proven practice methods (not just “storybook + video”)

There are separate creative-development and motion-generation pipelines. Combine them; the optimal workflow for a beautiful physical product is not a single universally proven service or model. The evidence below refers to documented professional usage or established editing practice; it is not a controlled performance benchmark.

| Method of making the film | What is created FIRST | How motion follows | Distinct advantage | Best fit / evidence |
|---|---|---|---|---|
| **Storyboard-first / scene-first** | sequential scene drawings or stills with visual direction and story beats | generate selected shots independently or in chains | narrative control and intentional cuts | default campaign approach; 9g ANTIПА, Superside |
| **Frame-generation / keyframe-first** | polished opening/closing stills, approved compatible states | Frames mode connects each pair | control composition and expected endpoint | ANTIПА and Superside; supported Flow feature |
| **Style-frame / look-development-first** | hero look, lighting/material bible, world design | derive all other shot stills from look and truth | coherent art direction, premium consistency | Superside still color/light preparation; use alongside storyboard |
| **Product-truth / reference-first** | multi-angle product photographs, CAD and label | reference-conditioned independent angles or accurate composite | reduces cumulative SKU drift | Liandan OHMAI, Pixel Studios and Gusto |
| **Animatic / timing-first** | storyboard placed into actual time sequence, rough audio or beat marks | replace still/placeholder with approved moving takes | verifies runtime and shot value before paying for generation | Morax previsualization and common edit list |
| **3D blockout / camera-first** | simple spatial geometry, planned paths, motion timing | compatible guide references or keyframe stills; optional actual 3D render | spatial precision and repeatable complex cameras | Morax Blender workflow, CGI comparator practice |
| **One-take extension-first** | hero pose and continuous action | native Extend if supported, or actual frame chain | genuine camera continuity potential | Google Flow documentation and prior extension precedent |
| **Shot-module / montage-first** | shot list of independent visual functions | multiple reference-driven generations; editorial cut on action/shape | modular retakes, diverse useful perspectives | Frantic campaign craft and editor's match-cut method |
| **Motion/event-first** | product state diagram and principal physical event | isolate each causal stage; capture or simulate hard parts | visual proof rather than effect montage | Nuii CGI material progression; use AI/hybrid as appropriate |
| **Sound-led timing-first** | original rhythmic/event cue plan and visual beats; optionally temporary permissible audio | generate shots to fit event windows, finish sound after picture | coherent pace and sensory identity | conventional split edit and Morax reported separate sound mix; not evidence of a Flow audio synchronization capability |
| **Packshot/composite-first** | accurate hero pack/3D asset and approved typography | animate environment, camera and noncritical effects separately | reliable real labels and geometry | hybrid Gusto method and Liandan retouching |
| **Experiment / discovery-first** | a few isolated material/motion tests rather than full ad | compare viable approaches, then commit storyboard and anchors | establishes what actual model/material can handle | Superside iterative generation and comparisons; proposed test §13 |

**Clarification:** scene-first means create the compositions and approve the sequence before motion. Frame-first means design specific starting/ending stills for each planned shot. They are complementary, not synonyms. Animatic-first is the timed version of a storyboard; it protects final rhythm. Reference-first is the fidelity layer that each approach should inherit.

### 15.8 Recommended hybrid: best workable default for this niche

**The strongest practical method for the user's agent is: product-reference-first → style-frame-first → storyboard/scene-first → timed animatic → paired or single frame generation → short controlled motion → purposeful editing → separate sound/graphics → QC.**

This recommendation synthesizes documented workflows instead of claiming an untested winner. It lets a new agent reproduce a method even if its Flow plan lacks Extend. It also provides decision points where specialized methods can replace one step.

1. **Brief:** choose 10s, 15s, 20s, 30s or 40s. Identify one true marketing message, not multiple unrelated effects. Limit scope to the product-only niche.
2. **Truth library:** gather approved actual product views, labels, materials, mechanism/state. Decide if some part needs an actual 3D asset or practical insert.
3. **Look development:** create a high-quality master hero still; approve lighting palette, set, shadow, surface quality and product scale. Also create a macro look if useful.
4. **Story:** define clear openings, establishment, feature proof, climax and final hero. Choose the right number of scenes. For 30s begin with 8/8/8/6 for a slow premium film or 3/5/4/7/6/5 for more editorial energy; for 40s add meaningful features, not filler.
5. **Scene creation BEFORE animation:** produce scene-by-scene storyboard images. Check product truth for every image; verify lens/world relationship and physical state order. Make pairs where available; identify incompatible changes that must be hard cuts.
6. **Timed animatic:** arrange stills against the actual timeline. Test whether the hook works early, feature dwell is sufficient, rhythm makes sense and closing copy stays readable.
7. **Generate in Flow:** use the correct image/ingredients controls. Use the maximum 10s source where appropriate for handles; choose supported shorter requests if they cover the intended action plus adequate margins. Generate enough selected material above the target duration. One action per shot unless a multi-action take is deliberately designed and actually valid.
8. **Continuation only when needed:** native Extend or actual saved-frame chain plus motion-state validation. For macro-to-wide or different angle use fresh paired truth anchors and a graphic/action cut. No need to create fake frames between every scene.
9. **Assemble and revise:** use Scenebuilder's actual trim/order/preview controls. Choose best in/out frames and replay joins. Replace rejected take rather than compromising geometry. Export individual sources for exact edits where useful.
10. **Finish:** coherent color, original Foley/ambience, appropriately authorized music if chosen, editorial copy, precise actual length, mobile review. Final hero from verified truth.
11. **Agent learning:** log the design decision, generation method, reference IDs, source intervals, actual boundaries, failure reasons, and recommended next test. Separate direct observations from proposed decisions.

**What to choose for a normal 30 seconds:** If time/credits permit and the product asks for rich visual detail, **4–6 distinct moving sources, usually of up to 10 seconds each, cut to 25–28 seconds of selected picture plus a 2–5 second hero/lockup** (depending on whether it is already within selected moving footage). The exact edit must total 30 seconds; do not add a hold twice. Use 3×10 seconds only if each chapter truly has enough meaningful controlled motion and every retained frame works, with minimal trimming. The one-shot method is a special style, not a universal solution.

For a strict 10-second finished deliverable the best workable approach can be one well-designed shot with approved start/ending states and the final settle within the ten seconds. If it needs a hook, detail and clean packshot from separate angles, generate multiple short source units and edit 2–3–3–2 or another valid 10-second pattern instead. The number of requests is not equal to the number of finished seconds.

### 15.9 The conclusion the agent must remember

**Create the scenes before creating the video.** But create them as a timed story and approved visual states, not just a stack of unrelated attractive images. A storyboard supplies narrative; a master gives product truth; planned frames supply composition; actual handoff frames preserve continuity when an uninterrupted shot matters; an animatic reserves the timing; the editor produces the final 10–40 seconds. Never let the raw 10-second generation dictate the cut.

A premium ad's flow is the combination of meaningful changes in scale, coherent visual world, consistent product identity and causal physical progression, supported by sound. Sometimes the most professional transition is a straight cut, sometimes a hidden cut or shared moving boundary is best. A perfectly matching still with reversed movement is a failed seamless join. A visually obvious cut with clear new product information can be an excellent edit.

---

## 16. Sources and evidence limits

### Primary documentation (checked during research)

- Google Flow [model availability and limits](https://support.google.com/flow/answer/16352836?hl=en): current duration/model/plan feature matrix as of research date.
- Google Flow [creating video and adding frames or visual references](https://support.google.com/flow/answer/16353334): model preferences, frame inputs and ingredients.
- Google Flow [editing and building scenes on desktop](https://support.google.com/flow/answer/16935718?co=Desktop&hl=en): Extend, save history/frame, Add to Scene, trim, rearrange, preview and download.
- Google [historical Veo features in Flow announcement](https://blog.google/innovation-and-ai/products/veo-updates-flow/): earlier documented extension concept, not a current universal implementation guarantee.
- Adobe [match cut](https://www.adobe.com/creativecloud/video/post-production/cuts-in-film/match-cut.html), [continuity editing](https://www.adobe.com/creativecloud/video/hub/ideas/what-is-continuity-editing-in-film.html), [J/L cuts](https://helpx.adobe.com/premiere/desktop/edit-projects/trim-clips/perform-j-cuts-and-l-cuts.html), [clip handles](https://helpx.adobe.com/uk/premiere/desktop/add-video-effects/apply-video-transitions/video-transitions-using-clip-handles.html), [time interpolation](https://helpx.adobe.com/nz/premiere/desktop/edit-projects/change-clip-speed/apply-time-interpolation-methods-to-adjust-clip-speed.html).
- TikTok [small-business guide including general duration advice](https://ads.tiktok.com/business/en/guides/video-advertising-guide), [performance creative best practices](https://ads.tiktok.com/resources/help/article/creative-best-practices).
- Meta [Reels creative lesson](https://secure.facebook.com/business/learn/video/reels-best-practices).

### Published production references

The cases and their specific evidence links are in §11. 9g ANTIПА, Morax, Liandan, Pixel Studios, Superside, Teragrid, Frantic Nuii/Sony/Molton Brown, Gusto, Mattias Peresini, related endpoint guides and creator examples. Some are prior-volume studies upgraded/reinterpreted for this purpose; none is counted here as a new complete viewing. The focus is the production method and transferable lessons. CGI cases are creative craft comparisons; mixed examples are only technical comparators.

### Status and decisions

- This is a new companion research file, not an edit to the GitHub repository. The larger corpus target remains separate and incomplete.
- This volume does not claim full playback of more than a thousand reels, millisecond-resolution observations, independently heard source audio, or measured source-specific cuts where evidence did not exist.
- Current Flow controls and model limits were researched through official documentation, but no account-specific model availability or actual Flow generation was tested. The 10-second source ceiling is the user-provided operating assumption.
- The 10–40-second standard and the 60-second maximum within this brief reflect the user's latest scope. The earlier 45/60s worked examples remain for exceptional needs; the typical user-facing recommendation is 10–40 seconds.
- The exact shot budgets, anchor manifest, candidate prompt text, audio cues, 30fps frame-rate choice, rubric, and best-workflow recommendation are original, hypothetical production directions rather than tested superiority claims. The simple numerical test and duration totals were actually executed.
- Test on the real product and model before final deployment. Document any model, reference, lighting, timing or compositing limitation.

