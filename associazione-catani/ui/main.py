# ui/main.py
import flet as ft

from .ui.app import main

if __name__ == "__main__":
    ft.run(main, view=ft.AppView.WEB_BROWSER, port=8555)