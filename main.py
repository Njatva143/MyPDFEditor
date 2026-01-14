from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.textfield import MDTextField
from kivy.uix.boxlayout import BoxLayout
from fpdf import FPDF
import os

class TypewriterApp(MDApp):
    def build(self):
        self.theme_cls.primary_palette = "Teal"
        screen = MDScreen()
        layout = BoxLayout(orientation="vertical", padding=30, spacing=15)
        self.editor = MDTextField(hint_text="Hindi/English Text Likhein", multiline=True)
        self.font_path = MDTextField(hint_text="Font Path (e.g. /sdcard/Download/krutidev.ttf)")
        btn = MDRaisedButton(text="SAVE AS PDF", pos_hint={"center_x": 0.5}, on_release=self.generate_pdf)
        layout.add_widget(self.editor)
        layout.add_widget(self.font_path)
        layout.add_widget(btn)
        screen.add_widget(layout)
        return screen

    def generate_pdf(self, obj):
        pdf = FPDF()
        pdf.add_page()
        f_p = self.font_path.text
        if f_p and os.path.exists(f_p):
            pdf.add_font("Custom", "", f_p)
            pdf.set_font("Custom", size=14)
        else:
            pdf.set_font("Courier", size=12)
        pdf.multi_cell(0, 10, txt=self.editor.text)
        pdf.output("/sdcard/Download/Typewriter_Doc.pdf")

if __name__ == "__main__":
    TypewriterApp().run()
  
