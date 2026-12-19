# Castwright

<p align="center"><img src="docs/assets/castwright-hero-banner.png" alt="Castwright — Casting, wardrobe and character boards" width="100%"></p>

[Wright Family](https://github.com/jamesltr0701-cell/Wright-Family)　·　[简体中文](README.zh-CN.md)

> From the first casting idea to a character board the crew can use.

Start with casting, a portrait, or an existing reference. The exploration sheet can keep the front head for a proportion check. Once the director picks the look, make one formal **Compact** board. Ask for **Classic** to get the five-angle layout. Both are included in one install.

## Try a scene

```text
$castwright Explore the night clerk. I want to recognize her from her rolled cuff before I see her face. Give me a Compact study and a separate portrait as prompts only.
```

With a supplied board, try `$castwright Review Compact only. Compare the shoulders, wrist attachment and boot line. Do not edit.` The [casting guide](skill/castwright/references/casting.md) covers identity and wardrobe. The [Compact](skill/castwright/references/compact.md) and [Classic](skill/castwright/references/classic.md) chapters describe each layout.

## Install

```text
$skill-installer install the skill from https://github.com/jamesltr0701-cell/Castwright/tree/main/skill/castwright
```

Start a new chat after installation and use `$castwright`.

The original board commands still work as standalone installs. You can skip both if you use Castwright.

## Character Board compatibility

| | Compact | Classic |
| --- | --- | --- |
| Installable folder | [`skill/character-board/`](skill/character-board/) | [`skill/character-board-classic/`](skill/character-board-classic/) |
| Invocation | `$character-board` | `$character-board-classic` |
| Default canvas | 4:3 landscape | 2:1 landscape |
| Face | Eye-level, frontal and relaxed by default, slight turn for defining details | Large hero portrait plus four expression portraits |
| Body | Neck-down front at center; complete rear at right | Front, side, back, high-angle and low-angle full-body studies |
| Layout | Bust at left, two full-height bodies alongside | Expression column at left, body studies in the center, hero portrait at right |
| Background | Neutral gray | Restrained flat color; soft ivory by default |
| Choose it for | Concentrating space on facial identity and front/back body detail | Reviewing a wider range of angles and expressions in one image |

Classic preserves the earlier multiview layout as a separate Skill. Compact is the current default at the existing `character-board` installation path. You can install either one or both; they have different invocation names and no runtime dependency on each other.

## Optional legacy installs

For Compact, ask Codex:

```text
$skill-installer install the skill from https://github.com/jamesltr0701-cell/Castwright/tree/main/skill/character-board
```

For Classic:

```text
$skill-installer install the skill from https://github.com/jamesltr0701-cell/Castwright/tree/main/skill/character-board-classic
```

Alternatively, copy the chosen folder into your project's `.agents/skills/` under its matching name. Keep its `LICENSE` and `NOTICE` with it. To update an existing installation, replace that installed Skill through your usual update workflow rather than installing a second copy under the same name.

Attach a character reference and invoke the chosen Skill. A name and short role note help when relevant:

```text
$character-board
Use this character reference to create a neutral-gray 4:3 board.
Preserve the face, clothing and mechanical body design.
```

```text
$character-board-classic
Create the classic 2:1 board from this reference.
Name: Lin. A quiet, practical repair technician.
```

The reference's visual medium stays intact: photorealistic sources remain photorealistic, and stylized sources remain stylized. Supplementary references should have clear roles, such as face, clothing or body construction. Neither Skill starts video production, invokes Framewright, or edits a film project.

## From exploration to formal Compact

Use independently or with a Castwright handoff. An exploration may keep the front head to assess proportions, shoulder width and front/rear consistency. A standalone Portrait selected for publicity does not confer publication rights or replace the approved identity.

- **Review:** “Can we use this exploration with a front head?” Assess the look and report remaining formal layout issues. Leave the original intact.
- **Approved layout:** “Crop only the center front to the collar without redrawing.” Use a non-generative edit on a copy. Preserve the neck and shoulder joins, body scale, left portrait and full rear view. Recheck alignment.
- **Decision needed:** Hair obscures the collar or a mechanical fitting would have to move. Explain the risk. The director may keep the original or approve a specific repair. Layout permission does not cover reconstruction.

The optional [read-only pixel check](skill/character-board/scripts/check_crop.py) detects changes outside a rectangular edit region. It cannot judge the neckline. High resolution helps inspect hair, fabric and attachments. Video consistency benefits require a controlled comparison.

## What a board establishes

Compact checks each study separately. The center view ends at the collar with gray above it. The rear keeps the whole head and hairstyle without showing a face. Compare soles, knees, pelvis and shoulders across both views. For changes, check the protected features against the approved reference and the edit target. The review flags defects and uncertainties for your decision. It does not authorize a paid retry.

A board can organize reference evidence; it cannot prove unseen anatomy, an unknown side profile, teeth or mechanical construction. Inferred design remains subject to review. Generated boards are candidates until you accept them, and should not overwrite the original references. Layout and text checks do not establish lower identity drift in later image or video generation.

Compact checks build separately from alignment. Even when the views line up, it compares head size relative to shoulders, torso and leg lengths, and limb thickness against the character at that age. Wardrobe changes and repairs retain the approved build. With only a portrait, inferred proportions are disclosed. The enlarged bust and cropped body cannot establish a numerical head-to-body ratio.

## Repository

The canonical editable source for Castwright and its two legacy entry points is this repository's `skill/` directory. Public documentation and the vector/raster banner live alongside them. Private production materials, character images and local evaluation records are excluded. Earlier retired tools remain available in Git history rather than as current installable entrypoints.

[Framewright](https://github.com/jamesltr0701-cell/framewright) handles director-steered cinematic compilation. [Playwright](https://github.com/jamesltr0701-cell/Playwright) handles screenwriting and performance. Character Board can be used independently of both.

## License and attribution

Castwright and Character Board is available under the [Apache License 2.0 with the Commons Clause License Condition v1.0](LICENSE), following the licensing scheme used by Framewright and Playwright. This is **source available**. Both layouts use the same terms; each installable folder includes a complete `LICENSE` and `NOTICE`.

Keep the project attribution and applicable terms when redistributing the Skills; see [NOTICE](NOTICE). Using them to make character images, films, advertisements or other creative work does not require Tairan Li to be credited in that work.
