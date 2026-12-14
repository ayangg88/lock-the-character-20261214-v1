import os

TEXT = """LOCK: same hero, voice, finish every shot.
1 SHEET: reference sheet front/side/back, 6 expressions, 4 poses, hands, palette hex. Anchors verbatim: [face/eyes/nose, hair+colour, outfit, colours, proportions, mark]; never reword.
2 LOCK: fixed seed+reference image every shot; LoRA/adapter if drift; same wardrobe/props/backgrounds; start clip from prior last frame; match-cut action/eyeline.
3 VOICE: one profile [age/timbre/accent/pace]; record/clone all lines first, timed to beats, pauses marked; lip-sync to audio, check plosives; ambience/music/SFX cued to action, duck under speech.
4 FINISH: gen 720p+, upscale 2x, interpolate 24/30fps, deflicker, inpaint artifacts, fix morphing hands/faces; export H.264 high-bitrate, sRGB, -14 LUFS.
5 TEMPLATE: [ANCHORS]+[action/expression]+[camera/lens/move]+[lighting]+[style] --neg different face/outfit,extra fingers,blur,watermark. Fix drift:raise ref/lower motion; flicker:deflicker/lower CFG; sync:re-time audio; blur:upscale/re-gen."""


def main():
    # Write the locked-character formula as the entry file.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
