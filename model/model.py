from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()
        self._lista_filiali=[]
        self._dizionario_filiali={}
        self._dizionario_collegamenti_non_filtrati={}
        self._risultati_uniti=[]

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()
        self._dizionario_collegamenti_non_filtrati={}
        self._risultati_uniti = []
        self._lista_filiali=[]
        self._dizionario_filiali={}
        try:
                if self._lista_filiali is not None:
                    self._lista_filiali=DAO.get_lista_filiali()
        except Exception as e:
                print(f"Errore nel grafo: {e}")
                self._lista_filiali=[]
        if self._lista_filiali is None:
            self._lista_filiali=[]
        for el in self._lista_filiali:
                self._dizionario_filiali[el.id]=el
        self.G.add_nodes_from(self._lista_filiali)
        if len(self._dizionario_collegamenti_non_filtrati)==0:
            try:
                if self._dizionario_collegamenti_non_filtrati is not None:
                    self._dizionario_collegamenti_non_filtrati=DAO.get_lista_bonifici_direzione_1()
            except Exception as e:
                print(f"Errore nel grafo: {e}")
                self._dizionario_collegamenti_non_filtrati={}
            if self._dizionario_collegamenti_non_filtrati is None:
                self._dizionario_collegamenti_non_filtrati={}
        self._risultati_uniti=self.unisci_risultati(self._dizionario_collegamenti_non_filtrati)
        for collegamenti in self._risultati_uniti:
            try:
                peso = (self._risultati_uniti[collegamenti][1] / self._risultati_uniti[collegamenti][0])
            except Exception as e:
                print(f"Errore nel grafo: {e}")
                peso=None

            if peso>=threshold and peso is not None:
               u=self._dizionario_filiali[collegamenti[0]]
               v= self._dizionario_filiali[collegamenti[1]]
               self.G.add_edge(u, v,peso=peso)

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return len(self.G.edges())

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return len(self._lista_filiali)

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return self.G.edges(data=True) #Data True dice a Python in pratica di restituire anche il peso e non solo gli indici delle filiali

    def unisci_risultati(self, dizionario_collegamenti:dict):
        dizionario_ordinato={}
        for keys in dizionario_collegamenti.keys():
            if keys not in dizionario_ordinato and keys[::-1] not in dizionario_ordinato:
                if keys[::-1] in dizionario_collegamenti:
                    importo_totale=dizionario_collegamenti[keys][1]+dizionario_collegamenti[keys[::-1]][1]
                    numero_bonifici=dizionario_collegamenti[keys[::-1]][0]+dizionario_collegamenti[keys][0]
                    dizionario_ordinato[keys]=[numero_bonifici,importo_totale]
                else:
                    dizionario_ordinato[keys]=dizionario_collegamenti[keys]
        return dizionario_ordinato
