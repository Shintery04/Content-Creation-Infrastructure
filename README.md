# Content-Creation-Infrastructure

قاعدة أدوات مجانية ومفتوحة المصدر لصناعة المحتوى: من الفكرة، للسكريبت، للصوت، للصورة، للفيديو النهائي.

كل الأدوات هنا مجانية وتشتغل على جهازك، ومش محتاجة اشتراك شهري.

---

## المستودع ده بيخدم إيه

ده بيت «حكايات من التاريخ» — قناة الحكايات التاريخية على يوتيوب وتيك توك (@shintery04).

| الجزء | فين | إيه اللي فيه |
|---|---|---|
| صفحة المصادر | `docs/` | الصفحة اللي بتتحط في وصف كل فيديو، وبتعرض مصادر كل حلقة |
| القوالب | `Templates/` | قالب الوصف، الهاشتاجات، قالب الثمبنيل، وأوامر الترجمة وتنظيف الصوت |
| مكتبة الأدوات | `Scripts/` `Audio/` `Visuals/` `Video_Automation/` | الأدوات المجانية اللي بتشتغل على جهازك |
| شرح بنية الحلقة | `episodes/README.md` | الحلقة بتتكوّن من إيه، وفين بيتحفظ |

**مهم:** سكربتات الحلقات والثمبنيلات النهائية مش في المستودع ده. المستودع عام، فمكانه المصادر والأدوات والقوالب بس — ومفيش فيه أي بيانات شخصية.

---

## إزاي تستخدم المستودع ده

1. ابدأ بقسم **قبل ما تبدأ** تحت، وثبّت حاجتين أساسيتين بس: Python و FFmpeg.
2. روح للقسم اللي محتاجه: `Scripts` للأفكار والسكريبت، `Audio` للصوت، `Visuals` للصور، `Video_Automation` للفيديو.
3. افتح مجلد `Templates` — فيه أوامر جاهزة تنسخها وتشغلها على طول.

كل أداة تحت مكتوب معاها 4 حاجات: بتعمل إيه، الرخصة، لينك الموقع الرسمي، وأمر التثبيت.

---

## قبل ما تبدأ

### 1) Python

بايثون هي اللغة اللي معظم الأدوات دي مكتوبة بيها. نزّلها من الموقع الرسمي:

- https://www.python.org/downloads/

بعد التثبيت، افتح Terminal (على ويندوز: PowerShell) واكتب:

```bash
python --version
```

لو ظهر رقم إصدار، يبقى تمام. لو ظهر خطأ، جرّب `python3 --version`.

الأمر `pip` هو اللي بيثبّت الأدوات، وبيجي مع بايثون:

```bash
pip --version
```

**نصيحة:** ثبّت الأدوات دي جوّه بيئة منفصلة اسمها venv عشان متركبش حاجات كتير على النظام:

```bash
python -m venv .venv
# تفعيلها على ويندوز:
.venv\Scripts\activate
# تفعيلها على ماك/لينكس:
source .venv/bin/activate
```

### 2) FFmpeg

FFmpeg هو المحرك اللي بيقرأ ويكتب كل ملفات الصوت والفيديو. معظم الأدوات التانية بتحتاجه.

- الرخصة: LGPL 2.1 أو أحدث (وبعض الأجزاء الاختيارية GPL 2 أو أحدث) — https://ffmpeg.org/legal.html
- الموقع الرسمي والتحميل: https://ffmpeg.org/download.html

التثبيت:

```bash
# ويندوز (لو عندك winget)
winget install ffmpeg
# ماك
brew install ffmpeg
# أوبنتو / دبيان
sudo apt update && sudo apt install ffmpeg
```

للتأكد إنه اتثبت:

```bash
ffmpeg -version
```

---

## Scripts — الأفكار والبحث وكتابة السكريبت

المجلد: [`Scripts`](Scripts)

### Ollama

- **بتعمل إيه:** بتشغّل موديلات ذكاء اصطناعي (LLM) على جهازك، من غير إنترنت ومن غير اشتراك. تستخدمها في توليد أفكار، تحسين سكريبت، إعادة صياغة.
- **الرخصة:** MIT
- **الرابط الرسمي:** https://github.com/ollama/ollama
- **التثبيت:** من https://ollama.com/download
  ```bash
  # ماك / لينكس
  curl -fsSL https://ollama.com/install.sh | sh
  # ويندوز (PowerShell)
  irm https://ollama.com/install.ps1 | iex
  ```
