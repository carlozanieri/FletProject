# app/ui/views/moderazione.py
import flet as ft
from app.ui.services.api_client import APIClient


def build_moderazione_dialog(page: ft.Page, api: APIClient, on_success) -> ft.AlertDialog:
    lista = ft.Column(spacing=8, scroll=ft.ScrollMode.AUTO)
    errore = ft.Text("", color=ft.Colors.RED)

    async def carica():
        try:
            bozze = await api.get_bozze()
        except Exception as ex:
            errore.value = f"Errore nel caricamento: {ex}"
            page.update()
            return

        lista.controls.clear()
        if not bozze:
            lista.controls.append(ft.Text("Nessuna bozza in attesa.", italic=True))
        else:
            for b in bozze:
                async def approva(e, invio_id=b["id"]):
                    try:
                        await api.approva(invio_id)
                        await carica()
                        await on_success()
                    except Exception as ex:
                        errore.value = f"Approvazione fallita: {ex}"
                        page.update()

                async def rifiuta(e, invio_id=b["id"]):
                    try:
                        await api.rifiuta(invio_id)
                        await carica()
                    except Exception as ex:
                        errore.value = f"Rifiuto fallito: {ex}"
                        page.update()

                lista.controls.append(
                    ft.Card(
                        content=ft.Container(
                            padding=10,
                            content=ft.Column(
                                controls=[
                                    ft.Text(b["titolo"], weight=ft.FontWeight.BOLD),
                                    ft.Text(b["contenuto"]),
                                    ft.Row(
                                        controls=[
                                            ft.Button(content="Approva", on_click=approva),
                                            ft.OutlinedButton(content="Rifiuta", on_click=rifiuta),
                                        ]
                                    ),
                                ],
                                spacing=6,
                            ),
                        )
                    )
                )
        page.update()

    # Carica subito le bozze all'apertura del dialog
    page.run_task(carica)

    return ft.AlertDialog(
        modal=True,
        title=ft.Text("Moderazione bozze"),
        content=ft.Container(
            content=ft.Column(controls=[lista, errore], tight=True, spacing=8),
            width=500,
            height=400,
        ),
        actions=[
            ft.TextButton("Chiudi", on_click=lambda e: page.pop_dialog()),
        ],
    )