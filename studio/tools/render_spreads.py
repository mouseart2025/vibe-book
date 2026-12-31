#!/usr/bin/env python3
"""Render lightweight, dark-mode-safe showcase spreads from a published PDF.

Usage:
    python3 render_spreads.py --pdf /path/to/MCV_Captains_Diary_Complete.pdf --out-dir /path/to/vibe-book
"""

import argparse
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import pypdfium2 as pdfium


BG_COLOR = (245, 239, 228)       # Warm editorial studio paper (#F5EFE4)
CARD_BG = (255, 253, 246)        # Warm ivory (#FFFDF6)
BORDER_COLOR = (224, 216, 202)   # Subtle sand border (#E0D8CA)
INK_COLOR = (26, 26, 26)         # Ink black (#1A1A1A)
MUTED_COLOR = (102, 96, 88)      # Warm gray (#666058)
RED_COLOR = (232, 64, 71)        # Chaihuo red (#E84047)


def load_font(size: int, bold: bool = False):
    candidates = [
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/Hiragino Sans GB.ttc",
        "/System/Library/Fonts/Helvetica.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc" if bold else "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size=size, index=1 if (bold and path.endswith(".ttc")) else 0)
            except Exception:
                try:
                    return ImageFont.truetype(path, size=size)
                except Exception:
                    pass
    return ImageFont.load_default()


def render_page(doc: pdfium.PdfDocument, page_num_1based: int, target_w: int, target_h: int) -> Image.Image:
    page = doc[page_num_1based - 1]
    w_pt, h_pt = page.get_size()
    scale = max((target_w * 2) / w_pt, (target_h * 2) / h_pt)
    bitmap = page.render(scale=scale)
    img = bitmap.to_pil().convert("RGB")
    return img.resize((target_w, target_h), Image.Resampling.LANCZOS)


def make_spread(doc: pdfium.PdfDocument, left_page: int, right_page: int, width: int, height: int) -> Image.Image:
    half_w = width // 2
    left = render_page(doc, left_page, half_w, height)
    right = render_page(doc, right_page, width - half_w, height)
    spread = Image.new("RGB", (width, height), (255, 255, 255))
    spread.paste(left, (0, 0))
    spread.paste(right, (half_w, 0))

    # Subtle realistic center book-spine crease
    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    crease_half = max(10, width // 65)
    for dx in range(-crease_half, crease_half + 1):
        alpha = int(38 * (1 - abs(dx) / crease_half) ** 2)
        x = half_w + dx
        if 0 <= x < width:
            draw.line([(x, 0), (x, height)], fill=(30, 24, 18, alpha))
    return Image.alpha_composite(spread.convert("RGBA"), overlay).convert("RGB")


def paste_with_shadow(canvas: Image.Image, img: Image.Image, xy: tuple[int, int], shadow_radius: int = 12):
    x, y = xy
    w, h = img.size
    pad = shadow_radius * 2
    shadow = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(shadow)
    sdraw.rectangle([pad, pad + 4, pad + w, pad + h + 4], fill=(40, 32, 22, 42))
    shadow = shadow.filter(ImageFilter.GaussianBlur(shadow_radius))
    canvas.paste(shadow, (x - pad, y - pad), shadow)
    canvas.paste(img, (x, y))
    # Hairline crisp paper edge
    cdraw = ImageDraw.Draw(canvas)
    cdraw.rectangle([x, y, x + w - 1, y + h - 1], outline=(210, 202, 190), width=1)


def build_hero_showcase(doc: pdfium.PdfDocument, out_path: Path):
    W, H = 1600, 770
    canvas = Image.new("RGB", (W, H), BG_COLOR)

    # Mathematical grid: top row = 480 + 28 + 960 = 1468; bottom row = 720 + 28 + 720 = 1468
    margin_x = (W - 1468) // 2
    top_y = 36

    cover = render_page(doc, 1, 480, 360)
    preface_map = make_spread(doc, 6, 7, 960, 360)
    infographic = make_spread(doc, 10, 11, 720, 270)
    body_spread = make_spread(doc, 20, 21, 720, 270)

    paste_with_shadow(canvas, cover, (margin_x, top_y))
    paste_with_shadow(canvas, preface_map, (margin_x + 480 + 28, top_y))
    paste_with_shadow(canvas, infographic, (margin_x, top_y + 360 + 28))
    paste_with_shadow(canvas, body_spread, (margin_x + 720 + 28, top_y + 360 + 28))

    # Minimal editorial footer strip
    draw = ImageDraw.Draw(canvas)
    font_b = load_font(17, bold=True)
    font_r = load_font(15, bold=False)
    footer_y = top_y + 360 + 28 + 270 + 26
    draw.rectangle([margin_x, footer_y + 4, margin_x + 8, footer_y + 20], fill=RED_COLOR)
    draw.text((margin_x + 18, footer_y), "VIBE BOOK · LIVING SHOWCASE", fill=INK_COLOR, font=font_b)
    draw.text(
        (margin_x + 310, footer_y + 1),
        "Born Wild: Chaihuo AI Basecamp Captain's Diary — 488 Pages · 925 Figures · 589 Links · Compiled with Typst",
        fill=MUTED_COLOR,
        font=font_r,
    )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, format="JPEG", quality=84, optimize=True, progressive=True)
    print(f"Saved {out_path} ({out_path.stat().st_size / 1024:.1f} KB)")


def build_mirrored_folio_spread(doc: pdfium.PdfDocument, out_path: Path):
    W, H = 1600, 670
    canvas = Image.new("RGB", (W, H), CARD_BG)
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, W - 1, H - 1], outline=BORDER_COLOR, width=2)

    spread_w, spread_h = 1480, 555
    sx = (W - spread_w) // 2
    sy = 28
    spread = make_spread(doc, 20, 21, spread_w, spread_h)
    paste_with_shadow(canvas, spread, (sx, sy), shadow_radius=10)

    # Bottom caption strip explaining the three editorial hallmarks
    font_b = load_font(16, bold=True)
    font_r = load_font(15, bold=False)
    bar_y = sy + spread_h + 26
    items = [
        ("01 对页镜像页码", "左页左下 · 右页右下，双页展开如实体画册"),
        ("02 ↗ 语雀原文胶囊", "每一站支持 PDF 一键跳回原版日记与视频"),
        ("03 锁死阅读呼吸感", "9pt / 1.75 倍行距 + 10mm 留白中缝"),
    ]
    col_w = spread_w // 3
    for i, (head, desc) in enumerate(items):
        cx = sx + i * col_w
        draw.rectangle([cx, bar_y + 4, cx + 6, bar_y + 22], fill=RED_COLOR if i == 0 else INK_COLOR)
        draw.text((cx + 14, bar_y), head, fill=INK_COLOR, font=font_b)
        draw.text((cx + 14, bar_y + 25), desc, fill=MUTED_COLOR, font=font_r)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, format="JPEG", quality=85, optimize=True, progressive=True)
    print(f"Saved {out_path} ({out_path.stat().st_size / 1024:.1f} KB)")


