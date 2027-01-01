# ui/src/views/chi_siamo.py
import flet as ft

SLOGAN_COMPLETO = (
    "Immaginiamo, per un attimo, come sarebbe il mondo se all'amore per il denaro "
    "sostituissimo l'amore per lo studio, per la conoscenza e per la coscienza."
)


def build_chi_siamo_dialog(page: ft.Page) -> ft.AlertDialog:
    return ft.AlertDialog(
        modal=True,
        title=ft.Text("Chi siamo"),
        content=ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text(SLOGAN_COMPLETO, italic=True, size=14),
                    ft.Divider(),
                    ft.Text(
                        "L'Associazione Stefano Catani nasce per promuovere lo studio "
                        "delle discipline scientifiche tra gli studenti, valorizzando il "
                        "metodo scientifico come strumento di comprensione del mondo e "
                        "di crescita personale e civile.",
                        size=14,
                    ),
                    ft.Text(
                        "La piattaforma è uno spazio per studenti, insegnanti e tutor: "
                        "blog, tutorial e contenuti costruiti insieme. I contenuti sono "
                        "anonimi: conta cosa scrivi, non chi lo scrive.",
                        size=14,
                    ),
                ],
                spacing=12,
                tight=True,
                scroll=ft.ScrollMode.AUTO,
            ),
            width=500,
        ),
        actions=[
            ft.TextButton("Chiudi", on_click=lambda e: page.pop_dialog()),
        ],
    )