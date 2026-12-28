# ui/src/views/footer.py
import asyncio
import flet as ft

SLOGAN_COMPLETO = (
    "Immaginiamo, per un attimo, come sarebbe il mondo se all'amore per il denaro "
    "sostituissimo l'amore per lo studio, per la conoscenza e per la coscienza."
)


def build_footer(page: ft.Page) -> ft.Control:
    testo = ft.Text(
        SLOGAN_COMPLETO,
        italic=True,
        size=12,
        color=ft.Colors.GREY_400,
        no_wrap=True,
    )

    container = ft.Container(
        content=testo,
        height=24,
        clip_behavior=ft.ClipBehavior.HARD_EDGE,
        expand=True,
    )

    async def anima():
        offset = 0
        larghezza_testo = 1200  # stima; si può misurare
        while True:
            await asyncio.sleep(0.05)
            offset += 1
            if offset > larghezza_testo:
                offset = 0
            testo.offset = ft.Offset(offset, 0)
            page.update()

    page.run_task(anima)

    return ft.Container(
        content=container,
        padding=ft.Padding.symmetric(vertical=4),
        alignment=ft.alignment.center,
    )