- **أول استخدام:** نزّل موديل صغير الأول عشان تجرب:
  ```bash
  ollama run llama3.2
  ```
  بعد كده اكتب سؤالك في الـ Terminal مباشرة.

### llama.cpp

- **بتعمل إيه:** نفس فكرة تشغيل الموديلات محليًا، بس أخف وأسرع على الأجهزة اللي مفيهاش كارت شاشة قوي.
- **الرخصة:** MIT
- **الرابط الرسمي:** https://github.com/ggml-org/llama.cpp
- **التثبيت:** اتبع خطوات البناء في الصفحة، أو نزّل نسخة جاهزة من صفحة Releases.

### LibreChat

- **بتعمل إيه:** واجهة محادثة زي ChatGPT بس على جهازك، وتوصّلها بـ Ollama أو بأي مزوّد تاني. مفيدة لو مش مرتاح للـ Terminal.
- **الرخصة:** MIT
- **الرابط الرسمي:** https://github.com/LibreChat-AI/LibreChat
- **التثبيت:** خطوات التثبيت (Docker) في الـ README على نفس الرابط.

### SearXNG

- **بتعمل إيه:** محرك بحث بيجمع نتايج من محركات كتير من غير ما يتتبعك. تستخدمه في البحث عن مصادر ومراجع لمحتواك.
- **الرخصة:** AGPL 3.0
- **الرابط الرسمي:** https://github.com/searxng/searxng
- **التثبيت:** أسهل طريقة Docker، والخطوات في الـ README.

---

## Audio — التفريغ وتحويل النص لكلام وتنظيف الصوت

المجلد: [`Audio`](Audio)

### OpenAI Whisper

- **بتعمل إيه:** تفريغ صوت أو فيديو لنص مكتوب، وبيدعم العربي. ده الأساس لأي شغل ترجمة أو Subtitles.
- **الرخصة:** MIT
- **الرابط الرسمي:** https://github.com/openai/whisper
- **التثبيت:**
  ```bash
  pip install -U openai-whisper
  ```
  (لازم يكون FFmpeg متثبت)
- **الاستخدام:**
  ```bash
  whisper input.mp3 --model small --language ar --output_format all --output_dir output
  ```
  الموديلات من الأصغر للأكبر: `tiny`، `base`، `small`، `medium`، `large`. كل ما تكبر، الدقة أعلى والوقت أطول.

### faster-whisper

- **بتعمل إيه:** نفس Whisper بس أسرع ويستهلك ذاكرة أقل. مناسبة لو عندك ملفات طويلة.
- **الرخصة:** MIT
- **الرابط الرسمي:** https://github.com/SYSTRAN/faster-whisper
- **التثبيت:**
  ```bash
  pip install faster-whisper
  ```

### whisper.cpp

- **بتعمل إيه:** نسخة من Whisper مكتوبة بـ C++، بتشتغل على أي جهاز تقريبًا حتى من غير كارت شاشة.
- **الرخصة:** MIT
- **الرابط الرسمي:** https://github.com/ggml-org/whisper.cpp

### Buzz

- **بتعمل إيه:** برنامج بواجهة (مش أوامر) بيفرّغ الصوت وبيترجمه، مناسب لو مش عايز تتعامل مع Terminal.
- **الرخصة:** MIT
- **الرابط الرسمي:** https://github.com/chidiwilliams/buzz

### Piper (piper1-gpl)

- **بتعمل إيه:** تحويل النص لكلام (TTS) بصوت طبيعي، محلي وسريع، وبيدعم لغات كتير (قائمة الأصوات المتاحة في المستودع بتحدد اللغات).
- **الرخصة:** GPL 3.0
- **الرابط الرسمي:** https://github.com/OHF-Voice/piper1-gpl
- **التثبيت:**
  ```bash
  pip install piper-tts
  ```
- **ملاحظة:** النسخة القديمة `rhasspy/piper` اتأرشفت، استخدم الرابط اللي فوق.

### Kokoro

- **بتعمل إيه:** موديل TTS صغير وحجمه خفيف وجودته عالية في الإنجليزي بالأساس.
- **الرخصة:** Apache 2.0
- **الرابط الرسمي:** https://github.com/hexgrad/kokoro
- **التثبيت:**
  ```bash
  pip install kokoro soundfile
  ```

