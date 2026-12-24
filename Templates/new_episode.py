#!/usr/bin/env python3
"""اعمل فولدر حلقة جديدة من القالب.

الاستخدام:
    python new_episode.py hokm-set "حكم ست"

بينسخ episodes/_template إلى episodes/<slug> وبيبدل {{title}} بالعنوان.
بيشتغل على ويندوز وماك ولينكس من غير أي مكتبات خارجية.
"""

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "episodes" / "_template"


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 1
    slug, title = sys.argv[1], sys.argv[2]
    dest = ROOT / "episodes" / slug
    if dest.exists():
        print(f"الفولدر موجود أصلًا: {dest}")
        return 1
    shutil.copytree(TEMPLATE, dest)
    for path in dest.glob("*.md"):
        path.write_text(
            path.read_text(encoding="utf-8").replace("{{title}}", title),
            encoding="utf-8",
        )
    print(f"اتعملت الحلقة: {dest}")
    print("ابدأ بـ sources.md، وبعدين اكتب السكريبت.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
