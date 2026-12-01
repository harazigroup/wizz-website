#!/usr/bin/env python3
"""Turn a rendered Wizz carousel into a vertical reel (MP4, 1080x1920, 30 fps, H.264 + AAC).

Usage:  python3 tools/social/reel.py slides_dir out.mp4 [--name wizz-us-llc] [--music track.mp3]

Takes the PNG slides that carousel.py wrote (<name>-01.png, <name>-02.png, ...), in order, and makes a
reel: each slide gets a slow zoom, slides cross-fade, the cover holds a little shorter and the CTA a
little longer. Total length is usually 15-25 s, which suits Instagram Reels and TikTok.

Without --music the video gets a silent audio track (some apps reject videos with no audio stream).
Only use music you have the rights to (royalty-free or licensed). Trending sounds must be added in the
TikTok / Instagram app, not here.

The slides already keep TikTok's safe area clear, so text is never covered by the app buttons.
"""
import argparse, glob, os, re, subprocess, sys, tempfile

FPS = 30
FADE = 0.45          # seconds of cross-fade between slides
COVER, BODY, CTA = 2.6, 3.4, 3.8   # seconds each slide is fully visible


def slides_in(d, name=None):
    pat = f"{name}-*.png" if name else "*.png"
    files = sorted(glob.glob(os.path.join(d, pat)), key=lambda p: [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", p)])
    if not files:
        sys.exit(f"No slides found in {d} ({pat})")
    return files


def clip(src, dur, out, zoom_in=True):
    """One slide -> short clip with a gentle Ken Burns zoom (1.00 -> 1.04 or back)."""
    frames = int(round(dur * FPS))
    z = f"1+0.04*on/{frames}" if zoom_in else f"1.04-0.04*on/{frames}"
    vf = (f"scale=2160:3840,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
          f":d={frames}:s=1080x1920:fps={FPS},format=yuv420p")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", src, "-vf", vf,
                    "-frames:v", str(frames), "-c:v", "libx264", "-preset", "medium", "-crf", "20", out], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slides_dir"); ap.add_argument("out")
    ap.add_argument("--name"); ap.add_argument("--music")
    a = ap.parse_args()
    files = slides_in(a.slides_dir, a.name)
    with tempfile.TemporaryDirectory() as tmp:
        parts, durs = [], []
        for i, f in enumerate(files):
            d = COVER if i == 0 else CTA if i == len(files) - 1 else BODY
            d += FADE if 0 < i < len(files) - 1 else FADE / 2
            p = os.path.join(tmp, f"c{i:02d}.mp4"); clip(f, d, p, zoom_in=(i % 2 == 0))
            parts.append(p); durs.append(d)
        # chain cross-fades
        inputs = sum([["-i", p] for p in parts], [])
        chain, last, t = [], "[0:v]", durs[0]
        for i in range(1, len(parts)):
            off = t - FADE
            lab = f"[v{i}]"
            chain.append(f"{last}[{i}:v]xfade=transition=fade:duration={FADE}:offset={off:.3f}{lab}")
            last, t = lab, off + durs[i]
        total = t
        vmap = last if chain else "[0:v]"
        fc = ";".join(chain) if chain else "[0:v]null[vout]"
        if not chain: vmap = "[vout]"
        if a.music:
            audio = ["-i", a.music]
            fc += f";[{len(parts)}:a]atrim=0:{total:.3f},afade=t=in:d=0.6,afade=t=out:st={max(total-1.2,0):.3f}:d=1.2[aout]"
        else:
            audio = ["-f", "lavfi", "-t", f"{total:.3f}", "-i", "anullsrc=r=44100:cl=stereo"]
        amap = "[aout]" if a.music else f"{len(parts)}:a"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, *audio, "-filter_complex", fc,
                        "-map", vmap, "-map", amap, "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                        "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "128k",
                        "-movflags", "+faststart", "-t", f"{total:.3f}", a.out], check=True)
    print(f"{a.out}  ({len(files)} slides, {total:.1f} s)")


if __name__ == "__main__":
    main()
