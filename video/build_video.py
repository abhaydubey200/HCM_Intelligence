"""Build the HCM Intelligence proposal video.

Usage: python build_video.py [preview|tts|frames|assemble|all] [--work DIR]
  preview  : render the final state of each scene to PNG and report overflow
  tts      : generate narration WAVs with the local Windows voice (no network)
  frames   : capture entrance-animation frames per scene with Edge (Playwright)
  assemble : build MP4 (H.264 + AAC) with soft subtitles, plus an .srt file
"""
import json, os, re, subprocess, sys, wave, struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import importlib  # noqa: E402

args = sys.argv[1:]
SCENE_MOD = args[args.index("--scenes") + 1] if "--scenes" in args else "scenes"
SCENES = importlib.import_module(SCENE_MOD).SCENES
NAME = "HCM_Intelligence_Proposal" + ("" if SCENE_MOD == "scenes" else "_" + SCENE_MOD.replace("scenes_", ""))
MODE = args[0] if args else "all"
WORK = Path(args[args.index("--work") + 1]) if "--work" in args else HERE / "_work"
OUT = HERE / "out"
FPS_ANIM = 15            # frames per second for entrance animations
ANIM_SECONDS = 2.6       # how long entrance animations are captured
LEAD, TAIL = 0.7, 1.1    # silence before and after narration in each scene
VOICE = "Microsoft Hazel Desktop"
RATE = 2                 # SAPI rate -10..10

for d in (WORK, WORK / "wav", WORK / "frames", WORK / "preview", OUT):
    d.mkdir(parents=True, exist_ok=True)


def ffmpeg():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def with_page(fn):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge")
        pg = b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
        pg.goto((HERE / "deck.html").as_uri())
        pg.evaluate("d => window.load(d)", SCENES)
        try:
            fn(pg)
        finally:
            b.close()


def preview():
    report = []
    def run(pg):
        for i, _ in enumerate(SCENES):
            pg.evaluate(f"window.render({i})")
            pg.evaluate("window.seek(10000)")
            ov = pg.evaluate("window.overflow()")
            pg.screenshot(path=str(WORK / "preview" / f"{i:03d}.png"))
            if ov > 0:
                report.append((i, SCENES[i].get("title"), ov))
    with_page(run)
    print("scenes:", len(SCENES))
    print("overflow:", report or "none")


def tts():
    # One PowerShell call renders every narration to its own WAV.
    jobs = [{"i": i, "text": s["say"], "path": str(WORK / "wav" / f"{i:03d}.wav")} for i, s in enumerate(SCENES)]
    jf = WORK / "tts_jobs.json"
    jf.write_text(json.dumps(jobs), encoding="utf-8")
    ps = f"""
Add-Type -AssemblyName System.Speech
$jobs = Get-Content -Raw -Encoding UTF8 '{jf}' | ConvertFrom-Json
foreach ($j in $jobs) {{
  $s = New-Object System.Speech.Synthesis.SpeechSynthesizer
  $s.SelectVoice('{VOICE}'); $s.Rate = {RATE}
  $fmt = New-Object System.Speech.AudioFormat.SpeechAudioFormatInfo(24000, [System.Speech.AudioFormat.AudioBitsPerSample]::Sixteen, [System.Speech.AudioFormat.AudioChannel]::Mono)
  $s.SetOutputToWaveFile($j.path, $fmt); $s.Speak($j.text); $s.Dispose()
}}
"""
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)
    print("tts done:", len(jobs))


def wav_seconds(p):
    with wave.open(str(p)) as w:
        return w.getnframes() / w.getframerate()


def durations():
    return [max(6.0, LEAD + wav_seconds(WORK / "wav" / f"{i:03d}.wav") + TAIL) for i in range(len(SCENES))]


def frames():
    n = int(FPS_ANIM * ANIM_SECONDS)
    def run(pg):
        for i, _ in enumerate(SCENES):
            d = WORK / "frames" / f"{i:03d}"
            d.mkdir(exist_ok=True)
            pg.evaluate(f"window.render({i})")
            for f in range(n + 1):
                pg.evaluate(f"window.seek({f * 1000 / FPS_ANIM})")
                pg.screenshot(path=str(d / f"{f:03d}.png"))
            print("scene", i, "frames", n + 1, flush=True)
    with_page(run)


def srt_time(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)):03d}".replace(",1000", ",999")


