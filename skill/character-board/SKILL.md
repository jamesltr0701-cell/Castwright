---
name: character-board
description: "Default Compact Character Board for character sheets, 角色卡 and 人物卡. Generate or revise one 4:3 board with one face, a neck-down front view and a complete rear view. Use for wardrobe and state continuity or to review an existing board. Excludes ordinary portraits and video prompts."
license: "See LICENSE (Apache 2.0 + Commons Clause 1.0)"
---

# Character Board

Use Compact when the user leaves the layout open. Do not ask them to choose a version or suggest Classic as a fallback. A different aspect ratio or an older multiview reference alone does not change the layout. Reserve Classic for explicit requests.

For review only, inspect the supplied board and return the verdict without editing or generating. If the original references are missing, assess the layout and mark likeness unverified. For prompt-only requests, return the specification and stop before generation. For new boards and authorized generative edits, deliver one finished board image using the built-in image-generation tool. The default is a horizontal 4:3 composition with exactly three studies and only one visible face.

## From exploration to formal Compact

Identify the requested task and the source's role separately. Accept a direct request or a Castwright handoff without requiring another installation.

- **Exploration Compact.** A front head is optional here. Before cropping, use it when visible to check head scale, shoulders and stance against the rear. Review the actual neckline, nape, hair and any device attachments. A useful exploration can still fail the formal layout. Showing a sample or choosing a look does not authorize editing.
- **Independent Portrait.** Keep it separate. Publicity use, publication permission and production identity approval are distinct. Use it for a board only in its assigned role. Retain the established identity for a settled look. Do not automatically deliver a second portrait, replace the master or infer build from the face.
- **Formal Compact.** Apply the layout and inspection gates below. The extra front head is never part of the formal deliverable. If the source already meets the brief, reuse it within scope.

For an existing board, separate these decisions **before** editing:

1. **Keep or review.** Default to preserving the selected original. Report the smallest useful change and the option to leave it alone. A request to assess a crop is not permission to perform it.
2. **Approved layout only.** When explicitly authorized, perform the specified non-generative operation directly on a new copy. For a center-head crop, mask only the head above the visible neck base and restore adjacent neutral gray. Keep the canvas, body scale and placement, collar, visible neck hardware, shoulder contours, portrait and rear pixels intact. No stretching, resampling or generative fill. Skip Generate. Compare before/after at native size, verify protected pixels and recheck the formal layout including shoulders, pelvis, knees and soles. Return the derivative and its source, not a new master.
3. **Structural or quality risk.** If hair hides a collar, an attachment crosses the cut, or a fix would reconstruct anatomy, move joints, change proportions, identity, mechanical state or image quality, pause that change. Explain what would be invented or lost, recommend a scope and let the director keep the original or specifically authorize repair. Never silently substitute generation for a blocked crop.

For a simple rectangular edit on matching 8-bit RGB/RGBA PNGs, optionally run `python3 scripts/check_crop.py BEFORE AFTER LEFT TOP RIGHT BOTTOM` from this skill (Pillow 10+). Inspect both images first. Supply tight pixel bounds around the editable head only, origin top left, right/bottom exclusive, ending before protected anatomy. Never widen the bounds to hide drift. For irregular edges use an exact mask comparison instead. A pass only confirms changed pixels are confined to that region. Inspect the crop edge for hair remnants, gray seams, lost neck details and invented sockets. If comparison is unavailable, report it as unverified.

Use high resolution for inspecting styling, texture and joins. Keep the original, upscale and platform copy distinct. Check for changed details. Higher resolution alone does not establish better video consistency without a controlled comparison.

## Project handoff and drift

For an existing asset handoff or drift diagnosis alone, use the available records and evidence, then stop before generation. For a project delivery, keep the image primary. Return one short line for coordination or shot planning (including Framewright) without invoking another tool or workflow:

`Character + age/state | identity, styling and wardrobe refs by role @ actual version + path | changed / preserved | status + allowed scope + approval source | result link or ID | next step / blocker / stop`

