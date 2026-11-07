# Character Board

<p align="center"><img src="docs/assets/character-board-hero-banner.png" alt="Character Board — Classic 2:1 and Compact 4:3 layouts" width="100%"></p>

> Two independently installable character-reference Skills for AI filmmaking.

Codex Skills · Source available · [简体中文](README.zh-CN.md)

Character Board turns an existing character reference into one finished board image. Choose the layout that suits the reference you need: a compact board with one large face and two body views, or the classic board with multiple angles and expressions.

Both preserve the supplied character's identity, outfit, proportions, materials and visual style. They generate the board directly; prompt text is the deliverable only when you explicitly request it.

## Choose a layout

| | Compact | Classic |
| --- | --- | --- |
| Installable folder | [`skill/character-board/`](skill/character-board/) | [`skill/character-board-classic/`](skill/character-board-classic/) |
| Invocation | `$character-board` | `$character-board-classic` |
| Default canvas | 4:3 landscape | 2:1 landscape |
| Face | One large bust, turned 15–30 degrees | Large hero portrait plus four expression portraits |
| Body | Neck-down front at center; complete rear at right | Front, side, back, high-angle and low-angle full-body studies |
| Layout | Bust at left, two full-height bodies alongside | Expression column at left, body studies in the center, hero portrait at right |
| Background | Neutral gray | Restrained flat color; soft ivory by default |
| Choose it for | Concentrating space on facial identity and front/back body detail | Reviewing a wider range of angles and expressions in one image |

Classic preserves the earlier multiview layout as a separate Skill. Compact is the current default at the existing `character-board` installation path. You can install either one or both; they have different invocation names and no runtime dependency on each other.

## Install and use

For Compact, ask Codex:

```text
$skill-installer install the skill from https://github.com/jamesltr0701-cell/ai-filmmaking-md-studio/tree/main/skill/character-board
```

For Classic:

```text
$skill-installer install the skill from https://github.com/jamesltr0701-cell/ai-filmmaking-md-studio/tree/main/skill/character-board-classic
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

## What a board establishes

The Compact front-body study deliberately omits the head as a clean reference-sheet crop. The rear retains the head and hairstyle, with no face visible. The two bodies share physical scale, shoulder height and a foot baseline. Empty hands and clear spacing keep body design readable.

A board can organize reference evidence; it cannot prove unseen anatomy, an unknown side profile, teeth or mechanical construction. Inferred design remains subject to review. Generated boards are candidates until you accept them, and should not overwrite the original references. Layout and text checks do not establish lower identity drift in later image or video generation.

## Repository

The canonical editable source for these two Skills is this repository's `skill/` directory. Public documentation and the vector/raster banner live alongside them. Private production materials, character images and local evaluation records are excluded. Earlier retired tools remain available in Git history rather than as current installable entrypoints.

[Framewright](https://github.com/jamesltr0701-cell/framewright) handles director-steered cinematic compilation. [Playwright](https://github.com/jamesltr0701-cell/Playwright) handles screenwriting and performance. Character Board can be used independently of both.

## License and attribution

Original Character Board material is available under the [Apache License 2.0 with the Commons Clause License Condition v1.0](LICENSE), following the licensing scheme used by Framewright and Playwright. This is **source available**. Both layouts use the same terms; each installable folder includes a complete `LICENSE` and `NOTICE`.

Keep the project attribution and applicable terms when redistributing the Skills; see [NOTICE](NOTICE). Using them to make character images, films, advertisements or other creative work does not require Tairan Li to be credited in that work.
