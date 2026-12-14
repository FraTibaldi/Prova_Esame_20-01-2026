import copy

import networkx as nx
from database.dao import DAO
from model.connection import Connection


class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists_list = []
        self._artists_dict = {}
        self.load_all_artists()

        self._nodes = []
        self.selected_artist = None


    def load_all_artists(self):
        self._artists_list = DAO.get_all_artists()
        for artista in self._artists_list:
            self._artists_dict[artista.id] = artista

    def load_artists_with_min_albums(self, min_albums):
        self._nodes = DAO.get_artists_with_min_albums(min_albums, self._artists_dict)

    def build_graph(self):
        self._graph.clear()
        self._graph.add_nodes_from(self._nodes)
        edges = DAO.get_edges(self._artists_dict)
        for connection in edges:
            if connection.artist1 in self._graph and connection.artist2 in self._graph:
                self._graph.add_edge(connection.artist1, connection.artist2, weight = connection.weight)

        return self._graph

    def connected_artists(self, artist_id):
        artista_origine = self._artists_dict[artist_id]
        connessi = []
        for artist, dati in self._graph[artista_origine].items():
            connessi.append((artist, dati["weight"]))
        connessi.sort(key = lambda x: x[1], reverse = True) # ordina in modo decrescente in base al peso
        return connessi

    def find_cammino(self, numero_artisti, min_duration, artist_id):
        artista_origine = self._artists_dict[artist_id]
        self._artisti_possibili = DAO.get_artist_with_min_durations(self._artists_dict, min_duration)
        self._migliore = []
        self._peso_max = -1
        if artista_origine in self._artisti_possibili:
            self._ricorsione([artista_origine], 0, numero_artisti)

        return self._migliore, self._peso_max


    def _ricorsione(self, parziale, peso, soglia_artisti):
        if len(parziale) == soglia_artisti and peso > self._peso_max:
            self._peso_max = peso
            self._migliore = copy.deepcopy(parziale)

        ultimo = parziale[-1]
        for vicino in self._graph.neighbors(ultimo):
            if vicino not in parziale and vicino in self._artisti_possibili:
                parziale.append(vicino)
                w = self._graph[ultimo][vicino]["weight"]
                self._ricorsione(parziale, peso + w, soglia_artisti)
                parziale.pop()



