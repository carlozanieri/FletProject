# ui/src/views/tutorial.py
import flet as ft
from services.api_client import APIClient

API_BASE = "http://stefanocatani.it:8895"


async def build_tutorial(api: APIClient, istituto_id: str, classe_id: str) -> ft.Control:
    try:
        tutorial = await api.get_tutorial(istituto_id, classe_id)
    except Exception as ex:
        return ft.Text(f"Errore nel caricamento dei tutorial: {ex}", color=ft.Colors.RED)

    if not tutorial:
        return ft.Text("Nessun tutorial disponibile per questa classe.", italic=True)

    controls = []
    for t in tutorial:
        url = t.get("url_contenuto", "")
        if url.startswith("/uploads/"):
            url_completo = f"{API_BASE}{url}"
        else:
            url_completo = url

        controls.append(
            ft.Card(
                content=ft.Container(
                    padding=12,
                    content=ft.Column(
                        controls=[
                            ft.Text(t["titolo"], weight=ft.FontWeight.BOLD, size=16),
                            ft.Text(t.get("descrizione", ""), size=14),
                            ft.TextButton(
                                content=ft.Text(url, size=12),
                                url=url_completo,
                            ),
                        ],
                        spacing=6,
                    ),
                )
            )
        )
    return ft.Column(controls=controls, spacing=10)