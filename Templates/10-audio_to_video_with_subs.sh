#!/usr/bin/env bash
# ============================================================
# audio_to_video_with_subs.sh
# صورة ثابتة + ملف صوت + ملف ترجمة SRT  =  فيديو نهائي بترجمة محروقة
#
# بيستخدم FFmpeg (LGPL 2.1+ / GPL 2+ لأجزاء اختيارية):
#   https://ffmpeg.org/
#
# الاستخدام:
#   chmod +x audio_to_video_with_subs.sh
#   ./audio_to_video_with_subs.sh cover.png voice.mp3 subs.srt
#
# الناتج: output/final.mp4  (1920x1080)
#
# تنبيه: خلّي أسماء الملفات من غير مسافات عشان FFmpeg ميتلخبطش.
# ============================================================

set -euo pipefail

IMAGE="${1:-}"
AUDIO="${2:-}"
SRT="${3:-}"
OUT_DIR="output"
OUTPUT="$OUT_DIR/final.mp4"

if [ -z "$IMAGE" ] || [ -z "$AUDIO" ] || [ -z "$SRT" ]; then
  echo "الاستخدام: $0 <صورة> <صوت> <ملف الترجمة srt>"
  exit 1
fi

for f in "$IMAGE" "$AUDIO" "$SRT"; do
  if [ ! -f "$f" ]; then
    echo "خطأ: الملف مش موجود: $f"
    exit 1
  fi
done

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "خطأ: ffmpeg مش متثبت."
  exit 1
fi

mkdir -p "$OUT_DIR"

# شرح الأمر:
#   -loop 1                 = الصورة تتكرر كأنها فيديو
#   -framerate 2            = إطارين في الثانية (كافي لصورة ثابتة)
#   scale + pad             = تظبيط الصورة على مقاس 1920x1080 من غير تمطيط
#   subtitles=...           = حرق ملف الترجمة على الصورة
#   force_style             = شكل الخط: أبيض بحدود سودا، تحت في النص
#   -tune stillimage        = ضغط أفضل للصور الثابتة
#   -shortest               = الفيديو يخلص لما الصوت يخلص
STYLE="FontName=Arial,FontSize=22,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Alignment=2,MarginV=60"

echo "جاري إنتاج الفيديو..."
ffmpeg -y \
  -loop 1 -framerate 2 -i "$IMAGE" \
  -i "$AUDIO" \
  -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,subtitles=${SRT}:force_style='${STYLE}'" \
  -c:v libx264 -preset veryfast -tune stillimage -crf 20 -pix_fmt yuv420p \
  -c:a aac -b:a 192k \
  -shortest \
  "$OUTPUT"

echo "تم. الناتج: $OUTPUT"
