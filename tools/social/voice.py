#!/usr/bin/env python3
"""Make the voiceover files for a motion reel from the "vo" lines in reel.json.

Usage:  python3 tools/social/voice.py reel.json vo/ [--voice am_michael] [--speed 1.15]

Writes vo/01.wav, vo/02.wav ... (one per scene that has "vo", in scene order, silence trimmed), which
motion.py --vo-dir vo/ then times the scenes to and mixes in.

Engine: Kokoro (open-source, Apache-2.0, runs offline). The first run installs kokoro-onnx with pip and downloads
the model (about 350 MB) from GitHub into ~/.cache/kokoro. Voices: am_michael (US male, default), af_heart
(US female), bm_george (UK male), bf_emma (UK female).

Writing tips: say prices as words the voice reads well ("1,199 ringgit", not "RM 1,199"); spell out short
forms that should be read as words; one or two short sentences per scene, about 2.5 words per second.
"""
import argparse, json, os, subprocess, sys

CACHE = os.path.expanduser("~/.cache/kokoro")
BASE = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
FILES = ["kokoro-v1.0.onnx", "voices-v1.0.bin"]


def ensure():
    try:
        import kokoro_onnx, soundfile  # noqa
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "kokoro-onnx", "soundfile"], check=True)
    os.makedirs(CACHE, exist_ok=True)
    for f in FILES:
        p = os.path.join(CACHE, f)
        if not os.path.exists(p) or os.path.getsize(p) < 1_000_000:
            subprocess.run(["curl", "-sSfL", "-o", p, BASE + f], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec"); ap.add_argument("out_dir")
    ap.add_argument("--voice", default="am_michael"); ap.add_argument("--speed", type=float, default=1.15)
    a = ap.parse_args()
    ensure()
    import soundfile as sf
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(CACHE, FILES[0]), os.path.join(CACHE, FILES[1]))
    lines = [s["vo"] for s in json.load(open(a.spec))["scenes"] if s.get("vo")]
    if not lines: sys.exit("No scene has a \"vo\" line")
    os.makedirs(a.out_dir, exist_ok=True)
    lang = "en-us" if a.voice.startswith("a") else "en-gb"
    trim = "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
    for i, text in enumerate(lines, 1):
        raw = os.path.join(a.out_dir, f"_raw{i:02d}.wav"); out = os.path.join(a.out_dir, f"{i:02d}.wav")
        samples, sr = k.create(text, voice=a.voice, speed=a.speed, lang=lang)
        sf.write(raw, samples, sr)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af", trim, out], check=True); os.remove(raw)
        print(f"{out}  {len(samples)/sr:.1f} s  {text}")


if __name__ == "__main__":
    main()
