"""Shared screen-space typography and colors for Manim Community."""
from functools import lru_cache

import manimpango
from manim import BOLD, LEFT, RIGHT, UP, Line, MathTypst, Text, VGroup

INK = "#F1F5FC"
MUTED = "#ACBED6"
AXIS = "#839ABA"
GRID = "#324462"
PHASE = "#65D8FF"
HEIGHT = "#FFD076"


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


def heading(title, formula):
    """Keep a 5% horizontal inset in the default 16:9 frame."""
    title = label(title, 34, bold=True).to_edge(LEFT, buff=0.72).set_y(3.25)
    formula.to_edge(RIGHT, buff=0.72).set_y(3.25)
    if title.get_right()[0] + 0.35 > formula.get_left()[0]:
        raise ValueError("제목과 식이 겹칩니다. 질문을 짧게 쓰거나 식을 다음 장면으로 옮기세요.")
    rule = Line(6.39 * LEFT, 6.39 * RIGHT, color=GRID, stroke_width=1.5).shift(2.68 * UP)
    return VGroup(title, formula, rule)
