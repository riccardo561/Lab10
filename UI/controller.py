import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        try:
            valore_soglia=float(self._view.importo_medio_minimo.value)
            if valore_soglia<0:
                self._view.show_alert('Devi inserire un valore di soglia valido in euro')
            else:
                try:
                    self._model.costruisci_grafo(valore_soglia)
                except Exception as e:
                    print('error',e)
                    return
                self._view.lista_visualizzazione.controls.clear()
                self._view.lista_visualizzazione.controls.append(ft.Text(f'numero di filiali: {self._model.get_num_nodes()}'))
                self._view.lista_visualizzazione.controls.append(ft.Text(f'Numero di collegamenti {self._model.get_num_edges()}'))
                for collegamenti in self._model.get_all_edges():
                    self._view.lista_visualizzazione.controls.append(ft.Text(f'{collegamenti[0].nome} -> {collegamenti[1].nome} -- Importo medio per bonifico: {collegamenti[2]['peso']:.1f}'))
                self._view.page.update()
        except ValueError:
            self._view.show_alert('Devi inserire un numero e non un dato differente!!!')