Use the project's selected profile only when relevant, as context, never authorization. Keep private notes out of the handoff. Apply status per reference and role:

- **Candidate**: review only. Missing or conflicting authorization blocks the disputed use. Mark unknowns and keep the last confirmed in-scope reference.
- **Local trial**: cite the decision and exact shot, look or test boundary. Stop there. One cut, a successful test or a newer filename cannot promote it or replace the master.
- **Approved master**: require explicit designation for that version, role and scope in a director decision or authorized project record. Cite it. Costume approval does not transfer identity or authorize other ages.

For drift, check the actual input bindings, versions and roles first, then compare camera angle, occlusion, movement and styling against the approved state. Identify the affected shot or frame and the smallest supported correction. If evidence is missing, report what is unverified. Preserve existing assets and approvals. A suspected board defect requires separate authorization to revise.

## Read the references

Use the designated character reference as the identity and design authority. Inspect local images with the image-viewing tool. For generation, include the references through the generator's supported image-input mechanism. Do not reconstruct the person from text while omitting their reference.

If no usable image is supplied or selected from the project, ask for one. Infer a missing name or short role only when it is clear; do not block a usable visual request on a biography.

Supplementary references may own specifically assigned evidence such as clothing, body construction, footwear, a worn device or the back of the hairstyle. State those roles internally and preserve them during generation. An old board may supply design evidence without owning the new layout, pose count or expression. Do not merge conflicting faces or treat every image as equally authoritative. Ask only when an unresolved conflict materially changes the result.

Preserve the selected face, facial proportions, age impression, complexion, hair silhouette, body proportions, outfit, asymmetry, equipment placement, materials, medium and rendering style. Photorealistic skin does not authorize a different face, standardized beauty treatment, exaggerated pores or loss of the chosen character's appeal. A stylized source stays stylized.

If lower-body clothing, footwear or rear construction is not visible in any admitted source, make one minimal coherent completion and reuse it consistently. Do not invent decorative mechanisms or claim an unseen design was recovered from the portrait. Disclose consequential inferred areas briefly at delivery. A single portrait does not establish every unseen side, tooth or facial detail.

## Keep the same character across changes

Before composing the request, identify the current approved version for this character and story stage if one exists. Decide what to keep, what changes and what remains unknown. Use project records when supplied, not the highest filename revision. Never treat a rejected candidate as the new identity reference.

- **First board.** Use the clearest selected portrait for facial features and a complete figure for head size relative to shoulders, limb lengths and build. Never derive body proportions from a magnified face, a neck-down crop or a fixed head-count formula.
- **Wardrobe or state change.** Compare sibling looks to the same approved identity. Use period-specific evidence for age and hair. A clothing model supplies cut, fabric and fit only. Preserve underlying anatomy, unchanged layers and footwear. For a staged modification, specify where the change begins and ends, how it connects, and which earlier parts remain. Update every affected view, including the bust when its neckline changes.
- **Local repair.** Use the board being corrected as the edit target. Limit the edit to the defect and its necessary consequences. Compare untouched areas to that board afterward, especially the portrait. If only the center head is wrong, restore gray above the existing collar and preserve the neckline, shoulders, body scale and other studies.
- **Shot requirements.** When a script or shot brief is supplied, protect the details the shot relies on, such as the color visible behind a shoulder. Distinguish removable items from permanent anatomy. Keep transient actions and prop handling out of the standing studies. Flag missing evidence for a critical angle or expression without automatically generating extra views.

Track asymmetric features by the **character's own side**. Their left appears on the viewer's right in front and the viewer's left from behind. Check attachment points, joints and clothing openings across views, allowing for occlusion.

## Set a body proportion profile

Before generation or review, record a short internal profile for this character at this story age. Resolve each trait in order: current user direction, designated build reference, approved same-age body, visible source evidence, then conservative design inference. Carry the approved profile across outfits and repairs. Change only directed traits. Compare each revision to that anchor, never to a chain of unapproved edits.

