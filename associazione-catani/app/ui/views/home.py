# app/ui/views/home.py
import flet as ft

SLOGAN = (
    "Immaginiamo, per un attimo, come sarebbe il mondo se all'amore per il denaro "
    "sostituissimo l'amore per lo studio, per la conoscenza e per la coscienza."
)


def build_home() -> ft.Control:
    return ft.Column(
        controls=[
            ft.Text("Associazione Stefano Catani", size=24, weight=ft.FontWeight.BOLD),
            ft.Text(SLOGAN, italic=True, size=14),
            ft.Divider(),
            ft.Text(
                "Uno spazio per studenti, insegnanti e tutor: blog, tutorial e "
                "contenuti costruiti insieme. I contenuti sono anonimi: conta cosa "
                "scrivi, non chi lo scrive.",
                size=14,
            ),
        ],
        spacing=12,
        scroll=ft.ScrollMode.AUTO,
    )