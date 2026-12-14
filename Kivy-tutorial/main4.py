import kivy
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.properties import ObjectProperty
from kivy.graphics import Rectangle
from kivy.graphics import Color


class Touch(Widget):
    def __init__(self, **kwargs):
        super(Touch, self).__init__(**kwargs)

        with self.canvas:
            Color(1, 0, 0, .5, mode='rgba')
            self.rect = Rectangle(pos = (0, 0), size=(50, 50))

    def on_touch_down(self, touch):
        self.rect.pos = touch.pos
        print(f"Mouse Down {touch}")
    
    def on_touch_move(self, touch):
        self.rect.pos = touch.pos
        print(f"Mouse Move {touch}")


class MyFourthApp(App):
    def build(self):
        return Touch()
    
if __name__ =="__main__":
    MyFourthApp().run()