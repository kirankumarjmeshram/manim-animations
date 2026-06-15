from manim import *

class HelloWorld(Scene):
    def construct(self):
        text = Text("Hello Kiran!")
        self.play(Write(text))
        self.wait(2)