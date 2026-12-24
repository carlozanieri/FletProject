# ui/views/home.py
import flet as ft


def build_home() -> ft.Control:
    return ft.Column(
        controls=[
            ft.Text(
                "Uno spazio per Studenti, Insegnanti e Tutor: Blog, tutorial e "
                "contenuti costruiti insieme. I contenuti sono anonimi: conta cosa scrivi  "
                " non chi sei.",
                size=14,
            ),
        ],
        spacing=12,
        
    )