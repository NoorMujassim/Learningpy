from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

class Calculator(GridLayout):
    def __init__(self, **kwargs):
        super(Calculator, self).__init__(**kwargs)
        self.cols = 4

        self.display = TextInput(multiline=False, readonly=True, halign="right", font_size=55)
        self.add_widget(self.display)
        self.add_widget(Button(text='C', on_press=self.clear))
        self.add_widget(Button(text='/', on_press=self.button_press))
        self.add_widget(Button(text='*', on_press=self.button_press))

        buttons = [
            '7', '8', '9', '-',
            '4', '5', '6', '+',
            '1', '2', '3', '=',
            '0', '.'
        ]

        for b in buttons:
            self.add_widget(Button(text=b, on_press=self.button_press))

    def button_press(self, instance):
        if instance.text == "=":
            try:
                self.display.text = str(eval(self.display.text))
            except:
                self.display.text = "Error"
        else:
            self.display.text += instance.text

    def clear(self, instance):
        self.display.text = ""

class CalculatorApp(App):
    def build(self):
        return Calculator()

if __name__ == "__main__":
    CalculatorApp().run()