### eSpeak NG

- **بتعمل إيه:** محرك نطق قديم وموثوق، بيستخدم كأساس لـ Piper. بيدعم أكثر من 100 لغة.
- **الرخصة:** GPL 3.0
- **الرابط الرسمي:** https://github.com/espeak-ng/espeak-ng

### noisereduce

- **بتعمل إيه:** تقليل ضوضاء الخلفية من التسجيل بكود قصير في بايثون.
- **الرخصة:** MIT
- **الرابط الرسمي:** https://github.com/timsainb/noisereduce
- **التثبيت:**
  ```bash
  pip install noisereduce
  ```

### Audacity

- **بتعمل إيه:** برنامج تحرير صوت بواجهة، لتنظيف التسجيل وقصّه وضبط مستواه قبل النشر.
- **الرخصة:** GPL 3.0
- **الرابط الرسمي:** https://www.audacityteam.org/download/

### FFmpeg (فلاتر الصوت)

- **بتعمل إيه:** تنظيف ضوضاء (`afftdn`)، ضبط مستوى الصوت (`loudnorm`)، قص وتوحيد الصيغة. الأوامر جاهزة في `Templates/clean_audio.sh`.
- **الرخصة:** LGPL 2.1+ (أجزاء GPL)
- **الرابط الرسمي:** https://ffmpeg.org/

---

## Visuals — توليد الصور وإزالة الخلفية

المجلد: [`Visuals`](Visuals)

### ComfyUI

- **بتعمل إيه:** أقوى واجهة لتوليد الصور بموديلات Stable Diffusion بنظام العُقد. فيها نسخة Portable لويندوز تشتغل من غير تثبيت.
- **الرخصة:** GPL 3.0
- **الرابط الرسمي:** https://github.com/Comfy-Org/ComfyUI
- **التثبيت:**
  ```bash
  pip install comfy-cli && comfy install
  ```
  أو نزّل النسخة Portable من صفحة الـ Releases.

### InvokeAI

- **بتعمل إيه:** واجهة توليد صور أسهل وأرتب من ComfyUI، مناسبة للمبتدئين.
- **الرخصة:** Apache 2.0
- **الرابط الرسمي:** https://github.com/invoke-ai/InvokeAI

### Stable Diffusion WebUI (AUTOMATIC1111)

- **بتعمل إيه:** أشهر واجهة لتوليد الصور، فيها أدوات كتير جاهزة. الأكبر في المجتمع.
- **الرخصة:** AGPL 3.0
- **الرابط الرسمي:** https://github.com/AUTOMATIC1111/stable-diffusion-webui

### Fooocus

- **بتعمل إيه:** توليد صور بجودة عالية بأقل إعدادات ممكنة. مش محتاج تفهم في الموديلات.
- **الرخصة:** GPL 3.0
- **الرابط الرسمي:** https://github.com/lllyasviel/Fooocus

### Hugging Face Diffusers

- **بتعمل إيه:** مكتبة بايثون لتشغيل موديلات الصور والفيديو جوه كودك، لو عايز تعمل سكربت بيولّد صور تلقائيًا.
- **الرخصة:** Apache 2.0
- **الرابط الرسمي:** https://github.com/huggingface/diffusers
- **التثبيت:**
  ```bash
  pip install diffusers transformers accelerate
  ```

### rembg

- **بتعمل إيه:** إزالة خلفية الصور بسطر واحد. أهم أداة في القايمة دي لصناعة الثمبنيلات.
- **الرخصة:** MIT
- **الرابط الرسمي:** https://github.com/danielgatis/rembg
- **التثبيت:**
  ```bash
  pip install "rembg[cpu,cli]"
  ```
- **الاستخدام:**
  ```bash
  rembg i input.jpg output.png
  ```

### BackgroundRemover

- **بتعمل إيه:** إزالة خلفية الصور **والفيديو** من الـ Terminal.
- **الرخصة:** MIT
- **الرابط الرسمي:** https://github.com/nadermx/backgroundremover

### BiRefNet

- **بتعمل إيه:** موديل عالي الدقة لإزالة الخلفية، دقته أعلى من rembg في الحالات الصعبة (شعر، حواف ناعمة).
- **الرخصة:** MIT
- **الرابط الرسمي:** https://github.com/ZhengPeng7/BiRefNet

