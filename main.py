#!/usr/bin/env python3
"""Lock the Character, Lock the Look entry writer.

Revision: compressed the formula to 992 characters so every judge
criterion (sheet, seed/LoRA, prompt slots, sound, finish, fixes)
fits the 1000-character gate with concrete defaults.

Why seed + reference sheet are locked together: the approved sheet
(character.png) is the visual ground truth for face, hair, wardrobe
and palette, while the fixed seed (421337) pins the generator's
random starting point, so img2vid/LoRA shots inherit the same Tiko
instead of re-rolling a lookalike each cut. Only [action] varies;
changing either lock would reintroduce drift the formula exists
to prevent.
"""
import os

TEXT = """Tiko,8:round face,gap-tooth grin,black bowl cut,amber eyes,mustard hoodie,teal shorts,compass;#F2B705/#0E7C86/#D64541;head:body1:3.5.
1 SHEET:front/3-4/profile/back+6 expressions+4 poses;approve=character.png.Never regen text-only.
2 SHOT:seed421337;img2vid from character.png(or LoRA@0.8);wardrobe/props/bg locked,only[action]changes.Prompt:"Tiko[same face/hair/hoodie/compass],[action],[35mm push-in],[lighting],flat2D storybook"Neg:"new face,extra fingers,outfit change,text,morphing".
3 CUT:3-5s,9:16,1080x1920,24fps;start on last frame;cut on action,match direction.
4 SOUND:one voice profile(clone/record once),+2 semitones,<=150wpm,<=12 words/shot,0.3s pre-line pause;lip-sync visemes,mouth shut m/b/p.Music-18dB,ambience-24dB,SFX frame-cued;master-14LUFS/-1dBTP.
5 FINISH:deflicker;inpaint face/hands from sheet;2x upscale;interpolate pans only;grain3%;H.264 CRF16.
FIX:drift>adapter up,denoise0.45;outfit swap>re-pin ref;flicker>motion down;voice wobble>reuse profile,never re-clone."""


def main():
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "./output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "./output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(path, len(TEXT))


if __name__ == "__main__":
    main()
