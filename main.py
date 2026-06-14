from kivy.app import App
from kivy.uix.screenmanager import Screen
from kivy.uix.label import Label
from kivy.core.window import Window

# Делаем белый фон
Window.clearcolor = (1, 1, 1, 1)

class TestApp(App):
    def build(self):
        screen = Screen()
        
        # Черный текст "Привет мир" на белом фоне
        label = Label(
            text="Привет мир", 
            color=(0, 0, 0, 1), 
            font_size='32sp'
        )
        
        screen.add_widget(label)
        return screen

if __name__ == '__main__':
    TestApp().run()
