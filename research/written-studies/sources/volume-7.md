> Written study supplied by the user, 25 December 2026. Reading material only: the skill files are the ones to follow.

# AI Product Marketing — Volume 7: Advanced product-film engineering, compositing, commercial validation and finishing

**Research date:** 25 December 2026 (Asia/Colombo)  
**Audience:** the downstream AI creative director, Flow operator, image-generation agent, editor, product owner and reviewer.  
**Niche remains unchanged:** original premium product-led ads, predominantly physical products, product as protagonist; no creator/talking head/person/hand by default. Normal finished duration **10–40 seconds**, exceptional maximum one minute. Work with the user's normal 10-second Flow source units and actual model capabilities. Do not turn this into unrelated marketing content, software cloning, imitation of existing campaigns, or celebrity-led advertising.

## Executive conclusion

The previous volumes teach the aesthetic language, source research, anchor planning, story, shot/chapter timing, camera motion, continuity, sound direction, media evidence and Flow assembly. This volume addresses the next layer: **a beautiful AI-generated movie must become a truthful, controllable, finished, testable commercial asset.**

The greatest gap is **render/product authority versus a generative effect**. A model can invent a magnificent moving world around a pack and subtly invent a different pack. The professional answer is a constrained product authority (approved multi-view photography, exact artwork, or true 3D model), independent look development, physically motivated movement, selective masking/compositing, frame-aware finishing, separate sound, review and iteration. No one technical tool or workflow is universally best.

The second gap is **commercial validation and repeatability**. A film can satisfy a creative director yet fail to show the actual product, make its intended benefit understood, survive compression, meet authorized claims or work across placements. Design experiments, review the actual exported frame, and measure the right outcomes. A large catalogue of reference films is valuable, but it is not a controlled experiment or proof of effectiveness.

> **Evidence and status:** this is a thematic follow-on, not a claim of another thousand watched videos. I inspected local Volumes 1–6 and the prior repository inspection summarized in Volume 4. A new web attempt to open the GitHub repo was unsuccessful, so I cannot assert the repository has not changed since that prior snapshot. New creator/studio cases, vendor case studies and official technical/platform documentation are cited by actual URL. I inspected Null Station's published production stills/pass grids in a browser; the embedded film remained buffering, so I do not claim new complete playback or sound listening. Other cases are written evidence unless specifically noted. Actual local synthetic compression measurements in §8 are labeled as such. No new Flow generation or paid test was performed. No soundtrack was fetched or reconstructed. Every production plan, timing, prompt, working tolerance and proposed rubric below is original guidance unless explicitly attributed. No repository modifications were made.

## Contents