def assemble():
    durs = durations()
    n = int(FPS_ANIM * ANIM_SECONDS)
    # 1. video concat list: animation frames, then hold the last frame
    lines = []
    for i, dur in enumerate(durs):
        d = WORK / "frames" / f"{i:03d}"
        for f in range(n + 1):
            hold = 1 / FPS_ANIM if f < n else dur - n / FPS_ANIM
            lines.append(f"file '{(d / f'{f:03d}.png').as_posix()}'\nduration {hold:.4f}")
    lines.append(f"file '{(WORK / 'frames' / f'{len(durs)-1:03d}' / f'{n:03d}.png').as_posix()}'")
    (WORK / "video.txt").write_text("\n".join(lines), encoding="utf-8")

    # 2. audio: silence lead, narration, silence fill per scene
    rate = 24000
    with wave.open(str(WORK / "narration.wav"), "wb") as out:
        out.setnchannels(1); out.setsampwidth(2); out.setframerate(rate)
        for i, dur in enumerate(durs):
            with wave.open(str(WORK / "wav" / f"{i:03d}.wav")) as w:
                assert w.getframerate() == rate and w.getsampwidth() == 2
                data = w.readframes(w.getnframes())
            lead = int(LEAD * rate)
            fill = int(dur * rate) - lead - len(data) // 2
            out.writeframes(b"\0\0" * lead + data + b"\0\0" * max(0, fill))

    # 3. subtitles: split narration into sentences, time by character share
    srt, t0, k = [], 0.0, 1
    for i, dur in enumerate(durs):
        speech = wav_seconds(WORK / "wav" / f"{i:03d}.wav")
        parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", SCENES[i]["say"]) if p.strip()]
        total = sum(len(p) for p in parts)
        t = t0 + LEAD
        for p in parts:
            span = speech * len(p) / total
            srt.append(f"{k}\n{srt_time(t)} --> {srt_time(t + span)}\n{p}\n"); k += 1
            t += span
        t0 += dur
    srt_path = OUT / f"{NAME}.srt"
    srt_path.write_text("\n".join(srt), encoding="utf-8")

    # 4. chapters file for players that support chapter navigation
    meta, t = [";FFMETADATA1", "title=HCM Intelligence - Product Proposal"], 0.0
    prev = None
    for s, dur in zip(SCENES, durs):
        if s["chapter"] != prev:
            meta.append(f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(t*1000)}\nEND={int((t+0.001)*1000)}\ntitle={s['chapter']}")
            prev = s["chapter"]
        t += dur
    # fix chapter END values to the next START
    chunks = "\n".join(meta).split("[CHAPTER]")
    starts = [int(re.search(r"START=(\d+)", c).group(1)) for c in chunks[1:]] + [int(t * 1000)]
    fixed = chunks[0] + "".join("[CHAPTER]" + re.sub(r"END=\d+", f"END={starts[j+1]}", c) for j, c in enumerate(chunks[1:]))
    (WORK / "chapters.txt").write_text(fixed, encoding="utf-8")

    mp4 = OUT / f"{NAME}.mp4"
    cmd = [ffmpeg(), "-y", "-f", "concat", "-safe", "0", "-i", str(WORK / "video.txt"),
           "-i", str(WORK / "narration.wav"), "-i", str(srt_path), "-i", str(WORK / "chapters.txt"),
           "-map", "0:v", "-map", "1:a", "-map", "2:s", "-map_metadata", "3", "-map_chapters", "3",
           "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
           "-c:a", "aac", "-b:a", "160k", "-c:s", "mov_text", "-metadata:s:s:0", "language=eng",
           "-movflags", "+faststart", "-shortest", str(mp4)]
    subprocess.run(cmd, check=True)
    tmp = OUT / f"{NAME}.tmp.mp4"
    subprocess.run([ffmpeg(), "-hide_banner", "-loglevel", "error", "-y", "-i", str(mp4), "-i", str(WORK / "chapters.txt"),
                    "-map", "0:v", "-map", "0:a", "-map", "0:s", "-map_metadata", "1", "-map_chapters", "1", "-c", "copy",
                    "-metadata:s:s:0", "language=eng", "-movflags", "+faststart", str(tmp)], check=True)
    os.replace(tmp, mp4)
    total = sum(durs)
    print(f"done: {mp4}  duration {int(total//60)}m{int(total%60):02d}s")


if MODE in ("preview",):
    preview()
if MODE in ("tts", "all"):
    tts()
if MODE in ("frames", "all"):
    frames()
if MODE in ("assemble", "all"):
    assemble()
