from manim import *
import numpy as np

class VectorTransformationDemo(Scene):
    def construct(self):
        # ── Title ──
        title = Text(
            "Linear Algebra: Matrix Transformation Demo",
            font_size=32,
            color=WHITE,
            weight=BOLD,
        )
        title.to_edge(UP, buff=0.3)
        title_bg = BackgroundRectangle(title, color=BLACK, fill_opacity=0.8, buff=0.15)

        # ── Number Plane (the grid) ──
        plane = NumberPlane(
            x_range=[-6, 6, 1],
            y_range=[-4, 4, 1],
            x_length=12,
            y_length=8,
            background_line_style={
                "stroke_color": BLUE_E,
                "stroke_width": 1,
                "stroke_opacity": 0.5,
            },
            axis_config={
                "stroke_color": WHITE,
                "stroke_width": 2,
                "include_tip": True,
                "tip_length": 0.2,
            },
        )

        # ── Basis Vectors ──
        i_vec = Arrow(
            plane.c2p(0, 0), plane.c2p(1, 0),
            buff=0, stroke_width=6, color=RED,
            max_tip_length_to_length_ratio=0.25,
        )
        j_vec = Arrow(
            plane.c2p(0, 0), plane.c2p(0, 1),
            buff=0, stroke_width=6, color=BLUE,
            max_tip_length_to_length_ratio=0.25,
        )

        # ── Labels ──
        i_label = Text("i = (1,0)", font_size=22, color=RED_B)
        i_label.next_to(i_vec, DOWN, buff=0.15)

        j_label = Text("j = (0,1)", font_size=22, color=BLUE_B)
        j_label.next_to(j_vec, LEFT, buff=0.15)

        # ── Animate initial scene ──
        self.play(Create(plane), run_time=1.5)
        self.play(FadeIn(title_bg), Write(title), run_time=1)
        self.play(GrowArrow(i_vec), GrowArrow(j_vec), run_time=1)
        self.play(FadeIn(i_label), FadeIn(j_label), run_time=0.7)
        self.wait(1)

        # ── Show the matrix ──
        matrix_tex = MathTex(
            r"A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}",
            font_size=34,
            color=YELLOW,
        )
        matrix_tex.to_corner(UL, buff=0.5).shift(DOWN * 0.7)
        matrix_bg = BackgroundRectangle(matrix_tex, color=BLACK, fill_opacity=0.85, buff=0.15)
        self.play(FadeIn(matrix_bg), Write(matrix_tex), run_time=1)
        self.wait(0.5)

        # ── Transformation matrix ──
        A = np.array([[2, 1], [1, 1]])

        # New basis vector endpoints
        new_i_end = plane.c2p(*(A @ np.array([1, 0])))
        new_j_end = plane.c2p(*(A @ np.array([0, 1])))

        # New arrows
        i_vec_new = Arrow(
            plane.c2p(0, 0), new_i_end,
            buff=0, stroke_width=6, color=RED,
            max_tip_length_to_length_ratio=0.15,
        )
        j_vec_new = Arrow(
            plane.c2p(0, 0), new_j_end,
            buff=0, stroke_width=6, color=BLUE,
            max_tip_length_to_length_ratio=0.15,
        )

        # New labels
        i_label_new = Text("i' = (2,1)", font_size=22, color=RED_B)
        i_label_new.next_to(i_vec_new.get_end(), DOWN + RIGHT, buff=0.15)

        j_label_new = Text("j' = (1,1)", font_size=22, color=BLUE_B)
        j_label_new.next_to(j_vec_new.get_end(), UP + LEFT, buff=0.15)

        # ── Fade labels before transform ──
        self.play(FadeOut(i_label), FadeOut(j_label), run_time=0.4)

        # ── Apply the transformation to the grid ──
        self.play(
            plane.animate.apply_matrix(A),
            Transform(i_vec, i_vec_new),
            Transform(j_vec, j_vec_new),
            run_time=3,
            rate_func=smooth,
        )
        self.wait(0.3)

        # ── Show new labels ──
        self.play(FadeIn(i_label_new), FadeIn(j_label_new), run_time=0.7)

        # ── Closing note ──
        note = Text(
            "Grid lines remain parallel & evenly spaced",
            font_size=22,
            color=GREEN_B,
            slant=ITALIC,
        )
        note.to_edge(DOWN, buff=0.3)
        note_bg = BackgroundRectangle(note, color=BLACK, fill_opacity=0.8, buff=0.12)
        self.play(FadeIn(note_bg), Write(note), run_time=1)
        self.wait(2)
