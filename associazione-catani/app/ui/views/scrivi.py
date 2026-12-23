# app/ui/views/scrivi.py
import flet as ft
from app.ui.services.api_client import APIClient


def build_scrivi_dialog(page: ft.Page, api: APIClient, on_success) -> ft.AlertDialog:
    titolo = ft.TextField(label="Titolo")
    contenuto = ft.TextField(label="Contenuto", multiline=True, min_lines=4)
    errore = ft.Text("", color=ft.Colors.RED)

    async def handle_invia(e):
        errore.value = ""
        if not titolo.value.strip() or not contenuto.value.strip():
            errore.value = "Titolo e contenuto sono obbligatori."
            page.update()
            return
        try:
            await api.crea_invio(titolo.value, contenuto.value)
            page.pop_dialog()
            await on_success()
        except Exception as ex:
            errore.value = f"Invio fallito: {ex}"
        page.update()

    def handle_annulla(e):
        page.pop_dialog()

    return ft.AlertDialog(
        modal=True,
        title=ft.Text("Scrivi una bozza"),
        content=ft.Column(
            controls=[titolo, contenuto, errore],
            tight=True,
            spacing=10,
        ),
        actions=[
            ft.TextButton("Annulla", on_click=handle_annulla),
            ft.Button(content="Invia", on_click=handle_invia),
        ],
    )