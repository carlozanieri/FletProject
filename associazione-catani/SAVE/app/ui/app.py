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

    async def handle_scrivi(e):
        page.show_dialog(build_scrivi_dialog(page, api, on_success=ricarica_dopo_invio))

    async def ricarica_dopo_invio():
        page.show_dialog(
            ft.AlertDialog(
                title=ft.Text("Bozza inviata"),
                content=ft.Text("La tua bozza è in attesa di moderazione."),
                actions=[ft.TextButton("OK", on_click=lambda e: page.pop_dialog())],
            )
        )

    async def handle_moderazione(e):
        page.show_dialog(build_moderazione_dialog(page, api, on_success=ricarica_tabs_dopo_approvazione))

    async def ricarica_tabs_dopo_approvazione():
        await ricostruisci_tabs()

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

    async def ricostruisci_tabs():
        print("DEBUG: ricostruisci_tabs() iniziato")
        utente = page.data.get("utente")
        ist = utente["istituto_id"] if utente else "FI-BARBERINO-1"
        cls = utente["classe_id"] if utente else "3A"

        try:
            blog_content = await build_blog(api, ist, cls)
        except Exception as ex:
            print(f"DEBUG: build_blog errore: {ex}")
            blog_content = ft.Text(f"Errore blog: {ex}", color=ft.Colors.RED)

        try:
            tutorial_content = await build_tutorial(api, ist, cls)
        except Exception as ex:
            print(f"DEBUG: build_tutorial errore: {ex}")
            tutorial_content = ft.Text(f"Errore tutorial: {ex}", color=ft.Colors.RED)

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
                            ft.Container(content=blog_content, padding=12),
                            ft.Container(content=tutorial_content, padding=12),
                        ],
                    ),
                ],
            ),
        )
        tabs_area.controls = [tabs]
        page.update()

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