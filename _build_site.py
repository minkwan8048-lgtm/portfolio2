"""
새 판 사이트(portfolio-hub2) — index.html · wartochess.html 을 만든다.

화면 = 참고 사이트 짜임 시안 1번 "옆 기둥 + 두 기둥"(2026-12-07 사용자 선택):
왼쪽에 고정된 소개 기둥, 오른쪽에 회사·개인 두 기둥. 카드는 표지가 오른쪽에 흐리게 깔리고 아래에 단추 줄. 색·꾸밈 = 아래 SKIN_X2 (보라·분홍, 기울인 단추·크게 깎은 칸, 민무늬 배경 — 12/08 사용자 확정).
머리글 옆 꼬마 캐릭터(움직임 없음)는 assets/chibi/<id>.png (_make_chibi.py 로 워토체스 모델에서 렌더).
글·쪽수·주소는 아래 ITEMS 에서만 고친다. 표지 그림은 assets/covers/<id>.png (1920x1080).

실행: python outputs/portfolio-hub2/_build_site.py
PDF 동기화는 _sync_pdfs.py (final2 → assets/pdfs).
"""
from __future__ import annotations

import datetime
import io
from pathlib import Path

HERE = Path(__file__).resolve().parent

NAME = "서민관"
ROLE = "전투 기획자"
SLOGAN = "방향을 정하고, 그 길을 닦는 전투 기획자"
META = "스펙터게임즈코리아 · 스펙터 에이전시 · 2025.05 ~ 2026.06"
EMAIL = "zoowif3@naver.com"
RECORDS = "https://minkwan8048-lgtm.github.io/game-records/"

