# app/ui/app.py
import flet as ft

from app.ui.services.api_client import APIClient
from app.ui.views.home import build_home
from app.ui.views.blog import build_blog
from app.ui.views.tutorial import build_tutorial
from app.ui.views.login import build_login

API_BASE = "http://app:8000"  # rete interna Docker: il servizio si chiama "app"


async def main(page: ft.Page):
    page.title = "Associazione Stefano Catani"

    api = APIClient(API_BASE)
    # Scrivere
page.session.store.set("api", api)  # oggetti non serializzabili? verifica
page.session.store.set("utente", utente_dict)

# Leggere
utente = page.session.store.get("utente")

    contenuto = ft.Column(expand=True, scroll=ft.ScrollMode.AUTO)

    async def aggiorna_vista():
        utente = page.data.get("utente")
        if not utente:
            contenuto.controls = [
                build_login(page, api, on_success=handle_login_success)
            ]
        else:
            ist, cls = utente["istituto_id"], utente["classe_id"]
            tabs = ft.Tabs(
                selected_index=0,
                length=3,
                expand=True,
                content=ft.Column(
                    expand=True,
                    controls=[
                        ft.TabBar(
                            tabs=[
                                ft.Tab(label="Home"),
                                ft.Tab(label="Blog"),
                                ft.Tab(label="Tutorial"),
                            ]
                        ),
                        ft.TabBarView(
                            expand=True,
                            controls=[
                                ft.Container(content=build_home(), padding=12),
                                ft.Container(
                                    content=await build_blog(page, api, ist, cls),
                                    padding=12,
                                ),
                                ft.Container(
                                    content=await build_tutorial(page, api, ist, cls),
                                    padding=12,
                                ),
                            ],
                        ),
                    ],
                ),
            )
            contenuto.controls = [tabs]
        page.update()

    async def handle_login_success():
        page.data["utente"] = await api.me()
        await aggiorna_vista()

    await aggiorna_vista()


if __name__ == "__main__":
    ft.run(main)