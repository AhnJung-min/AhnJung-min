"""README 헤더(SVG)와 작업 화면 이미지(WebP)를 만듭니다.

헤더의 글자는 보는 사람 PC에 폰트가 없어도 같은 모양으로 보이도록
윤곽선(path)으로 바꿔 넣습니다. 문구나 연도를 바꿀 때 이 파일을 고치고 다시 실행하세요.

    python assets/build_assets.py                      # 헤더 SVG만
    python assets/build_assets.py --shots <폴더>       # 작업 화면 WebP까지

필요한 것: fontTools, Pillow, Noto Sans KR 가변 폰트(SIL OFL 1.1, Windows 기본 포함).
작업 화면 원본은 포트폴리오 PPT에 넣은 캡처(nf_cc_poster_r.jpg 등)입니다.
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path

from fontTools import subset
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

HERE = Path(__file__).resolve().parent
DEFAULT_FONT = "C:/Windows/Fonts/NotoSansKR-VF.ttf"

W, H = 1200, 400
PAD = 64
GROUND = 296  # 가는 선의 높이. 아치 두 개가 이 선 위에 섭니다.

# 무채색 바탕 + 포트폴리오의 세이지 그린(9BB97C) 하나만 포인트로 씁니다.
THEMES = {
    "light": dict(bg="#FAFAFA", ink="#171717", text="#525252", muted="#737373",
                  line="#171717", line_op=0.10, edge="#000000", edge_op=0.07,
                  arch_a="#9BB97C", arch_b="#D6E2C9", arch_ab="#7E9E61"),
    "dark": dict(bg="#141415", ink="#EDEDED", text="#A1A1A6", muted="#85858B",
                 line="#FFFFFF", line_op=0.10, edge="#FFFFFF", edge_op=0.08,
                 arch_a="#9BB97C", arch_b="#364130", arch_ab="#6E8A55"),
}

TEXT = dict(
    top_left="Portfolio",
    top_right="2026",
    name="Ahn Jung-min",
    lead="AI로 반복 작업을 줄이는 ",
    role="AI 엔지니어 안정민",
    focus="AI 코딩 에이전트 · LLM · 업무 자동화 · 품질 검증",
)


def fmt(v: float) -> str:
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


class Face:
    """한 굵기로 고정한 폰트. 필요한 글자만 남겨 빠르게 읽습니다."""

    def __init__(self, path: str, weight: int, text: str):
        font = TTFont(path)
        opts = subset.Options()
        opts.layout_features = []
        opts.notdef_outline = True
        sub = subset.Subsetter(opts)
        sub.populate(text=text)
        sub.subset(font)
        self.font = instancer.instantiateVariableFont(font, {"wght": weight})
        self.glyphs = self.font.getGlyphSet()
        self.cmap = self.font.getBestCmap()
        self.upm = self.font["head"].unitsPerEm
        self.hmtx = self.font["hmtx"]

    def width(self, text: str, size: float, tracking: float = 0.0) -> float:
        s = size / self.upm
        adv = sum(self.hmtx[self.cmap[ord(c)]][0] * s for c in text)
        return adv + tracking * size * (len(text) - 1)

    def path(self, text: str, x: float, y: float, size: float,
             tracking: float = 0.0) -> tuple[str, float]:
        """글자를 path 데이터로 바꿉니다. (d, 끝 x)를 돌려줍니다."""
        s = size / self.upm
        pen = SVGPathPen(self.glyphs, ntos=fmt)
        cx = x
        for c in text:
            name = self.cmap[ord(c)]
            self.glyphs[name].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
            cx += self.hmtx[name][0] * s + tracking * size
        return pen.getCommands(), cx - tracking * size


def arch(x: float, w: float, top: float, ground: float) -> str:
    """바닥이 평평하고 위가 반원인 아치."""
    r = w / 2
    return (f"M{fmt(x)} {fmt(ground)}V{fmt(top + r)}"
            f"A{fmt(r)} {fmt(r)} 0 0 1 {fmt(x + w)} {fmt(top + r)}V{fmt(ground)}Z")


def header_svg(faces: dict[str, Face], theme: str) -> str:
    t = THEMES[theme]
    regular, medium = faces["regular"], faces["medium"]
    paths: list[tuple[str, str]] = []  # (d, fill)

    # 위쪽 줄
    d, _ = regular.path(TEXT["top_left"], PAD, 64, 15)
    paths.append((d, t["muted"]))
    rw = regular.width(TEXT["top_right"], 15)
    d, _ = regular.path(TEXT["top_right"], W - PAD - rw, 64, 15)
    paths.append((d, t["muted"]))

    # 이름과 한 줄 소개
    d, _ = medium.path(TEXT["name"], PAD - 3, 180, 84, tracking=-0.035)
    paths.append((d, t["ink"]))
    d, end = regular.path(TEXT["lead"], PAD, 238, 28, tracking=-0.01)
    paths.append((d, t["text"]))
    d, _ = medium.path(TEXT["role"], end, 238, 28, tracking=-0.01)
    paths.append((d, t["ink"]))

    # 아래쪽 줄: 하는 일
    d, _ = regular.path(TEXT["focus"], PAD, GROUND + 48, 15)
    paths.append((d, t["muted"]))

    # 선 위에 선 아치 두 개(포트폴리오 표지의 모양). 겹친 곳은 한 단계 짙게.
    aw, ax, bx = 124, W - PAD - 204, W - PAD - 124
    a = arch(ax, aw, 92, GROUND)
    b = arch(bx, aw, 164, GROUND)
    # 겹친 곳 = 뒤 아치(B) 가운데 앞 아치(A)의 오른쪽 변보다 왼쪽인 부분.
    # clip-path를 무시하는 렌더러도 있어 모양을 직접 계산합니다.
    r, right = aw / 2, ax + aw
    cy = 164 + r
    y_cut = cy - math.sqrt(max(r * r - (right - (bx + r)) ** 2, 0))
    ab = (f"M{fmt(bx)} {fmt(GROUND)}V{fmt(cy)}"
          f"A{fmt(r)} {fmt(r)} 0 0 1 {fmt(right)} {fmt(y_cut)}V{fmt(GROUND)}Z")
    shapes = (
        f'<path fill="{t["arch_a"]}" d="{a}"/>'
        f'<path fill="{t["arch_b"]}" d="{b}"/>'
        f'<path fill="{t["arch_ab"]}" d="{ab}"/>'
    )
    ground = (f'<rect x="{PAD}" y="{GROUND}" width="{W - 2 * PAD}" height="1" '
              f'fill="{t["line"]}" fill-opacity="{t["line_op"]}"/>')
    edge = (f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="15.5" fill="none" '
            f'stroke="{t["edge"]}" stroke-opacity="{t["edge_op"]}"/>')
    body = "".join(f'<path fill="{fill}" d="{d}"/>' for d, fill in paths)
    label = f'{TEXT["name"]} · {TEXT["lead"]}{TEXT["role"]}'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" role="img" aria-label="{label}">'
        f'<title>{label}</title>'
        f'<rect width="{W}" height="{H}" rx="16" fill="{t["bg"]}"/>'
        f'{edge}{shapes}{ground}{body}</svg>\n'
    )


# ---------- 작업 화면: 무채색 판 위에 캡처를 올립니다 ----------

SHOTS = {
    "creativechecker": "nf_cc_poster_r.jpg",
    "asab": "nf_asab_dash.jpg",
    "wayfinder": "nf_wf_start.jpg",
    "simpleminertycoon": "smt_play.png",
}
MAT = {
    "light": dict(bg=(244, 244, 245, 255), edge=(0, 0, 0, 20), outer=None),
    "dark": dict(bg=(22, 22, 24, 255), edge=(255, 255, 255, 24), outer=(255, 255, 255, 20)),
}


def framed(src: Path, out: Path, theme: str, inner_w: int = 1440,
           pad: int = 40, r_out: int = 16, r_in: int = 8) -> None:
    from PIL import Image, ImageDraw

    k = 4  # 모서리를 매끄럽게 그리려고 4배로 그린 뒤 줄입니다

    def mask(size, r):
        w, h = size
        m = Image.new("L", (w * k, h * k), 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, w * k - 1, h * k - 1], r * k, fill=255)
        return m.resize(size, Image.LANCZOS)

    def ring(size, box, r, rgba):
        w, h = size
        layer = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0))
        x0, y0, x1, y1 = (v * k for v in box)
        ImageDraw.Draw(layer).rounded_rectangle(
            [x0, y0, x1 - 1, y1 - 1], r * k, outline=rgba, width=k)
        return layer.resize(size, Image.LANCZOS)

    m = MAT[theme]
    shot = Image.open(src).convert("RGB")
    if shot.width != inner_w:
        shot = shot.resize((inner_w, round(shot.height * inner_w / shot.width)), Image.LANCZOS)
    size = (inner_w + 2 * pad, shot.height + 2 * pad)

    canvas = Image.new("RGBA", size, (0, 0, 0, 0))
    canvas.paste(Image.new("RGBA", size, m["bg"]), (0, 0), mask(size, r_out))
    piece = shot.convert("RGBA")
    piece.putalpha(mask(shot.size, r_in))
    canvas.alpha_composite(piece, (pad, pad))
    canvas = Image.alpha_composite(
        canvas, ring(size, (pad, pad, pad + shot.width, pad + shot.height), r_in, m["edge"]))
    if m["outer"]:
        canvas = Image.alpha_composite(canvas, ring(size, (0, 0, *size), r_out, m["outer"]))
    canvas.save(out, "WEBP", quality=86, method=6)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--font", default=DEFAULT_FONT)
    ap.add_argument("--shots", type=Path, help="포트폴리오 캡처가 있는 폴더")
    args = ap.parse_args()

    chars = "".join(sorted(set("".join(TEXT.values()))))
    faces = {
        "regular": Face(args.font, 400, chars),
        "medium": Face(args.font, 500, chars),
    }
    for theme in THEMES:
        out = HERE / f"header-{theme}.svg"
        out.write_text(header_svg(faces, theme), encoding="utf-8")
        print(out.name, out.stat().st_size // 1024, "KB")

    if args.shots:
        (HERE / "work").mkdir(exist_ok=True)
        for key, name in SHOTS.items():
            for theme in MAT:
                out = HERE / "work" / f"{key}-{theme}.webp"
                framed(args.shots / name, out, theme)
                print(out.name, out.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
