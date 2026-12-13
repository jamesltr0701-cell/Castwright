---
name: character-board-classic
description: "Only for explicit Character Board Classic requests. Generate the legacy 2:1 multiview board with five body angles, four expressions and a hero portrait."
license: "See LICENSE (Apache 2.0 + Commons Clause 1.0)"
---

# Character Board Classic

For creation requests, generate the finished character-board image with the built-in image-generation tool and deliver the image directly. Treat the generation prompt as an internal implementation detail. Do not return prompt text instead of the image unless the user explicitly asks for a prompt-only deliverable.

## Project handoff and drift

For an existing asset handoff or drift diagnosis alone, use the available records and evidence, then stop before generation. For a project delivery, keep the image primary. Return one short line for coordination or shot planning (including Framewright) without invoking another tool or workflow:

`Character + age/state | identity, styling and wardrobe refs by role @ actual version + path | changed / preserved | status + allowed scope + approval source | result link or ID | next step / blocker / stop`

Use the project's selected profile only when relevant, as context, never authorization. Keep private notes out of the handoff. Apply status per reference and role:

- **Candidate**: review only. Missing or conflicting authorization blocks the disputed use. Mark unknowns and keep the last confirmed in-scope reference.
- **Local trial**: cite the decision and exact shot, look or test boundary. Stop there. One cut, a successful test or a newer filename cannot promote it or replace the master.
- **Approved master**: require explicit designation for that version, role and scope in a director decision or authorized project record. Cite it. Costume approval does not transfer identity or authorize other ages.

For drift, check the actual input bindings, versions and roles first, then compare camera angle, occlusion, movement and styling against the approved state. Identify the affected shot or frame and the smallest supported correction. If evidence is missing, report what is unverified. Preserve existing assets and approvals. A suspected board defect requires separate authorization to revise.

## Inputs

Use:

1. One attached character reference image.
2. Character name.
3. A short character introduction, role, or personality note.

If the image is missing, ask the user to attach it and stop. Ask for missing text only when it cannot be safely inferred.

If the reference is a local file that is not already visible in the conversation, inspect it with the image-viewing tool before generation. When calling the image-generation tool, include the reference through its supported image-input mechanism. Never omit the reference or substitute a text-only reconstruction of it.

## Lock the reference

Inspect whether the source is full body, partial body, bust, or close portrait.

First establish one strict reference-look lock from all observable identity traits, proportions, design details, and stylistic rules. Apply it consistently across every angle, pose, and expression.

Preserve:

- face, facial proportions, age impression, skin tone, and distinctive features
- hairstyle and hair silhouette
- all visible costume and accessory evidence
- the source image's actual medium, rendering style, shape language, palette, texture, and finish

Nothing visibly established may drift, relocate, disappear, duplicate, or be replaced; allow only perspective-dependent changes in visibility. Correct an obvious accidental anatomy or generation defect, such as a clearly malformed hand, only when it can be repaired without changing the intended design or stylization.

If the source is cropped, infer a simple coherent full body, lower outfit, and footwear once from visible evidence and the character introduction. Lock that minimal completion across every view. Never use the role to redesign the visible identity or invent decorative detail.

## Exposure and color normalization

Judge technical visibility separately from artistic intent. If the portrait is muddy, unintentionally underexposed, strongly color-cast, highlight-clipped, or so contrast-heavy that the face, costume, or identity details cannot be read reliably, apply restrained color, exposure, and tonal correction when interpreting it for the board.

Correct only enough to:

- restore readable facial, hair, skin, costume, and accessory detail
- recover usable midtones and reduce accidental crushed shadows or clipped highlights
- neutralize an unintended color cast
- prevent the generated board from inheriting avoidable darkness or harsh tonal compression

Preserve:

- the original hue relationships, restrained or vivid saturation character, and recognizable skin and costume colors
- deliberate low-key lighting, chiaroscuro, shadow placement, light direction, and dramatic mood
- the source medium, brushwork, texture, edge treatment, rendering style, and finish
- intentional dark accents, stylized contrast, and palette design

Do not flatten the lighting, turn a low-key portrait into a high-key image, relight the character from another direction, beautify the skin, remove texture, standardize the palette, or convert the artwork into a cleaner or more realistic style.

Use one corrected visual baseline consistently across every view. When technical error and artistic intention are difficult to separate, make the minimum correction needed for reliable identity and costume readability; preserve style over normalization.

## Use the character introduction lightly

Silently compress the introduction into:

- a short role
- one core mood
- one understated posture tendency
- four distinct but character-appropriate expression variations

Use this information to guide stance, gaze, expressions, and the inferred outfit. Do not create narrative scenes or additional pose studies.

## Required board content

Generate exactly one 2:1 board containing only:

1. one large, slightly off-center primary front full-body view, facing the viewer with the head straight, eyes visible, and face sharp and unobstructed
2. one side full-body view in a restrained pose
3. one back full-body view in a restrained pose
4. one complete high-angle top-down full-body view
5. one complete low-angle full-body view
6. exactly four small head-and-shoulders expression portraits: front-facing, left three-quarter, right three-quarter, and side profile; use a distinct expression and matching gaze direction in each
7. one full-height tight hero close-up framed from the shoulders or upper chest upward, with the face rendered at the largest useful scale

Do not add:

