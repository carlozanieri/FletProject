# ui/src/views/scrivi.py
import flet as ft
from services.api_client import APIClient


def build_scrivi_dialog(page: ft.Page, api: APIClient, on_success) -> ft.AlertDialog:
    titolo = ft.TextField(label="Titolo")
    contenuto = ft.TextField(label="Contenuto", multiline=True, min_lines=4)
    errore = ft.Text("", color=ft.Colors.RED)

    # Avviso permanente: l'utente sa che il testo sarà analizzato
    avviso_analisi = ft.Text(
        "Il tuo testo verrà analizzato automaticamente per verificare il tono. "
        "Se qualcosa potrebbe essere percepito come ostile, ti verrà chiesto di rileggerlo.",
        size=11,
        italic=True,
        color=ft.Colors.GREY_600,
    )

    async def invia():
        try:
            await api.crea_invio(titolo.value, contenuto.value)
            page.pop_dialog()
            await on_success()
        except Exception as ex:
            errore.value = f"Invio fallito: {ex}"
            page.update()

    async def handle_invia(e):
        errore.value = ""
        if not titolo.value.strip() or not contenuto.value.strip():
            errore.value = "Titolo e contenuto sono obbligatori."
            page.update()
            return

        # Analisi lato API
        try:
            analisi = await api.analizza(contenuto.value)
        except Exception as ex:
            print(f"Analisi fallita: {ex}")
            analisi = None  # se l'analisi fallisce, non bloccare l'invio

        if analisi and analisi.get("needs_attention"):
            # Mostra avviso con spiegazione e due pulsanti
            page.show_dialog(
                ft.AlertDialog(
                    modal=True,
                    title=ft.Text("Attenzione al tono"),
                    content=ft.Column(
                        controls=[
                            ft.Text(analisi["explanation"], size=14),
                            ft.Text(
                                f"Rischio percepito: {analisi['communication_risk']:.0%}",
                                size=12,
                                italic=True,
                            ),
                        ],
                        tight=True,
                    ),
                    actions=[
                        ft.TextButton("Rileggi", on_click=lambda e: page.pop_dialog()),
                        ft.Button(
                            content="Invia comunque",
                            on_click=lambda e: page.run_task(invia),
                        ),
                    ],
                )
            )
        else:
            await invia()

    def handle_annulla(e):
        page.pop_dialog()

    return ft.AlertDialog(
        modal=True,
        title=ft.Text("Scrivi una bozza"),
        content=ft.Column(
            controls=[avviso_analisi, titolo, contenuto, errore],
            tight=True,
            spacing=10,
        ),
        actions=[
            ft.TextButton("Annulla", on_click=handle_annulla),
            ft.Button(content="Invia", on_click=handle_invia),
        ],
    )