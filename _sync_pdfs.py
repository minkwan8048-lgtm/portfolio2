"""
새 판 사이트(portfolio-hub2)의 PDF를 assets/pdfs/ 로 동기화한다.

이 사이트는 final2/ 폴더하고만 짝을 이룬다. 포트폴리오(보스 두 편·디멘션·워토체스) 모두 final2/ 에서 가져온다.
지원 서류(이력서·자소서·경력기술서)는 이 사이트에 올리지 않는다.

실행: python outputs/portfolio-hub2/_sync_pdfs.py
"""
from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FINAL2 = ROOT / "outputs" / "final2"
DEST = Path(__file__).resolve().parent / "assets" / "pdfs"

# (파일 패턴, 결과 이름) — 12/10 사용자: 보스는 두 편(4-1 까마귀 · 4-2 가고일), 어비스 던전은 올리지 않음
MAP = [
    (re.compile(r"^4-1\..*보스몬스터.*\.pdf$"), "boss_crow.pdf"),
    (re.compile(r"^4-2\..*보스몬스터.*\.pdf$"), "boss_gargoyle.pdf"),
    (re.compile(r"^5\..*디멘션.*\.pdf$"), "dimension.pdf"),
    (re.compile(r"^7\..*워토체스.*\.pdf$"), "wartochess.pdf"),
]


def find(pattern: re.Pattern) -> Path | None:
    for folder in (FINAL2,):
        for p in sorted(folder.glob("*.pdf")):
            if pattern.match(p.name):
                return p
    return None


def main() -> int:
    DEST.mkdir(parents=True, exist_ok=True)
    missing = 0
    for pattern, name in MAP:
        src = find(pattern)
        if src is None:
            print(f"[WARN] 찾지 못함: {name}")
            missing += 1
            continue
        shutil.copy2(src, DEST / name)
        print(f"[COPY] {src.parent.name}/{src.name} -> {name}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
