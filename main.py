from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


class CurrentDensityApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        self.length_input = TextInput(hint_text="长度 (μm)", multiline=False, font_size=22)
        self.width_input = TextInput(hint_text="宽度 (μm)", multiline=False, font_size=22)
        self.current_input = TextInput(hint_text="电流 (μA)", multiline=False, font_size=22)

        self.result_label = Label(text="", font_size=18, color=(0, 0, 0, 1), halign="left")
        self.result_label.bind(size=self.result_label.setter('text_size'))

        btn_layout = BoxLayout(size_hint_y=None, height=70, spacing=10)
        calc_btn = Button(text="计算", on_press=self.calculate, font_size=22)
        clear_btn = Button(text="清空", on_press=self.clear_all, font_size=22)
        btn_layout.add_widget(calc_btn)
        btn_layout.add_widget(clear_btn)

        layout.add_widget(self.length_input)
        layout.add_widget(self.width_input)
        layout.add_widget(self.current_input)
        layout.add_widget(btn_layout)
        layout.add_widget(self.result_label)

        return layout

    def calculate(self, instance):
        try:
            length = float(self.length_input.text.strip())
            width = float(self.width_input.text.strip())
            current_ua = float(self.current_input.text.strip())

            if length <= 0 or width <= 0:
                self.result_label.text = "提示：长和宽必须大于 0！"
                return

            area_um2 = length * width
            area_cm2 = area_um2 / 1e8
            current_a = current_ua / 1e6
            j = current_a / area_cm2

            self.result_label.text = (
                f"面积：{area_um2:,.2f} μm²\n"
                f"面积：{area_cm2:.4e} cm²\n"
                f"电流：{current_ua} μA（{current_a:.4e} A）\n"
                f"电流密度 J = {j:.4f} A/cm²"
            )
        except ValueError:
            self.result_label.text = "输入错误：请输入有效的数字！"
        except Exception as e:
            self.result_label.text = f"发生错误：{e}"

    def clear_all(self, instance):
        self.length_input.text = ""
        self.width_input.text = ""
        self.current_input.text = ""
        self.result_label.text = ""


if __name__ == '__main__':
    CurrentDensityApp().run()