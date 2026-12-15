# Templates — قوالب جاهزة

كل الملفات دي بتشتغل من الـ Terminal، ومكتوبة لأول مرة.

| الملف | بيعمل إيه | محتاج |
|---|---|---|
| `transcribe.sh` | يحوّل صوت/فيديو لملف ترجمة SRT ونص | Whisper + FFmpeg |
| `transcribe.py` | نفس الحاجة بـ faster-whisper | `pip install faster-whisper` |
| `clean_audio.sh` | ينضف الصوت ويضبط مستواه | FFmpeg |
| `audio_to_video_with_subs.sh` | صورة + صوت + SRT = فيديو بترجمة محروقة | FFmpeg |
| `audio_to_video_with_subs.py` | نفس الحاجة بـ MoviePy | `pip install moviepy` |

## طريقة التشغيل

```bash
# على ماك / لينكس: خلّي الملف قابل للتنفيذ الأول
chmod +x transcribe.sh clean_audio.sh audio_to_video_with_subs.sh

# بعد كده شغّله
./transcribe.sh my_audio.mp3 ar
```

على ويندوز: شغّل ملفات `.sh` من Git Bash، أو استخدم نسخ بايثون (`.py`).

## الترتيب المقترح

1. `transcribe.sh` لتوليد الترجمة.
2. `clean_audio.sh` لتنظيف الصوت.
3. `audio_to_video_with_subs.sh` لإنتاج الفيديو النهائي.

كل الملفات بتحفظ الناتج في مجلد `output/` عشان ميزحمش المستودع.