def build_before_after_card(source_jpg: Path, out_path: Path):
    if not source_jpg.exists():
        print(f"Skip before/after (missing {source_jpg})")
        return
    src = Image.open(source_jpg).convert("RGB")
    target_w = 1520
    scale = target_w / src.width
    target_h = int(src.height * scale)
    src = src.resize((target_w, target_h), Image.Resampling.LANCZOS)

    W, H = 1600, target_h + 110
    canvas = Image.new("RGB", (W, H), CARD_BG)
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, W - 1, H - 1], outline=BORDER_COLOR, width=2)

    font_b = load_font(18, bold=True)
    font_r = load_font(14, bold=False)
    draw.rectangle([40, 26, 48, 48], fill=RED_COLOR)
    draw.text((60, 24), "人机共审实录 · 改前改后印样对照（R22 → R23 封面 LOGO 裁切修正）", fill=INK_COLOR, font=font_b)
    draw.text((60, 52), "仅修正第 1 页裁切素材并回归验证：其余 487 页文本 0 差异、925 图位零重排、589 链接全绿通过", fill=MUTED_COLOR, font=font_r)

    paste_with_shadow(canvas, src, (40, 84), shadow_radius=8)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, format="JPEG", quality=82, optimize=True, progressive=True)
    print(f"Saved {out_path} ({out_path.stat().st_size / 1024:.1f} KB)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", required=True, help="Path to published complete PDF")
    ap.add_argument("--out-dir", required=True, help="Target repo root directory")
    ap.add_argument("--before-after", default="", help="Optional path to real before/after proofing image")
    args = ap.parse_args()

    out_dir = Path(args.out_dir)
    doc = pdfium.PdfDocument(args.pdf)
    build_hero_showcase(doc, out_dir / "docs/assets/hero-showcase.jpg")
    build_mirrored_folio_spread(doc, out_dir / "showcase/assets/spread-mirrored-folio.jpg")
    if args.before_after:
        build_before_after_card(Path(args.before_after), out_dir / "showcase/assets/before-after-proofing.jpg")


if __name__ == "__main__":
    main()
