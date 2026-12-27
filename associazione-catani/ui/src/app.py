# ui/src/app.py
import flet as ft

from services.api_client import APIClient
from views.home import build_home
from views.blog import build_blog
from views.tutorial import build_tutorial
from views.login import build_login_dialog
from views.scrivi import build_scrivi_dialog
from views.moderazione import build_moderazione_dialog
from views.gestisci_tutorial import build_gestisci_tutorial_dialog
from views.gestisci_utenti import build_gestisci_utenti_dialog


API_BASE = "http://stefanocatani.it:8895"

SLOGAN = (
    "Immaginiamo, per un attimo, come sarebbe il mondo se all'amore per il denaro "
    "sostituissimo l'amore per lo studio, per la conoscenza e per la coscienza."
)


async def main(page: ft.Page):
    page.title = "Associazione Stefano Catani"
    page.data = {}

    api = APIClient(API_BASE)
    page.data["api"] = api

    try:
        page.data["utente"] = await api.me()
    except Exception as ex:
        print(f"Errore in api.me(): {ex}")
        page.data["utente"] = None

    tabs_area = ft.Column(expand=True, scroll=ft.ScrollMode.AUTO)
    header = ft.Row(controls=[], alignment=ft.MainAxisAlignment.END)

    async def ricostruisci_tabs():
        utente = page.data.get("utente")
        ist = utente["istituto_id"] if utente else "FI-BARBERINO-1"
        cls = utente["classe_id"] if utente else "3A"

        try:
            blog_content = await build_blog(api, ist, cls)
        except Exception as ex:
            blog_content = ft.Text(f"Errore blog: {ex}", color=ft.Colors.RED)

        try:
            tutorial_content = await build_tutorial(api, ist, cls)
        except Exception as ex:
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
        
        try:
            utente = await api.me()
            
        except Exception as ex:
            
            utente = None
        page.data["utente"] = utente
       
        aggiorna_header()
        
        await ricostruisci_tabs()
        

    async def handle_accedi(e):
        page.show_dialog(
            build_login_dialog(page, api, on_success=handle_login_success)
        )

    async def handle_logout(e):
        await api.logout()
        page.data["utente"] = None
        aggiorna_header()
        await ricostruisci_tabs()

    async def ricarica_dopo_invio():
        page.show_dialog(
            ft.AlertDialog(
                title=ft.Text("Bozza inviata"),
                content=ft.Text("La tua bozza è in attesa di moderazione."),
                actions=[
                    ft.TextButton("OK", on_click=lambda e: page.pop_dialog())
                ],
            )
        )

    async def handle_scrivi(e):
        page.show_dialog(
            build_scrivi_dialog(page, api, on_success=ricarica_dopo_invio)
        )

    async def ricarica_tabs_dopo_approvazione():
        await ricostruisci_tabs()

    async def handle_moderazione(e):
        page.show_dialog(
            build_moderazione_dialog(
                page, api, on_success=ricarica_tabs_dopo_approvazione
            )
        )

    async def handle_gestisci_tutorial(e):
        page.show_dialog(
            build_gestisci_tutorial_dialog(
                page, api, on_success=ricarica_tabs_dopo_approvazione
            )
        )

    def aggiorna_header():
        
        utente = page.data.get("utente")
        
        if utente:
            voci = []
            if utente["ruolo"] == "admin":
                            voci.append(
                                ft.PopupMenuItem(
                                    content="Gestisci utenti",
                                    on_click=handle_gestisci_utenti,
                                )
                            )
            if utente["ruolo"] in ("moderatore", "admin"):
                
                voci.append(
                    ft.PopupMenuItem(
                        content="Moderazione",
                        on_click=handle_moderazione,
                    )
                )
                
                voci.append(
                    ft.PopupMenuItem(
                        content="Gestisci tutorial",
                        on_click=handle_gestisci_tutorial,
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
                    content=ft.Text(
                        f"{utente['username']} ({utente['ruolo']})", size=12
                    ),
                    items=voci,
                ),
            ]
            
        else:
            header.controls = [
                ft.TextButton("Accedi", on_click=handle_accedi),
            ]

            
    page.update()
        
    async def handle_gestisci_utenti(e):
        page.show_dialog(
            build_gestisci_utenti_dialog(page, api, on_success=ricarica_tabs_dopo_approvazione)
        )

    page.add(
        ft.Column(
            expand=True,
            controls=[
                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                "Associazione Stefano Catani",
                                size=22,
                                weight=ft.FontWeight.BOLD,
                            ),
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

    aggiorna_header()
    await ricostruisci_tabs()