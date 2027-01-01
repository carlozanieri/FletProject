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
from views.footer import build_footer
from views.chi_siamo import build_chi_siamo_dialog
API_BASE = "https://stefanocatani.it"

SLOGAN = (
    "Immaginiamo, per un attimo, come sarebbe il mondo se all'amore per il denaro "
    "sostituissimo l'amore per lo studio, per la conoscenza e per la coscienza."
)

SLOGAN_BREVE = "Studiare non è un sacrificio, è un privilegio!"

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
    is_mobile = (page.width or 0) < 600
    footer = build_footer(page)
    # --- Funzioni di supporto per le voci di menu ---

    async def carica_vocimenu():
        try:
            page.data["vocimenu"] = await api.get_vocimenu()
        except Exception as ex:
            print(f"Errore vocimenu: {ex}")
            page.data["vocimenu"] = []

    def risolvi_azione(azione: str):
        if azione == "moderazione":
            return handle_moderazione
        if azione == "gestisci_tutorial":
            return handle_gestisci_tutorial
        if azione == "gestisci_utenti":
            return handle_gestisci_utenti
        if azione == "scrivi":
            return handle_scrivi
        if azione == "logout":
            return handle_logout
        if azione == "chi_siamo":
            return handle_chi_siamo       
        return None

    def aggiorna_header():
        utente = page.data.get("utente")
        if utente:
            voci = []
            for v in page.data.get("vocimenu", []):
                if v["azione"] == "link":
                    voci.append(
                    ft.PopupMenuItem(
                        content=v["label"],
                        on_click=lambda e, u=v["url"]: page.run_task(apri_link, u),
                )
        )
                else:
                    handler = risolvi_azione(v["azione"])
                    if handler:
                        voci.append(
                            ft.PopupMenuItem(
                                content=v["label"],
                                on_click=handler,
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

    # --- Funzioni asincrone ---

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
        utente = await api.me()
        page.data["utente"] = utente
        await carica_vocimenu()
        aggiorna_header()
        await ricostruisci_tabs()

    async def handle_accedi(e):
        page.show_dialog(
            build_login_dialog(page, api, on_success=handle_login_success)
        )

    async def handle_logout(e):
        await api.logout()
        page.data["utente"] = None
        await carica_vocimenu()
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

    async def handle_gestisci_utenti(e):
        page.show_dialog(
            build_gestisci_utenti_dialog(
                page, api, on_success=ricarica_tabs_dopo_approvazione
            )
        )

    async def handle_chi_siamo(e):
        page.show_dialog(build_chi_siamo_dialog(page))

    async def apri_link(url: str):
        await ft.UrlLauncher().launch_url(url)

    # --- Layout ---

    page.add(
        ft.SafeArea(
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
                                ft.Text(SLOGAN_BREVE, italic=True, size=13, color=ft.Colors.RED_600,),
                            ],
                            spacing=4,
                        ),
                        padding=12,
                    ),
                    header,
                    ft.Divider(),
                    tabs_area,
                    ft.Divider(),
                    build_footer(page),
                ],
            ),
            expand=True,
        )
    )

    await carica_vocimenu()
    aggiorna_header()
    await ricostruisci_tabs()