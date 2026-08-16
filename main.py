from kivymd.app import MDApp
from kivymd.uix.label import MDLabel

class MyApp(MDApp):
    def build(self):
        return MDLabel(text="Hello, World!", halign="center", theme_text_color="Custom", text_color=(1, 1, 1, 1))
MyApp().run()