Capture age impression and build, relative head size and shoulder span, shoulder/waist/hip silhouette, torso versus leg length, thigh versus lower leg and limb thickness. Distinguish observed traits from inferred ones. A portrait alone leaves body shape open. Do not require a measurement form.

Only for missing evidence, rough design starting points in head heights are infant/toddler 4–5, young child 5–6, school-age 6–7, teen 6.5–7.5, ordinary adult 7–7.5, elongated adult 7.5–8 and fashion-tall adult 8–8.5. These are optional drawing cues, never age tests, acceptance thresholds or reasons to override a stylized design.

- For a child, preserve age-specific head scale, shoulder width, torso and limb lengths together. Avoid a scaled-down adult or an automatic long-legged fashion pose.
- For a tall, slender character, retain the chosen pelvis height, leg share, shoulder span and limb taper. Avoid shortening the legs to fit, stretching the calves alone or shrinking the head to meet a number.

## Board layout

Use one flat or near-flat **neutral medium-gray background throughout**, without a colored cast, scenery, paper texture, decorative gradients or a palette sampled from the source environment. Keep studies separate with open gray space; no boxes, panels, dense labels or overlapping silhouettes.

Default to 4:3 landscape unless the user specifies another canvas. Arrange the three studies side by side, using approximately 40% of the width for the portrait and 30% for each body. These are usable design areas, not visible panels. Use nearly the full image height for the bodies, with safe margins and no cropped hands or footwear:

1. **Left — one large bust.** Make facial identity the largest readable detail on the board. Include the complete crown, defining hairstyle, chin and identity-relevant ears or head accessories. Use a close head-and-upper-chest view; body detail is carried by the full-height front study, so do not automatically widen the portrait to the waist. Default to a frontal, eye-level, relaxed closed-mouth portrait with level chin and readable eyes. Use a slight 15–30 degree turn when it better shows a defining feature or matches the chosen evidence, or follow a requested angle. Keep one expression.
2. **Center — front body, neck down.** Show the character facing straight forward in a relaxed standing position, framed from the base of the neck or collar to the soles. The head is deliberately outside this study's crop; it is an editorial crop, not a decapitation, exposed cut surface, mannequin head socket or altered anatomy. Preserve the whole torso, both arms, hands, legs and shoes within the study. Do not restore a second front-facing head.
3. **Right — complete rear full body.** Show the same character facing directly away, with the entire back of the head, hairstyle, neck, torso, arms, hands, legs and footwear visible. Do not turn the rear head back toward the camera or expose an extra face.

Describe the pair as two projections of the same standing body at a common camera height and scale. Fit the complete rear figure first. Transfer its sole line, knees, pelvis and shoulder joints to the front, then omit only the front head. Leave uninterrupted neutral gray above the center neckline up to the top edge. Keep the rear crown higher. Never align the tops of the two silhouettes or stretch the front to fill that space. Leave a continuous clear gray gap between adjacent studies without visible guide lines. Leave clear separation from the portrait. Keep important torso, limb and garment structures unobstructed and readable from the supplied sources; do not invent extra design detail to simulate sharpness.

Both body figures stand naturally with arms slightly clear of the torso and **hands empty**. Preserve worn accessories or body-attached equipment that belongs to the design, but do not attach a handheld story prop permanently to the character. Do not add action poses, alternate outfits, side or high/low-angle studies, expression rows, detail insets or duplicate portraits.

Use no visible text by default. If the user supplies a character name for display, include that exact name once as a small unobtrusive title; no view labels, biographies, measurements, branding or watermark.

## Light and material

Use readable, restrained neutral display lighting appropriate to the source medium, with consistent exposure across the studies. Remove environmental color spill only enough to reveal the established local colors and facial identity. The gray backdrop is a presentation choice, not permission to recolor skin, costume or mechanical parts.

