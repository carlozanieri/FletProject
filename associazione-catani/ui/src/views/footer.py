# ui/src/views/footer.py
import asyncio
import flet as ft

SLOGAN_COMPLETO = (
    "Immaginiamo, per un attimo, come sarebbe il mondo se all'amore per il denaro "
    "sostituissimo l'amore per lo studio, per la conoscenza e per la coscienza."
)

SLOGAN_BREVE = "Studiare non è un sacrificio, è un privilegio!"


def build_footer(page: ft.Page, is_mobile: bool) -> ft.Control:
    testo = SLOGAN_BREVE if is_mobile else SLOGAN_COMPLETO
    larghezza = 2000

    scroll_row = ft.Row(
        controls=[
            ft.Text(testo, italic=True, size=12, color=ft.Colors.GREY_400),
        ],
        scroll=ft.ScrollMode.HIDDEN,
        width=larghezza,
    )

    container = ft.Container(
        content=scroll_row,
        height=24,
        clip_behavior=ft.ClipBehavior.HARD_EDGE,
        expand=True,
    )

    async def anima():
        offset = 0
        while True:
            await asyncio.sleep(0.05)
            offset += 1
            if offset > larghezza:
                offset = 0
            try:
                await scroll_row.scroll_to(offset=offset, duration=50)
            except Exception:
                break

    page.run_task(anima)

    return ft.Container(
        content=container,
        padding=ft.Padding.symmetric(vertical=4),
        alignment=ft.Alignment.CENTER,
    )