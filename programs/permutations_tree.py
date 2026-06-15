from manim import *


class PermutationTree(Scene):
    def construct(self):
        title = Text("Permutations using Backtracking", font_size=42)
        title.to_edge(UP)

        self.play(Write(title))
        self.wait(1)

        # Tree nodes
        root = Circle(radius=0.35).shift(UP * 2)
        root_label = Text("[]", font_size=24).move_to(root)

        self.play(Create(root), Write(root_label))

        # Level 1
        n1 = Circle(radius=0.35).shift(LEFT * 4)
        n2 = Circle(radius=0.35)
        n3 = Circle(radius=0.35).shift(RIGHT * 4)

        n1.shift(UP * 0.5)
        n2.shift(UP * 0.5)
        n3.shift(UP * 0.5)

        l1 = Text("[1]", font_size=20).move_to(n1)
        l2 = Text("[2]", font_size=20).move_to(n2)
        l3 = Text("[3]", font_size=20).move_to(n3)

        edges1 = VGroup(
            Line(root.get_bottom(), n1.get_top()),
            Line(root.get_bottom(), n2.get_top()),
            Line(root.get_bottom(), n3.get_top()),
        )

        self.play(
            Create(edges1),
            Create(n1),
            Create(n2),
            Create(n3),
            Write(l1),
            Write(l2),
            Write(l3),
        )

        self.wait()

        # Highlight first branch
        self.play(
            n1.animate.set_fill(YELLOW, opacity=0.5)
        )

        explanation = Text(
            "Choose 1 and mark it visited",
            font_size=28
        ).to_edge(DOWN)

        self.play(Write(explanation))
        self.wait(1)

        # Level 2
        n12 = Circle(radius=0.3).shift(LEFT * 5 + DOWN * 1.5)
        n13 = Circle(radius=0.3).shift(LEFT * 3 + DOWN * 1.5)

        e12 = Line(n1.get_bottom(), n12.get_top())
        e13 = Line(n1.get_bottom(), n13.get_top())

        l12 = Text("[1,2]", font_size=18).move_to(n12)
        l13 = Text("[1,3]", font_size=18).move_to(n13)

        self.play(
            Create(e12),
            Create(e13),
            Create(n12),
            Create(n13),
            Write(l12),
            Write(l13),
        )

        self.wait()

        self.play(
            n12.animate.set_fill(BLUE, opacity=0.5),
            FadeOut(explanation)
        )

        explanation = Text(
            "Choose 2 and recurse",
            font_size=28
        ).to_edge(DOWN)

        self.play(Write(explanation))
        self.wait()

        # Level 3
        n123 = Circle(radius=0.3).shift(LEFT * 5 + DOWN * 3)

        e123 = Line(n12.get_bottom(), n123.get_top())

        l123 = Text("[1,2,3]", font_size=16).move_to(n123)

        self.play(
            Create(e123),
            Create(n123),
            Write(l123)
        )

        self.wait()

        self.play(
            n123.animate.set_fill(GREEN, opacity=0.7)
        )

        self.play(
            FadeOut(explanation)
        )

        explanation = Text(
            "Base Case Reached → Store [1,2,3]",
            font_size=28,
            color=GREEN
        ).to_edge(DOWN)

        self.play(Write(explanation))
        self.wait(2)

        # Backtracking
        self.play(
            n123.animate.set_fill(RED, opacity=0.7)
        )

        self.play(
            FadeOut(explanation)
        )

        explanation = Text(
            "Backtrack: pop 3 and unvisit it",
            font_size=28,
            color=RED
        ).to_edge(DOWN)

        self.play(Write(explanation))
        self.wait(2)

        self.play(
            FadeOut(n123),
            FadeOut(e123),
            FadeOut(l123)
        )

        self.wait()

        explanation2 = Text(
            "Try next choice → [1,3]",
            font_size=28,
            color=YELLOW
        ).to_edge(DOWN)

        self.play(
            FadeOut(explanation),
            Write(explanation2)
        )

        self.play(
            n13.animate.set_fill(YELLOW, opacity=0.6)
        )

        self.wait(2)

        final_text = Text(
            "Backtracking explores all permutations",
            font_size=34,
            color=BLUE
        )

        final_text.move_to(DOWN * 3)

        self.play(
            Write(final_text)
        )

        self.wait(3)