GROUPS = [
    ("01", "회사 포트폴리오", "스펙터 에이전시에서 기획·제작한 콘텐츠"),
    ("02", "개인 프로젝트", "혼자 만든 게임"),
]
CHIBI = ["wd_fal", "wd_bow"]      # 머리글 옆 꼬마 캐릭터 (GROUPS 순서대로)
ITEMS = [
    # 12/10 사용자: 보스는 두 편(까마귀·가고일)으로, 어비스 던전은 빼 둠 (설명 = 각 PDF 표지의 한 줄)
    dict(id="boss_crow", g=0, tag="PROJECT PORTFOLIO", meta="11 pages", title="보스 몬스터 ① 까마귀",
         desc="지나간 깃털을 한 번 더 피하게 하는 보스.",
         href="assets/pdfs/boss_crow.pdf", cta="PDF 보기"),
    dict(id="boss_gargoyle", g=0, tag="PROJECT PORTFOLIO", meta="9 pages", title="보스 몬스터 ② 가고일",
         desc="피하기보다, 더 세게 때려야 하는 보스.",
         href="assets/pdfs/boss_gargoyle.pdf", cta="PDF 보기"),
    dict(id="dimension", g=0, tag="PROJECT PORTFOLIO", meta="11 pages", title="디멘션 던전",
         desc="1HP로 10분을 버티는 일일 숙제 던전. 컨셉에서 전투로, 전투에서 밸런싱으로.",
         href="assets/pdfs/dimension.pdf", cta="PDF 보기"),
    dict(id="wartochess", g=1, tag="PERSONAL PROJECT", meta="14 pages", title="워토체스",
         desc="혼자 만든 3인 난전 현대전 오토배틀러. 재미의 방향 세 가지와 그에 맞춘 규칙, 수치 검증.",
         href="assets/pdfs/wartochess.pdf", cta="PDF 보기", video="wartochess.html"),
]
# 게임 기록지 = 카드가 아니라 왼쪽 기둥 아래의 따로 된 칸 + 단추 (2026-12-09 사용자)
REC_DESC = "장르별 게임 기록을 모은 사이트."   # 업적·티어는 넣지 않음 (12/10 사용자)

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900'
         '&family=Space+Grotesk:wght@400;500;700&family=Rajdhani:wght@500;600;700&display=swap" rel="stylesheet">')

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
a{color:inherit;text-decoration:none}
:root{--bg:#110F22;--pan:#1A1733;--fg:#F3EFFF;--mut:#A9A2CF;--line:#3B3668;--acc:#FF78B9;--sub:#74E4FF;--ink:#220A1A}
body{font-family:'Noto Sans KR',sans-serif;line-height:1.6;-webkit-font-smoothing:antialiased;word-break:keep-all;color:var(--fg);background:radial-gradient(900px 600px at 88% -8%,rgba(255,120,185,.16),transparent 65%),radial-gradient(800px 600px at 30% 108%,rgba(116,228,255,.12),transparent 65%),var(--bg);background-attachment:fixed}
img{display:block;max-width:100%}
.en{font-family:'Space Grotesk','Noto Sans KR',sans-serif}
.lay{display:grid;grid-template-columns:300px minmax(0,1fr);min-height:100vh}
.side{position:sticky;top:0;height:100vh;border-right:1px solid var(--line);padding:36px 28px 28px;display:flex;flex-direction:column;gap:26px;background:rgba(13,11,28,.72)}
.brand{font-size:12px;letter-spacing:.18em;color:var(--sub);padding-bottom:22px;border-bottom:1px solid var(--line)}
.who h1{font-size:40px;font-weight:900;letter-spacing:-.02em;line-height:1.2}
.who .role{display:block;font-size:14px;font-weight:700;color:var(--acc);border-left:3px solid var(--acc);padding-left:9px;margin-top:8px;line-height:1.2}
.who p{font-size:15px;font-weight:700;margin-top:22px;line-height:1.55}
.car{border-top:1px solid var(--line);padding-top:22px}
.car b{display:block;font-size:11px;letter-spacing:.18em;color:var(--sub);margin-bottom:8px}
.car p{font-size:14px;font-weight:700}.car span{font-size:13px;color:var(--mut)}
.lk{display:grid;gap:10px}
.lk a{display:flex;justify-content:space-between;align-items:center;gap:8px;border:1px solid var(--line);border-radius:10px;padding:12px 14px;font-size:14px;font-weight:700;background:var(--pan)}
.lk a:hover,.lk a:focus-visible{border-color:var(--acc);color:var(--acc)}
.lk a i{font-style:normal;color:var(--mut);font-weight:400}
.rec{margin-top:auto;border-top:1px solid var(--line);padding-top:22px}
.rec b{display:block;font-size:11px;letter-spacing:.18em;color:var(--sub);margin-bottom:8px}
.rec p{font-size:16px;font-weight:900}.rec span{display:block;font-size:13px;color:var(--mut);margin:4px 0 16px}
.rec ul{list-style:none;margin:12px 0 16px;display:grid;gap:5px}
.rec li{font-size:13px;font-weight:700;padding-left:12px;border-left:3px solid var(--sub);line-height:1.35}
.upd{font-size:12px;color:var(--mut)}
main{padding:36px 48px 64px;min-width:0}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:44px;align-items:start}
.gh{position:relative;display:flex;align-items:flex-end;gap:12px;flex-wrap:wrap;min-height:124px;padding:0 140px 14px 0;border-bottom:2px solid transparent;border-image:linear-gradient(90deg,var(--acc),var(--sub)) 1;margin-bottom:22px}
.gh b{font-size:13px;color:var(--sub);padding-bottom:5px}.gh h2{font-size:24px;font-weight:900;line-height:1.3}.gh p{font-size:13px;color:var(--mut);padding-bottom:4px}
.gh img{position:absolute;right:10px;bottom:0;height:122px}
.card{border:1px solid var(--line);border-radius:14px;overflow:hidden;background:var(--pan);margin-bottom:20px;transition:border-color .2s,box-shadow .2s}
.card:hover{border-color:var(--acc);box-shadow:0 0 0 1px var(--acc),0 10px 36px rgba(255,120,185,.22)}
.cv{position:relative;min-height:200px;padding:24px 26px 22px}
.cv::before{content:'';position:absolute;inset:0 0 0 50%;background:var(--img) right center/cover;-webkit-mask-image:linear-gradient(90deg,transparent,#000 35%);mask-image:linear-gradient(90deg,transparent,#000 35%);opacity:.9}
.cv>*{position:relative}
.chip{display:inline-block;font-size:11px;letter-spacing:.06em;color:var(--sub);border:1px solid rgba(116,228,255,.45);background:rgba(116,228,255,.08);border-radius:99px;padding:2px 10px;white-space:nowrap}
.cv h3{font-size:26px;font-weight:900;letter-spacing:-.02em;margin:8px 0 8px}
.cv p{font-size:14px;color:#D6D0F0;max-width:47%}
.row{display:flex;border-top:1px solid var(--line)}
.cell{flex:1;display:flex;justify-content:space-between;align-items:center;gap:10px;padding:13px 18px;font-size:14px;font-weight:700;white-space:nowrap}
.cell+.cell{border-left:1px solid var(--line)}
.cell i{font-style:normal;font-size:12px;font-weight:400;color:var(--mut)}
.cell:hover,.cell:focus-visible{background:linear-gradient(90deg,var(--acc),#FFA3D1);color:var(--ink)}.cell:hover i,.cell:focus-visible i{color:var(--ink)}
.gh1{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap}
.acts{display:flex;gap:10px;flex-wrap:wrap}
.act{font-size:13px;font-weight:700;padding:9px 16px;border:1px solid var(--line);border-radius:99px;white-space:nowrap}
footer.bot{max-width:1100px;margin:0 auto;padding:56px 48px 72px;font-size:14px;color:var(--mut);display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
footer.bot a:hover,.back:hover{color:var(--fg)}
@media(max-width:1250px){.cols{grid-template-columns:1fr}}
@media(max-width:900px){
  .lay{display:block}
  .rec{margin-top:0}
  .side{position:static;height:auto;border-right:0;border-bottom:1px solid var(--line);padding:28px 22px}
  main{padding:16px 22px 48px}
}
@media(max-width:600px){
  .cv p{max-width:100%}.cv::before{opacity:.22}
  .row{flex-direction:column}.cell+.cell{border-left:0;border-top:1px solid var(--line)}
  .gh{padding-right:104px;min-height:100px}.gh img{height:96px;right:0}
  footer.bot{padding:40px 24px 56px}
}
/* 영상 쪽 */
.vp{max-width:1100px;margin:0 auto;padding:48px 48px 0}
.back{font-size:14px;color:var(--mut)}
.vp .gh1{margin:28px 0 20px}.vp .gh1 b{font-size:13px;color:var(--acc)}.vp .gh1 h1{font-size:28px;font-weight:900}.vp .gh1 p{font-size:14px;color:var(--mut)}
.vp video{width:100%;aspect-ratio:16/9;background:#000;border-radius:6px;display:block}
.vp .acts{margin-top:20px}
.vp .act{background:none;border-color:var(--line);color:var(--fg)}
.vp .act:hover{background:var(--fg);color:var(--bg)}
@media(max-width:760px){.vp{padding:32px 24px 0}}
"""

# 꾸밈 = UI 시안 6차 X2(보라·분홍, 기울인 단추·크게 깎은 칸) + 민무늬 배경 (2026-12-08 사용자 확정). 위 CSS 를 덮어쓴다.
SKIN_X2 = """
:root{--bg:#0a0616;--pan:rgba(30,14,60,.62);--fg:#f3ecff;--mut:#a899cf;--line:#b06bff;--acc:#c78bff;--sub:#ff6bd6;--ink:#14062a}
body,.stage{background:radial-gradient(900px 700px at 48% 48%,rgba(176,107,255,.2),transparent 70%),#0a0616;background-attachment:fixed}
.card,.pn,.pf{border-radius:0;box-shadow:none;border:1px solid var(--line);background-color:rgba(30,14,60,.62);backdrop-filter:blur(6px);clip-path:polygon(44px 0,100% 0,100% calc(100% - 44px),calc(100% - 44px) 100%,0 100%,0 44px);background-image:linear-gradient(135deg,var(--line) 32.7px,transparent 0),linear-gradient(-45deg,var(--line) 32.7px,transparent 0);}
.lk a,.mi,.dv{border-radius:0;border:0;border-top:2px solid var(--line);border-bottom:2px solid var(--line);background-color:transparent;background-image:linear-gradient(90deg,color-mix(in srgb,var(--acc) 42%,transparent),color-mix(in srgb,var(--acc) 4%,transparent));clip-path:polygon(18px 0,100% 0,calc(100% - 18px) 100%,0 100%);padding-left:34px;padding-right:30px}
.mi.pr,.mi:hover,.dv:hover,.lk a:hover,.lk a:focus-visible,.cell:hover,.cell:focus-visible{background:var(--acc);color:var(--ink)}
.chip{border:0;border-radius:0;background:var(--acc);color:var(--ink);padding:2px 18px;clip-path:polygon(9px 0,100% 0,calc(100% - 9px) 100%,0 100%)}
.gh,.ul{border-image:none;border-bottom:2px solid var(--acc)}
.side{background:var(--sidebg,rgba(0,0,0,.35))}.cv p{color:var(--fg);opacity:.82}.card:hover{border-color:var(--acc);box-shadow:none;filter:brightness(1.12)}
.bd{display:none}.ttl,.who h1{font-style:italic;letter-spacing:.02em}.gh h2,.cv h3{font-style:italic}.gh::after,.ul::after{content:'';position:absolute;left:0;bottom:-14px;width:220px;height:8px;background:var(--acc);clip-path:polygon(8px 0,100% 0,calc(100% - 8px) 100%,0 100%)}.pn h4{padding-left:30px}.pf{clip-path:polygon(16px 0,100% 0,100% calc(100% - 16px),calc(100% - 16px) 100%,0 100%,0 16px);background-image:linear-gradient(135deg,var(--line) 12.9px,transparent 0),linear-gradient(-45deg,var(--line) 12.9px,transparent 0);}.gh::after,.ul::after{background:var(--sub)}.who .role{color:var(--sub);border-color:var(--sub)}
body{background:var(--bg)}
.en{font-family:'Rajdhani','Noto Sans KR',sans-serif}
.row .cell:last-child{padding-right:46px}
"""
CSS += SKIN_X2


def head(title, desc):
    return (f'<!DOCTYPE html>\n<html lang="ko">\n<head>\n<meta charset="UTF-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
            f'<meta name="description" content="{desc}">\n<title>{title}</title>\n{FONTS}\n<style>{CSS}</style>\n</head>\n<body>\n')


def cells(it):
    mark = "↗" if it["href"].startswith("http") else "→"
    out = (f'<a class="cell" href="{it["href"]}" target="_blank" rel="noopener">'
           f'{it["cta"]}<i class="en">{it["meta"]} {mark}</i></a>')
    if it.get("video"):
        out += f'<a class="cell" href="{it["video"]}">▶ 영상 보기<i class="en">47초 →</i></a>'
    return out


def card(it):
    return (f'<article class="card"><div class="cv" style="--img:url(assets/covers/{it["id"]}.png?v=1210b)">'
            f'<span class="chip en">{it["tag"]}</span><h3>{it["title"]}</h3><p>{it["desc"]}</p></div>'
            f'<div class="row">{cells(it)}</div></article>')


def footer():
    today = datetime.date.today().strftime("%Y.%m.%d")
    return (f'<footer class="bot"><a class="en" href="mailto:{EMAIL}">{EMAIL}</a>'
            f'<span class="en">Last updated · {today}</span>'
            f'<a href="{RECORDS}" target="_blank" rel="noopener">게임 기록지 ↗</a></footer>\n</body>\n</html>\n')


def side():
    company, period = META.rsplit(" · ", 1)
    today = datetime.date.today().strftime("%Y.%m.%d")
    return (f'<aside class="side"><div class="brand en">PORTFOLIO PACKAGE</div>'
            f'<div class="who"><h1>{NAME}</h1><span class="role">{ROLE}</span><p>{SLOGAN}</p></div>'
            f'<div class="car"><b class="en">CAREER</b><p>{company}</p><span class="en">{period}</span></div>'
            f'<nav class="lk"><a class="en" href="mailto:{EMAIL}">{EMAIL}<i>✉</i></a></nav>'
            f'<div class="rec"><b class="en">GAME RECORDS</b><p>게임 기록지</p><span>{REC_DESC}</span>'
            f'<nav class="lk"><a href="{RECORDS}" target="_blank" rel="noopener">사이트 보기<i>↗</i></a></nav></div>'
            f'<div class="upd en">Last updated · {today}</div></aside>')


def index():
    cols = ""
    for g, (nb, t, sub) in enumerate(GROUPS):
        its = [it for it in ITEMS if it["g"] == g]
        cols += (f'<section><div class="gh"><b class="en">{nb}</b><h2>{t}</h2><p>{sub}</p>'
                 f'<img src="assets/chibi/{CHIBI[g]}.png" alt="" aria-hidden="true"></div>\n'
                 + "\n".join(card(it) for it in its) + "\n</section>\n")
    body = f'<div class="lay">{side()}\n<main><div class="cols">\n{cols}</div></main></div>\n</body>\n</html>\n'
    return head(f"{NAME} — Portfolio Package",
                f"{NAME} — {ROLE} 포트폴리오 패키지 (회사 포트폴리오·개인 프로젝트)") + body


def video():
    w = next(it for it in ITEMS if it["id"] == "wartochess")
    body = (f'<main class="vp"><a class="back" href="index.html">← 포트폴리오 목록으로</a>'
            f'<div class="gh1"><b>{GROUPS[1][1]}</b><h1>워토체스 영상</h1><p>혼자 만든 3인 난전 현대전 오토배틀러. 47초.</p></div>\n'
            f'<video controls playsinline preload="metadata" poster="assets/video/wartochess_trailer.jpg">'
            f'<source src="assets/video/wartochess_trailer.mp4" type="video/mp4">'
            f'이 브라우저에서는 영상을 재생할 수 없습니다. <a href="assets/video/wartochess_trailer.mp4">파일로 열기</a></video>\n'
            f'<div class="acts"><a class="act" href="{w["href"]}" target="_blank" rel="noopener">워토체스 포트폴리오 PDF 보기 · {w["meta"]} →</a></div></main>\n')
    return head(f"워토체스 영상 — {NAME}", f"워토체스 플레이 영상 — {NAME} 개인 프로젝트") + body + footer()


if __name__ == "__main__":
    io.open(HERE / "index.html", "w", encoding="utf-8", newline="\n").write(index())
    io.open(HERE / "wartochess.html", "w", encoding="utf-8", newline="\n").write(video())
    print("ok")
