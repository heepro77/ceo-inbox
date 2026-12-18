#!/usr/bin/env python3
"""업무 의견 입력(ceo-inbox) — PWA 앱 아이콘 생성

icons/icon.svg와 같은 디자인(민트→파랑 그라데이션 + 메모지 + 체크)을
PIL로 그려 해상도별 PNG를 만든다. (외부 패키지: Pillow, numpy)

    python3 tools/make_icons.py
"""
import math
import os
from PIL import Image, ImageDraw
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "icons")
os.makedirs(OUT, exist_ok=True)

SS = 4  # 슈퍼샘플링 배율


def gradient(w, h):
    """왼쪽 위 #14b8a6 → 오른쪽 아래 #2563eb 대각선 그라데이션."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (xx / max(w - 1, 1) + yy / max(h - 1, 1)) / 2.0
    c0 = np.array([20, 184, 166], dtype=np.float32)
    c1 = np.array([37, 99, 235], dtype=np.float32)
    rgb = c0[None, None, :] * (1 - t[..., None]) + c1[None, None, :] * t[..., None]
    return Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), "RGB")


def thick_line(draw, pts, width, fill):
    r = width / 2.0
    for i in range(len(pts) - 1):
        draw.line([pts[i], pts[i + 1]], fill=fill, width=int(width))
    for (x, y) in pts:
        draw.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def draw_icon(size, maskable=False, rounded=True, bg_only=False):
    S = size * SS
    img = gradient(S, S).convert("RGBA")

    # maskable은 안전 영역(가운데 80%) 안에 내용을 줄여 넣는다
    scale = 0.78 if maskable else 1.0
    off = (1.0 - scale) / 2.0

    def P(v):
        return (off * 512 + v * scale) / 512.0 * S

    def L(v):
        return v * scale / 512.0 * S

    d = ImageDraw.Draw(img)

    if not bg_only:
        # 메모지
        d.rounded_rectangle(
            [P(132), P(102), P(380), P(410)],
            radius=L(38), fill=(255, 255, 255, 255)
        )
        # 줄 3개
        line_c = (148, 168, 186, 255)
        for x0, y0, w, h in [
            (172, 162, 168, 20),
            (172, 208, 168, 20),
            (172, 254, 104, 20),
        ]:
            d.rounded_rectangle(
                [P(x0), P(y0), P(x0 + w), P(y0 + h)],
                radius=L(h / 2.0), fill=line_c
            )
        # 체크 배지 (흰 테두리 + 민트 원 + 체크)
        cx, cy, cr = P(362), P(366), L(70)
        d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=(13, 148, 136, 255))
        ring = L(16)
        d.ellipse(
            [cx - cr, cy - cr, cx + cr, cy + cr],
            outline=(255, 255, 255, 255), width=max(int(ring), 1)
        )
        thick_line(
            d,
            [(P(330), P(368)), (P(352), P(390)), (P(394), P(342))],
            L(20), (255, 255, 255, 255)
        )

    img = img.resize((size, size), Image.LANCZOS)

    if rounded and not maskable and not bg_only:
        # 둥근 모서리 마스크 (rx 112/512)
        mask = Image.new("L", (size * SS, size * SS), 0)
        ImageDraw.Draw(mask).rounded_rectangle(
            [0, 0, size * SS - 1, size * SS - 1],
            radius=int(size * SS * 112 / 512.0), fill=255
        )
        mask = mask.resize((size, size), Image.LANCZOS)
        out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        out.paste(img, (0, 0), mask)
        img = out

    return img


def save(img, name):
    path = os.path.join(OUT, name)
    img.save(path, "PNG", optimize=True)
    print("saved", path, img.size)


def main():
    save(draw_icon(192), "icon-192.png")
    save(draw_icon(512), "icon-512.png")
    save(draw_icon(512, maskable=True, rounded=False), "icon-maskable-512.png")
    # iOS 홈 화면 아이콘: 꽉 찬 정사각형(시스템이 모서리를 둥글게 잘라냄)
    save(draw_icon(180, rounded=False, bg_only=False), "apple-touch-icon-180.png")
    save(draw_icon(32), "favicon-32.png")


if __name__ == "__main__":
    main()
