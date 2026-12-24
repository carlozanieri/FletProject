# app/ui/views/home.py
import flet as ft


def build_home() -> ft.Control:
    return ft.Column(
        controls=[
            ft.Text(
                "Uno spazio per studenti, insegnanti e tutor: blog, tutorial e "
                "contenuti costruiti insieme. I contenuti sono anonimi: conta cosa "
                "scrivi, non chi lo scrive.",
                size=14,
            ),
        ],
        spacing=12,
    )