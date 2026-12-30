# ui/services/api_client.py
import httpx


class APIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")
        self._client = httpx.AsyncClient(
            base_url=self.base_url,
            timeout=10.0,
            follow_redirects=True,
        )

    async def close(self):
        await self._client.aclose()

    async def login(self, username: str, password: str, istituto_id: str, classe_id: str) -> dict:
        r = await self._client.post(
            "/api/auth/login",
            json={
                "username": username,
                "password": password,
                "istituto_id": istituto_id,
                "classe_id": classe_id,
            },
        )
        r.raise_for_status()
        return r.json()

    async def me(self) -> dict | None:
        r = await self._client.get("/api/auth/me")
        if r.status_code == 401:
            return None
        r.raise_for_status()
        return r.json()

    async def logout(self):
        await self._client.post("/api/auth/logout")

    async def get_articoli(self, istituto_id: str, classe_id: str) -> list:
        r = await self._client.get(
            "/api/articoli",
            params={"istituto_id": istituto_id, "classe_id": classe_id},
        )
        r.raise_for_status()
        return r.json()

    async def get_tutorial(self, istituto_id: str, classe_id: str) -> list:
        r = await self._client.get(
            "/api/tutorial",
            params={"istituto_id": istituto_id, "classe_id": classe_id},
        )
        r.raise_for_status()
        return r.json()

    async def crea_invio(self, titolo: str, contenuto: str) -> dict:
        r = await self._client.post(
            "/api/invii",
            json={"titolo": titolo, "contenuto": contenuto},
        )
        r.raise_for_status()
        return r.json()

    async def get_bozze(self) -> list:
        r = await self._client.get("/api/moderazione/bozze")
        r.raise_for_status()
        return r.json()

    async def approva(self, invio_id: int) -> dict:
        r = await self._client.post(f"/api/moderazione/{invio_id}/approva")
        r.raise_for_status()
        return r.json()

    async def rifiuta(self, invio_id: int) -> dict:
        r = await self._client.post(f"/api/moderazione/{invio_id}/rifiuta")
        r.raise_for_status()
        return r.json()

    async def crea_tutorial(self, titolo: str, descrizione: str, url_contenuto: str, ordine: int = 0) -> dict:
        r = await self._client.post(
            "/api/tutorial",
            json={
                "titolo": titolo,
                "descrizione": descrizione,
                "url_contenuto": url_contenuto,
                "ordine": ordine,
            },
        )
        r.raise_for_status()
        return r.json()

    async def modifica_tutorial(self, tutorial_id: int, titolo: str, descrizione: str, url_contenuto: str, ordine: int = 0) -> dict:
        r = await self._client.put(
            f"/api/tutorial/{tutorial_id}",
            json={
                "titolo": titolo,
                "descrizione": descrizione,
                "url_contenuto": url_contenuto,
                "ordine": ordine,
            },
        )
        r.raise_for_status()
        return r.json()

    async def elimina_tutorial(self, tutorial_id: int) -> dict:
        r = await self._client.delete(f"/api/tutorial/{tutorial_id}")
        r.raise_for_status()
        return r.json()

    async def upload_tutorial_bytes(self, content: bytes, filename: str) -> dict:
        r = await self._client.post(
            "/api/tutorial/upload",
            files={"file": (filename, content)},
        )
        r.raise_for_status()
        return r.json()

    async def crea_tutorial(self, titolo: str, descrizione: str, url_contenuto: str, ordine: int = 0) -> dict:
        r = await self._client.post(
            "/api/tutorial",
            json={
                "titolo": titolo,
                "descrizione": descrizione,
                "url_contenuto": url_contenuto,
                "ordine": ordine,
            },
        )
        r.raise_for_status()
        return r.json()

    async def modifica_tutorial(self, tutorial_id: int, titolo: str, descrizione: str, url_contenuto: str, ordine: int = 0) -> dict:
        r = await self._client.put(
            f"/api/tutorial/{tutorial_id}",
            json={
                "titolo": titolo,
                "descrizione": descrizione,
                "url_contenuto": url_contenuto,
                "ordine": ordine,
            },
        )
        r.raise_for_status()
        return r.json()

    async def elimina_tutorial(self, tutorial_id: int) -> dict:
        r = await self._client.delete(f"/api/tutorial/{tutorial_id}")
        r.raise_for_status()
        return r.json()

    async def get_classi(self) -> list:
        r = await self._client.get("/api/admin/classi")
        r.raise_for_status()
        return r.json()

    async def crea_classe(self, codice: str, nome: str) -> dict:
        r = await self._client.post(
            "/api/admin/classi",
            json={"codice": codice, "nome": nome},
        )
        r.raise_for_status()
        return r.json()

    async def elimina_classe(self, codice: str) -> dict:
        r = await self._client.delete(f"/api/admin/classi/{codice}")
        r.raise_for_status()
        return r.json()

    async def get_utenti(self) -> list:
        r = await self._client.get("/api/admin/utenti")
        r.raise_for_status()
        return r.json()

    async def crea_utente(self, username: str, password: str, ruolo: str, classe_id: str) -> dict:
        r = await self._client.post(
            "/api/admin/utenti",
            json={
                "username": username,
                "password": password,
                "ruolo": ruolo,
                "classe_id": classe_id,
            },
        )
        r.raise_for_status()
        return r.json()

    async def elimina_utente(self, utente_id: int) -> dict:
        r = await self._client.delete(f"/api/admin/utenti/{utente_id}")
        r.raise_for_status()
        return r.json()

    async def get_vocimenu(self) -> list:
        r = await self._client.get("/api/vocimenu")
        r.raise_for_status()
        return r.json()

    async def analizza(self, testo: str) -> dict:
        r = await self._client.post(
            "/api/analisi",
            json={"testo": testo},
        )
        r.raise_for_status()
        return r.json()