"""SVG 그림을 PNG로 바꿔 눈으로 확인할 수 있게 합니다.

준비: python3 -m pip install cairosvg
사용: python3 운영안내/도구/그림확인.py 그림/01장 /tmp/그림확인
"""
import glob
import os
import re
import sys

import cairosvg

# 한글이 들어 있는 글꼴. 없으면 `fc-list :lang=ko`로 찾아 바꿉니다.
FONT = os.environ.get("SVG_FONT", "WenQuanYi Zen Hei")

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for path in sorted(glob.glob(os.path.join(src, "*.svg"))):
    with open(path, encoding="utf-8") as f:
        svg = f.read()
    svg = re.sub(r"""font-family=('[^']*'|\"[^\"]*\")""", f'font-family="{FONT}"', svg)
    png = os.path.join(out, os.path.basename(path)[:-4] + ".png")
    cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to=png)
    print(png)
