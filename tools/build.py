"""Build core/extended WOFF2 subsets and a stylesheet for one font family.

Usage:
  pip install fonttools brotli
  python tools/build.py <slug> "<CSS family>" 700=Bold.ttf 800=ExtraBold.ttf
"""
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
SETS = ("extended", "core")


def read(name):
    return {c for c in (ROOT / "glyphs" / f"{name}.txt").read_text("utf-8") if c != "\n"}


def ranges(codes):
    runs = []
    for c in sorted(codes):
        if runs and c == runs[-1][1] + 1:
            runs[-1][1] = c
        else:
            runs.append([c, c])
    return ",".join(f"U+{a:X}" if a == b else f"U+{a:X}-{b:X}" for a, b in runs)


def main():
    slug, family, *weights = sys.argv[1:]
    out = ROOT / "fonts" / slug
    out.mkdir(parents=True, exist_ok=True)
    chars = {"core": read("core") | {" ", "\u00a0"}, "extended": read("extended")}
    css = []
    for item in weights:
        weight, src = item.split("=", 1)
        for name in SETS:
            font = TTFont(src)
            codes = {ord(c) for c in chars[name]} & set(font.getBestCmap())
            opt = subset.Options()
            opt.layout_features = ["*"]
            opt.name_IDs = ["*"]
            opt.name_languages = ["*"]
            opt.notdef_outline = True
            sub = subset.Subsetter(opt)
            sub.populate(unicodes=codes)
            sub.subset(font)
            for rec in font["name"].names:
                if rec.nameID in (1, 16):
                    rec.string = family
                elif rec.nameID == 4:
                    rec.string = f"{family} {weight}"
                elif rec.nameID == 6:
                    rec.string = f"{family.replace(' ', '')}-{weight}"
            font.flavor = "woff2"
            file = f"{slug}-{weight}-{name}.woff2"
            font.save(out / file)
            print(file, len(codes), (out / file).stat().st_size)
            css.append(
                f'@font-face {{\n  font-family: "{family}";\n  font-weight: {weight};\n'
                f"  font-style: normal;\n  font-display: swap;\n"
                f'  src: url("./{file}") format("woff2");\n  unicode-range: {ranges(codes)};\n}}\n'
            )
    (out / f"{slug}.css").write_text("\n".join(css), "utf-8")


if __name__ == "__main__":
    main()
