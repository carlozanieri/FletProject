# ui/src/views/gestisci_utenti.py
import flet as ft
from services.api_client import APIClient


def build_gestisci_utenti_dialog(page: ft.Page, api: APIClient, on_success) -> ft.AlertDialog:
    errore = ft.Text("", color=ft.Colors.RED)

    # --- Sezione classi ---
    lista_classi = ft.Column(spacing=4, scroll=ft.ScrollMode.AUTO)
    classe_codice = ft.TextField(label="Codice classe", width=120)
    classe_nome = ft.TextField(label="Nome classe", width=200)

    async def carica_classi():
        try:
            classi = await api.get_classi()
        except Exception as ex:
            errore.value = f"Errore classi: {ex}"
            page.update()
            return
        lista_classi.controls.clear()
        if not classi:
            lista_classi.controls.append(ft.Text("Nessuna classe.", italic=True))
        else:
            for c in classi:
                async def elimina_classe(e, codice=c["codice"]):
                    try:
                        await api.elimina_classe(codice)
                        await carica_classi()
                    except Exception as ex:
                        errore.value = f"Eliminazione classe: {ex}"
                        page.update()

                lista_classi.controls.append(
                    ft.Row(
                        controls=[
                            ft.Text(f"{c['codice']} - {c['nome']}", expand=True),
                            ft.IconButton(icon=ft.Icons.DELETE, on_click=elimina_classe),
                        ]
                    )
                )
        page.update()

    async def aggiungi_classe(e):
        errore.value = ""
        if not classe_codice.value.strip():
            errore.value = "Il codice classe è obbligatorio."
            page.update()
            return
        try:
            await api.crea_classe(classe_codice.value.strip(), classe_nome.value.strip())
            classe_codice.value = ""
            classe_nome.value = ""
            await carica_classi()
        except Exception as ex:
            errore.value = f"Creazione classe: {ex}"
        page.update()

    # --- Sezione utenti ---
    lista_utenti = ft.Column(spacing=4, scroll=ft.ScrollMode.AUTO)
    utente_username = ft.TextField(label="Username", width=150)
    utente_password = ft.TextField(label="Password", password=True, width=150)
    utente_ruolo = ft.Dropdown(
        label="Ruolo",
        width=130,
        value="studente",
        options=[
            ft.dropdown.Option("studente"),
            ft.dropdown.Option("moderatore"),
            ft.dropdown.Option("admin"),
        ],
    )
    utente_classe = ft.TextField(label="Classe", width=100, value="3A")

    async def carica_utenti():
        try:
            utenti = await api.get_utenti()
        except Exception as ex:
            errore.value = f"Errore utenti: {ex}"
            page.update()
            return
        lista_utenti.controls.clear()
        if not utenti:
            lista_utenti.controls.append(ft.Text("Nessun utente.", italic=True))
        else:
            for u in utenti:
                async def elimina_utente(e, uid=u["id"]):
                    try:
                        await api.elimina_utente(uid)
                        await carica_utenti()
                    except Exception as ex:
                        errore.value = f"Eliminazione utente: {ex}"
                        page.update()

                lista_utenti.controls.append(
                    ft.Row(
                        controls=[
                            ft.Text(
                                f"{u['username']} ({u['ruolo']}, {u['classe_id']})",
                                expand=True,
                            ),
                            ft.IconButton(icon=ft.Icons.DELETE, on_click=elimina_utente),
                        ]
                    )
                )
        page.update()

    async def aggiungi_utente(e):
        errore.value = ""
        if not utente_username.value.strip() or not utente_password.value.strip():
            errore.value = "Username e password sono obbligatori."
            page.update()
            return
        try:
            await api.crea_utente(
                utente_username.value.strip(),
                utente_password.value,
                utente_ruolo.value,
                utente_classe.value.strip(),
            )
            utente_username.value = ""
            utente_password.value = ""
            await carica_utenti()
        except Exception as ex:
            errore.value = f"Creazione utente: {ex}"
        page.update()

    async def carica_tutto():
        await carica_classi()
        await carica_utenti()

    page.run_task(carica_tutto)

    return ft.AlertDialog(
        modal=True,
        title=ft.Text("Gestisci utenti e classi"),
        content=ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text("Classi", weight=ft.FontWeight.BOLD),
                    ft.Row(
                        controls=[
                            classe_codice,
                            classe_nome,
                            ft.Button(content="Aggiungi", on_click=aggiungi_classe),
                        ]
                    ),
                    lista_classi,
                    ft.Divider(),
                    ft.Text("Utenti", weight=ft.FontWeight.BOLD),
                    ft.Row(
                        controls=[
                            utente_username,
                            utente_password,
                            utente_ruolo,
                            utente_classe,
                            ft.Button(content="Aggiungi", on_click=aggiungi_utente),
                        ]
                    ),
                    lista_utenti,
                    errore,
                ],
                tight=True,
                spacing=8,
                scroll=ft.ScrollMode.AUTO,
            ),
            width=700,
            height=600,
        ),
        actions=[
            ft.TextButton("Chiudi", on_click=lambda e: page.pop_dialog()),
        ],
    )