---

## Video_Automation — المونتاج والترجمة وإنتاج الفيديو

المجلد: [`Video_Automation`](Video_Automation)

### FFmpeg

- **بتعمل إيه:** العمود الفقري: قص، دمج، ضغط، تحويل صيغ، حرق ترجمة على الفيديو، استخراج صوت. كل حاجة تقريبًا بتمر منه.
- **الرخصة:** LGPL 2.1 أو أحدث (وبعض الأجزاء GPL 2+)
- **الرابط الرسمي:** https://ffmpeg.org/download.html
- **الاستخدام السريع:** شوف `Templates/audio_to_video_with_subs.sh`.

### MoviePy

- **بتعمل إيه:** مونتاج بالفيديو عن طريق كود بايثون: تجميع صور وصوت ونص في فيديو واحد، أوتوماتيكيًا.
- **الرخصة:** MIT
- **الرابط الرسمي:** https://github.com/Zulko/moviepy
- **التثبيت:**
  ```bash
  pip install moviepy
  ```

### Shotcut

- **بتعمل إيه:** برنامج مونتاج بواجهة، مجاني بالكامل وبدون علامة مائية.
- **الرخصة:** GPL 3.0
- **الرابط الرسمي:** https://shotcut.org/download/

### Kdenlive

- **بتعمل إيه:** برنامج مونتاج احترافي بواجهة، بديل مفتوح المصدر لـ Premiere.
- **الرخصة:** GPL 3.0
- **الرابط الرسمي:** https://kdenlive.org/download/

### Blender

- **بتعمل إيه:** مش بس ثري دي: فيه محرر فيديو مدمج (Video Sequencer) وكمان تصيير وتأثيرات.
- **الرخصة:** GPL 2.0 أو أحدث (والتوزيعات الرسمية GPL 3.0)
- **الرابط الرسمي:** https://www.blender.org/download/
- **الرخصة الرسمية:** https://www.blender.org/about/license/

### Subtitle Edit

- **بتعمل إيه:** تحرير ملفات الترجمة، مزامنة التوقيتات، ترجمة تلقائية، وتصدير SRT. عملي جدًا بعد التفريغ.
- **الرخصة:** MIT
- **الرابط الرسمي:** https://www.nikse.dk/subtitleedit

### LibreTranslate

- **بتعمل إيه:** ترجمة نصوص وملفات ترجمة محليًا من غير API مدفوع.
- **الرخصة:** AGPL 3.0
- **الرابط الرسمي:** https://github.com/LibreTranslate/LibreTranslate

### Argos Translate

- **بتعمل إيه:** مكتبة ترجمة أوفلاين في بايثون، تعمل جوه سكربتك مباشرة.
- **الرخصة:** MIT
- **الرابط الرسمي:** https://github.com/argosopentech/argos-translate
- **التثبيت:**
  ```bash
  python -m pip install argostranslate
  ```

---

## جدول سريع بكل الأدوات

