# kidlesson-flow

## What this is
A free script that turns the same lesson file (JSON) used by `kidlesson-2d` into a ready-to-paste prompt pack for Google Flow: one block describing the cartoon boy teacher so he looks the same in every clip, the full narration, one short video prompt per scene (about 8 seconds each), the exact board text to check, and an assembly checklist.

## When to use it
Use it when you want a more polished 3D-style video and you choose to spend your Flow free credits. The script itself never logs in to anything and never spends credits. For a free local 2D video, use the sister repo `kidlesson-2d`.

## How to use it in 3 steps
1. Write or copy a lesson file from `lessons/` (subject-agnostic: math, science, animals, space, English).
2. Run `python3 src/flow_pack.py lessons/your-lesson.json pack.md`.
3. Open `pack.md`, generate one still of the character in Flow, then paste the consistency block plus each clip prompt, and follow the checklist at the end.

## Notes
- Examples: `samples/area-rectangle-flow-pack.md` and `samples/heart-flow-pack.md`.
- The prompts are not tested against Flow yet. Flow can garble text on boards, so the checklist tells you to verify it or add the text yourself.
- Character art (SVG layers) is in `assets/` for reference. It is an original cartoon.
- Check every fact before you publish. Byline comes from the lesson file.

Sister repo: https://github.com/KhaledDawod88/kidlesson-2d
