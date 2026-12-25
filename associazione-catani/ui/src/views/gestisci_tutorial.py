# ui/views/gestisci_tutorial.py
import flet as ft
from ui.services.api_client import APIClient


def build_gestisci_tutorial_dialog(page: ft.Page, api: APIClient, on_success) -> ft.AlertDialog:
    lista = ft.Column(spacing=8, scroll=ft.ScrollMode.AUTO)
    errore = ft.Text("", color=ft.Colors.RED)

    titolo = ft.TextField(label="Titolo")
    descrizione = ft.TextField(label="Descrizione", multiline=True, min_lines=2)
    url = ft.TextField(label="URL contenuto")
    ordine = ft.TextField(label="Ordine", value="0", width=100)

    async def carica():
        try:
            tutorial = await api.get_tutorial(
                page.data["utente"]["istituto_id"],
                page.data["utente"]["classe_id"],
            )
        except Exception as ex:
            errore.value = f"Errore nel caricamento: {ex}"
            page.update()
            return

        lista.controls.clear()
        if not tutorial:
            lista.controls.append(ft.Text("Nessun tutorial presente.", italic=True))
        else:
            for t in tutorial:
                async def elimina(e, tid=t["id"]):
                    try:
                        await api.elimina_tutorial(tid)
                        await carica()
                        await on_success()
                    except Exception as ex:
                        errore.value = f"Eliminazione fallita: {ex}"
                        page.update()

                lista.controls.append(
                    ft.Card(
                        content=ft.Container(
                            padding=10,
                            content=ft.Row(
                                controls=[
                                    ft.Column(
                                        controls=[
                                            ft.Text(t["titolo"], weight=ft.FontWeight.BOLD),
                                            ft.Text(t.get("descrizione", "")),
                                            ft.Text(t.get("url_contenuto", ""), size=12, color=ft.Colors.BLUE),
                                        ],
                                        spacing=4,
                                        expand=True,
                                    ),
                                    ft.IconButton(icon=ft.Icons.DELETE, on_click=elimina),
                                ]
                            ),
                        )
                    )
                )
        page.update()

    async def aggiungi(e):
        errore.value = ""
        if not titolo.value.strip():
            errore.value = "Il titolo è obbligatorio."
            page.update()
            return
        try:
            await api.crea_tutorial(
                titolo.value,
                descrizione.value,
                url.value,
                int(ordine.value or 0),
            )
            titolo.value = ""
            descrizione.value = ""
            url.value = ""
            ordine.value = "0"
            await carica()
            await on_success()
        except Exception as ex:
            errore.value = f"Creazione fallita: {ex}"
        page.update()

    page.run_task(carica)

    return ft.AlertDialog(
        modal=True,
        title=ft.Text("Gestisci tutorial"),
        content=ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text("Nuovo tutorial", weight=ft.FontWeight.BOLD),
                    titolo,
                    descrizione,
                    url,
                    ordine,
                    ft.Button(content="Aggiungi", on_click=aggiungi),
                    ft.Divider(),
                    ft.Text("Tutorial esistenti", weight=ft.FontWeight.BOLD),
                    lista,
                    errore,
                ],
                tight=True,
                spacing=8,
                scroll=ft.ScrollMode.AUTO,
            ),
            width=600,
            height=500,
        ),
        actions=[
            ft.TextButton("Chiudi", on_click=lambda e: page.pop_dialog()),
        ],
    )