Keep illumination soft, with readable shadows and no clipped highlights, hard cast shadows, colored edge glow or rim-light treatment. Describe the light's effect without placing lamps, reflectors, stands or a photographic set in the image. The board should not embed scene-specific lighting that fights later reuse.

Keep natural skin or the source's intentional texture, material roughness, cloth weight and designed wear. Avoid beauty smoothing, plastic shine, arbitrary grime, false relief or invented surface detail. Correct an unmistakable accidental anatomy defect only without redesigning the selected character. Do not copy background scenery or flatten intentional material shading into a uniform fill.

## Generate

Compose one concise internal specification with the actual references and their roles, the identity/design locks, gray background and three-study layout. Pass every relevant reference through the image tool's supported inputs; do not merely mention filenames in the prose prompt.

Include the center crop, shared body landmarks and the profile's distinctive visual cues in the generation request. Apply them to both bodies at one scale. Avoid describing the pair as two complete head-to-toe figures. Generate **one initial board** for a creation or edit request.

## Inspect the actual image before delivery

Inspect the whole board for layout, then compare the details with the sources at sufficient resolution. Apply the following gates to formal boards. For exploration reviews, separate design usefulness from formal readiness. Mark each check pass, fail or uncertain internally. Never infer a pass from prompt wording.

1. **Count by location.** Left has one intact head and the only visible face. Center has zero heads. Inspect the space above the collar for any chin, hair, head outline, blurred face or placeholder. Right has one intact rear head and zero visible faces. A faceless center head still fails. Check the three silhouettes stay separate and hands and feet fit.
2. **Compare horizontal landmarks.** Trace across from the rear soles to the front soles, then compare knee centers, pelvis and the midpoint of the two shoulder joints. Use corresponding anatomical points even under different collar heights, pads or bags. Check each shoulder for unintended tilt, allowing documented asymmetry. A common vertical offset suggests placement error. A growing offset toward the shoulders suggests scale drift. A single displaced joint suggests local distortion. Flag visible mismatch, never force natural asymmetry level. If clothing hides a landmark, use available evidence and disclose material uncertainty.
3. **Compare proportions to the profile independently.** Both bodies can align yet both be wrong. At comparable perspective and scale, match shoulder-to-sole height to the anchor and check pelvis and knee positions, silhouette widths and limb thickness. Check rear head width against shoulders where visible. Allow for clothing, padding and hair. Estimate total height in heads only from a single upright full figure with readable skull crown, chin and feet, discounting hair, headwear and shoe lift. Never combine the enlarged bust with the center body or substitute a rear collar for a hidden chin. Use visible landmarks instead. Mark an unsupported exact target unverified.
4. **Compare identity and state.** Check face, stance, side-specific features, connections, shared layers, empty hands, materials, neutral light and shot-critical details. For revisions compare both the requested change and the protected regions against the starting image.

Report a brief verdict covering head placement, body alignment and proportion fidelity separately. A wrong number of heads, second face, clipped body, overlapping studies, clear alignment error or material drift in age, build, proportions, identity or state makes the candidate **needs correction**. Name the affected view and smallest repair. For inconclusive evidence mark **needs review**. Even a passing candidate awaits the user's acceptance.

Generation is not a guarantee of exact identity or mechanical topology. If a material mismatch remains, name it and deliver the result as a candidate for review rather than declaring fidelity achieved. Do not silently regenerate, upscale or create variants; another paid attempt needs current authorization. Never overwrite source images or promote the candidate to Accepted on the user's behalf.

Deliver the generated image inline as the primary result, with a short note on any material limitation or inferred completion. Save a project-bound candidate at a new stable task path and return its link; preserve the original inputs. Keep the internal prompt out of the main response unless requested. If generation is unavailable or fails, explain that clearly instead of pretending prompt text is a completed board.

This skill does not invoke Framewright, start video production, create other characters or use ChatCut. Follow current project generation and spending boundaries.
