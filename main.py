from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label

class MyApp(App):

    def build(self):

        layout = BoxLayout(orientation='vertical')

        self.name_input = TextInput(
            hint_text="Enter your name",
            multiline=False
        )

        button = Button(text="Submit")

        self.output_label = Label(text="Hello")

        button.bind(on_press=self.show_name)

        layout.add_widget(self.name_input)
        layout.add_widget(button)
        layout.add_widget(self.output_label)

        return layout

    def show_name(self, instance):

        name = self.name_input.text

        self.output_label.text = "Hello " + name

MyApp().run()