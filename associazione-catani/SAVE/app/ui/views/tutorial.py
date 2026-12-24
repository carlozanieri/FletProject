# app/ui/views/tutorial.py
import flet as ft
from app.ui.services.api_client import APIClient


async def build_tutorial(api: APIClient, istituto_id: str, classe_id: str) -> ft.Control:
    try:
        tutorial = await api.get_tutorial(istituto_id, classe_id)
    except Exception as ex:
        return ft.Text(f"Errore nel caricamento dei tutorial: {ex}", color=ft.Colors.RED)

    if not tutorial:
        return ft.Text("Nessun tutorial disponibile per questa classe.", italic=True)

    controls = []
    for t in tutorial:
        controls.append(
            ft.Card(
                content=ft.Container(
                    padding=12,
                    content=ft.Column(
                        controls=[
                            ft.Text(t["titolo"], weight=ft.FontWeight.BOLD, size=16),
                            ft.Text(t.get("descrizione", ""), size=14),
                            ft.Text(t.get("url_contenuto", ""), size=12, color=ft.Colors.BLUE),
                        ],
                        spacing=6,
                    ),
                )
            )
        )
    return ft.Column(controls=controls, spacing=10)