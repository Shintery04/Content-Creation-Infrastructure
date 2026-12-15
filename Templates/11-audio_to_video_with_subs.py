#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
audio_to_video_with_subs.py
صورة ثابتة + ملف صوت + ملف ترجمة SRT  =  فيديو نهائي.

الطريقة:
  1) MoviePy (رخصة MIT) يبني الفيديو من الصورة والصوت.
  2) FFmpeg يحرق الترجمة على الفيديو.

التثبيت:
    pip install moviepy
    ولازم FFmpeg يكون متثبت على الجهاز.

الاستخدام:
    python audio_to_video_with_subs.py --image cover.png --audio voice.mp3 --srt subs.srt
    # الناتج: output/final.mp4

ملاحظة: لو مش عايز ترجمة محروقة، شيل --srt.
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def build_video(image: Path, audio: Path, out_path: Path) -> Path:
    """بناء فيديو من صورة ثابتة + صوت باستخدام MoviePy."""
    try:
        from moviepy import AudioFileClip, ImageClip  # MoviePy 2.x
    except ImportError:
        print("خطأ: moviepy مش متثبت. شغّل: pip install moviepy", file=sys.stderr)
        raise

    audio_clip = AudioFileClip(str(audio))
    # الصورة تفضل ظاهرة طول مدة الصوت
    video = ImageClip(str(image)).with_duration(audio_clip.duration).with_audio(audio_clip)

    video.write_videofile(
        str(out_path),
        fps=2,                # إطارين في الثانية كافيين لصورة ثابتة
        codec="libx264",
        audio_codec="aac",
        preset="veryfast",
        logger=None,          # يقلل الكلام الكثير في الـ Terminal
    )
    audio_clip.close()
    return out_path


def burn_subtitles(video_in: Path, srt: Path, video_out: Path) -> Path:
    """حرق الترجمة على الفيديو باستخدام FFmpeg."""
    if shutil.which("ffmpeg") is None:
        print("تحذير: FFmpeg مش متثبت، هننسخ الفيديو من غير ترجمة.", file=sys.stderr)
        shutil.copy(video_in, video_out)
        return video_out

    # شكل الترجمة: خط أبيض بحدود سودا، في النص تحت
    style = (
        "FontName=Arial,FontSize=22,PrimaryColour=&H00FFFFFF,"
        "OutlineColour=&H00000000,BorderStyle=1,Outline=2,Alignment=2,MarginV=60"
    )

    cmd = [
        "ffmpeg", "-y",
        "-i", str(video_in),
        "-vf", f"subtitles={srt}:force_style='{style}'",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
        "-pix_fmt", "yuv420p",
        "-c:a", "copy",
        str(video_out),
    ]
    subprocess.run(cmd, check=True)
    return video_out


def main() -> int:
    parser = argparse.ArgumentParser(description="صورة + صوت + ترجمة = فيديو")
    parser.add_argument("--image", required=True, help="مسار الصورة")
    parser.add_argument("--audio", required=True, help="مسار الصوت")
    parser.add_argument("--srt", default=None, help="ملف الترجمة (اختياري)")
    parser.add_argument("--out-dir", default="output", help="مجلد الناتج")
    args = parser.parse_args()

    image, audio = Path(args.image), Path(args.audio)
    for path in (image, audio):
        if not path.is_file():
            print(f"خطأ: الملف مش موجود: {path}", file=sys.stderr)
            return 1

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    temp_video = out_dir / "_temp_no_subs.mp4"
    final_video = out_dir / "final.mp4"

    print("1/2 جاري بناء الفيديو من الصورة والصوت...")
    build_video(image, audio, temp_video)

    if args.srt:
        srt_path = Path(args.srt)
        if not srt_path.is_file():
            print(f"خطأ: ملف الترجمة مش موجود: {srt_path}", file=sys.stderr)
            return 1
        print("2/2 جاري حرق الترجمة...")
        burn_subtitles(temp_video, srt_path, final_video)
        temp_video.unlink(missing_ok=True)  # نشيل الملف المؤقت
    else:
        temp_video.rename(final_video)

    print(f"تم. الناتج: {final_video}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