- seated, leaning, crouching, action, or alternate-costume poses
- silhouette studies
- detail studies of eyes, hair, hands, fabric, shoes, or props
- repeated portrait rows
- extra turnaround angles
- decorative objects or environmental fragments

## Minimal editorial layout

Create an open 2:1 composition inspired by a premium cinematic animation artbook or fashion character plate.

- Use one clean flat or near-flat background color: soft ivory by default, or one restrained color field derived from the character palette.
- Reserve the rightmost approximately 25% for the tight hero close-up. Fill this zone edge to edge and top to bottom with the portrait image; leave no outer margin or empty strip inside it.
- Frame the hero close-up from the shoulders or upper chest upward. Make the face the dominant readable subject, while keeping the entire crown, chin, defining hair silhouette, ears when identity-relevant, and signature head accessories intact. Do not crop through the face or defining head silhouette.
- Match the reference identity, facial proportions, rendering style, palette, texture, and lighting language in the hero close-up. Do not enlarge the face by changing its proportions or smoothing away identity detail. Place no text or other study over this zone.
- Reserve the leftmost approximately 10–12% for the character name at the top and exactly four clearly separated expression portraits stacked vertically beneath it.
- Use the central remaining approximately 63–65% for the large front full-body view plus the side, back, high-angle, and low-angle views. Keep the front view most prominent and the other views smaller but fully readable.
- Allow restrained pose variation without sacrificing direct comparison of body proportions, costume construction, or footwear.
- Separate every study with clear breathing room. Do not overlap figures or crop any required full-body view, expression face, or the complete head silhouette of the hero close-up.

Avoid grids, cards, visible panel borders, contact sheets, technical diagrams, dense annotation systems, collage fragments, paper scraps, and repeated rectangular image tiles.

## Minimal text

Visible text must never dominate the page.

Include only the exact character name as one clean editorial title at the top of the left section.

Do not show view labels, `NAME:`, `ROLE:`, `CORE MOOD:`, `VISUAL SIGNATURE:`, secondary lines, biographies, paragraphs, slogans, measurements, or technical notes.

## Identity consistency

Keep the same face, facial proportions, hairstyle, skin tone, outfit, inferred lower-body design, footwear, body proportions, visual medium, and palette across every view.

## Generate and deliver

1. Compose one concise internal image-generation specification from the instructions above. Replace all inferred details before generation; leave no placeholders.
2. Use the built-in image-generation tool with the attached portrait as the strict identity and style reference. Generate one board image by default.
3. Inspect the result for identity consistency, complete bodies, the seven required study groups, minimal text, and an open unboxed layout.
4. If the first result has a material identity, anatomy, cropping, text, or layout failure, identify it. Make a targeted regeneration only within the user's current explicit retry authorization; do not infer another paid attempt from a failed result.
5. Deliver the image inline as the primary response, marking unresolved material failures as candidate limitations. Keep accompanying text to a brief completion note. Do not overwrite source references or accept a candidate on the user's behalf.

Do not expose the internal prompt, offer prompt alternatives, or begin another filmmaking workflow unless the user asks. If image generation is unavailable or fails, report the failure clearly; do not replace the requested image with prompt text. A current prompt-only request remains prompt-only and does not authorize generation.

## Internal generation specification

Build the generation request around these constraints:

- Use case: stylized-concept.
- Asset type: premium minimalist 2:1 character identity board.
- Use the attached reference as the strict identity and style anchor.
- Establish a strict reference-look lock before composing the board. Keep every visible identity and design feature fixed across views; permit only perspective-dependent visibility changes.
- State the source coverage and any inferred lower outfit or footwear.
- Preserve the exact visible identity, costume evidence, visual medium, and palette.
- Repair only unmistakable accidental anatomy or generation defects, without redesigning or restyling the character.
- If technical darkness, color cast, crushed shadows, clipped highlights, or extreme tonal compression obscures identity or costume evidence, request restrained color, exposure, and tonal normalization while explicitly preserving deliberate low-key lighting, contrast design, palette relationships, texture, and rendering style.
- Request only the seven required study groups.
- Specify the 10–12% left expression column, 63–65% central body-study field, and 25% right edge-to-edge tight hero close-up.
- Require the hero close-up to prioritize facial detail at shoulder or upper-chest framing while preserving the complete head and defining silhouette.
- Include only the exact character name as visible text.
- Repeat the identity-consistency and complete-head-to-feet requirements.
- Repeat all excluded poses, studies, objects, frames, grids, logos, and watermarks.

## Quality gate

Before finishing, verify:

- an image was generated and is the primary deliverable
- the attached reference was passed into image generation
- the board contains only the requested seven study groups
- the rightmost approximately 25% is filled edge to edge by a shoulder-up or upper-chest-up hero close-up with a large, detailed face and intact defining head silhouette
- exactly four expression portraits use distinct front, left three-quarter, right three-quarter, and side-profile angles with matching gaze directions
- silhouettes, detail studies, and extra poses are absent
- visible text is limited to the exact character name
- the layout uses open negative space rather than tiles or boxes
- every required full-body view is complete from head to feet
- full-body completion and reference-style inheritance remain consistent
- exposure and color correction improves readability only where needed, without flattening deliberate lighting or changing the source style
- no internal prompt or placeholder text is exposed
