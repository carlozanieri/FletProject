# app/ui/views/login.py
import flet as ft
from app.ui.services.api_client import APIClient


def build_login(page: ft.Page, api: APIClient, on_success) -> ft.Control:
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
            await on_success()
        except Exception as ex:
            errore.value = f"Login fallito: {ex}"
        page.update()

    return ft.Column(
        controls=[
            ft.Text("Accedi", size=20, weight=ft.FontWeight.BOLD),
            istituto,
            classe,
            username,
            password,
            ft.ElevatedButton("Entra", on_click=handle_login),
            errore,
        ],
        spacing=10,
    )