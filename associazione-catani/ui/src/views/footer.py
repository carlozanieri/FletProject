# ui/src/views/footer.py
import asyncio
import flet as ft

SLOGAN_COMPLETO = (
    "Immaginiamo, per un attimo, come sarebbe il mondo se all'amore per il denaro "
    "sostituissimo l'amore per lo studio, per la conoscenza e per la coscienza."
)


class FooterMarquee(ft.Container):
    def __init__(self, testo: str, altezza: int = 24, passo_px: int = 1, intervallo_ms: int = 30):
        super().__init__()
        self.testo = testo
        self.passo_px = passo_px
        self.intervallo_ms = intervallo_ms
        self.posizione = 0.0
        self.larghezza_iniziale = 1200
        self.larghezza_testo = 1800
        self.attivo = True
        self.task = None

        self.testo_ctrl = ft.Text(
            testo,
            italic=True,
            size=12,
            color=ft.Colors.GREY_400,
            no_wrap=True,
        )

        self.wrapper = ft.Container(
            content=self.testo_ctrl,
            left=self.larghezza_iniziale,
            top=0,
        )

        self.stack = ft.Stack(
            controls=[self.wrapper],
            height=altezza,
            expand=True,
        )

        self.content = ft.Container(
            content=self.stack,
            height=altezza,
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
            expand=True,
        )
        self.height = altezza
        self.expand = True

    async def anima(self):
        await asyncio.sleep(0.3)

        # Prova a leggere la larghezza reale del contenitore
        try:
            if self.width:
                self.larghezza_iniziale = int(self.width)
        except Exception:
            pass

        # Prova a leggere la larghezza reale del testo
        try:
            if self.testo_ctrl.width:
                self.larghezza_testo = int(self.testo_ctrl.width)
        except Exception:
            pass

        self.posizione = float(self.larghezza_iniziale)

        while self.attivo:
            await asyncio.sleep(self.intervallo_ms / 1000.0)
            if not self.attivo:
                break

            self.posizione -= self.passo_px

            if self.posizione <= -self.larghezza_testo:
                self.posizione = float(self.larghezza_iniziale)

            try:
                self.wrapper.left = self.posizione
                self.wrapper.update()
            except Exception:
                break

    def stop(self):
        self.attivo = False
        if self.task:
            self.task.cancel()
            self.task = None


def build_footer(page: ft.Page) -> ft.Control:
    marquee = FooterMarquee(SLOGAN_COMPLETO, altezza=24, passo_px=1, intervallo_ms=30)
    page.run_task(marquee.anima)
    return ft.Container(
        content=marquee,
        padding=ft.Padding.symmetric(vertical=4),
        alignment=ft.Alignment.CENTER,
    )