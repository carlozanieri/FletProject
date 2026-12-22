# app/ui/views/blog.py
import flet as ft
from app.ui.services.api_client import APIClient


async def build_blog(api: APIClient, istituto_id: str, classe_id: str) -> ft.Control:
    try:
        articoli = await api.get_articoli(istituto_id, classe_id)
    except Exception as ex:
        return ft.Text(f"Errore nel caricamento degli articoli: {ex}", color=ft.Colors.RED)

    if not articoli:
        return ft.Text("Nessun articolo pubblicato per questa classe.", italic=True)

    controls = []
    for a in articoli:
        controls.append(
            ft.Card(
                content=ft.Container(
                    padding=12,
                    content=ft.Column(
                        controls=[
                            ft.Text(a["titolo"], weight=ft.FontWeight.BOLD, size=16),
                            ft.Text(a["contenuto"], size=14),
                        ],
                        spacing=6,
                    ),
                )
            )
        )
    return ft.Column(controls=controls, spacing=10)