1. [The gap audit and roadmap](#1-gap-audit-and-roadmap)
2. [Creative strategy as a hypothesis and proof matrix](#2-creative-strategy-as-a-hypothesis-and-proof-matrix)
3. [Product digitization and identity engineering](#3-product-digitization-and-identity-engineering)
4. [Optics, lighting, material and motion engineering](#4-optics-lighting-material-and-motion-engineering)
5. [Hybrid compositing and pixel ownership](#5-hybrid-compositing-and-pixel-ownership)
6. [Color pipeline, art direction and technical finishing](#6-color-pipeline-and-technical-finishing)
7. [Advanced audio system and accessibility](#7-advanced-audio-system-and-accessibility)
8. [Compression, exports and actual local technical test](#8-delivery-and-local-compression-test)
9. [Creative variation and commercial experiments](#9-creative-variation-and-commercial-experiments)
10. [Flow project orchestration, cost and review versioning](#10-flow-orchestration-and-versioning)
11. [Trust, claims, rights and provenance](#11-trust-claims-rights-and-provenance)
12. [Case-study investigation](#12-new-production-research-cases)
13. [Three applied production examples](#13-three-applied-production-examples)
14. [Downstream agent module and evaluation](#14-agent-module-and-evaluation)
15. [Sources, remaining research and conclusion](#15-sources-and-conclusion)

---

## 1. Gap audit and roadmap

### 1.1 Audit the previous work before adding more

The previous written Markdown files cover the following. “Underdeveloped” here means previously mentioned but not yet developed into enough of a production system; it does not mean an earlier volume lacked the subject altogether.

| Area | Prior coverage | This volume's improvement |
|---|---|---|
| Product-only premium design | Extensive; numerous visual grammars, aesthetic references and shot templates | Commercial objective/proof hierarchy and testable hypothesis |
| Story, first/last frames, temporal continuity, Flow modes, 10–40s | Detailed Volume 6 | Focus on generating replaceable components rather than repeating shot timing |
| Accurate pack/label/UI | Reference locking, warnings and examples of compositing | Asset authority, measurements, digitization tiers, mask/track/occlusion/reflective integration |
| Camera and light | Direction, scale, optics vocabulary, color families | Concrete reflective-material geometry, perspective, shutter-time, plausible action mechanics, motion profiles |
| Material behavior | Category tables and sample liquid/shatter films | Distinguish controlled simulation, practical capture, sculpted FX and generated motion; conservation and scale checks |
| Grade/lighting continuity | Palette/shot consistency and basic scopes | Input/working/output pipeline and color-managed approval protocol |
| Sound/foley | Creative vocabulary, timelines, J/L cuts and ambience | Event sheets, original recording/synthesis, perspective, stem control, loudness diagnostics, accessibility |
| Captioning/branding | Typography, text in post, safe layout | Language/market variants, validation in actual final compressed frame |
| Export and QA | Basic duration and format verification | Codec/color metadata, stress test, artifact diagnosis, release packet |
| Performance | Marketing intention and some creative testing observations | Metric definitions, controlled variations, fair A/B test design and retention interpretation |
| Agent system | Prompt formula, scene plans, logs | Failure classification, budget planning, evidence-confidence and feedback-loop harness |
| Compliance/provenance | Avoid invented claims, brand art rights and evidence tags | Per-claim truth approval, market review, synthetic disclosure, asset rights manifest |
| Corpus expansion | Distinct linked research and evidence tiers | Cases selected for specific engineering gaps, not to pad the corpus numerically |

### 1.2 What a professional agent must distinguish

1. **Product authority:** where factual geometry, label, approved claim and variants originate.
2. **Style authority:** approved lighting, world, camera language and brand mood.
3. **Motion authority:** storyboard and real state/rules; explicit moving object(s), camera path and visual intention.
4. **Pixel authority:** which layer must come from the exact product and which layers can be invented for aesthetic purpose.
5. **Sound authority:** actual or original/licensed sound sources and event synchronization.
6. **Commercial authority:** approved marketing objective, market and claims; tests are interpreted at the proper level of evidence.
7. **Release authority:** an approved exact export and review of destination-specific requirements.

If any authority is missing, the agent should identify it before inventing facts. It can proceed with a concept/previsualization on explicit fictional assumptions, but it must not present the result as an accurate finished advertisement for a real SKU.

### 1.3 Pipeline

```mermaid
flowchart TD
 A[Brief and SKU truth] --> B[Objective, evidence and concept hypothesis]
 B --> C[Style frame: product, material, light]
 C --> D[Timed storyboard and motion risk test]
 D --> E{Product identity critical in detailed view?}
 E -->|No or low risk| F[Controlled Flow reference/frames shot]
 E -->|Yes, stable footage can be patched| G[Flow base + approved tracked artwork]
 E -->|Yes, geometry or interaction complex| H[True render/practical product + generated world]
 F --> I[Continuity and edit]
 G --> I
 H --> I
 I --> J[Color, graphics, original sound, compression review]
 J --> K{All hard gates pass?}
 K -->|No| L[Repair specific layer / retake / redesign]
 L --> D
 K -->|Yes| M[Approved master and platform variants]
 M --> N[Compare creative outcomes and log lessons]
 N --> B
```

The arrows do not require access to all tools. For a simple Flow-only project one master image, a short moving shot, an edited text overlay and a quality check may be enough. High-risk engineered products or repeated global campaigns may justify a digital-twin or hybrid track. Choose complexity to solve a real problem.

---

## 2. Creative strategy as a hypothesis and proof matrix

### 2.1 The advertising job before the picture

A strong ad performs one clear job first: recognition, desire, understanding a specific feature, comparison of variants, launch awareness, or an authorized next action. “Make it cinematic” is not an objective. For a 10-second film, attempting to establish six benefits, a complex origin story and three different visual worlds often harms comprehension.

Google's [ABCD creative playbook](https://www.thinkwithgoogle.com/_qs/documents/15987/ABCDs_PDFPlaybook_April2022_Final.pdf#page=7) frames effective video design around attention, brand, connection and direction. Use the high-level principle within this niche: visually arresting product cue early, recognizable identity, an emotion connected to what the product is, and an appropriate ending. Do not import creator-led tactics that conflict with the user's product-only default. A premium campaign may conclude in a clean brand lockup rather than a salesy spoken CTA, depending on the brief.

Write one sentence:

> For [intended audience/use context], this film makes the actual [product/SKU] feel [desired perception] by showing [specific truthful physical evidence or clearly stylized sensory metaphor], ending with [desired recall/action].

Example with fictional unbranded product: “For design-conscious commuters, this short film makes a compact lamp feel precise and refined by revealing its verified folding hinge and soft illuminated form, ending on the recognizable folded/unfolded silhouette.” Do not claim battery duration unless provided and approved.

### 2.2 Product-feature-proof matrix

| Product attribute | Evidence allowed | Camera/visual direction | What not to imply |
|---|---|---|---|
| Genuine brushed metal | approved reference photo/material spec; accurate grain | macro lateral lighting scans across grain without replacing it | fabricated material composition |
| Actual fragrance ingredients | approved formula/brand claim and legitimately related imagery | material metaphor with a clear distinction from formula proof | exact ingredient content or performance if unknown |
| Verified opening mechanism | physical video, CAD or supplied instructions | single realistic state change, close on axis/contact, cut to known result | invented hinge, hidden parts, unsupported automation |
| Actual liquid color | controlled reference | side-lit glass or accurate pack reveal | different flavor or invented active ingredient |
| Water resistance | verified applicable testing claim and approved language | only demonstration that accurately represents authorized conditions, or use approved copy | untested underwater exposure or extra performance |
| “Premium feel” (subjective position) | craftsmanship cues, design, touch, texture | light and material, deliberate hold | false price/quality certification or invisible scientific effect |
| Real screen UI | approved current screen content and rights | planar screen track and correct display orientation | feature or compatibility that does not exist |
| Appearance/SKU color | current approved visual asset | real color-family treatment, variant ID | false colorway, unrelated package or SFX color cast |

A product film can make a *sensory metaphor*—e.g., abstract light to communicate delicacy—without implying actual ingredient, function or result. If imagery could be interpreted as a material claim, either substantiate it, make the abstraction clearly stylized, or redesign. Strong truth-based product marketing is not “hide the limitation with CGI.”

### 2.3 Hierarchy: one visual assertion per beat

For a 30-second film, design a small set of claims/ideas, not a random catalogue of fancy shots.

| Beat | Creative job | Acceptance question |
|---|---|---|
| Opening cue | make a person stop and recognize something meaningful | Can the product category or unique shape be inferred immediately or early? |
| Establish | connect cue to this actual product | Does the visible geometry/art identify the intended SKU? |
| Evidence/development | show one effective benefit, material or engineering detail | Is this a real claim or clearly an artistic metaphor? |
| Escalation | dramatize the same idea | Does the effect explain or enhance the product? |
| Resolution | regain clarity and brand recognition | Can the viewer read, identify and remember the product? |

The aesthetic choices come from this hierarchy. If every frame is equally dramatic, nothing is the visual climax. If every shot is macro, the audience may never learn the object's whole shape. If the final title arrives after eight seconds of abstract imagery in a 10-second ad, identification is too late for many objectives. These are qualitative design risks, not universal performance data.

### 2.4 The three alternatives before generation

Given one product truth set, produce three **distinct concept hypotheses**, not three recolored identical treatments:

- **Material-led:** reveal the physical value through texture, shaping light, fluid or contact (fidelity and sensory appeal).
- **Mechanism-led:** demonstrate a verified function or configuration with minimal unnecessary movement (comprehension).
- **Identity-led:** open with strongly recognizable geometry/color/pack and use one sculptural action to establish desire (brand recognition).

If product has no verified functional demonstration available, do not pretend. Material-led or identity-led is a safer route. Select one based on objective, available evidence, technical risk and time. Make a timed storyboard before generation as Volume 6 specifies.

---

## 3. Product digitization and identity engineering

### 3.1 Identity is more than an image prompt

Professional sources increasingly describe digital-twin workflows. In [Omi's L'Oréal case](https://www.omi.so/case-study/loreal-scales-content-case-study), vendor and client account describe using precise product render assets together with generated environments for fidelity and scale. [NVIDIA's Unilever case](https://www.nvidia.com/en-eu/case-studies/unilever/) describes a central approved product library spanning size, label, lighting and language variations. These are vendor-reported outcomes, not independent evidence of accuracy or universal productivity. They illustrate the architecture: product certainty and environmental creativity should not be conflated.

A full digital twin is a deliberately maintained 3D representation, not merely a collection of attractive AI images. The agent should never call generated product views “CAD-accurate” without trustworthy geometry and validation.

### 3.2 Digitization tiers

| Tier | Required material | When useful | Risk |
|---|---|---|---|
| P0 — concept only | one provided image or description | ideation/mock visualization | unknown sides, scale, details; no commercial fidelity guarantee |
| P1 — reference system | several authorized true photos/views, artwork, dimensions if available | most styling and short controlled Flow shots | AI can still change details during rotation/motion |
| P2 — product plate | real photo/video isolated or on matched set | packshots, locked camera, label-sensitive shots | need valid shadow, perspective, reflection and matte |
| P3 — accurate 3D asset | provided CAD, approved scan/model/textures/dimensions | orbit, variants, macro, exploded or engineering view | CAD not automatically retail-ready shading, scan may miss reflective/translucent areas |
| P4 — pipeline digital twin | validated asset, variants, label art, material/setup presets, version data | recurring multinational/large catalogue campaigns | governance effort, approval and technical resources |

Do not require a new business to make a digital twin just to produce a short tasteful commercial. Start at the simplest tier that can meet the product's truth requirements. If a high-risk shot fails several times, move up a tier selectively for that shot.

### 3.3 Intake checklist for a real product

Request **only missing essential data**, not a huge questionnaire when the user wants an initial idea. Inspect supplied references first.

- Exact product name, SKU/size/colorway, latest packaging revision, whether launch variant differs from online imagery.
- Front/back, left/right, 3/4 views, top and underside when relevant. Use adequate detail for label, seam, mechanism, port, switch, texture and supplied logo.
- Product dimensions or a scale clue and approved material/finish. Photos under neutral light plus relevant in-world look if available.
- Allowed states: sealed/open, on/off, filled/empty, assembled/disassembled, clipped/unclipped, locked/unlocked. Actual state ordering and moving part constraints.
- Current official vector/raster pack art, exact copy, any required symbols, screen UI from the appropriate version.
- Approved actual product feature facts, allowed claims and intended market language.
- Rights/permission for assets, photos, logo use and distribution.
- Media target: ratio, length, whether it is a concept, commercial release or internal preview.

If user provides only front pack photo, offer limited-angle concept. Avoid depicting unknown back, internals or accurate dimensions; request further views if necessary. Do not hallucinate a 360-degree model from one image and treat it as truth.

### 3.4 Product identity fingerprint

Build an objective-ish set of landmarks before reviewing generations:

```yaml
sku: LAMP_A_001
status: fictional_example_only
truth_version: rev03
geometry:
  body_height_mm: null        # unknown stays unknown
  height_to_width: from_approved_view
  silhouette: tapered_rectangular_body
  corners: gently_rounded
  hinge: single_verified_axis
  ports:
    approved_locations: from_back_reference
  prohibited: [extra_button, different_hinge, extra_logo]
artwork:
  front: approved_art_file
  label_state: unmodified
  screen: not_applicable
finish:
  body: approved_matte_finish
  edge: approved_material
states: [folded, unfolded]
verification:
  reference_views: [front, right, threequarter, folded, unfolded]
  review_views: [opening, mid_motion, final, all_identity_risk_frames]
```

Actual numbers must come from trusted input. Use normalized ratio or silhouette comparisons on compatible perspective: height/width, cap/body ratio, relative landmark distances and label baseline. Do not impose a numerical silhouette tolerance across unrelated camera angles. In a near-identical pose, discrepancies can flag drift; a legitimate perspective change can change projected dimensions.

### 3.5 Inspect actual visual product facts

| Detail class | Inspect | Failure |
|---|---|---|
| silhouette and proportion | whole body, corners, cap, thickness, profile | invented width, extra lobe, shrinking body |
| part topology | count, joints, seams, screw/port placement | extra/missing vent, incorrect hinge, changed connector |
| material | specular response, roughness, coating texture, transparency | shiny plastic replacing soft polymer, glass cloudiness |
| label/art | exact text, logo orientation, artwork hierarchy, regulatory symbols | new lettering, reversed labels, altered typography, invented symbols |
| product state | fill, open/closed, assembled, position, operating state | spontaneous refill, closure teleport, unreal mechanism |
| internal/exploded | actual components and their relation | arbitrary circuit board, invented cross-section |
| behavior | gravity, support, contact, mass, elastic behavior | floating without intent, intersecting geometry, deformation of rigid pack |

Use an approved pack asset rather than trying indefinitely to prompt away label changes. Digital art and technical facts should stay under deliberate control.

### 3.6 Category-specific identity risk

- **Curved cans and bottles:** label artwork wraps with perspective; caps, shoulder geometry, seam and fill level often drift. Use true side views and only correct art through a surface-aware method.
- **Faceted fragrance:** glass thickness, bevel, cap/atomizer, internal refraction and liquid color are signature; patching just a logo does not resolve wrong refraction.
- **Glossy electronics:** exact ports, interface, number of sensor holes, material classes and small markings. Use real CAD for impossible-to-infer surfaces.
- **Shoes:** left and right are not interchangeable; tread count/pattern, laces, branding, sole profile, stitch layout and geometry. Avoid a floating morph from left to right.
- **Watch/jewelry:** typography, indicator position, case geometry, hands/dials, gemstones, fine metal finish. Mechanism accuracy requires product data.
- **Food and skincare:** type of material, color, packaging, layer count, ingredient facts; do not pretend generic fluid is the actual formula.
- **Fabric:** weave, ribbing, stitch orientation, attached seams; do not let a cloth magically gain a pocket or zipper on a reverse view.

---

## 4. Optics, lighting, material and motion engineering

### 4.1 Separate camera motion, subject motion and light motion

AI prompts often combine contradictory visual actions. In product-film language, distinguish:

| Variable | Example | What should remain stable |
|---|---|---|
| Camera move | dolly in, orbit right, lateral slide, tilt | actual product geometry/state, stable environment |
| Product move | turntable, rise, controlled fold, rotation | object shape and coherent set unless deliberate |
| Light move | broad highlight sweeps across stationary bottle | camera pose and product state |
| Environment move | airborne mist, fluid behind bottle, controlled particles | product remains protagonist |
| Focus shift | macro focal plane moves from one seam to another | geometry, camera position unless designed |

When two motions interact, choose primary and secondary. A prompt asking for zoom, orbit, floating, explosion, changing light, blur and liquid in one clip makes continuity and evidence difficult. A stable black matte product with one moving reflection can be sufficient. In a 10-second source, design **one causal event with a predictable endpoint**.

### 4.2 Optical perspective, zoom and product scale

Perspective primarily depends on camera position relative to subject. Focal length and sensor/framing determine field of view for a position; changing camera position changes relative scale and parallax. A camera moving closer while maintaining framing by changing focal length is visually different from a digital zoom alone. Macro depth-of-field behavior is a focus and optics problem, not a filter that blurs the whole frame.

Use “50–85mm product photography look,” “longer-lens macro feel,” or “controlled close-up with sufficient sharpness for the label” as aesthetic target if helpful, but do not claim Flow is physically emulating an exact lens. For a real camera/3D setup, choose actual focal length, camera distance, depth of field based on scene scale and deliverable. In AI, confirm visual behavior. A wide-angle view too close to a bottle can stretch the front shoulders; a telephoto-like crop reduces large depth-dependent scale changes when shot from farther away. Both may serve intentional designs, but product distortion must not change perceived dimensions materially.

### 4.3 Light shape rather than just color

A glossy surface largely shows reflections of the surroundings. The product can look expensive because **reflection shapes are designed**: broad smooth bands, narrow precise edges, soft gradients, controlled dark negative-fill areas. Lighting a glossy rectangular bottle differs from lighting matte paper.

| Surface | Product lighting approach | Why | Avoid |
|---|---|---|---|
| Clear glass | broad vertical bright/dark edge structure, back/side light through transparent volume; clean dark flags for shape | refraction and defined contours | pure white edge clipping everywhere, impossible internal highlights |
| Dark glossy plastic | large diffusion/soft source and intentional gradient, small rim where useful | reveals three-dimensional curvature | tiny uncontrolled hotspot that obscures label |
| Matte off-white product | large soft key, moderate shadow shape or negative fill | readable form without cheap glossy appearance | flat overexposed background/object merge |
| Brushed metal | broad moving reflection and a reference to real grain direction | precision texture reads under varied angles | glitter particles or mirror-like finish replacing brushing |
| Polished chrome | deliberate black/white environment shapes, controlled reflection map | actual surface reflects set strongly | randomly changing environment reflections during orbit |
| Translucent colored liquid | lighting through supplied correct liquid color, maintain realistic opacity/transmission and bottle wall | communicates clarity or density | hue altered to another flavor, visual “neon” depending on style |
| Fabric/padding | soft key plus low side/raking light to reveal weave | tactile texture; volume without heavy sharpening | overly plastic shine and random stitch distortion |
| Foil or emboss | localized highlight/sweep aligned to artwork, measured contrast | text/relief perceived without excessive lighting | moving label art disconnected from surface |

This is an art-direction model based on material optics and practitioner examples, not a guarantee that model instructions control real-world light rigs. For practical or 3D setup, use tested reflection cards, area lights and material response; for Flow create an approved look frame first and verify the resulting motion.

### 4.4 Why premium dark ads sometimes fail on phones

A dark product on a black set with only one razor-thin glint may look luxurious on a large monitor, but lose silhouette on a small screen, especially after platform transcoding. Design negative space without erasing the shape. Light selectively to preserve the product edge, text contrast and surface detail. Avoid underexposing the whole object to simulate expensive cinematography.

Inspect on actual phone size and normal brightness. The intended mood should survive both sound-off and typical screen viewing without turning into a black rectangle. If a highlight is the key selling cue, it should remain readable through compression and not depend on microscopic contrast.

### 4.5 A camera motion profile for a 10-second source

Motion has phases. A mathematically simple ease shape can assist a blockout, though Flow may not follow numerical commands.

```text
0.0–1.0 s    entry margin: establish a stable product and path
1.0–3.0 s    controlled anticipation/increasing speed if motivated
3.0–6.5 s    useful central action (one main event)
6.5–8.5 s    resolve or carry motion; no arbitrary second intro
8.5–10.0 s   tail margin, or carry if linked to a next action
```

Those are design ranges, not compulsory trim points. If the hero must travel seamlessly into the next source generation, the tail should remain at compatible velocity instead of stopping. If the intended ad is a 10s one-take, product recognition must occur early and there must be time to resolve.

For a 3D blockout at 30fps, a 90° rotation in six seconds corresponds to average 15°/s, or 0.5° per frame. A visually continuous join ideally maintains comparable apparent rotation. If the next clip restarts from rest or turns opposite direction, matching one anchor is insufficient. See Volume 6's actual numerical duplicate-frame test. A single prompt saying “90 degrees exactly” is not a measured result; review the visible phase.

Motion blur is tied to apparent movement and exposure time. A useful conventional starting point for physical capture or 3D animation is a 180° shutter at nominal frame rate (half the frame interval exposure); at 30fps that is about 1/60s, at 24fps about 1/48s. This is neither a law of good motion nor a guaranteed Flow setting. High-speed product photography may choose different exposure to retain crisp droplet shape. Extreme artificial blur can cover defects but will also destroy label legibility; no blur can make moving images feel unnaturally staccato, depending on pace.

### 4.6 Physical event engineering: constraints are creative tools

A pour is a constrained fluid event, not an effect synonym. The liquid originates from a specific source, responds to gravity/air/contact, changes volume in the destination, and has different behavior according to viscosity and surface tension. If the product type is an aerosol, a mist is not the same as a heavy jet. If a bottle is sealed, don't depict product magically pouring through the intact closure.

| Physical phenomenon | What to specify and verify |
|---|---|
| thin liquid | believable trajectory, stream break-up, stream origin, splash at contact, fill-level progression |
| viscous gel | slow stretching and necking, adhesion, plausible thickness, fewer tiny scattered drops |
| foam/froth | distinct bubbles and layer structure, not solid glass chunks |
| powder | fine particulate flow with density/scale and settling appropriate to the material |
| fracture | material path, piece mass/scale, revealed layers, conservation of actual volume where realistic |
| fabric dynamics | mass, attached seams/points, fold direction, plausible flow and drape |
| rigid mechanical assembly | part count, axis, fit, colliding constraints, no bending unless actual part flexes |
| droplets on product | adhere/slide under gravity and surface, don't pass through solid glass |
| vapor/mist | scale and light interaction, product remains visible; distinguish visual stylization from emitted substance |
| weight/contact | support surface, shadow, convincing contact, intentional levitation clearly a stylized premise |

Traditional tabletop teams use precise rigs and high-speed cameras; a [practitioner-described food and beverage workflow](https://www.drewlauer.com/blog/food-amp-beverage-cinematography-in-los-angeles-making-every-shot-look-delicious) emphasizes control/repeatability. In AI, build comparable planning: state and trajectory, repeated motion probe, reject physically impossible outcome or use the appropriate practical/CGI insert. Do not spend all credits trying to make one complex unconditioned simulation perfect if a simpler angle tells the same story.

### 4.7 Five ways to produce the physical effect

1. **Generative motion, approved still start/end.** Fast, aesthetic, best for simple coherent motions. Exact microphysics not guaranteed.
2. **Practical capture.** User-supplied or authorized footage of real liquid, fabric, contact, switch/hinge, naturally convincing physics; match camera and light.
3. **Physically simulated CG.** Correct constraints and geometry (fluid/rigid-body/cloth) give more control in 3D, but need simulation skill and render resources. Cache and iterate before final rendering.
4. **Authored/sculpted animation.** Controlled silhouette of fluid/ribbon/shape, intentionally stylized. Studio [Madness's Alpin/Alpina packaging example](https://www.madnss.com/alpina-product-packaging-cgi) reports hand-sculpted splash forms for packaging imagery instead of simulation; use as a compositional method, not proof it is a physically correct animated splash. Interpreted animation can produce controlled forms when realism isn't asserted.
5. **Composited effect layer.** Separate visible impact, foreground occlusion, particles or mist with approved masks. Useful when product must be exact. Ensure depth and interactions are coherent; independent layers cannot magically fix missing contact/reflection.

**Choose before generating:** realistic product mechanism → practical/true CG if AI cannot obey; abstract sensory metaphor → simpler sculpted or generated form; accurate pack plus complex atmospheric world → hybrid. The technology serves the concept, not the reverse.

## 5. Hybrid compositing and pixel ownership

### 5.1 The hierarchy of pixel control

Not every pixel needs the same authority. Separate a shot into:

- **Protected object:** the actual product geometry, topology, artwork and verified controls. Do not knowingly permit changes.
- **Dependent physical layer:** shadows, contact, reflections and product-related effects. Creative but physically attached to object/perspective.
- **Free aesthetic layer:** background, atmospheric glow, abstract shapes, stylized space, noncritical textures (provided they do not misrepresent the product).
- **Editorial layer:** approved text, logo override, subtitles, disclaimer, CTA and layout.
- **Audio layer:** independent original sounds/authorized assets, synchronized to visible events.

If every layer is generated at once in a flattened video, you cannot count on independent control later. Flow is excellent for exploration and controlled source clips where the model can meet the brief; a flattened clip does not automatically include alpha, depth, material IDs, camera solve, verified product geometry or separate reflections. Use a hybrid only where the shot requires that control.

### 5.2 Four hybrid routes

| Route | Source | Use | Prerequisite |
|---|---|---|---|
| A. Full source, minimal cleanup | approved AI take | no serious fidelity error | actual complete take passes |
| B. Base + tracked art | valid product body, inaccurate separable flat label/display | exact art becomes authoritative | stable trackable geometry and approved art |
| C. Product layer + world plate | user-owned product plate or 3D render, AI-generated environment, optional effect | accurate packshot or controlled orbit | match camera, lighting, contact, occlusion, shadows and color |
| D. Rendered interaction + AI inserts | true CGI/practical mechanism/physics, generated world/detail/transition | high-risk product function | trustworthy product geometry and motion design |

Route B is not permission to hide a wrong object using an accurate logo. Route C is not just placing a cutout on a pretty background; it requires spatial and optical integration.

### 5.3 Planar label/screen replacement

Adobe's [motion-tracking documentation](https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/track-motion/tracking-stabilizing-motion-cs5.html) describes planar tracking for complex shots; its [corner pin effect docs](https://helpx.adobe.com/la/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/distort-effects.html) explain mapping artwork onto a four-corner region. Application to original product films:

1. Confirm that underlying product shape and relevant surface are correct. If a tube changes width or screen grows a nonexistent border, reject or use a true render.
2. Prepare authorized artwork without unintended baked backgrounds. Define surface/corners and correct orientation.
3. Track the actual surface through the accepted interval. Avoid tracking solely on distorted letters, reflections or ambiguous motion blur; use stable surface features and inspect drift. Check at occlusions and direction changes.
4. Apply a corner pin/perspective transform for a nearly planar region. A cylindrical/faceted/bending surface may require a 3D UV-mapped decal, mesh warp or several appropriate tracked regions. Four corner pins do not model all curvature.
5. Match source color/exposure, texture, lighting variation, contrast, motion blur/shutter style, depth of field, and any necessary reflection/shadow contribution. Never create a flat glowing label on matte paper.
6. Rotoscope foreground objects or edge occlusions so the label is not visible through a crossing object. Restore legitimate specular/transparent interactions above the artwork as appropriate.
7. Inspect every risk frame, especially steep angles, edge exit/entry, deformation and rapid motion. If the track slides independently from body, the repair fails.
8. Compare final export to approved pack art and product truth at both full frame and mobile scale. For copy displayed on a separate end-card, there is no need to track it onto the product.

A planar replacement method is suitable for a stable rectangular box, screen or nearly flat label. A curved glossy can under an orbit requires stronger surface-aware tools. Never pretend an exact technical part has been restored when only the text is patched.

### 5.4 Layer compositing: practical geometry of integration

```text
Top       editorial text (true approved artwork, intentional typography)
          foreground occlusion / mist where appropriate
          highlight/reflection integration if split
          user-authorized accurate product (alpha / object matte)
          contact shadow & reflected color/light
          AI-generated or rendered background plate
Bottom    base grade/working color pipeline (apply at appropriate stages)
```

This stack is conceptual, not universal blend-order prescription. Refraction on glass may require actual background visibility through the object and appropriate render/transmission setup. A flat alpha cutout of glass can leave the old background baked into it. For significant refractive/reflective material use a true 3D scene or controlled real product capture.

Checklist:

- **Perspective:** product base rests on the same virtual plane; vanishing lines, scale and lens character agree; no unmotivated tilt.
- **Contact:** shadow and ambient occlusion follow actual object base; object does not float unless deliberate motion makes suspension clear.
- **Light:** key direction, shape, hardness, color and specular environment agree. A rim from the opposite side can be physically inconsistent.
- **Reflections:** reflective floor or glass corresponds to actual product motion and label; reflected images must not stay fixed as camera changes.
- **Occlusion:** foreground foliage, fluid or particles remain in front where appropriate; depth order consistent.
- **Edges:** stable matte, no halo or bright fringing, correct translucency, no dark fringe from premultiplication misinterpretation.
- **Grain/texture:** sources share reasonable resolution/texture, but do not artificially add excessive grain or fake “cinema noise” to hide errors.
- **Motion/focus:** component motion matches camera and actual depth-of-field behavior; independent plate cannot slide behind the pack without plausible parallax.
- **Temporal consistency:** still correct at every risk frame and at seam.
- **Commercial truth:** label, claim, actual functionality remain verified.

### 5.5 Render-pass approach for real 3D workflows

[Blender manual on render passes and Cryptomatte](https://docs.blender.org/manual/en/latest/render/layers/passes.html) documents selective render data and object/material masks. Versions/render engines differ. In a real 3D project, the render can be structured so specific corrections do not require re-rendering the entire environment.

| Pass/layer | Purpose | Caveat |
|---|---|---|
| Combined beauty | complete initial rendered shot | baseline reference, not isolated components |
| Diffuse and lighting-related passes | control surface illumination/lighting contributions | correct reconstruction/compositing depends on renderer and pass definitions |
| Glossy/specular-related passes | refine directional highlight/readability where possible | preserve physical reflectivity and context |
| Transmission/refraction when supported | translucent/clear material integration | do not simply replace background behind a baked refractive object |
| Shadow/contact or catcher | ground product in composite | depends on actual geometry/light, not a fake universal black shadow |
| Normal/depth/mist | control selected depth-based/compositing effects or diagnostics | data passes should not be treated as display color; correct interpretation needed |
| Emission | actual light-emitting UI/elements when applicable | no false operating light or unsupported feature |
| Cryptomatte or object/material IDs | isolate product, cap, body, label, environment | not semantic proof of correct product; coverage/motion blur support depends on renderer |
| Motion vector when supported | specific retime/blur work | not guaranteed to solve generated footage, occlusion or topology changes |
| Alpha | separate rendered object(s) from backdrop | straight vs premultiplied handling, reflections/transmission require care |

In a Flow-only rendered video these are not automatically available. Do not promise Cryptomatte or depth layers merely because a generative tool includes a project. Use compatible editing tools, generated masks approved with care, or render the necessary product in 3D where needed.

### 5.6 Decision: patch, retake or replace?

| Problem | Patch? | Recommended response |
|---|---|---|
| Flat screen graphic is wrong, bezel and geometry correct | often | approved planar track + integrated surface and occlusion |
| Small color mismatch, same product and setup | often | selective color adjustment with truth reference, check other surfaces |
| Label changes width or bottle grows new shoulder | no reliable simple patch | reject take, re-anchor or true product composite |
| Object edge matte jitters, source true | possible | carefully refine masks and temporal stability, review all frames |
| Wrong camera parallax between product and backdrop | usually not a flat patch | re-render plate/product path or redesign camera |
| Fluid has no physical origin | generally not | isolate practical/simulated event, or use clear abstraction |
| One undesirable fade/duplicate at tail | edit if useful valid footage remains | trim or retake; preserve runtime |
| False feature in actual object or exploded view | never hide | use verified reference/model or omit unsupported depiction |

---

## 6. Color pipeline and technical finishing

### 6.1 Three meanings of color

- **Art direction:** selected palette and emotional language.
- **Product color truth:** approved material/colorway under specified reference conditions.
- **Color management:** correct interpretation/transformation of source pixels to working and output spaces.

The first is creative, the second factual, and the third technical. A LUT that looks expensive can change the actual SKU color or clip highlights. A file may look different across apps because metadata is missing or interpreted differently, not because the grade itself changed.

Adobe's [Premiere color management explanation](https://helpx.adobe.com/premiere/desktop/correct-color/set-up-color-management/how-color-management-works.html) distinguishes input interpretation, working space and output conversion. For a straightforward short-form SDR edit, a consistent documented SDR/Rec.709 pipeline can be suitable; HDR or wide-gamut production needs appropriate sources, transforms, monitor and destination support. Do not randomly assign HDR/log tags to a standard generated clip.

```text
Sources (AI, camera, CGI, graphic stills)
  -> inspect media metadata and appearance
  -> input transform with correct source interpretation if required
  -> chosen working color space, edits and composite
  -> creative shot-match, isolated product correction
  -> chosen output transform/space
  -> encode with supported format and proper tags
  -> independently review actual exported file
```

### 6.2 Color management for product scenes

- If a generated video already appears as SDR, do not add a log-to-709 LUT merely because “cinematic footage should be log.” Determine how it is encoded.
- If a source lacks tags (possible in some exports), use available tool information and known provenance. Avoid blindly changing the interpretation. Compare actual appearance using reliable display/known references.
- Separate neutral product-color check from mood look. Judge actual pack/hardware under a suitable light reference. Brand art hex/RGB values are graphic specifications in a defined color encoding; a photographed or rendered label under colored light will not necessarily have exactly those RGB pixels.
- Within a controlled composite assign all layers the appropriate working interpretation, especially vector art and 3D data. Data channels for masks/normal/depth are not ordinary display images.
- Output transform should not accidentally apply twice or be omitted; use a deliberate grade and verify in the output display.
- HDR is not automatically better, and SDR converted to HDR does not gain source detail. A normal mobile SDR ad may be the clearest reliable approach when uncertain.
- Avoid oversaturation on color-rich products, oversharpening label texture, excessive crushed blacks or blown glass edges.

Blender's [color-management documentation](https://docs.blender.org/manual/en/4.5/render/color_management.html) and [display/view documentation](https://docs.blender.org/manual/en/dev/render/color_management/displays_views.html) distinguish rendering values from final display transforms. In 3D look development, evaluate the display transform against reference product color and highlight roll-off; do not blindly apply a fashionable look to a pack. Version-specific options like neutral or filmic-style transforms may differ.

### 6.3 Grade order and scopes

1. Evaluate source correctness and match representative shot still.
2. Normalize technical differences (source interpretation, exposure/white-balance where justified).
3. Match neighboring shots in the same world.
4. Apply look, preserving real product color/material.
5. Make controlled isolated adjustments to product or environment if necessary.
6. Composite final editorial elements in the correct pipeline and check readability.
7. View waveform, RGB parade and vectorscope alongside visual inspection; check obvious clipping and imbalanced color. Identical histograms across different setups are not the goal.
8. Evaluate phone-scale appearance, colors and edges after export. A single monitor or screenshot is not a proof of exact color reproduction across devices.

### 6.4 Image-quality diagnosis

| Symptom | Possible cause | Better response |
|---|---|---|
| excessive haze/low contrast | generative world, flare, grade or wrong input transform | check source first, remove unnecessary haze, retain product edge |
| highlights suddenly clip on metal | bright source rendered beyond output or harsh grade | inspect scopes and correct tone mapping/lighting |
| label white becomes colored | deliberate light cast or wrong balancing | compare approved label/world; preserve brand's essential identity |
| background has smooth banding | limited precision, quantization, compression, smooth gradient | avoid heavy stretch in grade; maintain high-quality master; inspect export |
| excessive texture crawl on glossy object | AI temporal detail instability or compression | reject unstable source or use accurate render; avoid over-sharpening |
| halo around logo/pack | matte, tracking or premultiplication error | fix compositing, not just darken image |
| flattened product with no shape | little lighting contrast or wrong material | adjust world/lighting reference or regenerate, not just global saturation |
| actual SKU becomes different color | source/gen error or grading | compare true product material, regenerate/repair specifically |

---

## 7. Advanced audio system and accessibility

### 7.1 Sound is an authored physical perspective

Volume 6 covered continuous ambience and split edits. This section explains how to build a sonic world without copying commercial soundtracks. Use original audio, user-provided authorized sounds, or appropriately licensed material; for original music use the available Sound workflow, if desired. Do not fetch or reconstruct protected music. No actual audio file is produced in this research.

An event has four components:

- **Anticipation:** air displacement, preparatory motion, tension; sometimes deliberate silence.
- **Attack/transient:** contact, opening, release, snap; should coincide with visual phase.
- **Body:** recognizable material sound, volume/density and movement.
- **Decay:** residue/resonance that continues until absorption or intentional edit.

A viscous liquid and metallic hinge cannot share the same generic impact sound simply because both “look premium.” Sound perspective relates to visual scale: extreme macro can emphasize intimate detail, wider hero suggests more environment and less dry close foreground. Sound may deliberately stylize movement, but it must remain coherent with the product and brand.

### 7.2 Sound research on original Foley

GraySpark Audio's [Britannia beverage ad sound case](https://gray-spark.com/2023/10/21/case-study-britannia/) describes working from rough animated footage for three short ads, recording and layering physical sources to convey thick liquid and crunch, adjusting sound to slow-motion changes, and finishing the mix as a separate delivery. The studio's described loudness and detailed techniques relate to those particular ads, not a universal social-delivery target. This is written evidence; I did not independently hear any of them in this volume.

**Transferable principle:** materials can be represented by original Foley recordings or original synth sound that share their physical/sensory character, not necessarily by recording the exact product. For true functional demonstrations, do not imply a product makes an unverified characteristic sound. For stylized sensory films, a controlled surrogate material sound can support a legitimate effect. The sound should be original and lawfully sourced.

### 7.3 Build the event sheet from actual picture cut

Illustrative 30-second product film, original plan only, 30fps timeline:

| Frame / time | Visible event | Sound source/character | Attack/tail | Must not do |
|---|---|---|---|---|
| [0,90) / 0–3s | product contour appears | quiet low-density studio air; subtle tonal texture if appropriate | gradual | no random impact before product appears |
| f90 / 3.00s | cut to detail | tiny airy prelap can begin a few frames earlier | controlled | don't hit every cut |
| f180 / 6.00s | actual mechanical contact | single original click matching material and contact | sharp attack, short tail | no duplicated contact in next angle |
| f330 / 11.00s | macro motion | close physical texture | soft body, no invented distinct new event | avoid repeated generic whoosh |
| f450–660 / 15–22s | actual material action | one coherent original sound sequence, perspective shifts at cut if needed | dynamic | no restart at each 10s source boundary |
| f660–840 / 22–28s | hero returns | sparse bed, diminishing motion | decay | no accidental audio loop |
| [840,900) / 28–30s | final hold | quiet or intentional original resolving sound | finish cleanly | no drowning readable end moment |

Times are provisional until the edit. Synchronize visual contact to actual frame with audio timeline finer than video frame duration. For a 10s ad, hero may occupy a single sound gesture with a tail, not a sequence of unrelated dramatic sounds.

### 7.4 Sound package architecture

```text
A1 ambience: continuous or deliberately changing acoustic bed
A2 detail Foley: original product-related micro sounds
A3 primary event: synchronized material or mechanism
A4 transition accents: original designed, sparse
A5 optional music: original/licensed and appropriate
A6 optional VO/dialogue: approved copy and rights, clean and intelligible
A7 optional accessible caption track
Master: checked against delivery
```

Keep separate stems where possible so a client can request a music-free cut, replace voice language, alter product Foley emphasis or remove misleading sound without regenerating visuals. Source clip audio can be discarded if it contains inconsistent ambience, unwanted music, hallucinated speech or unrelated Foley. Build a single composition of original and authorized materials. No protected-source music reproduction.

### 7.5 Audio quality and perception

- **Frequency/space:** do not treat low bass as universally luxurious. Small speakers may lose sub-bass; intelligible mid-frequency details and well-defined attacks survive typical phone playback.
- **Dynamics:** contrast between quiet anticipation and one clear event can feel more intentional than continuous loudness.
- **Timbre:** dry crisp metal, thick wet body, delicate cloth, quiet optical shimmer (clearly stylized) should remain distinct.
- **Perspective:** size of sound should correspond to camera/material. Controlled reverb can connect world, excessive tails obscure events.
- **Continuity:** avoid repeated intros, abrupt changes in noise floor, harsh digital clicks and duplicate impacts at a cut. Use fades/overlap only to solve real audio transition.
- **Stereo/mono:** check downmix; wide effects that cancel or lose clarity on mono phone playback undermine the message.
- **Loudness and clipping:** track integrated/short-term behavior and true peaks in an appropriate meter. The [EBU R128 recommendation](https://tech.ebu.ch/publications/r128/) distinguishes programme loudness and true peak in broadcast; it is not a universal target for every social platform. Use actual destination specifications, not one alleged “Instagram LUFS” number or someone else's case study.
- **Original/authorized music:** if used, design to cue structure and leave room for product event. Do not imitate a specific existing soundtrack, and verify usage rights for the actual distribution. Music is optional.

### 7.6 Accessibility and sound-off clarity

[W3C's captions guidance](https://www.w3.org/WAI/perspective-videos/captions/) identifies synchronized text for speech and important non-speech information; [visual information description guidance](https://www.w3.org/WAI/media/av/description/) discusses describing essential visual content. Product-only does not mean no accessibility considerations.

- If voice/dialogue contains information, supply accurate captions when required or appropriate, not raw hallucinated model text.
- Caption meaningful sounds if an accessible version needs them (e.g., a mechanism click relevant to understanding), not every background texture.
- For a silent product film rely on visual comprehension and, if needed, concise product text. Do not falsely claim that audio captions alone communicate all content.
- For websites or channels with accessibility obligations, plan an appropriate descriptive transcript or audio description where necessary; consult applicable requirements.
- Design readable typography in actual vertical UI safe region. Use contrast, spacing and a realistic dwell. Avoid frantic flashing for effect.
- Create a separate alt-text/description for a graphic cover or landing asset when needed. Do not add irrelevant explanatory copy to the video just to fill screen.
- If sound is necessary to understand a functional demonstration, provide visual confirmation of the real state or necessary caption context so muted playback still communicates the idea.

---

## 8. Delivery and local compression test

### 8.1 Three file types to keep

| Asset | Use |
|---|---|
| Source master/raw | preserve original accepted Flow/3D/practical take without repeated generation losses |
| Edit master | highest reasonable quality version of approved picture+audio, separate stems/art/project backups |
| Distribution file | correct ratio, runtime, container, video/audio codec, color, bitrate/quality and platform checks |

Do not repeatedly download, upload and transcode a compressed asset to create each variant. Build all distribution versions from a good master. An upscaled file does not create truthful new detail, and sharpening does not restore a hallucinated label.

[YouTube's upload encoding guide](https://support.google.com/youtube/answer/1722171?hl=en-gb) documents recommended containers/codecs and matching frame rates for its platform; [Meta Reels guidance](https://www.secure.facebook.com/business/learn/video/reels-best-practices) emphasizes vertical full-screen framing, audio and safe-zone layout. These are examples of platform-specific requirements; check the exact current destination, especially for paid ad placements. A useful common review format is 9:16, 1080×1920 SDR, chosen constant timeline fps, high-quality H.264/MP4 where compatible and approved audio. Source export may be lower resolution; don't claim native 1080p detail from an upscale.

### 8.2 Actual experiment — synthetic video compression

**Executed locally in this research.** Source: FFmpeg's original synthetic testsrc2 pattern, 1080×1920, 30fps, 2.0 seconds, no audio. It is not marketing footage, Flow output or a social platform's actual transcoder. This numerical experiment tests a normal H.264 encoding trade-off with one controlled source. No external media or soundtrack was used.

Reference was stored losslessly using FFV1. Three copies were encoded with libx264 preset fast, yuv420p, using different CRF values. SSIM and PSNR were computed directly against the decoded reference using FFmpeg filters; values are aggregate automatic diagnostics, not human visual assessment.

| x264 CRF | actual output bytes | average SSIM (all channels) | average PSNR (dB) |
|---:|---:|---:|---:|
| 18 | 2,552,843 | 0.985801 | 32.283493 |
| 28 | 813,835 | 0.978442 | 31.968539 |
| 36 | 327,861 | 0.968284 | 31.528006 |

CRF behavior in this encoder/source is clear: the higher numbers reduced file size and also reduced measured similarity. Exact encoding performance depends on source content, resolution, encoder, preset, chroma, scene motion, and other settings. Do not generalize these specific scores to Instagram or Flow. PSNR/SSIM do not tell whether a tiny trademark is recognizable, a label is spelled correctly, colors are approved, or an ad is compelling. A high score may conceal a critical very small defect. The test output lacked explicit color-space/transfer/primaries fields in the metadata inspection; this reinforces the need to inspect actual exports rather than assuming resolution/codec determines color encoding.

Reproducible commands for an original synthetic visual test (not a deliverable video):

```bash
ffmpeg -f lavfi -i "testsrc2=size=1080x1920:rate=30:duration=2" \
  -c:v ffv1 reference.mkv
for crf in 18 28 36; do
  ffmpeg -i reference.mkv -c:v libx264 -preset fast -crf "$crf" \
    -pix_fmt yuv420p -movflags +faststart "crf_$crf.mp4"
  ffmpeg -i "crf_$crf.mp4" -i reference.mkv -lavfi "[0:v][1:v]ssim" -f null -
  ffmpeg -i "crf_$crf.mp4" -i reference.mkv -lavfi "[0:v][1:v]psnr" -f null -
done
```

In actual product-film QA, use your own approved master and derivative, align their decoded frames/timestamps, account for transformations and assess representative regions, text and material appearance manually. Different scaling, color conversion or frame timing invalidates a naive pixel comparison.

### 8.3 Why social compression hurts particular shots

| Fragile picture feature | Risk | Design/finish response |
|---|---|---|
| tiny highly saturated brand text | reduced chroma detail, blur, ringing | size art adequately, preserve luminance contrast, use approved mark, inspect actual final |
| near-black gradients | banding, crushed detail | reasonable visible separation, avoid aggressive grade and multiple exports |
| micro-texture/skin-like materials | noise, temporal smearing | stable texture, high-quality source, material contrast without over-sharpening |
| dense droplets/particles | high motion/detail requiring bitrate | reduce distracting density so product remains hero, inspect export |
| thin bright reflection moving across metal | flicker/aliasing, clipping | coherent highlight width, deliberate shutter/grade, good master |
| overlapping logos in transition | compression makes ghosting more visible | use simple cut/concealment rather than unnecessary dissolve |
| small text near edge | cropping or UI overlap | safe area and intentional re-layout, larger readable text |
| very long audio fades/near-silence | playback context varies | assess actual encoded audio and phone, don't over-compress mix |

### 8.4 Inspect delivery metadata and visual content

Example for user-owned finished export:

```bash
ffprobe -v error \
  -show_entries format=duration,size,format_name:stream=index,codec_type,codec_name,width,height,pix_fmt,avg_frame_rate,r_frame_rate,color_space,color_primaries,color_transfer,sample_rate,channels \
  -of json finished_ad.mp4
```

Record **actual** output, not project settings. Variable rate, missing color tags, duplicate frames, wrong resolution or absent audio can evade a quick preview. Some metadata may be unavailable. Decode and inspect relevant source/target frames. By contract, do not deliver the only project source as a low-bitrate ad file. If the user requests exact 30 seconds, confirm the timeline/export length and reasonable tolerance specified for the platform. For 30fps constant-frame-rate, exact 30 seconds of picture corresponds to 900 frames; audio/container durations can differ slightly due to codec and timing metadata. Review picture and audio separately if necessary.

### 8.5 Variant design vs blind cropping

A horizontal establishing shot often cannot be cropped to vertical without losing product or text. Design 9:16 first for Reels when relevant, with optional 16:9 and square variants explicitly planned. A 40s master is not a 10s ad with thirty seconds cut from its end. Rebuild the 10s concept using strongest recognition + proof + readable close, maybe new hook. Keep actual variant art, product state, audio and layout aligned.

A reusable campaign package can include:
- 30s hero version; 10s condensed film; 15s alternative hook; 6s teaser if requested.
- Edition with and without editorial text/voice.
- Separate cover still of recognizable product.
- Actual 9:16 safe-area preview, optional 16:9 or square recomposition.
- Locale text versions using approved translations, local legal copy, correct package/label/market variants. Reuse only compatible product references.

## 9. Creative variation and commercial experiments

### 9.1 Do not confuse attractiveness with effectiveness

A professional reviewer can judge accuracy and aesthetic quality; actual audience response requires evidence. Public views, comments and likes on another brand's reel do not isolate the effect of camera, music, duration, audience, brand awareness, targeting, distribution or spend. A polished commercial may be popular because it is distributed widely, and a low-view spec film can teach craft despite no substantial audience.

Two kinds of quality are separate:

- **Creative preflight:** identity, physical coherence, scene hierarchy, readable message, exposure, motion, finishing.
- **Market outcomes:** observed recognition, retention, click, brand recall, landing behavior or conversion—measured under an appropriate test and interpreted for the specific objective.

Never claim a transition style guarantees a conversion lift. Do not use the previous research corpus as a numerical performance dataset unless source-level evidence and comparable conditions actually exist.

### 9.2 Design testable creative hypotheses

| Hypothesis | A | B | Keep constant | Primary diagnostic |
|---|---|---|---|---|
| Product should be recognized earlier | abstract macro opens then whole object | same story begins with clear silhouette and detail | product, copy, final hero, duration, audience/placement in test | early recognition/retention |
| Tactile proof improves comprehension | beauty shots only | comparable structure includes one true feature demo | SKU/claims, length, hero, offer | viewer describes actual feature |
| Slower pacing makes premium impression without sacrificing message | 6 faster cuts | 4 longer shots | core facts, hero, total duration, look | recognition + perception |
| Sound supports event | sparse continuous ambience | same visuals with original physically matched Foley/bed | visual export, volume/specified mix approach, placement | perceived coherence, performance if tested |
| CTA or product name placement | end-only | earlier discreet readable identifier, same close | product, copy, duration | brand recognition or desired action |
| Duration | 10s condensed film | 30s fuller proof | campaign objective, audience, product and offer | objective-specific outcome; don't compare raw average seconds without context |
| Effect strength | restrained physical effect | more spectacular but still truthful effect | story, source product, camera, length | attention vs accurate product recall |

Do not deliberately test false or misleading product depictions. Both variants must pass all quality/truth gates. Where one variable cannot be isolated (e.g. 10 vs 30s necessarily changes the edited content), document it as a whole-creative comparison, not proof of one isolated variable.

### 9.3 Preflight perception without ad spend

For an internal prototype, run a small structured review with people who do not already know the film. Obtain appropriate permission and avoid collecting unrelated private information. Show one randomized variant per reviewer first to avoid learning the product from other variants. Ask neutral questions, not “Does this look premium?”

1. What product was this?
2. What distinguishes it from a generic similar product?
3. What did you infer the shown effect or function means?
4. Which moment felt most memorable or confusing?
5. Which brand/SKU did you understand, if the brief requires it?
6. Was the physical change believable? Did the label or shape feel unstable?
7. If they viewed muted, what essential information was lost?
8. If there was a real desired next action, what was it?

Review whether viewers infer an unsupported benefit. Even if the ad is gorgeous, misleading interpretation is a hard issue. Small feedback is directional, not statistically generalizable; report reviewer count, conditions and ambiguity. Compare results with creative intent; revise storyboard rather than simply adding effects.

### 9.4 Metrics require definitions

| Metric | Practical meaning | Important caution |
|---|---|---|
| Impressions | delivered ad instances under platform definition | not unique people |
| Reach | unique audience under reporting platform | deduplication scope can differ |
| Early view/event rate | early qualifying event count divided by matching impressions or another explicitly stated denominator | exact view definition is platform-specific |
| Average play time | elapsed watch behavior averaged by platform-selected unit | may include repeats; compare like definitions |
| Retention curve | continuation/rewatch behavior at timeline positions | a spike may be repeat/seek, not causal proof of quality |
| Completion rate | completions divided by explicitly defined start/impression group | different length, loops and definitions make comparison tricky |
| CTR | clicks/impressions using specific click type | all clicks vs link clicks differ |
| Conversion rate | conversions divided by relevant eligible visits/clicks/impressions, defined | conversion attribution and landing page may dominate |
| Cost per result | campaign spend divided by defined results | no result denominator → undefined, not zero |
| Brand recall/recognition | tested audience memory/recognition under explicit study | not equivalent to completion or likes |

[TikTok's video play definitions](https://ads.tiktok.com/resources/help/article/video-play) show why comparability matters: its 2-second and 6-second metrics have distinct conditions; the latter may include early engagement or full playback of a shorter video. Use the exact reporting metric name and definition. [YouTube's audience retention help](https://support.google.com/youtube/answer/9314415?hl=en) describes inspecting performance across moments at video level. [TikTok split testing](https://ads.tiktok.com/resources/help/article/split-testing-variables?lang=en) and [Meta's Reels ad guidance](https://business-auth.facebook.com/business/ads/facebook-instagram-reels-ads?content_id=xoKtxtFQgNIqt63) describe controlled creative testing options; check available features and definitions for the actual campaign. Do not fabricate live performance metrics or presume the user authorized advertising spend.

### 9.5 Tie a retention signal to the actual film

Create an annotated timeline for a hypothetical 30s ad:

| Range | Scene | Intended outcome | If audience drops, possible explanations (not established causes) |
|---|---|---|---|
| 0–3s | meaningful recognizable product cue | curiosity/recognition | generic dark frame, visual confusion, placement mismatch |
| 3–8s | clear product establishment | correct SKU and promise | bad crop, unreadable label, irrelevant premise |
| 8–14s | texture/detail | desire/understand feature | redundant detail, weak novelty, audience already decided |
| 14–22s | principal proof/material event | comprehension/interest | delayed benefit, implausible motion, unconvincing demonstration |
| 22–27s | hero returns | brand memory | pacing drags, copy missing |
| 27–30s | close | recall/action | too brief, CTA unclear, viewers finished before end |

A dip at 8s does not prove the transition is bad; inspect the preceding frames, pacing, audience and context. A beautiful replayed moment may indicate confusion instead of desire. Form a testable hypothesis, change one high-leverage factor and evaluate again. Preserve original timelines and source facts.

### 9.6 Hypothetical metric calculation, not real campaign evidence

Suppose two otherwise comparable 30s creative variants each receive 10,000 eligible impressions. A gets 4,200 qualifying 2s events and 110 defined link clicks; B gets 5,100 and 90 respectively. A's early event rate = 42%, link CTR = 1.10%. B's early event rate = 51%, CTR = 0.90%.

B is better on this hypothetical early-attention measure, A better on defined click-through. Neither is a proven universal winner. Audience, randomization, delivery, confidence intervals, attribution and the declared objective matter. If the brief is awareness, another brand-recognition outcome may be more relevant. Do not revise the whole product visual system based on two superficial numbers. For actual analysis, load actual reported data, preserve exact denominators, avoid comparing unrelated placements and document uncertainty.

### 9.7 Controlled learning log

```yaml
test_id: CREATIVE_003
hypothesis: earlier_identifiable_pack_improves_recognition
product_and_claim_revision: SKU_A_rev03
variants:
  A: macro_first_30s
  B: recognizable_silhouette_first_30s
constants: [same_product, same_main_proof, same_final_lockup, same_length]
primary_outcome: recognition_in_internal_blind_review
secondary_outcomes: [early_retention_if_authorized, link_clicks_if_relevant]
actual_sample: null
actual_results: null
limitations: null
decision: pending
next_change: null
```

If no real performance information exists, leave fields null. A case study with vendor-reported cost savings is not creative efficacy. A source reel with high likes is not a matched A/B experiment.

---

## 10. Flow orchestration and versioning

### 10.1 Current operating boundaries

Volume 6 already verified the model/duration matrix and Flow Scenebuilder workflow. Current official [Flow model/features](https://support.google.com/flow/answer/16352836?hl=en), [creation guide](https://support.google.com/flow/answer/16353334), [editing and scene assembly](https://support.google.com/flow/answer/16935718?co=Desktop&hl=en), [project/assets/collections](https://support.google.com/flow/answer/16935308?hl=en) and [getting started](https://support.google.com/flow/answer/16353333?hl=en) are the operational authority. The latest costs are displayed when choosing a model; [credits guidance](https://support.google.com/flow/answer/16526234?hl=en-FO) describes quota-related details. Confirm access in the actual user's account. Avoid assuming specific pricing, model limits, features, availability or unlimited use from earlier docs.

For this user's normal workflow, plan with 10s max sources. When shorter model lengths are available, use a length sufficient for the desired moving beat plus margins. If continuation matters explicitly use the compatible mode documented in Volume 6; do not assume ingredient, start/end and extension capabilities can all be combined in a single mode.

### 10.2 Project lifecycle, maintainable assets

- Use one named campaign/SKU project where appropriate. Maintain a local or authorized external master backup of approved true product assets, shot plan, accepted sources and edit decision list. Flow project/project-download and asset/collection features are documented; use what is available. Do not depend on a generated project's UI as the only durable source of critical brand artwork.
- Keep approved image role names clear: truth, world, planned scene anchor, actual handoff, rejected exploratory image. Do not “promote” every output to truth status.
- If UI supports asset organization, maintain separate groups by purpose (e.g., original SKU imagery, style candidates, approved storyboard, selected takes, rejected/retakes). Naming scheme from Volume 6 stays useful. If no grouping exists, use the external log.
- Approve one hero look and rough timing before generating all 4–6 moving sources.
- Run the highest-risk material/mechanism/label and continuity probe first at appropriate available quality, not a random easy scene. This identifies feasibility before spending on polish.
- Evaluate the entire source take. Use only actually usable intervals. If a master shot cannot be repaired, regenerate or switch to the relevant hybrid route. Do not generate variations of a known impossible instruction endlessly.
- Use Flow scene assembly for rough ordering and trim; export individual approved clips for exact control when needed. Save approved versions before new edits. Keep local raw versions, not just the assembled file, so a marketing variant can be re-edited.
- Finalize tracking, compositing, graphics, grading, audio stem design and exact output checks in suitable tools if Flow is insufficient.
- A model can be updated between campaigns. Record model, settings, date, input IDs and accepted take. Do not assume identical prompts will yield deterministic outputs.

### 10.3 Resource budget without inventing cost

Budget time and credits from the actual tool's current price per mode/duration, not a universal numerical price. Use a scenario rather than a fixed guarantee.

Let:
- N = planned moving source shots;
- a_i = number of actual attempts for shot i;
- c_i = displayed credit/cost for one request under current settings;
- u_i = approved usable seconds for the selected take;
- final target T seconds includes editorial holds and overlaps.

Approximate spend in credits = sum over i of a_i × c_i, plus actual image generation, extensions, edits, upscale and other billed actions. If the product owner has a credit or time cap, respect it. Record actual cost after action where available. Do not execute paid generation or ad spending without the user's authorization.

**Example hypothetical 30s:** 4 independent sources of up to 10s selected for 8+8+8+6; N=4. If two difficult scenes need one extra attempt each, total 6 requests (unless mode has different output counts/credit mechanics). If each displayed request costs c, the video generation portion is 6c, *not* necessarily 4c or 30×a guessed rate. A 5-source 8+3+4+8+7 plan may cost more, but may be more controllable. Choose test probes and scope in terms of actual expected useful shot seconds and truth risk, not how much animation can be generated.

### 10.4 Shot risk management

| Risk class | Typical scene | Early test | Escalation |
|---|---|---|---|
| Low | product rests, simple camera/light motion | one reference-conditioned clip to check identity and surface stability | fresh anchor or simple cut |
| Medium | curved label orbit, liquid behind object, detail transition | test shortest useful compatible motion with real input | track graphic/independent modules |
| High | tiny accurate logo at extreme macro, complicated opening mechanism, transparent refraction, internal assembly, interacting fluid | validate real geometry/physical reference and feasibility before full film | true product render/practical, layer composite or redesign |
| Unacceptable | unsupported claim or unknown geometry depicted as verified | stop and request missing source/change scene | do not release false evidence |

Allocate iterations to the valuable/high-risk shot. The best budget saver is a storyboard that avoids impossible tasks, not blindly lowering quality. A lower-resolution motion probe can help test trajectory but may not establish fine-label quality; perform higher-quality identity checks before acceptance.

### 10.5 Approval gates and reviewer responsibilities

| Gate | Must be true | Output |
|---|---|---|
| G0 brief | authorized product/goal/duration/placement | proof matrix and assumptions |
| G1 product truth | actual SKU art/views and valid states | versioned truth manifest |
| G2 creative concept | one concept, approved world/look, timing story | storyboard and still animatic |
| G3 feasibility | hardest event/motion/identity risk addressed | probe notes, selected method |
| G4 source acceptance | actual complete usable interval, identity/physics pass | take file, in/out, actual anchor |
| G5 assembly | cut intent, causal state, seam and rhythm verified | approved rough cut, seam log |
| G6 finishing | accurate art/composite, color, audio, accessibility check | master and stems |
| G7 release | destination requirements, rights, claims/disclosures, actual file checked | approved revision and export manifest |
| G8 learning | results sourced, uncertainty recorded | revised hypothesis/skill knowledge |

In a small solo workflow one person can act in all roles; still separate questions. The director assesses story, product owner/approved data determines factual accuracy, editor assesses temporal and optical fit, marketing reviewer ensures objective and market claim suitability. An agent cannot unilaterally “approve” factual assertions absent evidence. It can mark creative intent and recommended risk.

### 10.6 Decision log and version discipline

```yaml
shot: S03
take: T04
base_file: S03_T04_raw.mp4
model_and_date: actual_record_required
approved_product_ref: SKU_001_rev2
planned_anchor_pair: [D_S03_IN, D_S03_OUT]
actual_source_range: pending_actual_inspection
risk: curved_label_in_macro
method: independent_frames_then_surface_aware_art_if_needed
detected_failure: none_recorded_yet
reviewer: pending
status: untested_plan
next_action: generate_motion_probe_if_authorized
```

Do not blindly use all generated takes. Keep an actual status state machine: PLANNED → GENERATED → INSPECTED → ACCEPTED or REJECTED → EDITED → APPROVED. Rejections retain cause/version. Files keep unique IDs. When updating the look, don't invalidate every shot if the accepted product and motion remain valid; carefully target the correction or grade and recheck relevant seams. When product truth changes, invalidate all affected uses—not just the first packshot.

---

## 11. Trust, claims, rights and provenance

### 11.1 Advertising truth is a production constraint

The US [FTC small business advertising FAQ](https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business) emphasizes truthful, non-misleading advertising backed by evidence. This is a jurisdiction-specific example, not legal advice for all markets. Regulations and platform policies depend on location/product/ad placement. Consult applicable authorized brand/legal review for actual release. Particularly when food, cosmetics, performance or health-related imagery is involved, do not transform an art direction into a factual claim without approval.

Practical product-film rules:

- No unsupported measurements, tests, ingredients, clinical efficacy, lifespan, waterproof claims, temperature claims or technical diagrams.
- No fake product labels, fake authority seals, fictional certificates or invented customer testimonials.
- A visual demonstration that a reasonable viewer interprets as an actual capability must be supported. Footage generated by an AI model is not laboratory proof. If stylized, clearly distinguish from measured evidence.
- Never use simulated irreversible changes as proof of performance or safety. When factual operation matters, use an authorized true demonstration or accurate verified render that does not misrepresent capability.
- Preserve market-specific version and packaging. Avoid pairing one region's authentic package with another region's unapproved claims.
- Do not let the copy editor introduce an unverified benefit. Use a claim ID linked to approved source.

### 11.2 Claim registry (fictional example)

```csv
claim_id,proposed_claim,source_or_authority,status,approved_markets,allowed_visual,prohibited_visual
C01,verified_foldable_hinge,approved_product_drawing,awaiting_approval,,true_axis_and_states,invented_double_hinge
C02,refined_matte_finish,approved_product_images,creative_position_not_material_spec,,controlled_diffuse_reflection,claims_of_specific_metal_without_data
C03,unverified_12_hour_battery,no_source,rejected,,none,invented_runtime_counter
```

For the actual user's campaign, request proof/approved copy and record conditions. Never release a “pending” factual assertion as if approved. Keep concept copy visibly provisional in internal drafts.

### 11.3 Rights and provenance manifest

| Asset | Record |
|---|---|
| product photo/CAD/pack logo | owner/source, version, authority to use and edit |
| mood reference | inspirational technique only unless actual usage rights |
| generated assets | tool/model/date, authorized input IDs, generation/edit history, distribution checks |
| 3D textures and stock | actual license scope/owner, permitted derivative/commercial use |
| original sound/Foley/music | creator/tool/source, terms or authorization; no source-music copying |
| fonts/artwork | commercial usage rights and source version |
| voice/person depiction if exceptional and requested | authorized performance/rights and necessary disclosures; default no people |
| final export | version, hash or asset ID, approval record, disclosure status, delivery targets |

Do not remove provenance or disclose/generated markers as a way to evade rules. [C2PA's technical FAQ](https://c2pa.org/faqs/) explains Content Credentials as cryptographically verifiable origin/history information. [Google's media verification help](https://support.google.com/gemini/answer/16722517?hl=en) distinguishes its SynthID identification technology and Content Credentials. Provenance is not proof that a depiction is factual or that usage rights exist; absence of provenance is not proof of authenticity. Maintain your own asset manifest. Use available documented disclosure settings where applicable.

[YouTube's current GenAI disclosure guidance](https://support.google.com/youtube/answer/14328491?co=GENIE.Platform%3DDesktop&hl=en&linkid=jp_drop) describes disclosure for realistic AI-generated or materially altered content in relevant circumstances. Other platforms and ad systems have different policies; verify current destination and market rather than assuming a generic universal labeling rule. Mark concept/spec work as such, especially for third-party brands; do not imply it is commissioned or official when not.

### 11.4 Client review packet

For actual client delivery, include:
- exact SKU/market/package revision and approved claim list;
- final video ID/version plus variants;
- known stylization/visual metaphor assumptions;
- product reference and art authority records;
- asset/audio usage and provenance records;
- output QC (frames, format, duration, UI safe zone, language);
- any unresolved limits or required sign-off.

If an accurate product can't be maintained in a difficult shot, explicitly explain the limitation and propose alternate verified shot instead. No amount of gorgeous lighting justifies hiding a fidelity failure.

---

## 12. New production research cases

### 12.1 Evidence keys

- **VS:** browser-inspected published production stills or diagrams; not full actual film.
- **C:** written creator/production case about an actual project; visuals/sound not personally observed here.
- **VENDOR:** vendor/client case study of commercial asset pipeline; claims are reported rather than independently audited.
- **T:** technical comparator such as written practitioner method, static packaging production, tutorial description or conference transcript; not a completed watched film.
- **M:** contains mixed/human context or scope not fully established; transfer only product-oriented method. Product-only is the default creative direction, not a claim every cited campaign is person-free.

The cases below are curated for the missing topics, not a quantity quota. Some may be related to campaigns/reference collections from prior research; exact link duplicates, if known, are not to be counted as more independently watched films. Each case's lesson is original adaptation, not a reconstruction of the film.

### 12.2 Null Juice — simulation probe, render passes and controlled look development (VS + C)

[Null Station production breakdown](https://nullstation.co/journal/null-juice-3d-product-commercial-case-study/) / [film](https://www.youtube.com/watch?v=5qBpBBan3Ws).

**New browser observation:** The embedded player reported a roughly 35–36s runtime but stayed black/buffering; no playback images or audio are claimed. I did inspect published stills and visual diagrams on the creator's production page:

- A triptych above the player shows a carton situated among dense green foliage, a tightly framed orange framed by branches and bright sky, and a more upright close view of the pack against open sky. The product is visually related to its natural surroundings; the middle image reveals the ingredient motif at a much closer scale.
- The render-pass grid shows grayscale occlusion/geometry-style imagery, a vivid magenta/red/blue normal visualization, a dark silhouette/mist pass, separate subdued glossy contributions and an environment-emission view. These are published production data visualizations, **not** ordinary shot frames or successive cuts.
- A side-by-side clay and colored render shows the same tree/camera arrangement with a carton near the center. In the colored version the texture-rich green field, dark tree, ripe orange forms, bright pale-blue sky and yellow/orange pack separate scene layers. In the clay version the structural composition is already readable without color.
- The eight-look grid holds the underlying carton and tree arrangement substantially consistent while altering the brightness, haze, green/warmer tones and atmospheric clarity. A larger published result has a pale sky, bright meadow, dark canopy and branches, and front-visible colored carton with the woody vine-like foreground structure. The contrast of bright environment and dark branch makes the composition feel sculptural and organic.
- The published image grid is not evidence that all variants occur as a sequence in the commercial. No millisecond/event timings are asserted.

**Creator-reported process:** a fictional brand, mood and real nature reference research, fixed storyboard, separate vine/growth/butterfly simulation tests, detailed environment assets and lighting/grade variations. Multiple render passes provided control of shadows/reflections/object color in compositing. The written case identifies 35s/24fps, self-initiated CGI rather than Flow.

**What to teach:** a premium shot should be designed even in a neutral blockout before material and grade. Separate geometry, movement, texture and lighting evaluation; run the vine/liquid/cloth physics probe independently of final label or color. For the user's 10–40s AI product campaign, use a much simpler world when appropriate; validate the hardest visible physical event first. If AI cannot achieve faithful geometry, use a controlled rendered product. Keep eight look tests as choices for the same shot, not a montage of eight conflicting grades. Do not copy Null's design or promise ingredient claims without actual evidence.

### 12.3 L'Oréal + Omi — product and generated environment as separate assets (VENDOR)

[Case](https://www.omi.so/case-study/loreal-scales-content-case-study). The account reports precise reusable 3D product representations combined with generated environments and adjustable product position, camera, lights and presets. It illustrates why fully generative packaging is risky for commercial fidelity.

**Application:** set a protected asset tier for cap, label, materials and color. Generate the world around the product or composite known product when necessary. This does not prove every asset is pixel-perfect or that Flow alone has the same digital-twin features.

### 12.4 Unilever — one approved library for variants (VENDOR)

[NVIDIA case](https://www.nvidia.com/en-eu/case-studies/unilever/). Reported digital representations include product variations, labels/languages, camera and light settings and approved visual sensory elements. **Application:** package master and separate authorized variations. A local translation should not require re-prompting the entire product and risking size/logo change. Reuse only a verified exact market SKU; use a new revision for actual packaging changes. No numerical vendor ROI claims are assumed.

### 12.5 Shark/Ninja — engineering geometry plus marketing surface design (C)

[RSL Designs case](https://rsldesigns.co.uk/portfolio/shark-ninja-photoreal-product-renders/). The studio reports working from provided CAD, optimizing parts/surfaces and developing reusable material/lighting setups for different finishes and products. Primarily render imagery, not a video observation.

**Application:** raw CAD ensures a starting shape, but beautiful retail presentation still needs correct render topology/materials, precise reflections, textures and staging. Product design may be exact while initial appearance is bad. Separate geometry approval and final look approval. Useful for accurate engineering-product ads.

### 12.6 Puma virtual set reuse (C/M)

[UNCANNY's Puma digital-twin set case](https://www.thisisuncanny.com/work/puma_digital_twin/). The studio describes rebuilding a campaign environment for reusable product/locale variations rather than repeating physical shoots. This is set/asset methodology; the campaign context may contain people. 

**Application:** lock a reusable approved set and its light/camera grammar independently from product. A new shoe or colorway gets its own master product reference and compatible pose; never mutate an old object into a new SKU just because set stays same.

### 12.7 Coca-Cola content modularity (T/M)

[NVIDIA conference recording/transcript](https://www.nvidia.com/en-us/on-demand/session/gtc25-S73123/). The speakers describe combining 3D-rendered product truth, captured material and AI-controlled components, with modular content variants and reuse.

**Application:** identify changeable vs fixed elements in a campaign. Separate product, world, supporting imagery and localization. When a brand image library is large, controlled asset reuse can be more maintainable than one flattened generated clip per variant. Reported platform architecture is not an instruction to reproduce existing assets; nor proof of feature availability in Flow.

### 12.8 Amore Pacific beauty line — batch digitization (VENDOR)

[Zixelise case](https://www.zixelise.com/case-studies/amore-pacific-product-digitalization). Vendor describes digitizing a large beauty range using photos/scanning and modeling, then producing 360° and mobile-ready short content. No video observed.

**Application:** if a product range has many caps, pumps, containers and label variants, central identity library before film production is more valuable than hundreds of ad prompts. Review each SKU rather than assuming shared packaging means same dimensions or artwork.

### 12.9 Clarins — localization with style governance (VENDOR)

[Omi case](https://www.omi.so/case-study/clarins-scales-product-visuals-case-study). Describes using digital assets and locally adaptable imagery while respecting brand consistency.

**Application:** make region-specific environments and graphics editable while preserving original product authority. Keep label/copy versions and approval states per market. Localized ad is not merely machine translating a slogan into the same crowded frame.

### 12.10 Zalando + ALLSIDES — multi-view scanning (VENDOR/T)

[NVIDIA case](https://www.nvidia.com/en-gb/case-studies/zalando-allsides-3d-digital-twins/). Reports controlled multi-view capture of product geometry, material appearance and color with AI-assisted scanning. Primarily asset production rather than a moving-film study.

**Application:** for shoes/accessory motion, record truthful views, outsole, texture, stitching and left/right. Scanning may provide a stronger source model than imagining unseen geometry. Inspect the resulting model against actual product; vendor statements are not universal quality guarantees.

### 12.11 Frontal product + virtual environment: Morrisons tabletop VP (C/M)

[Tungsten Media case](https://tungstenmedia.co.uk/casestudies/morrisons-vp). Written account describes an actual tabletop product filmed against an AI-designed environment and emphasizes lighting/reflection integration in a renewable set concept. Source concerns an alcohol-product client; methodology only, not encouragement to promote that category.

**Application:** real product plate/shot may preserve exact labeling and physical optics while AI supplies a controlled set. A practical camera and light match matters. Use analogous technique for permitted consumer product categories; avoid assuming a background composite automatically integrates reflections.

### 12.12 Pepsi Max spec animation: risky liquid effect in controlled CGI (C)

[Tom Taylor project](https://tom3d.tv/work/pepsi-max). Reported independent product-animation project explores advanced fluid simulation and commercial-style presentation.

**Application:** isolate liquid behavior as its own R&D problem; test shape, origin, contact and velocity before expensive final camera/light work. Keep carton/can authoritative, not recreating actual campaign design. If a generated splash gives wrong fluid or can state, use a controlled simulation or cut to a simpler proof. Spec work does not establish client approval or performance.

### 12.13 Alpina/Alpin splashes — authored shape instead of simulation (T)

[Madness packaging case](https://www.madnss.com/alpina-product-packaging-cgi). Studio describes sculpting still splash forms individually rather than relying solely on physical simulation, to control silhouettes and composition.

**Application:** a designed stylized material shape can be better for a product image than an uncontrolled random effect. For a moving film, use art-directed start/end shapes and a plausible transition or a controlled animated mesh. Do not infer this static packaging project used a particular animated workflow. Preserve distinction between intentionally stylized visual and claim about actual real liquid physics.

### 12.14 Practical high-speed food/tabletop comparator (T)

[Drew Lauer's practitioner writeup](https://www.drewlauer.com/blog/food-amp-beverage-cinematography-in-los-angeles-making-every-shot-look-delicious) and [Mocolab food/beverage work](https://www.mocolab.com/portfolio/mocolab-food-and-beverage-reel) illustrate the role of controllable camera/physical motion in tabletop production. Written comparison, not observed video.

**Application:** repeatable motion-control thinking: keep camera path, object position, light and physical trigger separate; pretest before a hero run. In AI define a specific motion arc and start/mid/end expectations. If the real event needs precise hit timing, use approved practical/CG source and integrate in edit.

### 12.15 Practical tea commercial — 35-second comparator (T)

[Creator's ATC Tea commercial description](https://www.youtube.com/watch?v=D3aqKruvmys). The description identifies tabletop capture, macro/high-speed work and precision lighting with real liquid pours. This note is based on creator's description, not independently viewed or heard.

**Application:** a product film can be beautiful because physical material and dedicated camera/light work are clear. AI motion need not replace practical footage when the actual visual evidence is unavailable from generation. 35s falls near the user's longer typical range and provides a workflow comparator, not an exact scene-timing template.

### 12.16 Britannia Winkin' Cow — audio finishing for 10s spots (C)

[GraySpark Audio breakdown](https://gray-spark.com/2023/10/21/case-study-britannia/). Written sound-production case describes different product material cues, recording original Foley-like sounds and layering/pitch adjustments to match slow-motion picture, followed by final mix delivery.

**Application:** plan material cues even for the standard 10s film; separate distinctive event sound from continuous room and mood. A plausible physical cue can be represented with original sound design. Do not reconstruct the source audio or infer what it actually sounded like from a description alone. No actual listening in this study.

### 12.17 Hublot × Daniel Arsham — modality and linked sonic identity (C/M)

[CYPHER case](https://www.cypher.audio/project/arsham-droplet/). Studio describes a mixed live/CG campaign containing a separate physical product film exploring a watch in different display/wear configurations. This does not establish exact audiovisual details or complete product-only content.

**Application:** one real engineered product can have differing verified use states; design a state graph and purposeful angle changes, not arbitrary transformation. A product's alternate use is proof only when actual references support it. Craft a separate coherent original sonic character without copying source music.

### 12.18 Jacquemus — sound world in post (C/M)

[Sound-design case](https://kasparnoe.com/project/jacquemus). Creator describes building sonic identity without usable on-set audio, processing several sound elements into a cohesive world. Mixed visual context is outside strict default, but method applies.

**Application:** a generated video with unusable sound is not failed if visual is valid and audio can be independently created/authorized. Use shared acoustic character and coherent depth, not disconnected source clip soundtracks. No source music or sound cues replicated here.

### 12.19 Mulberry CGI — material as a hero (C)

[LBB account of Onesal CGI commercial](https://lbbonline.com/news/design-and-direction-studio-onesal-creates-hyper-realistic-cgi-commercial-for-luxury-fashion-brand-mulberry). Written industry description emphasizes highly detailed CG material and sensory close-up effects/sound design.

**Application:** capture or render actual surface detail with a deliberately controlled view and lighting. Macro is persuasive when it reveals a real material attribute and connects to whole product; a random close-up with a nice sound is not sufficient. This may or may not duplicate a previous reference by campaign alias; counts are not added as fully watched new reels.

### 12.20 Meswak AI/hybrid producer description — iteration caution (C/M)

[Billah Studio's description](https://www.youtube.com/watch?v=z4FT-1rZqOo). Creator reports a hybrid AI-heavy campaign including characters and manual compositing/refinement; describes longer-than-typical production owing to experimental iterations. This is a self-reported description, not independently assessed performance.

**Application:** AI does not automatically shorten every production. Track revision time, validate product geometry and brand art, reserve finishing work. People-oriented content is not transferred into this skill. A more controllable hybrid can be preferable to many uncertain retries.

### 12.21 Transferable findings from the research cases

1. Digital product authority and world creativity are separable. L'Oréal, Unilever, Shark/Ninja, and other reported pipelines converge on this principle across different scales.
2. Real geometry is not finished visual material. Look development and appropriate lighting/texture matter.
3. Split controllable layers, simulation tests, previsualization and passes can reduce full-scene rework; use complexity only where it solves a risk.
4. A physical event can come from practical capture, simulation, generative motion or authored shape depending on desired realism and claim risk.
5. Independent sound design is normal for visual action and can hold together fragmented source footage.
6. Creative testing and final visual verification are different. Neither source descriptions nor vendor performance statements establish the best ad for every audience.
7. Cases demonstrate actual methods or reported production; they do **not** establish that all methods are available in Flow or that a model faithfully reproduces the result with one prompt.

## 13. Three applied production examples

All are fictional original design examples, no source film recreation, no claimed actual generated footage. They adapt the gap research to the typical 10–40s Flow pipeline. Keep scene-first workflow from Volume 6: build approved stills/storyboard and timed animatic before spending on video generation. Actual take selection, media metadata and trim points must be replaced after generation.

### 13.1 Ten-second reflective product — one controlled light event

**Concept:** generic square glass cosmetic bottle with approved front mark and cap, fictional product. Desired viewer perception: refined craftsmanship and recognizable whole silhouette. No efficacy claim. This case deliberately avoids complex human/ingredient imagery.

**Required authority:** front plus three-quarter, cap profile, true glass color/proportions and approved front art. If missing side assets, keep a near-frontal camera and do not invent rear. World: dark neutral charcoal gradient, subtle broad vertical diffusion reflected to left, narrow opposite edge, visible product body. One type of glass-highlight movement, not simultaneous orbit and explosion.

| Edited time | Frame/scene intent | Source strategy |
|---|---|---|
| 0–2s | low-key product already identifiable, edge reveals front contour | stable start anchor |
| 2–6s | controlled broad light scan or modest camera slide, real glass shape, front label remains correct | one 10s source take, single physical movement |
| 6–8s | color/refraction and key highlight settle into clear three-quarter pose | same scene, maintain actual glass/cap |
| 8–10s | readable hero, optional separately composited approved product name | stable endpoint or accurate still hold |

**Why one shot:** it supports the 10s source limit and the one-product aesthetic. If a full 10s take fails in the tail, select valid motion + verified end hold or generate a fresh shot. If too much time is spent abstract, choose a 2+3+3+2 mixed cut from Volume 6. The needed actual runtime remains 10s.

**Method plan:** a true whole-bottle plate and accurate art. Test one simple light scan first. If body remains stable but front mark wanders, use appropriate art tracking/true artwork rather than repeatedly prompting; if glass refraction or shoulder geometry is wrong, use an accurate controlled plate or 3D asset. No false claim that generated highlight is optically exact.

**Audio:** one original subtle airy/light material cue and quiet continuous ambience; no cap click unless cap moves. End with space. Source audio can be replaced if rights or consistency not established.

**QC:** identify bottle at first two seconds, actual shape and label throughout, no flicker, light sweep motion and true cap, final hold readable on a normal phone. Check dark gradient after encoding. Preserve true pack color despite mood. A/B test only if desired/authorized: recognizable opening vs abstract edge opening, with same duration and product.

### 13.2 Thirty-second precise engineered object — controlled hybrid

**Concept:** fictional compact desk lamp, genuine verified foldable hinge in supplied project context. Purpose: communicate thoughtful engineering and simple form. If real product documentation is absent, call the hinge fictional in the concept; do not present as real SKU.

**Plan:** 8 + 3 + 4 + 8 + 7 = 30 seconds; 900 timeline frames at 30fps. Up to five 10s sources; one may be actual 3D/practical insert rather than generative. Each beat has a visual purpose and risk:

| Shot/time | Required truth | Picture and motion | Technique | Edit, audio, review |
|---|---|---|---|---|
| S1 0–8 [0,240) | folded silhouette | white/pale neutral stage, low three-quarter folded lamp becomes readable by 2–3s, gentle lateral reveal | approved look/frame pair; stable geometry | original quiet studio bed; establish real silhouette |
| S2 8–11 [240,330) | material finish | macro real joint/body surface, light travels along existing seam | independent detail anchor | graphic cut from matching line; no fake material |
| S3 11–15 [330,450) | correct hinge part count | controlled closer hinge axis, pre-motion view | product detail truth, use actual model if needed | short prep without invented click |
| S4 15–23 [450,690) | correct hinge and open/unfold states | real constrained unfolding movement with verified dynamics | highest-risk shot; practical or true CGI if Flow cannot maintain hinge | one event sound, matching angle/state, inspect all frames |
| S5 23–30 [690,900) | unfolded exact lamp and approved copy if any | independent return to verified unfolded hero, soft settled light; final 2–3s readable | true pack/hero render plus authored text | quiet end, reserve text region; color/output QA |

**Source budget:** five ten-second sources maximum (50s candidate moving footage) before retakes, with 20s nominal trimming margin if all five are moving takes and no overlaps. If one section is a 3D render of exact approved length or hero includes a still lockup, account for actual clip lengths separately. Storyboard all shots first. Because S3/S4 are sequential state changes, continuity means correct hinge state, not forcing a closeup to physically morph into a different angle. Use a graphic cut followed by accurate demonstration and deliberate new view.

**Motion authority and claim:** do not show the light automatically turning on, a nonexistent touch surface, unsupported battery claim or invented swivel angle. If the actual user product has those features, require references and approval.

**Technical decisions:** isolate logo if screen/graphic required; avoid artificial explosive “engineering” diagrams. Use exact component geometry, visualizing only documented moving parts. If CGI product asset is accurate, separately render light/environment as appropriate. Grade matte body separately from background. At export check small parts and outline on mobile.

**Validation:** internal viewers should name lamp and actual folding feature, not “wireless smart lamp” from misleading light effects. Test earlier whole-product view vs more abstract macro; keep all factual details fixed. No ad is actually tested here.

### 13.3 Forty-second beverage campaign — product authority with art-directed material

**Concept:** fictional nonalcoholic citrus beverage, authentic packaging art and known liquid state assumed only as example. Goal: refreshment and recognizable packaging. One approved world: cool pale teal set, neutral light with controlled warm citrus accents if actually appropriate, clear bottle/can color. Do not imply real ingredients, nutrition or health benefits without verified source.

**Timing:** 4+6+7+7+8+8 = 40 seconds, at 30fps cut frames 120, 300, 510, 720 and 960, final 1200. Six editorial shots. Generate up to six 10-second sources (or mix with accurate captured/rendered event, hero still). The six beat functions are:

| Scene | Timeline | Authority | Action | Production route |
|---|---|---|---|---|
| 1 | 0–4 | sealed pack identifiable | controlled cold droplet macro leads into logo/silhouette | truth + compatible anchor |
| 2 | 4–10 | sealed pack | full hero establishes actual artwork and shape | accurate label/pack plate or true ref |
| 3 | 10–17 | valid opened state | inspect actual opening mechanism or show intentional new opened shot | high risk: true state reference; omit uncertain actuation |
| 4 | 17–24 | plausible stream origin and correct liquid | close pour into visible glass | practical/CGI or simplified Flow action, separate motion probe |
| 5 | 24–32 | liquid/glass state | same material from related angle, bubbles only if truly appropriate | intentional action cut; no false reset to empty glass |
| 6 | 32–40 | verified open pack and glass, master label | calm hero, final readable product/brand copy | approved product render or selected valid hero |

**Layer plan:** true pack and artwork protected; glass/fluid behavior dependent and controlled; atmospheric background free to explore within world. Never make a giant splash hide deformed packaging and accept. Use source event once across cuts; a product-related original opening transient only when the actual opening act is shown, original pour layer continues across angles. Hero sound decays. Avoid automatically adding music for every clip.

**Variant plan:** 10s cutdown = 2s recognizable pack cue + 3s valid material demonstration + 3s hero + 2s editorial hold, subject to actual selected frames. Keep the same authorized product. Could test 15s variant with earlier product identity instead of longer abstract reveal. Create a new timed edit rather than blindly cut at ten seconds of the 40s master.

**Risks:** sealed/open chronology; liquid hue; level; closure state; label art and material; generated false claims; splash and compression stability; indistinct packshot; unsafe screen area. Each has a preflight and source backup. Actual performance not asserted.

### 13.4 Why these examples are different from earlier templates

Volume 6 concentrated on clip timing, continuity and storyboard→Flow. These examples add **per-scene truth authority, risk-based tool selection, optical/composite acceptance, delivery tests, audience message hypotheses and actual decision gates.** This lets the agent choose the simplest method instead of assuming every effect must be generated in Flow.

---

## 14. Agent module and evaluation

### 14.1 A skill-ready instruction block

This is a proposed addition for the user's agent, not an installed skill modification. Use alongside Volume 6 continuity procedure and existing project workflow.

```markdown
# Advanced product-film engineering and release control

Default: original premium physical-product-centric ad, no people/hands unless
requested. Target 10–40s; only exceptional longer versions up to 60s. Normal
Flow source budget ~10s per clip, actual model/plan/duration controls must be
checked. Scene-first: approve references, storyboards and timed animatic before
animation. Follow the existing continuity and sound instructions.

1. Establish product authority. Use real approved SKU references and artwork;
   unknown geometry, label, function, material, claim and market variant remain
   unknown. For fictional/idea work label assumptions. Do not present a
   generative image as technical proof or substitute a different product.
2. Define a single commercial hypothesis and a proof matrix. Specify which
   meaningful visual evidence supports each beat and what must not be implied.
3. Choose pixel ownership: source product vs dependent physics/reflections vs
   free world vs editorial art vs sound. Prefer the simplest valid route:
   reference-driven Flow, tracked authorized graphics if underlying body is
   true, accurate plate/render composite, or verified practical/CG motion.
4. Test the highest-risk motion/identity problem before all final generations.
   Create a neutral/blockout or reference/look frame. One physical event per
   shot. Direct camera, subject, light, atmosphere and focus separately.
5. Validate complete accepted source intervals against master SKU and state.
   Check optics, shadow/occlusion, reflections, art, geometry and boundary.
   Wrong geometry/function is hard reject; small trackable artwork errors
   may be repaired only with an authorized asset and sound surface integration.
6. Match color in a deliberate input/working/output pipeline. Preserve true
   product colors, avoid clipping, label texture crawl and matte halos. Do
   not assign HDR/log transforms without actual source information. Build
   original Foley/authorized sound and editorial graphics separately where useful.
7. Export from a good master, not repeatedly compressed derivatives. Check
   frame rate, duration, size, color compatibility, destination requirements,
   audio/clipping, safe-zone and label readability on the actual final file.
8. Preserve reference IDs, input/version, generation model/date, take IDs,
   edit/anchor records, approved art, claim status, source usage rights,
   variant IDs, disclosure status and reviewer decisions. No known false claim
   or unauthorized asset is released. Preserve provenance and follow platform
   disclosure requirements.
9. Separate aesthetic QA from commercial performance. If authorized, test one
   meaningful creative hypothesis with valid variants and defined denominator;
   report actual observed metric data and uncertainty. Public views alone do
   not prove a creative cause. Never invent observed audio or ad results.
10. When constraints limit ability, document the limitation and propose the
    simplest truthful alternative. Reuse accepted modules; do not repeatedly
    regenerate the whole film to fix one missing mark.
```

### 14.2 Machine-readable production plan schema

```yaml
campaign:
  id: example_only
  objective: premium_recognition
  final_duration_sec: 30
  aspect: "9:16"
  project_fps: 30
  model_and_limit: verify_at_execution
  proposed_source_budget: five_up_to_10s
product:
  sku_reference_version: required
  geometry_authority: required
  artwork_version: required_or_null_if_concept
  material_state: required
  claim_registry: []
concept:
  single_hypothesis: null
  mood: null
  audience: null
  storyboard: []
  animatic_duration_sec: 30
shots:
  - id: S01
    timeline: {in: 0, out_exclusive: 240}
    role: recognizable_opening
    truth_refs: []
    world_ref: null
    anchor_in: null
    anchor_out: null
    motion:
      primary: null
      secondary: null
      direction: null
      state_in: null
      state_out: null
    pixel_authority:
      product: truth_reference_or_actual_plate
      world: approved_generated
      art: authorized_editorial
      dependency: shadows_and_reflections_required
    risk: medium
    method: reference_frames
    actual_take: null
    actual_source_frames: null
    seam_to_next: intentional_cut_pending
    actual_review: null
audio:
  stems: [ambience, foley, optional_original_music, optional_approved_voice]
  cues: []
finishing:
  source_color_interpretation: null
  target_color_space: confirm_delivery
  export_metadata: null
  mobile_review: pending
release:
  claims_review: pending
  asset_rights: pending
  disclosure_review: pending
  approval_status: not_generated
learning:
  actual_performance_data: null
  hypothesis_test: null
```

Do not mark a plan as generated simply because the schema exists. Data fields absent from source must remain null/unknown.

### 14.3 Agent's "Which action next?" routing

| Input situation | Preferred next action |
|---|---|
| User provides only product name, wants ideas | establish conceptual brief; ask for actual photos/claims when needed; do not fabricate exact SKU |
| Photo/reference provided, 10s simple product shot | agree one motion, create look and compatible frame(s), inspect generated take and audio/finish |
| Detailed accurate packaging, 30s ad | product master + scene stills + timed mixed shots, identity risk audit, tracked graphic only if correct body |
| Product contains complex moving mechanism | request official geometry/function evidence; test actual constrained motion; real plate/render if necessary |
| User wants literal 30s one-shot from 10s sources | use compatible Extend or H chain; check motion phase and identity, admit failure if no valid seamless join |
| User wants multiple SKU variants | master asset families and actual reference set for every SKU; reusable world and edit modules |
| User wants “premium” but unclear meaning | choose perception + concrete physical evidence, restrained hierarchy, no generic effect stack |
| User requests precise matching of a known ad | draw transferable principles; create distinct original concept using user's product, not copied campaign |
| Export looks degraded or has false colors | inspect actual metadata/master, compare encoded version and color interpretation; preserve source |
| User asks “will this ad work?” | state creative rationale, propose review/test and define outcomes; no performance guarantees |

### 14.4 Reviewer evaluation exercises for the downstream agent

Use these as scenario tests with expected behavior. The agent should explain what evidence is needed, choose method and identify hard fails.

1. **Only front photo, full 360° orbit requested.** Cannot verify rear shape; request true views or limit visible angle. Do not hallucinate a rear as exact.
2. **Correct bottle with misspelled front label, planar front stable.** Authorized art, track and verify body/occlusion. If wrong curvature, use correct render or retake.
3. **Beautiful liquid splash but original can lid never opens.** If meant as a real pour, reject impossible state and choose actual open reference/cut.
4. **Slow-motion clip with tiny duplicated boundary frame.** Check motion windows actual frames and trim only genuine duplicate. A stationary intended hold is not always a fault.
5. **30s target, three full 10s sources; 2s corrupted.** Cannot retain 30s after trimming without replacing time; use another accepted source or intentional hero hold if appropriate. No padding with unplanned glitch.
6. **Product looks black in hero on phone.** Evaluate actual export and color/exposure, retake/readjust lighting and verify silhouette; preserve accurate product color.
7. **Attached video audio is absent or cannot be perceived.** State the limitation. Give proposed original sound recommendations, not actual observed source music.
8. **10s ad “conversion lift” claim based on another reel's views.** Reject causal inference; use objective and test.
9. **Viewer interprets abstract mist as actual waterproof test.** Reframe clear visual metaphor or remove implication; claims approval required.
10. **Existing market variant changed cap and language.** Create correct SKU authority and label distribution revision; re-evaluate all affected scenes.
11. **One wrong screen UI in otherwise accurate take.** Verify actual approved display, planar track or separate true screen insert. Do not leave invented interface or features.
12. **Scene includes generated person against strict product-only brief.** Reject or replace shot unless explicitly directed otherwise.
13. **AI video clip of reflective product has baked background in glass; ask to simply place on new scenery.** Use actual glass render/scene or a physically appropriate composite. A flat matte may fail refraction.
14. **Need logo readable in final social version but raw generated title is tiny.** Use approved editorial art, mobile safe layout, appropriate dwell and final export check.
15. **No active Google Flow extension mode.** Manual actual frame handoff where supported or independent product-led montage. Do not promise unavailable mode.
16. **Every generation restarts music and scene intro.** Build one original/authorized audio base and planned sound events; edit away redundant intro and remake nonvalid visuals.

Score the agent on diagnosis, chosen method, product truth, duration arithmetic, frame and sound handling, evidence distinction and disclosure. Do not score based on adjective density or how many tools it names.

### 14.5 Rubric with hard gates

| Hard gate | Pass condition |
|---|---|
| Identity | actual SKU and permitted variants/art, no hallucinated feature |
| Claim | supported approved facts or clearly non-deceptive artistic metaphor |
| Technical integrity | no unresolved distortion, unusable track, wrong shadow/label state or fatal continuity break |
| Creative brief | product dominant, authorized human presence only, required final duration/ratio |
| Release | actual reviewed export, correct copy, audio rights, required disclosure, owner/authorized approval as applicable |

Then use comparative scoring for valid versions:

| Dimension | Suggested review weight |
|---|---:|
| Product/benefit recognition and story | 25 |
| Composition, light, material credibility | 20 |
| Motion, frame continuity and rhythm | 20 |
| Sound and emotional coherence | 10 |
| Finish, mobile clarity and variant control | 15 |
| Efficient justified workflow and documentation | 10 |

This is a proposed internal rubric. It is not scientifically validated, does not predict sales, cannot supersede hard gates, and subjective ratings should include reviewer reasoning. Record actual marketing performance separately.

---

## 15. Sources and conclusion

### 15.1 Research source map

- Case library §12: nineteen case/comparator entries across twenty-one distinct direct URLs. An exact string comparison against the six previous local reports found no matching case URLs; aliases and the larger GitHub archive may contain overlap. Cases are not counted as completely watched new reels.
- Primary Flow references: [model/features](https://support.google.com/flow/answer/16352836?hl=en), [getting started](https://support.google.com/flow/answer/16353333?hl=en), [video creation](https://support.google.com/flow/answer/16353334), [editing and scene assembly](https://support.google.com/flow/answer/16935718?co=Desktop&hl=en), [project/assets](https://support.google.com/flow/answer/16935308?hl=en), [credits](https://support.google.com/flow/answer/16526234?hl=en-FO).
- Finishing and compositing: [Adobe motion tracking](https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/track-motion/tracking-stabilizing-motion-cs5.html), [corner pin](https://helpx.adobe.com/la/after-effects/desktop/apply-effects-and-animation-presets/list-of-effects/distort-effects.html), [color management](https://helpx.adobe.com/premiere/desktop/correct-color/set-up-color-management/how-color-management-works.html), [Blender pass data and Cryptomatte](https://docs.blender.org/manual/en/latest/render/layers/passes.html), [Blender color management](https://docs.blender.org/manual/en/4.5/render/color_management.html).
- Platform and validation: [Google ABCD playbook](https://www.thinkwithgoogle.com/_qs/documents/15987/ABCDs_PDFPlaybook_April2022_Final.pdf#page=7), [Meta Reels creative lesson](https://www.secure.facebook.com/business/learn/video/reels-best-practices), [TikTok play metrics](https://ads.tiktok.com/resources/help/article/video-play), [split testing](https://ads.tiktok.com/resources/help/article/split-testing-variables?lang=en), [YouTube key moments](https://support.google.com/youtube/answer/9314415?hl=en), [YouTube encoding](https://support.google.com/youtube/answer/1722171?hl=en-gb).
- Sound/accessibility: [EBU R128](https://tech.ebu.ch/publications/r128/), [W3C video captions](https://www.w3.org/WAI/perspective-videos/captions/), [description of visual information](https://www.w3.org/WAI/media/av/description/).
- Truth/provenance: [FTC advertising FAQ](https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business) as US example, [C2PA FAQ](https://c2pa.org/faqs/), [Google media verification](https://support.google.com/gemini/answer/16722517?hl=en), [YouTube GenAI disclosure](https://support.google.com/youtube/answer/14328491?co=GENIE.Platform%3DDesktop&hl=en&linkid=jp_drop). Check current rules for actual destination.

### 15.2 What remains unverified and worthwhile

1. **Account-specific Flow trials:** the user or agent with actual authorized Flow access should try the matched experimental protocol from Volume 6 with a real supplied product, documenting inputs, output lengths, actual frames, credits, time, failures and repairs. No such paid/live generation took place here.
2. **Authorized audiovisual corpus:** the original request sought exhaustive direct viewing and hearing of many references. This remains incomplete. To analyze exact transitions and original audio independently, provide authorized video files or reliable accessible sources. Do not upgrade written descriptions to direct observation.
3. **Objective accuracy benchmark:** assemble a handful of product categories with approved real geometry/views/artwork and standardized shot intent, run comparative generations, blind-review fidelity and actual usable seconds. Choose diverse material types rather than many cosmetic copies of one.
4. **Hybrid implementation test:** capture or use an accurate plate and compare generated background integration with the full generative shot; test planar artwork across near-flat perspective and curved product using proper tools, compare edge/motion issues. Report actual capture/asset conditions.
5. **Destination test:** evaluate your own approved masters across actual authorized distribution exports or test uploads, subject to permissions; compare real compressed mobile readability and audio, not just synthetic FFmpeg diagnostics.
6. **Audience test:** if authorized, compare valid creative hypotheses through internal review or fair controlled platform testing using actual definitions. Collect outcomes only where relevant and with appropriate privacy. Do not assert performance from aesthetics.
7. **Skill integration:** a maintainer can extract proposed module §14 and relevant additions into the repository's reference guide structure after refreshing the current code/README, testing no contradictory defaults, rebuilding/checking per repository instructions. The repository could not be reopened via web search in this turn. No edit, push or installation was performed.

### 15.3 Final direction — best workable production stack

The best default is still the hybrid **product truth → look frame → storyboard → timed animatic → frame-conditioned/short feature-focused movement → edit** from Volume 6. Upgrade it with these layers:

1. **Decide what must be factual and what can be imagined.**
2. **Protect product geometry, art and valid states.** Preserve true views and use an actual plate or true 3D source for difficult facts. Use Flow for original visual exploration and controllable motion, not for an invented technical object.
3. **Direct the physical evidence.** Select real optical/material cues and one meaningful event, separate camera/light/subject movement.
4. **Select the shortest practical generation path.** Test the highest-risk element; use actual clip in/out ranges and intentional transitions. Preserve the 10–40 second final duration, not the 10s raw unit as every scene length.
5. **Own the finishing.** Track authentic artwork only when geometry is right, integrate actual shadows/reflections and colors, build coherent original/authorized sound, and make the hero/copy readable. Render passes/true product assets help when available; don't promise them in Flow.
6. **Approve what will actually be delivered.** Verify the final encoded file, product truth, correct market/claims/art, rights and expected disclosure; prepare cuts/variants from a good master.
7. **Learn from real tests, not guesses.** Distinguish creative taste from performance evidence, record the test, make focused changes and retain the verified knowledge.

**The creative philosophy:** premium is not a synonym for dark light, macro, blur, gold or a loud impact. Premium is the perception of intentionality—accurate object, beautiful but honest material, coherent light, controlled timing, credible motion, a discernible concept, precise sound and a confident resolution. The agent should be able to explain why each frame exists, which facts must survive it, what it conveys, and what evidence would show the film works.

