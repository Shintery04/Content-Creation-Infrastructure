#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
transcribe.py — تفريغ صوت أو فيديو إلى ملف ترجمة SRT + نص عادي

بيستخدم faster-whisper (رخصة MIT):
    https://github.com/SYSTRAN/faster-whisper

ميزته عن whisper العادي: أسرع ويستهلك ذاكرة أقل، وبيطلع توقيت كل كلمة.

التثبيت (مرة واحدة):
    pip install faster-whisper

الاستخدام:
    python transcribe.py input.mp3
    python transcribe.py input.mp3 --lang ar --model small
"""

import argparse
import sys
from pathlib import Path


def format_timestamp(seconds: float) -> str:
    """تحويل الثواني لصيغة التوقيت اللي بيفهمها ملف SRT: 00:00:01,240"""
    if seconds < 0:
        seconds = 0.0
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int(round((seconds - int(seconds)) * 1000))
    # معالجة حالة التقريب لـ 1000 مللي ثانية
    if millis == 1000:
        secs += 1
        millis = 0
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def write_srt(segments, out_path: Path) -> None:
    """كتابة ملف SRT من المقاطع اللي رجعها الموديل."""
    lines = []
    for index, segment in enumerate(segments, start=1):
        text = segment.text.strip()
        if not text:
            continue
        lines.append(str(index))
        lines.append(f"{format_timestamp(segment.start)} --> {format_timestamp(segment.end)}")
        lines.append(text)
        lines.append("")  # سطر فاضي بين كل مقطع
    out_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="تفريغ صوت/فيديو إلى SRT ونص")
    parser.add_argument("input", help="مسار ملف الصوت أو الفيديو")
    parser.add_argument("--lang", default="ar", help="كود اللغة، الافتراضي ar")
    parser.add_argument("--model", default="small",
                        help="حجم الموديل: tiny / base / small / medium / large-v3")
    parser.add_argument("--out-dir", default="output", help="مجلد الناتج")
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.is_file():
        print(f"خطأ: الملف مش موجود: {input_path}", file=sys.stderr)
        return 1

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("خطأ: faster-whisper مش متثبت. شغّل: pip install faster-whisper", file=sys.stderr)
        return 1

    # device="cpu" بيشتغل على أي جهاز. لو عندك كارت NVIDIA غيّرها لـ "cuda"
    # compute_type="int8" أسرع وأخف على المعالج
    model = WhisperModel(args.model, device="cpu", compute_type="int8")

    print("جاري التفريغ... (لو الملف طويل، ممكن ياخد دقايق)")
    segments, info = model.transcribe(
        str(input_path),
        language=args.lang,
        vad_filter=True,        # يتجاهل فترات السكوت
        word_timestamps=False,  # خليها True لو محتاج توقيت كل كلمة
    )

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # لازم نلف على المقاطع مرة واحدة بس، لأنها generator
    segment_list = list(segments)

    srt_path = out_dir / (input_path.stem + ".srt")
    txt_path = out_dir / (input_path.stem + ".txt")

    write_srt(segment_list, srt_path)
    txt_path.write_text("\n".join(s.text.strip() for s in segment_list), encoding="utf-8")

    print(f"تم. اللغة المكتشفة: {info.language} (ثقة {info.language_probability:.2f})")
    print(f"ملف الترجمة: {srt_path}")
    print(f"ملف النص    : {txt_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
