#!/usr/bin/env python3
"""Render a 30s luxury property tour MP4 from storyboard stills."""

import subprocess
import os
import sys

from PIL import Image, ImageDraw, ImageFont

WORKDIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(WORKDIR)

FPS = 30
SEG_DUR = 6.4
FADE_DUR = 0.5
OUTPUT = "property-tour-30s-improved.mp4"
W, H = 1080, 1920

FONT_BOLD = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"
FONT_REG = "/System/Library/Fonts/Supplemental/Georgia.ttf"
if not os.path.isfile(FONT_BOLD):
    FONT_BOLD = "/Library/Fonts/Arial Bold.ttf"
    FONT_REG = "/Library/Fonts/Arial.ttf"

SHOTS = [
    {
        "image": "images/shot1_exterior.jpg",
        "badge": "HOOK",
        "headline": "$4.2M",
        "specs": "Oceanfront · Now Listed",
        "caption": "This is not a house. This is a lifestyle.",
        "pan": 0.0,
    },
    {
        "image": "images/shot4_living.jpg",
        "badge": "EXTERIOR",
        "headline": "4,200 sq ft",
        "specs": "3 Bed · 4 Bath",
        "caption": "Pure glass and steel — right on the water.",
        "pan": 0.03,
    },
    {
        "image": "images/shot2_kitchen.jpg",
        "badge": "KITCHEN",
        "headline": "Chef's Kitchen",
        "specs": "Wine Storage · 300 Bottles",
        "caption": "Marble island that seats 8.",
        "pan": -0.03,
    },
    {
        "image": "images/shot3_master_bed.jpg",
        "badge": "PRIMARY SUITE",
        "headline": "Ocean View",
        "specs": "Primary Suite",
        "caption": "Wake up to this every single morning.",
        "pan": 0.0,
    },
    {
        "image": "images/shot5_backyard.jpg",
        "badge": "TOUR NOW",
        "headline": "$4.2M",
        "specs": "@yourname · DM to Tour",
        "caption": "Your new address. This one won't last.",
        "pan": 0.04,
    },
]

def make_overlay(shot: dict, path: str) -> None:
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    grad = Image.new("RGBA", (W, 520), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(grad)
    for y in range(520):
        a = int(200 * (y / 520) ** 1.4)
        gdraw.line([(0, y), (W, y)], fill=(0, 0, 0, a))
    img.paste(grad, (0, H - 520), grad)

    badge_font = ImageFont.truetype(FONT_BOLD, 20)
    head_font = ImageFont.truetype(FONT_BOLD, 56)
    spec_font = ImageFont.truetype(FONT_REG, 30)
    cap_font = ImageFont.truetype(FONT_REG, 24)

    y = H - 470
    badge = shot["badge"]
    bbox = draw.textbbox((0, 0), badge, font=badge_font)
    bw, bh = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.rounded_rectangle([32, y, 32 + bw + 28, y + bh + 16], radius=6, fill=(255, 255, 255, 235))
    draw.text((46, y + 6), badge, fill=(10, 10, 10, 255), font=badge_font)

    y += 52
    draw.text((32, y), shot["headline"], fill=(255, 255, 255, 255), font=head_font)
    y += 72
    draw.text((32, y), shot["specs"], fill=(255, 255, 255, 230), font=spec_font)
    y += 48
    draw.text((32, y), shot["caption"], fill=(255, 255, 255, 175), font=cap_font)

    progress = Image.new("RGBA", (W, 4), (0, 0, 0, 0))
    pd = ImageDraw.Draw(progress)
    pd.rectangle([0, 0, W, 4], fill=(255, 255, 255, 90))
    img.paste(progress, (0, 0), progress)

    img.save(path)


def segment_filter(pan: float) -> str:
    px = int(50 * pan)
    n = int(SEG_DUR * FPS)
    return (
        f"[0:v]scale=1280:2272:force_original_aspect_ratio=increase,"
        f"crop=w='1080+min(80,n*0.42)':h='1920+min(140,n*0.74)':"
        f"x='max(0,(iw-ow)/2)+{px}*n/{n}':y='max(0,(ih-oh)/2)',"
        f"scale=1080:1920:flags=lanczos,fps={FPS},"
        f"eq=brightness=0.03:saturation=1.14:gamma=1.06,"
        f"fade=t=in:st=0:d=0.35,fade=t=out:st={SEG_DUR - 0.45}:d=0.45[bg];"
        f"[1:v]format=rgba[ov];[bg][ov]overlay=0:0"
    )


def run(cmd: list[str], label: str) -> None:
    print(f"\n→ {label}")
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-5000:] if r.stderr else "(no stderr)")
        sys.exit(r.returncode)


def main() -> None:
    segments = []
    for i, shot in enumerate(SHOTS, 1):
        if not os.path.isfile(shot["image"]):
            print(f"Missing image: {shot['image']}")
            sys.exit(1)
        overlay = f"overlay_{i:02d}.png"
        make_overlay(shot, overlay)
        out = f"seg_{i:02d}.mp4"
        segments.append(out)
        run(
            [
                "ffmpeg",
                "-y",
                "-loop",
                "1",
                "-t",
                str(SEG_DUR),
                "-i",
                shot["image"],
                "-loop",
                "1",
                "-t",
                str(SEG_DUR),
                "-i",
                overlay,
                "-filter_complex",
                segment_filter(shot["pan"]),
                "-an",
                "-c:v",
                "libx264",
                "-preset",
                "medium",
                "-crf",
                "17",
                "-pix_fmt",
                "yuv420p",
                "-movflags",
                "+faststart",
                out,
            ],
            f"Shot {i}/{len(SHOTS)} — {shot['badge']}",
        )

    offsets = [SEG_DUR - FADE_DUR]
    for _ in range(len(segments) - 2):
        offsets.append(offsets[-1] + SEG_DUR - FADE_DUR)

    fc_parts = []
    prev = "[0:v]"
    for i in range(1, len(segments)):
        nxt = f"[{i}:v]"
        out_label = "[vout]" if i == len(segments) - 1 else f"[x{i}]"
        fc_parts.append(
            f"{prev}{nxt}xfade=transition=fade:duration={FADE_DUR}:offset={offsets[i - 1]:.2f}{out_label}"
        )
        prev = out_label

    inputs = []
    for seg in segments:
        inputs.extend(["-i", seg])

    run(
        [
            "ffmpeg",
            "-y",
            *inputs,
            "-filter_complex",
            ";".join(fc_parts),
            "-map",
            "[vout]",
            "-t",
            "30",
            "-c:v",
            "libx264",
            "-preset",
            "slow",
            "-crf",
            "15",
            "-pix_fmt",
            "yuv420p",
            "-movflags",
            "+faststart",
            OUTPUT,
        ],
        "Merging with crossfades → " + OUTPUT,
    )

    dur = subprocess.run(
        [
            "ffprobe",
            "-v",
            "quiet",
            "-show_entries",
            "format=duration",
            "-of",
            "csv=p=0",
            OUTPUT,
        ],
        capture_output=True,
        text=True,
    )
    size_mb = os.path.getsize(OUTPUT) / 1024 / 1024
    print(f"\n✓ {OUTPUT} — {dur.stdout.strip()}s, {size_mb:.1f} MB")

    for f in segments + [f"overlay_{i:02d}.png" for i in range(1, len(SHOTS) + 1)]:
        try:
            os.remove(f)
        except OSError:
            pass


if __name__ == "__main__":
    main()
