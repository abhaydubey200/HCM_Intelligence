# HCM Intelligence proposal video

Output: `out/HCM_Intelligence_Proposal.mp4` (1080p, about 34.5 minutes, 76 scenes, 12 chapters, English subtitle track) and `out/HCM_Intelligence_Proposal.srt`.

## Files
- `scenes.py`: the script. One entry per scene: layout fields plus `say` (the narration). Edit text here.
- `deck.html`: renders every scene type (cover, chapter, cards, feature, flow, table, timeline, layers, model).
- `build_video.py`: the pipeline.

## Rebuild
Needs Python 3.12 with `playwright` and `imageio-ffmpeg` (pip), and Microsoft Edge. Narration uses the local Windows voice "Microsoft Hazel Desktop", so no text leaves the machine.

```powershell
python build_video.py preview
```
```powershell
python build_video.py all
```

`preview` writes a still of each scene to `_work/preview` and reports any layout overflow. `all` runs narration, frame capture and assembly, which takes about 15 to 20 minutes. Use `--work <dir>` to keep the working files elsewhere.

To change the voice speed, edit `RATE` in `build_video.py`. To use a professional voiceover, replace the WAVs in `_work/wav/NNN.wav` with recorded files (24 kHz, 16-bit, mono), then run `python build_video.py assemble`.

## Sources
Facts and comparisons come from `reports/HCM Intelligence blueprint validation.md`. Comparison slides are labelled as intended positioning, not claims of superiority. Third-party pricing is marked as such.

## Version 2 (complete proposal, 103 scenes, about 50 minutes)

Script: `scenes_v2.py` (reuses `scenes.py`, ladders from `v2_ladders.py`). The comparison matrix is read from
Appendix A of `reports/HCM vendor feature matrix and value.md`, so editing that table and rebuilding updates the slides.

```
python build_video.py all --scenes scenes_v2 --work <scratch dir>
```

Output: `out/HCM_Intelligence_Proposal_v2.mp4` and `.srt`.
