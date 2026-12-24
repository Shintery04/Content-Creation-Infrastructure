#!/usr/bin/env python3
"""صورة + صوت + ترجمة SRT = فيديو عمودي 1080x1920 لتيك توك وشورتس.

الاستخدام:
    python vertical_video.py cover.png voice.mp3 subs.srt out.mp4

محتاج FFmpeg بس. الترجمة بتتحرق بخط كبير واضح على الموبايل،
والصورة بتتظبط تملأ الشاشة من غير ما تتمط.
"""

import shutil
import subprocess
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 5:
        print(__doc__)
        return 1
    image, audio, subs, out = sys.argv[1:5]
    if shutil.which("ffmpeg") is None:
        print("FFmpeg مش متسطب. شوف قسم «قبل ما تبدأ» في README.")
        return 1
    for f in (image, audio, subs):
        if not Path(f).exists():
            print(f"الملف مش موجود: {f}")
            return 1
    # مسار الترجمة جوّه فلتر FFmpeg محتاج هروب للنقطتين والباك سلاش (ويندوز)
    subs_filter = Path(subs).resolve().as_posix().replace(":", "\\:")
    vf = (
        "scale=1080:1920:force_original_aspect_ratio=increase,"
        "crop=1080:1920,"
        f"subtitles='{subs_filter}':force_style="
        "'FontSize=18,Alignment=2,MarginV=140,Outline=2'"
    )
    cmd = [
        "ffmpeg", "-y",
        "-loop", "1", "-i", image,
        "-i", audio,
        "-vf", vf,
        "-c:v", "libx264", "-tune", "stillimage",
        "-c:a", "aac", "-b:a", "192k",
        "-pix_fmt", "yuv420p", "-r", "30",
        "-shortest", out,
    ]
    print(" ".join(cmd))
    return subprocess.call(cmd)


if __name__ == "__main__":
    raise SystemExit(main())
