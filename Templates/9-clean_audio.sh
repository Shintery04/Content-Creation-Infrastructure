#!/usr/bin/env bash
# ============================================================
# clean_audio.sh — تنظيف الصوت وضبط مستواه بـ FFmpeg
#
# FFmpeg رخصته LGPL 2.1+ (بعض الأجزاء GPL):
#   https://ffmpeg.org/
#
# التثبيت:
#   winget install ffmpeg        (ويندوز)
#   brew install ffmpeg          (ماك)
#   sudo apt install ffmpeg      (أوبنتو)
#
# الاستخدام:
#   chmod +x clean_audio.sh
#   ./clean_audio.sh raw.wav
#
# الناتج: output/raw_clean.wav
# ============================================================

set -euo pipefail

INPUT="${1:-}"
OUT_DIR="output"

if [ -z "$INPUT" ]; then
  echo "الاستخدام: $0 <ملف الصوت>"
  exit 1
fi

if [ ! -f "$INPUT" ]; then
  echo "خطأ: الملف مش موجود: $INPUT"
  exit 1
fi

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "خطأ: ffmpeg مش متثبت."
  exit 1
fi

mkdir -p "$OUT_DIR"
BASENAME="$(basename "${INPUT%.*}")"
OUTPUT="$OUT_DIR/${BASENAME}_clean.wav"

# شرح الفلاتر:
#   highpass=f=80       = يشيل الترددات الواطي جدًا (دوشة الميكروفون والاهتزاز)
#   afftdn=nf=-25       = تقليل ضوضاء الخلفية بالـ FFT (كل ما الرقم قل، التنظيف زاد)
#   loudnorm=I=-16      = يوحّد مستوى الصوت على -16 LUFS (المستوى المعتاد للنشر)
#   TP=-1.5             = يمنع تشويه الصوت في القمم
#   -ar 48000           = معدل عينات 48 كيلوهرتز
#   -ac 1               = مونو (لو عايز ستيريو شيل السطر ده)
echo "جاري تنظيف الصوت..."
ffmpeg -y -i "$INPUT" \
  -af "highpass=f=80,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" \
  -ar 48000 -ac 1 \
  "$OUTPUT"

echo "تم. الناتج: $OUTPUT"
