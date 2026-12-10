"""
워토체스 캐릭터 모델을 머리 큰 비율로 렌더해(_render_chibi.py) 사이트 머리글 옆에 놓을
꼬마 캐릭터 아이콘을 만든다 → assets/chibi/<id>.png (투명 배경, 흰 스티커 테두리, 아래는 평평하게 잘림).

실행: python outputs/portfolio-hub2/_make_chibi.py
캐릭터·방향·자세는 아래 CHARS 에서 고친다 (id: 방향 각도, 동작 이름, 장면 번호).
"""
from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
OUT = HERE / "assets" / "chibi"
BLENDER = r"C:\Program Files\Blender Foundation\Blender 4.2\blender.exe"

CHARS = {
    "wd_fal": (-20, "Idle_Neutral", 10),       # 그로자
    "wd_bow": (20, "Wave", 10),                # 컴파운드 보우
    "wd_builder_m": (20, "Idle_Neutral", 10),  # 건설병
    "wd_vector": (20, "Idle_Neutral", 10),     # 벡터
}
EDGE = 9   # 흰 테두리 두께(1024 기준)


def sticker(raw: Path, dst: Path):
    im = Image.open(raw).convert("RGBA")
    a = im.getchannel("A")
    ring = a.filter(ImageFilter.MaxFilter(EDGE * 2 + 1)).filter(ImageFilter.GaussianBlur(1))
    out = Image.new("RGBA", im.size, (255, 255, 255, 0))
    out.putalpha(ring)
    out.alpha_composite(im)
    box = out.getbbox()
    out = out.crop((box[0], box[1], box[2], im.height - EDGE - 2))   # 아래 테두리는 잘라 평평하게
    out.thumbnail((640, 640), Image.LANCZOS)
    out.save(dst)
    return out.size


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        specs = [f"{k}:{y}:{a}:{f}" for k, (y, a, f) in CHARS.items()]
        subprocess.run([BLENDER, "-b", "--factory-startup", "-P", str(HERE / "_render_chibi.py"), "--", tmp, *specs],
                       check=True, stdout=subprocess.DEVNULL)
        for k in CHARS:
            print(k, sticker(Path(tmp) / f"{k}_raw.png", OUT / f"{k}.png"))
