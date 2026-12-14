from pathlib import Path
from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.utils import get_color_from_hex
from kivy.core.window import Window

from src.bmi_core import calculate_bmi, classify_adult_bmi, recommendation_for
from src.history import HistoryStore
from src.pdf_report import create_pdf_report

BG = get_color_from_hex("#F3F6FB")
NAVY = get_color_from_hex("#14243A")
BLUE = get_color_from_hex("#2563EB")
MUTED = get_color_from_hex("#64748B")
WHITE = get_color_from_hex("#FFFFFF")

class BMIApp(App):
    def build(self):
        self.title = "BMI Calculator"
        Window.clearcolor = BG
        self.history = HistoryStore(str(Path(self.user_data_dir) / "bmi_history.db"))
        self.last_result = None

        outer = BoxLayout(orientation="vertical", padding=dp(18), spacing=dp(12))
        header = BoxLayout(orientation="vertical", size_hint_y=None, height=dp(72), spacing=dp(3))
        header.add_widget(Label(text="BMI Calculator", color=NAVY, bold=True, font_size="25sp",
                                halign="left", valign="middle"))
        header.add_widget(Label(text="Your personal body mass index tracker", color=MUTED,
                                font_size="13sp", halign="left"))
        outer.add_widget(header)

        card = BoxLayout(orientation="vertical", padding=dp(16), spacing=dp(10),
                         size_hint_y=None)
        card.bind(minimum_height=card.setter("height"))
        card.add_widget(self.field_label("Age (years)"))
        self.age = TextInput(hint_text="Enter age", multiline=False, input_filter="int",
                             size_hint_y=None, height=dp(46), padding=dp(12))
        card.add_widget(self.age)
        card.add_widget(self.field_label("Gender"))
        self.gender = Spinner(text="Select gender", values=("Female", "Male", "Other", "Prefer not to say"),
                              size_hint_y=None, height=dp(46))
        card.add_widget(self.gender)

        row = GridLayout(cols=2, spacing=dp(10), size_hint_y=None, height=dp(82))
        hbox = BoxLayout(orientation="vertical", spacing=dp(4))
        wbox = BoxLayout(orientation="vertical", spacing=dp(4))
        hbox.add_widget(self.field_label("Height (cm)"))
        self.height = TextInput(hint_text="e.g. 170", multiline=False, input_filter="float",
                                size_hint_y=None, height=dp(46), padding=dp(12))
        hbox.add_widget(self.height)
        wbox.add_widget(self.field_label("Weight (kg)"))
        self.weight = TextInput(hint_text="e.g. 65", multiline=False, input_filter="float",
                                size_hint_y=None, height=dp(46), padding=dp(12))
        wbox.add_widget(self.weight)
        row.add_widget(hbox); row.add_widget(wbox)
        card.add_widget(row)

        calc = Button(text="Calculate BMI", size_hint_y=None, height=dp(50),
                      background_normal="", background_color=BLUE, color=WHITE,
                      bold=True)
        calc.bind(on_release=self.calculate)
        card.add_widget(calc)
        outer.add_widget(card)

        self.result_box = BoxLayout(orientation="vertical", padding=dp(16), spacing=dp(7),
                                    size_hint_y=None, height=dp(150))
        self.result_box.add_widget(Label(text="Your result will appear here",
                                         color=MUTED, font_size="15sp"))
        outer.add_widget(self.result_box)

        actions = GridLayout(cols=2, spacing=dp(10), size_hint_y=None, height=dp(48))
        hist = Button(text="View History", background_normal="", background_color=NAVY)
        hist.bind(on_release=self.show_history)
        pdf = Button(text="Export PDF", background_normal="", background_color=get_color_from_hex("#0F766E"))
        pdf.bind(on_release=self.export_pdf)
        actions.add_widget(hist); actions.add_widget(pdf)
        outer.add_widget(actions)

        note = Label(text="For general information only. BMI is a screening measure, not a diagnosis.",
                     color=MUTED, font_size="11sp", size_hint_y=None, height=dp(34),
                     halign="center", valign="middle")
        outer.add_widget(note)
        return outer

    def field_label(self, text):
        return Label(text=text, color=NAVY, bold=True, font_size="13sp",
                     size_hint_y=None, height=dp(20), halign="left",
                     valign="middle")

    def message(self, title, body):
        content = BoxLayout(orientation="vertical", padding=dp(14), spacing=dp(12))
        content.add_widget(Label(text=body, color=NAVY))
        close = Button(text="Close", size_hint_y=None, height=dp(44))
        popup = Popup(title=title, content=content, size_hint=(0.88, 0.48))
        close.bind(on_release=popup.dismiss)
        content.add_widget(close)
        popup.open()

    def calculate(self, *_):
        try:
            age = int(self.age.text)
            height_cm = float(self.height.text)
            weight_kg = float(self.weight.text)
            if age < 1 or age > 120:
                raise ValueError("Enter an age between 1 and 120.")
            bmi = calculate_bmi(weight_kg, height_cm)
            if self.gender.text == "Select gender":
                raise ValueError("Please select a gender option.")
        except (ValueError, TypeError) as exc:
            self.message("Check your details", str(exc) or "Enter valid age, height and weight.")
            return

        category = classify_adult_bmi(bmi) if age >= 18 else "Age-specific assessment required"
        recommendation = recommendation_for(bmi, age)
        self.last_result = {
            "age": age, "gender": self.gender.text, "height_cm": height_cm,
            "weight_kg": weight_kg, "bmi": bmi, "category": category,
            "recommendation": recommendation
        }
        self.history.add(self.last_result)
        self.result_box.clear_widgets()
        self.result_box.add_widget(Label(text=f"BMI  {bmi:.1f}", color=BLUE,
                                         bold=True, font_size="27sp"))
        self.result_box.add_widget(Label(text=category, color=NAVY, bold=True, font_size="16sp"))
        self.result_box.add_widget(Label(text=recommendation, color=MUTED, font_size="12sp"))

    def show_history(self, *_):
        records = self.history.recent(30)
        text = "\n".join(
            f"{r['created_at']}  |  BMI {r['bmi']:.1f}  |  {r['category']}"
            for r in records
        ) or "No saved measurements yet."
        scroll = ScrollView()
        label = Label(text=text, color=NAVY, size_hint_y=None, halign="left",
                      valign="top", padding=dp(12))
        label.bind(texture_size=lambda obj, size: setattr(obj, "size", size))
        scroll.add_widget(label)
        Popup(title="BMI History", content=scroll, size_hint=(0.92, 0.72)).open()

    def export_pdf(self, *_):
        if not self.last_result:
            self.message("No report available", "Calculate BMI first, then export your report.")
            return
        try:
            path = create_pdf_report(self.last_result, self.user_data_dir)
            self.message("PDF report created", f"Saved to app storage:\n{path}")
        except Exception as exc:
            self.message("PDF export failed", str(exc))

    def on_stop(self):
        self.history.close()

if __name__ == "__main__":
    BMIApp().run()
