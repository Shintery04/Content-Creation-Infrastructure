# Video_Automation — المونتاج والترجمة وإنتاج الفيديو

| الأداة | الوظيفة | الرخصة | الرابط |
|---|---|---|---|
| FFmpeg | معالجة الفيديو والصوت | LGPL-2.1+ | https://ffmpeg.org/download.html |
| MoviePy | مونتاج بالكود | MIT | https://github.com/Zulko/moviepy |
| Shotcut | مونتاج بواجهة | GPL-3.0 | https://shotcut.org/download/ |
| Kdenlive | مونتاج بواجهة | GPL-3.0 | https://kdenlive.org/download/ |
| Blender | ثري دي + محرر فيديو | GPL | https://www.blender.org/download/ |
| Subtitle Edit | تحرير وترجمة الترجمات | MIT | https://www.nikse.dk/subtitleedit |
| LibreTranslate | ترجمة محلية | AGPL-3.0 | https://github.com/LibreTranslate/LibreTranslate |
| Argos Translate | ترجمة بالكود | MIT | https://github.com/argosopentech/argos-translate |

## خط الإنتاج المقترح

1. تفريغ الصوت بـ Whisper (مجلد `Audio`).
2. تصحيح الترجمة في Subtitle Edit.
3. ترجمة لو محتاج بـ LibreTranslate أو Argos.
4. حرق الترجمة على الفيديو بـ FFmpeg أو MoviePy.

القوالب الجاهزة في [`../Templates`](../Templates).
