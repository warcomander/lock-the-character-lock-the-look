"""Lock the Character, Lock the Look: write the reusable character-lock formula."""

import os

ENTRY = 'SAME ORIGINAL CHARACTER EVERY SHOT:\n1 SHEET [Pip,8,round face,3 freckles left cheek,teal bob+red clip,mustard hoodie,navy shorts,3-heads-tall,#0E7C86/#E8A33D/#1D3557] front/side/back+6 expressions; hero frame=ref; anchors pasted verbatim in every prompt.\n2 TEMPLATE "CHARACTER:[anchors] ACTION:[verb+expression] CAMERA:[35mm eye-level,push-in] LIGHTING:[soft window] STYLE:[flat 2D,thick outline,cel] seed 42 ref hero. NEGATIVE:changed face/hair/outfit,extra fingers,morph,text"\n3 CONTINUITY seed+ref locked (LoRA 0.8,ref 0.85); wardrobe/props/bg in scene bible; start on prior last frame,cut on action; drift=regenerate;verify 1st/last vs hero.\n4 SOUND one clone [bright,young,150wpm] from take 1 reused; <=12-word lines recorded first,lip-sync to waveform; ambience -24dB,music -12dB ducked,SFX on visible hits.\n5 FINISH 720p,2x upscale,24fps interpolation,deflicker,fix hands/eyes;1080x1920 H.264 CRF18,-14 LUFS.\nFIX drift=raise ref;flicker=lock seed;voice=re-clone take 1;lips=shorten line.'


def main():
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
