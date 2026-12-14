import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_create_graph(self, e):
        try:
            n_alb = int(self._view.txtNumAlbumMin.value)
        except ValueError:
            self._view.show_alert("Immettere un valore valido, intero")
            return

        if n_alb <= 0:
            self._view.show_alert("Immettere un valore valido, intero positivo")
            return
        self._model.load_artists_with_min_albums(n_alb)
        grafo = self._model.build_graph()
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(
            ft.Text(f"Grafo creato: {grafo.number_of_nodes()} nodi (artisti), {grafo.number_of_edges()} archi"))
        self._view.ddArtist.options.clear()
        self._view.ddArtist.value = None
        self._model.selected_artist = None
        for a in self._model._nodes:
            self._view.ddArtist.options.append(ft.dropdown.Option(text = a.name, key = a.id))

        self._view.ddArtist.disabled = False
        self._view.btnArtistsConnected.disabled = False
        self._view.txtMaxArtists.disabled = False
        self._view.txtMinDuration.disabled = False
        self._view.btnSearchArtists.disabled = False

        self._view.update_page()

    def handle_connected_artists(self, e):
        try:
            artista_id = int(self._view.ddArtist.value)
        except ValueError:
            self._view.show_alert("Selezionare un artista")
            return
        connessi = self._model.connected_artists(artista_id)
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Artisti direttamente collegati all'artista {self._model._artists_dict[artista_id]}"))
        for c, peso in connessi:
            self._view.txt_result.controls.append(ft.Text(f"{str(c)} - Numero di generi in comune: {peso}"))

        self._view.update_page()

    def handle_search_artist(self, e):
        # cerca il cammino con peso massimo da artista e lunghezza pari al valore impostato
        try:
            n_art = int(self._view.txtMaxArtists.value)
        except ValueError:
            self._view.show_alert("Immettere un valore valido, intero maggiore di 1")
            return
        try:
            min_duration = round(float(self._view.txtMinDuration.value), 1)
        except ValueError:
            self._view.show_alert("Immettere un valore valido, decimale maggiore di 0")
            return
        if min_duration <= 0:
            self._view.show_alert("Immettere un valore valido, decimale maggiore di 0")
            return
        if n_art < 1 or n_art > len(self._view.ddArtist.options):
            self._view.show_alert(f"Immettere un valore valido, intero maggiore di 1 e minore di {len(self._view.ddArtist.options)}")
            return
        try:
            artista_id = int(self._view.ddArtist.value)
        except ValueError:
            self._view.show_alert("Selezionare un artista")
            return
        cammino, peso_max = self._model.find_cammino(n_art, min_duration, artista_id)
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Cammino di peso massimo dall'artista {self._model._artists_dict[artista_id]}"))
        self._view.txt_result.controls.append(ft.Text(f"Lunghezza: {len(cammino)}"))
        self._view.txt_result.controls.append(ft.Text(f"peso cammino: {peso_max}"))
        for c in cammino:
            self._view.txt_result.controls.append(ft.Text(f"{str(c)}"))