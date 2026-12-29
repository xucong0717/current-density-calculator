import sys
import os

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.resources import resource_add_path

# ---------- 字体：仅 Windows 需要手动加载中文字体 ----------
CHINESE_FONT = None

if sys.platform == 'win32':
    font_dir = r"C:\Windows\Fonts"
    # 打包成 exe 后，字体可能被 --add-data 放在临时根目录
    if getattr(sys, 'frozen', False):
        resource_add_path(sys._MEIPASS)
        CHINESE_FONT = "msyh.ttc"
    elif os.path.exists(font_dir):
        resource_add_path(font_dir)
        for name in ("msyh.ttc", "msyh.ttf", "simhei.ttf", "simsun.ttc"):
            if os.path.exists(os.path.join(font_dir, name)):
                CHINESE_FONT = name
                break

# Android / iOS 用系统默认字体，本身就支持中文，不用设置


class CurrentDensityApp(App):
    def build(self):
        self.title = "电流密度计算器"

        # 配色：Windows 浅底黑字，Android 深底白字
        if sys.platform == 'win32':
            Window.clearcolor = (0.93, 0.93, 0.93, 1)
            text_color = (0, 0, 0, 1)
        else:
            Window.clearcolor = (0.1, 0.1, 0.1, 1)
            text_color = (1, 1, 1, 1)

        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        def make_input(hint):
            kwargs = dict(hint_text=hint, multiline=False, font_size=22)
            if CHINESE_FONT:
                kwargs['font_name'] = CHINESE_FONT
            return TextInput(**kwargs)

        self.length_input = make_input("长度 (μm)")
        self.width_input = make_input("宽度 (μm)")
        self.current_input = make_input("电流 (μA)")

        label_kwargs = dict(text="", font_size=18, color=text_color, halign="left")
        if CHINESE_FONT:
            label_kwargs['font_name'] = CHINESE_FONT
        self.result_label = Label(**label_kwargs)
        self.result_label.bind(size=self.result_label.setter('text_size'))

        def make_button(text, callback):
            kwargs = dict(text=text, on_press=callback, font_size=22)
            if CHINESE_FONT:
                kwargs['font_name'] = CHINESE_FONT
            return Button(**kwargs)

        btn_layout = BoxLayout(size_hint_y=None, height=70, spacing=10)
        btn_layout.add_widget(make_button("计算", self.calculate))
        btn_layout.add_widget(make_button("清空", self.clear_all))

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