# Working rules for Claude in this repo

This repo makes a 1-minute talking cartoon about Ella (a child) and her pony Streep. **PLAN.md is the source of truth.** Read it first, and update its decision table when the owner decides something.

## Gates
- Don't generate images, video, voices or music, and don't spend credits, until PLAN.md shows the owner's OK for that step.
- Never generate a shot that isn't in `production/shot-list.md`.

## Child safety (fixed)
- Ella is a stylized cartoon character inspired by her look. Never make a photoreal likeness.
- Never upload her real photos to any AI or generation service. Describe her in words.

## The owner
- A layman. Use plain language, ask 2–3 questions at a time, and give one recommendation.

## Using the reference pipeline (`pipeline/`)
- Its skills are very large (100KB+). Read only the section a step needs. Start with `pipeline/WORKFLOW.md`.
- Follow its prompt rules (no names or brands in prompts, standalone prompts, mid-gray character sheets, ≤15s shots, 720p, one copy), **except** its photoreal default. This project is a **stylized 3D family-movie cartoon**.
- Skip Topaz and the NLE. Assembly is done here with ffmpeg.

## Logging
- Log every generation in `production/generation-log.md` (prompt, references, result, cost).
