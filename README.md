# Lock the Character, Lock the Look

![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)
![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/ayangg88/lock-the-character-20261214-v1/reward.svg)

A reusable AI video formula for a short animated story that keeps the same character recognisable across scenes, shots, expressions and poses, with one consistent voice and a high-quality finish.

```
LOCK: same hero, voice, finish every shot.
1 SHEET: reference sheet front/side/back, 6 expressions, 4 poses, hands, palette hex. Anchors verbatim: [face/eyes/nose, hair+colour, outfit, colours, proportions, mark]; never reword.
2 LOCK: fixed seed+reference image every shot; LoRA/adapter if drift; same wardrobe/props/backgrounds; start clip from prior last frame; match-cut action/eyeline.
3 VOICE: one profile [age/timbre/accent/pace]; record/clone all lines first, timed to beats, pauses marked; lip-sync to audio, check plosives; ambience/music/SFX cued to action, duck under speech.
4 FINISH: gen 720p+, upscale 2x, interpolate 24/30fps, deflicker, inpaint artifacts, fix morphing hands/faces; export H.264 high-bitrate, sRGB, -14 LUFS.
5 TEMPLATE: [ANCHORS]+[action/expression]+[camera/lens/move]+[lighting]+[style] --neg different face/outfit,extra fingers,blur,watermark. Fix drift:raise ref/lower motion; flicker:deflicker/lower CFG; sync:re-time audio; blur:upscale/re-gen.
```

Usage: fill the bracketed anchor and voice slots once for your hero, build the reference sheet, then reuse the template for every shot, changing only action, camera and lighting. Record dialogue before generating picture so lip-sync, ambience, music and SFX all cue to the same timing, and run the finish pass on every clip before export. If a shot drifts, use the Fix line instead of rewording the anchors.

## How to run

```bash
python3 main.py
```

This writes the entry text to `/output/entry.txt`.

Referral: `ye9vf8mj` — join make.fun with this code.
