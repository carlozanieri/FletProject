# app/ui/views/login.py
import flet as ft
from app.ui.services.api_client import APIClient


def build_login_dialog(page: ft.Page, api: APIClient, on_success) -> ft.AlertDialog:
    istituto = ft.TextField(label="Codice istituto", value="FI-BARBERINO-1")
    classe = ft.TextField(label="Classe", value="3A")
    username = ft.TextField(label="Username")
    password = ft.TextField(label="Password", password=True)
    errore = ft.Text("", color=ft.Colors.RED)

    async def handle_login(e):
        errore.value = ""
        try:
            await api.login(
                username.value, password.value, istituto.value, classe.value
            )
            page.pop_dialog()
            await on_success()
        except Exception as ex:
            print(f"DEBUG LOGIN ERRORE: {ex}")
            errore.value = f"Login fallito: {ex}"
        page.update()

    def handle_annulla(e):
        page.pop_dialog()

    return ft.AlertDialog(
        modal=True,
        title=ft.Text("Accedi"),
        content=ft.Column(
            controls=[istituto, classe, username, password, errore],
            tight=True,
            spacing=10,
        ),
        actions=[
            ft.TextButton("Annulla", on_click=handle_annulla),
            ft.Button("Entra", on_click=handle_login),
        ],
    )