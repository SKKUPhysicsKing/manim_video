"""Monochrome type and drawing roles. See docs/design.md before adding a hue."""
from dataclasses import dataclass
from functools import lru_cache

import manimpango
from manim import BOLD, LEFT, RIGHT, MathTypst, Text, VGroup


@dataclass(frozen=True)
class Palette:
    ground: str
    ink: str
    muted: str
    axis: str
    grid: str
    accent: str  # Opt in for a single target that is also marked by shape.


NIGHT = Palette("#050505", "#F6F6F6", "#B7B7B7", "#888888", "#393939", "#DFCBA4")
PAPER = Palette("#FAFAFA", "#101010", "#555555", "#737373", "#DADADA", "#785628")

# Default scene matches manim.cfg. For a light scene set the camera ground
# and pass PAPER colors to the drawing helpers, including labels and math.
BACKGROUND, INK, MUTED, AXIS, GRID = NIGHT.ground, NIGHT.ink, NIGHT.muted, NIGHT.axis, NIGHT.grid
PHASE, HEIGHT = MUTED, INK


@lru_cache(maxsize=1)
def korean_font():
    installed = set(manimpango.list_fonts())
    for family in ("Noto Sans CJK KR", "Noto Sans KR", "Malgun Gothic", "Apple SD Gothic Neo", "NanumGothic"):
        if family in installed:
            return family
    raise RuntimeError("한글 글꼴이 필요합니다. Noto Sans KR을 설치한 후 다시 실행하세요.")


def label(text, size=28, color=INK, *, bold=False):
    return Text(text, font=korean_font(), font_size=size, color=color,
                weight=BOLD if bold else "NORMAL")


def math(source, size=38, color=INK):
    return MathTypst(source, font_size=size, color=color)


def heading(title, formula, *, color=INK):
    """One quiet title, no persistent toolbar. Use only where the pairing helps."""
    title = label(title, 32, color=color).to_edge(LEFT, buff=1.20).set_y(3.14)
    formula.to_edge(RIGHT, buff=1.20).set_y(3.14)
    if title.get_right()[0] + 0.35 > formula.get_left()[0]:
        raise ValueError("제목과 식이 겹칩니다. 질문을 짧게 쓰거나 식을 다음 장면으로 옮기세요.")
    return VGroup(title, formula)