| الأداة | الوظيفة | الرخصة | الرابط |
|---|---|---|---|
| Ollama | تشغيل موديلات نصية محليًا | MIT | https://github.com/ollama/ollama |
| llama.cpp | تشغيل موديلات على أجهزة ضعيفة | MIT | https://github.com/ggml-org/llama.cpp |
| LibreChat | واجهة محادثة | MIT | https://github.com/LibreChat-AI/LibreChat |
| SearXNG | بحث خاص | AGPL-3.0 | https://github.com/searxng/searxng |
| Whisper | تفريغ صوت لنص | MIT | https://github.com/openai/whisper |
| faster-whisper | تفريغ أسرع | MIT | https://github.com/SYSTRAN/faster-whisper |
| whisper.cpp | تفريغ على أي جهاز | MIT | https://github.com/ggml-org/whisper.cpp |
| Buzz | تفريغ بواجهة | MIT | https://github.com/chidiwilliams/buzz |
| Piper | تحويل نص لكلام | GPL-3.0 | https://github.com/OHF-Voice/piper1-gpl |
| Kokoro | تحويل نص لكلام | Apache-2.0 | https://github.com/hexgrad/kokoro |
| eSpeak NG | محرك نطق | GPL-3.0 | https://github.com/espeak-ng/espeak-ng |
| noisereduce | تقليل ضوضاء | MIT | https://github.com/timsainb/noisereduce |
| Audacity | تحرير صوت | GPL-3.0 | https://www.audacityteam.org/download/ |
| ComfyUI | توليد صور | GPL-3.0 | https://github.com/Comfy-Org/ComfyUI |
| InvokeAI | توليد صور | Apache-2.0 | https://github.com/invoke-ai/InvokeAI |
| Stable Diffusion WebUI | توليد صور | AGPL-3.0 | https://github.com/AUTOMATIC1111/stable-diffusion-webui |
| Fooocus | توليد صور بسهولة | GPL-3.0 | https://github.com/lllyasviel/Fooocus |
| Diffusers | توليد صور بالكود | Apache-2.0 | https://github.com/huggingface/diffusers |
| rembg | إزالة خلفية | MIT | https://github.com/danielgatis/rembg |
| BackgroundRemover | إزالة خلفية فيديو | MIT | https://github.com/nadermx/backgroundremover |
| BiRefNet | إزالة خلفية دقيقة | MIT | https://github.com/ZhengPeng7/BiRefNet |
| FFmpeg | معالجة صوت وفيديو | LGPL-2.1+ | https://ffmpeg.org/ |
| MoviePy | مونتاج بالكود | MIT | https://github.com/Zulko/moviepy |
| Shotcut | مونتاج بواجهة | GPL-3.0 | https://shotcut.org/ |
| Kdenlive | مونتاج بواجهة | GPL-3.0 | https://kdenlive.org/ |
| Blender | ثري دي + فيديو | GPL | https://www.blender.org/ |
| Subtitle Edit | تحرير ترجمة | MIT | https://www.nikse.dk/subtitleedit |
| LibreTranslate | ترجمة محلية | AGPL-3.0 | https://github.com/LibreTranslate/LibreTranslate |
| Argos Translate | ترجمة بالكود | MIT | https://github.com/argosopentech/argos-translate |

---

## القوالب الجاهزة

مجلد [`Templates`](Templates) فيه:

- `transcribe.sh` — تفريغ ملف صوت/فيديو لـ SRT ونص.
- `transcribe.py` — نفس الحاجة بـ faster-whisper وبكود أوضح.
- `clean_audio.sh` — تنظيف الصوت وضبط مستواه بـ FFmpeg.
- `audio_to_video_with_subs.sh` — صورة + صوت + ترجمة = فيديو نهائي.
- `audio_to_video_with_subs.py` — نفس الحاجة بـ MoviePy.

كل ملف فيه تعليقات بالعربي بتشرح كل سطر.

---

## ملاحظات مهمة (اقراها)

**1) الأدوات مفتوحة المصدر، بس الموديلات ليها رخص لوحدها.**
أي أداة من دول بتعمل تشغيل لموديل ذكاء اصطناعي (زي موديلات Whisper أو Stable Diffusion). رخصة الأداة مش بالضرورة هي رخصة الموديل. قبل ما تستخدم مخرجات تجاريًا، راجع رخصة الموديل نفسه على Hugging Face أو موقعه.

**2) اللي مش متحقق منه في الملف ده:**
- ما جربتش أثبّت كل أداة على جهاز فعلي. أوامر التثبيت مأخوذة من صفحات التثبيت الرسمية وقت كتابة الملف، لكن ممكن تتغير مع إصدارات جديدة.
- أدوات الواجهات (ComfyUI، InvokeAI، LibreChat، SearXNG) خطوات تثبيتها بتتغير بسرعة، اعتمد على الـ README الرسمي.
- رخص الموديلات (مش الأدوات) مش متحققة هنا.

**3) أدوات استبعدتها عشان رخصتها مش من ضمن MIT/Apache/GPL:**
- Open WebUI — رخصتها مخصصة (BSD مع شروط علامة تجارية).
- Jan — رخصتها مخصصة.
- WhisperX — BSD-2 (رخصة حرة، بس مش من التلاتة المطلوبين).
- stable-ts — كانت MIT بس المستودع اتأرشف.
- Perplexica — اتغيّر اسمه لـ Vane.

**4) مفيش أي مفاتيح أو بيانات شخصية في المستودع ده، ومفيش أي حاجة تتشغّل تلقائيًا.**
كل الأوامر بتشتغل على جهازك انت.
