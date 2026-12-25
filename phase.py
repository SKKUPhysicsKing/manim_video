"""Two views of sine. Render either scene with python -m manim -ql phase.py NAME."""
import numpy as np
from manim import (
    DEGREES, DOWN, LEFT, PI, RIGHT, TAU, UP,
    Arc, Axes, Circle, Create, DashedLine, Dot, FadeIn, FadeOut, Line,
    MovingCameraScene, ParametricFunction, Restore, ThreeDScene,
    VGroup, ValueTracker, always_redraw, linear, smooth,
)

from style import AXIS, GRID, HEIGHT, INK, MUTED, PHASE, heading, label, math

RADIUS = 1.62
CENTER = np.array([-4.26, -0.10, 0.0])
QUARTERS = (0, PI / 2, PI, 3 * PI / 2, TAU)
TICK_NAMES = ("0", r"pi \/ 2", "pi", r"3pi \/ 2", "2pi")


def circle_point(t):
    return CENTER + RADIUS * np.array([np.cos(t), np.sin(t), 0.0])


def graph_axes():
    # Keep the vertical scale identical to the unit circle.
    axes = Axes(
        x_range=[0, TAU, PI / 2], y_range=[-1, 1, 1],
        x_length=6.90, y_length=2 * RADIUS, tips=False,
        axis_config={"include_ticks": False, "stroke_width": 2, "color": AXIS},
    )
    axes.shift(np.array([-1.15, CENTER[1], 0]) - axes.c2p(0, 0))
    return axes


def graph_labels(axes):
    grid, ticks = VGroup(), VGroup()
    for t, name in zip(QUARTERS, TICK_NAMES):
        if t > 0:
            grid.add(Line(axes.c2p(t, -1), axes.c2p(t, 1), color=GRID, stroke_width=1.5))
        ticks.add(math(name, 35, MUTED).move_to(axes.c2p(t, -1) + 0.39 * DOWN))
    for y in (-1, 1):
        grid.add(Line(axes.c2p(0, y), axes.c2p(TAU, y), color=GRID, stroke_width=1.5))
        ticks.add(math(str(y), 32, MUTED).next_to(axes.c2p(TAU, y), RIGHT, buff=0.18))
    ticks.add(math("theta", 40, PHASE).next_to(axes.c2p(TAU, 0), RIGHT, buff=0.22))
    ticks.add(math("y", 40, HEIGHT).next_to(axes.c2p(0, 1), UP, buff=0.17))
    return VGroup(grid, axes, ticks)


def caption(words):
    return label(words, 27).set_y(-3.02)


class CircleToSine(MovingCameraScene):
    """Keep the point, vertical projection and trace on the same phase clock."""

    def construct(self):
        theta = ValueTracker(PI / 3)
        angle = theta.get_value
        tip = lambda: circle_point(angle())
        foot = lambda: tip() - RADIUS * np.sin(angle()) * UP
        axes = graph_axes()
        graph_tip = lambda: axes.c2p(angle(), np.sin(angle()))

        frame = self.camera.frame
        frame.save_state()
        frame.set(width=8.8).move_to(CENTER + 0.88 * RIGHT)
        circle = Circle(RADIUS, color=AXIS, stroke_width=2.6).move_to(CENTER)
        cross = VGroup(*[
            Line(CENTER - 1.94 * v, CENTER + 1.94 * v, color=AXIS, stroke_width=1.6)
            for v in (RIGHT, UP)
        ])
        radius = always_redraw(lambda: Line(CENTER, tip(), color=PHASE, stroke_width=4))
        sweep = always_redraw(lambda: Arc(
            radius=0.42, start_angle=0, angle=max(angle(), 1e-6), arc_center=CENTER,
            color=PHASE, stroke_width=3,
        ))
        # A new line per frame also handles the zero-length projection at pi.
        height = always_redraw(lambda: Line(foot(), tip(), color=HEIGHT, stroke_width=5))
        point = Dot(tip(), radius=0.092, color=HEIGHT).set_z_index(4)
        point.add_updater(lambda m: m.move_to(tip()))
        self.add(cross, circle, Dot(CENTER, radius=0.05, color=INK), radius, point)
        local_labels = VGroup(
            math("theta", 30, PHASE).move_to(CENTER + 0.55 * RIGHT + 0.29 * UP),
            math("r = 1", 30, PHASE).move_to(CENTER + 0.49 * LEFT + 0.77 * UP),
            math("y", 36, HEIGHT).next_to(height, RIGHT, buff=0.14),
        )
        self.play(Create(sweep), FadeIn(height), FadeIn(local_labels), run_time=0.8)
        definition = math("sin {{ theta : t }} = {{ y : h }} / r", 34)
        definition.select("h").set_color(HEIGHT)
        definition.select("t").set_color(PHASE)
        definition.move_to(CENTER + 3.37 * RIGHT)
        self.play(FadeIn(definition), run_time=0.45)
        self.wait(1.8)
        self.play(FadeOut(local_labels), FadeOut(definition), run_time=0.35)
        self.play(theta.animate.set_value(0), run_time=0.95, rate_func=smooth)
        self.play(Restore(frame), run_time=1.55, rate_func=smooth)

        equation = math("{{ y : h }} = sin {{ theta : t }}", 49)
        equation.select("h").set_color(HEIGHT)
        equation.select("t").set_color(PHASE)
        head = heading("한 바퀴를 돌면 왜 사인파가 될까?", equation)
        note = caption("각도에 따라 점의 높이를 오른쪽에 기록해 보자.")
        self.play(FadeIn(head), FadeIn(graph_labels(axes)), FadeIn(note), run_time=0.75)

        guide = always_redraw(lambda: DashedLine(
            tip(), graph_tip(), dash_length=0.115, dashed_ratio=0.58,
            stroke_width=2, color=HEIGHT, stroke_opacity=0.82,
        ))
        sample = Dot(graph_tip(), radius=0.092, color=HEIGHT).set_z_index(4)
        sample.add_updater(lambda m: m.move_to(graph_tip()))
        # Equal phase increments, so the revealed fraction is theta / (2 pi).
        full = axes.plot(np.sin, x_range=[0, TAU, TAU / 360], use_smoothing=False,
                         color=HEIGHT, stroke_width=5)
        trace = full.copy()
        trace.add_updater(lambda m: m.pointwise_become_partial(full, 0, angle() / TAU))
        self.add(trace)
        self.play(FadeIn(guide), FadeIn(sample), run_time=0.6)
        self.wait(0.6)
        for end, description in (
            (PI / 2, "반 바퀴를 더 돌면 높이는 어떻게 바뀔까?"),
            (3 * PI / 2, "반 바퀴를 더 돌면 높이가 1에서 −1로 바뀐다."),
            (TAU, "한 바퀴를 돌면 높이가 다시 0이 되고 한 주기가 완성된다."),
        ):
            self.play(theta.animate.set_value(end), run_time=8 * (end - angle()) / TAU,
                      rate_func=linear)
            next_note = caption(description)
            self.play(FadeOut(note), run_time=0.24)
            self.play(FadeIn(next_note), run_time=0.32)
            note = next_note
            self.wait(1.8 if end < TAU else 2.5)


