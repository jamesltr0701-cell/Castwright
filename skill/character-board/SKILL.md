---
name: character-board
description: "Generate and directly deliver a compact 4:3 landscape character reference board on neutral gray: one large slightly angled bust at left, a neck-down front body in the center, and a complete rear full-body view at right. Use for Character Board or compact three-study identity-board requests. For the classic 2:1 multiview layout, select character-board-classic. Not for ordinary portraits, redesign or video prompts."
license: "See LICENSE (Apache 2.0 + Commons Clause 1.0)"
---

# Character Board

Deliver one finished board image using the built-in image-generation tool. The default is a horizontal 4:3 composition with exactly three studies and only one visible face. Return prompt text instead only when the user explicitly requests a prompt-only deliverable.

## Read the references

Use the supplied character image as the identity and design authority. A local image must be inspected with the image-viewing tool before generation and included through the generator's supported image-input mechanism. Do not reconstruct the person from text while omitting their reference.

If no usable image is supplied or selected from the project, ask for one. Infer a missing name or short role only when it is clear; do not block a usable visual request on a biography.

Supplementary references may own specifically assigned evidence such as clothing, body construction, footwear, a worn device or the back of the hairstyle. State those roles internally and preserve them during generation. An old board may supply design evidence without owning the new layout, pose count or expression. Do not merge conflicting faces or treat every image as equally authoritative. Ask only when an unresolved conflict materially changes the result.

Preserve the selected face, facial proportions, age impression, complexion, hair silhouette, body proportions, outfit, asymmetry, equipment placement, materials, medium and rendering style. Photorealistic skin does not authorize a different face, standardized beauty treatment, exaggerated pores or loss of the chosen character's appeal. A stylized source stays stylized.

If lower-body clothing, footwear or rear construction is not visible in any admitted source, make one minimal coherent completion and reuse it consistently. Do not invent decorative mechanisms or claim an unseen design was recovered from the portrait. Disclose consequential inferred areas briefly at delivery. A single portrait does not establish every unseen side, tooth or facial detail.

## Board layout

Use one flat or near-flat **neutral medium-gray background throughout**, without a colored cast, scenery, paper texture, decorative gradients or a palette sampled from the source environment. Keep studies separate with open gray space; no boxes, panels, dense labels or overlapping silhouettes.

Default to 4:3 landscape unless the user specifies another canvas. Arrange the three studies side by side, using approximately 40% of the width for the portrait and 30% for each body. These are usable design areas, not visible panels. Use nearly the full image height for the bodies, with safe margins and no cropped hands or footwear:

1. **Left — one large bust.** Make facial identity the largest readable detail on the board. Include the complete crown, defining hairstyle, chin and identity-relevant ears or head accessories. Use a close head-and-upper-chest view; body detail is carried by the full-height front study, so do not automatically widen the portrait to the waist. Turn the face only **15–30 degrees in yaw** from straight-on; this is a slight turn, not a 45-degree three-quarter view, profile, head tilt or dramatic overhead angle. Keep the chin naturally level and the eyes readable. Choose the side that best preserves known identity or worn-device evidence unless specified otherwise. Use one natural expression, not an expression set.
2. **Center — front body, neck down.** Show the character facing straight forward in a relaxed standing position, framed from the base of the neck or collar to the soles. The head is deliberately outside this study's crop; it is an editorial crop, not a decapitation, exposed cut surface, mannequin head socket or altered anatomy. Preserve the whole torso, both arms, hands, legs and shoes within the study. Do not restore a second front-facing head.
3. **Right — complete rear full body.** Show the same character facing directly away, with the entire back of the head, hairstyle, neck, torso, arms, hands, legs and footwear visible. Do not turn the rear head back toward the camera or expose an extra face.

Match the two bodies' actual scale and proportions, shoulder height and sole baseline. The rear head extends higher than the neck-down front crop; do not enlarge or stretch the front body to force matching top edges. Leave clear separation from the portrait. Keep important torso, limb and garment structures unobstructed and readable from the supplied sources; do not invent extra design detail to simulate sharpness.

Both body figures stand naturally with arms slightly clear of the torso and **hands empty**. Preserve worn accessories or body-attached equipment that belongs to the design, but do not attach a handheld story prop permanently to the character. Do not add action poses, alternate outfits, side or high/low-angle studies, expression rows, detail insets or duplicate portraits.

Use no visible text by default. If the user supplies a character name for display, include that exact name once as a small unobtrusive title; no view labels, biographies, measurements, branding or watermark.

## Light and material

Use readable, restrained neutral display lighting appropriate to the source medium, with consistent exposure across the studies. Remove environmental color spill only enough to reveal the established local colors and facial identity. The gray backdrop is a presentation choice, not permission to recolor skin, costume or mechanical parts.

Keep illumination soft, with readable shadows and no clipped highlights, hard cast shadows, colored edge glow or rim-light treatment. Describe the light's effect without placing lamps, reflectors, stands or a photographic set in the image. The board should not embed scene-specific lighting that fights later reuse.

Keep natural skin or the source's intentional texture, material roughness, cloth weight and designed wear. Avoid beauty smoothing, plastic shine, arbitrary grime, false relief or invented surface detail. Correct an unmistakable accidental anatomy defect only without redesigning the selected character. Do not copy background scenery or flatten intentional material shading into a uniform fill.

## Generate and inspect

Compose one concise internal specification with the actual references and their roles, the identity/design locks, gray background and three-study layout. Pass every relevant reference through the image tool's supported inputs; do not merely mention filenames in the prose prompt.

Generate **one initial board**. Inspect the resulting image against the admitted references and check:

- The same identity is retained in the large bust; the face turn is slight and the complete hair silhouette fits.
- Exactly three studies appear side by side: bust left, neck-down front center, full rear right. There is no extra front head, rear face or expression row.
- The gray is neutral and the studies have clear spacing; the two bodies share scale, shoulder height and a foot baseline.
- Clothing, body topology, proportions, worn devices and anatomical left/right placements agree across views. Hands and feet are complete where required; hands are empty.
- The source medium and protected material distinctions survive. Guessed rear or lower details are not presented as established evidence.

Generation is not a guarantee of exact identity or mechanical topology. If a material mismatch remains, name it and deliver the result as a candidate for review rather than declaring fidelity achieved. Do not silently regenerate, upscale or create variants; another paid attempt needs current authorization. Never overwrite source images or promote the candidate to Accepted on the user's behalf.

Deliver the generated image inline as the primary result, with a short note on any material limitation or inferred completion. Save a project-bound candidate at a new stable task path and return its link; preserve the original inputs. Keep the internal prompt out of the main response unless requested. If generation is unavailable or fails, explain that clearly instead of pretending prompt text is a completed board.

This skill does not invoke Framewright, start video production, create other characters or use ChatCut. Follow current project generation and spending boundaries.
