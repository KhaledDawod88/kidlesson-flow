#!/usr/bin/env python3
"""Lesson JSON -> Google Flow prompt pack (markdown). Spends nothing: you paste the prompts into Flow yourself.
usage: flow_pack.py lessons/x.json out.md"""
import json, sys
CHAR = ("A friendly 9-year-old boy teacher in a Pixar-style 3D cartoon look: short black wavy hair with a side fringe, "
        "warm olive skin, big kind brown eyes, a dark teal-blue oversized t-shirt with a small white pattern rectangle on the chest, "
        "navy shorts. Same face, hair, clothes and proportions in every clip.")
SET = ("A bright, tidy kids' classroom: warm wall, bookshelf with a small globe, a large green classroom board on the right side "
       "of the frame, soft daylight, 16:9, smooth gentle camera, no text artifacts.")
def main():
    L=json.load(open(sys.argv[1])); o=[]
    o.append(f"# Flow prompt pack: {L['title']} ({L.get('subject','')}, {L.get('subtitle','')})\n")
    o.append("Nothing here is sent anywhere. You choose when to spend Flow credits. Byline on every video: " + L["byline"] + "\n")
    o.append("## 1. Character consistency block (paste at the start of EVERY clip prompt)\n\n"+CHAR+"\n\n"+SET+"\n")
    o.append("Tip: generate one still of the character first, then use it as the reference image / 'ingredient' for every clip. Do not upload real photos of children if you prefer to keep them private; the description above is enough.\n")
    o.append("## 2. Full narration script (for voice-over or the clips' own voice)\n")
    o.append("\n".join(f"{i+1}. {s['say']}" for i,s in enumerate(L["scenes"]))+"\n")
    o.append("## 3. Clip prompts (about 8 s each)\n")
    for i,s in enumerate(L["scenes"]):
        board=[b for b in s["board"] if b["t"] in ("heading","text","eq","label")]+[dict(text=" / ".join(b["items"])) for b in s["board"] if b["t"] in ("bullets","flow")]
        grid=[b for b in s["board"] if b["t"]=="grid"]
        txt="; ".join(f'"{b["text"]}"' for b in board)
        gtxt=f" A rectangle grid of {grid[0]['cols']} by {grid[0]['rows']} equal squares is drawn on the board." if grid else ""
        pose={"wave":"waves hello with a big smile","point":"points at the board while explaining","thumb":"gives a thumbs up and smiles"}[s.get("pose","point")]
        o.append(f"### Clip {i+1}\n\n**Prompt:** [paste consistency block] The boy {pose}. He says: \"{s['say']}\" "
                 f"Board text shown clearly, spelled exactly: {txt}.{gtxt} Calm, cheerful, educational tone.\n\n"
                 f"**Board text to verify in the result:** {txt}\n")
    o.append("## 4. Assembly checklist\n")
    o.append("- [ ] Check every clip's board text and the maths (Flow often garbles text; regenerate or overlay the text yourself).\n- [ ] Same character in all clips? If not, regenerate with the reference still.\n- [ ] Cut the clips in order, trim silence, add captions from the narration script.\n- [ ] Add the byline \"%s\" on the first and last clip.\n- [ ] Do not post until the maths is checked by you.\n"%L["byline"])
    open(sys.argv[2],"w").write("\n".join(o))
main()
