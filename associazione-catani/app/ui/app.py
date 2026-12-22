# app/ui/app.py
import flet as ft


async def main(page: ft.Page):
    page.title = "Associazione Stefano Catani"
    await page.add_async(
        ft.Text(
            "Immaginiamo, per un attimo, come sarebbe il mondo se all'amore per il denaro "
            "sostituissimo l'amore per lo studio, per la conoscenza e per la coscienza.",
            italic=True,
        )
    )


if __name__ == "__main__":
    ft.run(main)