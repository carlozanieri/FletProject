# app/ui/app.py
import flet as ft

from app.ui.services.api_client import APIClient
from app.ui.views.home import build_home
from app.ui.views.blog import build_blog
from app.ui.views.tutorial import build_tutorial
from app.ui.views.login import build_login_dialog
from app.ui.views.scrivi import build_scrivi_dialog
from app.ui.views.moderazione import build_moderazione_dialog

API_BASE = "http://127.0.0.1:8000"

SLOGAN = (
    "Immaginiamo, per un attimo, come sarebbe il mondo se all'amore per il denaro "
    "sostituissimo l'amore per lo studio, per la conoscenza e per la coscienza."
)


async def main(page: ft.Page):
    print("DEBUG: main() iniziato")
    page.title = "Associazione Stefano Catani"
    page.data = {}  # FONDAMENTALE in Flet 1.x: page.data parte da None

    api = APIClient(API_BASE)
    page.data["api"] = api

    print("DEBUG: prima di api.me()")
    try:
        page.data["utente"] = await api.me()
        print(f"DEBUG: api.me() -> {page.data['utente']}")
    except Exception as ex:
        print(f"DEBUG: api.me() errore: {ex}")
        page.data["utente"] = None

    tabs_area = ft.Column(expand=True, scroll=ft.ScrollMode.AUTO)

    def aggiorna_header():
        utente = page.data.get("utente")
        if utente:
            voci = []
            if utente["ruolo"] in ("moderatore", "admin"):
                voci.append(
                    ft.PopupMenuItem(
                        content="Moderazione",
                        on_click=handle_moderazione,
                    )
                )
            voci.append(
                ft.PopupMenuItem(
                    content="Scrivi bozza",
                    on_click=handle_scrivi,
                )
            )
            voci.append(
                ft.PopupMenuItem(
                    content="Logout",
                    on_click=handle_logout,
                )
            )
            header.controls = [
                ft.PopupMenuButton(
                    content=ft.Text(f"{utente['username']} ({utente['ruolo']})", size=12),
                    items=voci,
                ),
            ]
        else:
            header.controls = [
                ft.TextButton("Accedi", on_click=handle_accedi),
            ]
        page.update()

    async def handle_accedi(e):
         page.show_dialog(build_login_dialog(page, api, on_success=handle_login_success))

    async def handle_login_success():
        page.data["utente"] = await api.me()
        aggiorna_header()
        await ricostruisci_tabs()

    async def handle_logout(e):
        await api.logout()
        page.data["utente"] = None
        aggiorna_header()
        await ricostruisci_tabs()

    header = ft.Row(controls=[], alignment=ft.MainAxisAlignment.END)

    print("DEBUG: prima di page.add()")
    page.add(
        ft.Column(
            expand=True,
            controls=[
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Text("Associazione Stefano Catani", size=22, weight=ft.FontWeight.BOLD),
                            ft.Text(SLOGAN, italic=True, size=13),
                        ],
                        spacing=4,
                    ),
                    padding=12,
                ),
                header,
                ft.Divider(),
                tabs_area,
            ],
        )
    )
    print("DEBUG: dopo page.add()")

    aggiorna_header()
    print("DEBUG: prima di ricostruisci_tabs() finale")
    await ricostruisci_tabs()
    print("DEBUG: main() completato")


if __name__ == "__main__":
    ft.run(main)