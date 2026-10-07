# AI Filmmaking MD Studio

A public studio for original, reusable Markdown systems developed by filmmaker **Tairan Li** for AI filmmaking pre-production and visual development.

This repository contains the reusable Character Board Skill. Framewright is maintained separately.

## Studio systems

### Character Board

- [`Character Board Skill`](skill/character-board/SKILL.md) — generates and directly delivers one premium minimalist 2:1 character-board image from an attached portrait, character name, and short introduction.

The current Character Board locks reference identity and style, applies restrained exposure and color normalization when technical darkness or contrast obscures important details, and uses a structured three-zone layout: four expressions at left, full-body angle studies at center, and an edge-to-edge tight hero close-up at right for stronger facial detail.

## Install Character Board in Codex

Ask Codex to install:

> `https://github.com/jamesltr0701-cell/ai-filmmaking-md-studio/tree/main/skill/character-board`

Invoke it with `$character-board`, then attach a character image and provide the character name plus a short introduction.

The Skill uses the attached portrait as its identity and style reference, generates the board image directly, and returns the finished image rather than a prompt. It does not start video generation or another filmmaking workflow unless the user separately requests that action.

## Related project

[Framewright](https://github.com/jamesltr0701-cell/framewright) is maintained separately as a versioned system and installable Codex Skill.

## Repository policy

Excluded by design: videos, generated images, case libraries, active projects, private working material, caches, and third-party tools such as Koda.

Copyright © 2026 Tairan Li. All rights reserved. No license for reuse or redistribution is granted unless stated separately.