# Equal scales for the last two components. Center the phase axis for the orbit.
def helix(t):
    return np.array([1.34 * (t - PI), RADIUS * np.cos(t), RADIUS * np.sin(t)])


class HelixViews(ThreeDScene):
    """The same stationary curve, first viewed end-on and then from the side."""

    def construct(self):
        # A long focal distance approximates parallel projection in Cairo.
        self.set_camera_orientation(phi=90 * DEGREES, theta=0, gamma=0, focal_distance=100000)
        formula = math("({{ theta : t }}, cos theta, {{ sin theta : h }})", 43)
        formula.select("t").set_color(PHASE)
        formula.select("h").set_color(HEIGHT)
        head = heading("같은 나선을 옆에서 보면?", formula)
        self.add_fixed_in_frame_mobjects(head)

        backbone = Line(4.7 * LEFT, 4.7 * RIGHT, color=PHASE, stroke_width=2)
        # All five rings coincide when viewed along the phase axis.
        rings, spokes = VGroup(), VGroup()
        for t in QUARTERS:
            center = helix(t)[0] * RIGHT
            rings.add(ParametricFunction(
                lambda a, c=center: c + RADIUS * np.array([0, np.cos(a), np.sin(a)]),
                t_range=[0, TAU, 0.06], color=AXIS, stroke_opacity=0.5, stroke_width=1.8,
            ))
            spokes.add(Line(center, helix(t), color=AXIS, stroke_width=2.1))
        curve = ParametricFunction(helix, t_range=[0, TAU, 0.026],
                                   color=HEIGHT, stroke_width=5.5)
        self.add(rings, backbone, spokes, curve)
        peaks = [Dot(helix(t), radius=0.091, color=HEIGHT) for t in (PI / 2, 3 * PI / 2)]
        self.add_fixed_orientation_mobjects(*peaks)

        def explain(words):
            text = caption(words)
            self.add_fixed_in_frame_mobjects(text)
            self.play(FadeIn(text), run_time=0.38)
            return text

        def clear(text):
            self.play(FadeOut(text), run_time=0.32)
            self.remove_fixed_in_frame_mobjects(text)

        note = explain("위상축을 따라 보면 원이 보인다.")
        self.wait(1.7)
        clear(note)
        self.move_camera(phi=78 * DEGREES, theta=-60 * DEGREES,
                         run_time=2.4, rate_func=smooth)
        note = explain("두 점의 위상 차이는 반 바퀴, 즉 π 라디안이다.")
        self.wait(2.2)
        clear(note)
        self.move_camera(phi=90 * DEGREES, theta=-90 * DEGREES,
                         run_time=2.4, rate_func=smooth)
        self.play(FadeOut(rings), run_time=0.55)
        projected = math("arrow.r ({{ theta : t }}, {{ sin theta : h }})", 43)
        projected.select("t").set_color(PHASE)
        projected.select("h").set_color(HEIGHT)
        projected.to_edge(RIGHT, buff=0.72).set_y(3.25)
        self.play(formula.animate.shift((projected.width + 0.17) * LEFT), run_time=0.55)
        self.add_fixed_in_frame_mobjects(projected)
        self.play(FadeIn(projected), run_time=0.38)
        marks = VGroup()
        for t, name in zip(QUARTERS, TICK_NAMES):
            marks.add(math(name, 35, MUTED).move_to(helix(t)[0] * RIGHT + 2.03 * DOWN))
        marks.add(math("theta", 39, PHASE).next_to(4.7 * RIGHT, RIGHT, buff=0.18))
        self.add_fixed_in_frame_mobjects(marks)
        self.play(FadeIn(marks), run_time=0.4)
        explain("옆에서 보면 두 점이 사인파의 마루와 골이 된다.")
        self.wait(2.7)
