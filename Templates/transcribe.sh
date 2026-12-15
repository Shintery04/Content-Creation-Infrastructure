#!/usr/bin/env bash
# ============================================================
# transcribe.sh — تفريغ ملف صوت أو فيديو إلى نص وترجمة SRT
#
# بيستخدم OpenAI Whisper (رخصة MIT):
#   https://github.com/openai/whisper
#
# التثبيت (مرة واحدة):
#   pip install -U openai-whisper
#   ولازم يكون FFmpeg متثبت على الجهاز.
#
# الاستخدام:
#   chmod +x transcribe.sh
#   ./transcribe.sh input.mp3 ar
#
# أول باراميتر : مسار ملف الصوت أو الفيديو (إجباري)
# تاني باراميتر: كود اللغة (اختياري، الافتراضي ar للعربي)
# ============================================================

set -euo pipefail   # لو أي أمر فشل، السكربت يقف ويطلع خطأ واضح

INPUT="${1:-}"
LANG_CODE="${2:-ar}"
OUT_DIR="output"

# --- التأكد إن المستخدم كتب اسم الملف ---
if [ -z "$INPUT" ]; then
  echo "الاستخدام: $0 <ملف الصوت أو الفيديو> [كود اللغة، الافتراضي ar]"
  exit 1
fi

# --- التأكد إن الملف موجود فعلًا ---
if [ ! -f "$INPUT" ]; then
  echo "خطأ: الملف مش موجود: $INPUT"
  exit 1
fi

# --- التأكد إن whisper متثبت ---
if ! command -v whisper >/dev/null 2>&1; then
  echo "خطأ: whisper مش متثبت. شغّل: pip install -U openai-whisper"
  exit 1
fi

# --- تجهيز مجلد الناتج ---
mkdir -p "$OUT_DIR"

# حجم الموديل:
#   tiny   = أسرع وأقل دقة
#   small  = توازن كويس (المستخدم هنا)
#   medium = أدق وأبطأ
#   large  = الأعلى دقة والأبطأ
MODEL="small"

echo "جاري التفريغ... (لو الملف طويل، ممكن ياخد دقايق)"
whisper "$INPUT" \
  --model "$MODEL" \
  --language "$LANG_CODE" \
  --task transcribe \
  --output_format all \
  --output_dir "$OUT_DIR"

echo "تم. الملفات في مجلد: $OUT_DIR"
echo "أهم ملفين: ملف .srt (الترجمة) وملف .txt (النص)."
