# Audio — التفريغ والصوت

## التفريغ (صوت ← نص)

| الأداة | الوظيفة | الرخصة | الرابط |
|---|---|---|---|
| Whisper | تفريغ دقيق ويدعم العربي | MIT | https://github.com/openai/whisper |
| faster-whisper | نفس النتيجة أسرع | MIT | https://github.com/SYSTRAN/faster-whisper |
| whisper.cpp | يشتغل على أي جهاز | MIT | https://github.com/ggml-org/whisper.cpp |
| Buzz | برنامج بواجهة للتفريغ | MIT | https://github.com/chidiwilliams/buzz |

```bash
pip install -U openai-whisper
whisper input.mp3 --model small --language ar --output_format all --output_dir output
```

## تحويل النص لكلام (TTS)

| الأداة | الرخصة | الرابط |
|---|---|---|
| Piper (piper1-gpl) | GPL-3.0 | https://github.com/OHF-Voice/piper1-gpl |
| Kokoro | Apache-2.0 | https://github.com/hexgrad/kokoro |
| eSpeak NG | GPL-3.0 | https://github.com/espeak-ng/espeak-ng |

```bash
pip install piper-tts
```

## تنظيف الصوت

| الأداة | الرخصة | الرابط |
|---|---|---|
| FFmpeg (فلاتر) | LGPL-2.1+ | https://ffmpeg.org/ |
| noisereduce | MIT | https://github.com/timsainb/noisereduce |
| Audacity | GPL-3.0 | https://www.audacityteam.org/download/ |

الأمر الجاهز في [`../Templates/clean_audio.sh`](../Templates/clean_audio.sh).
