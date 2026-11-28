from mysql.connector import Error
from mysql.connector.errorcode import ER_BAD_DB_ERROR

from database.DB_connect import DBConnect
from model.filiale import Filiale


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_lista_filiali():
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Errore nella connessione al database.")
            return None

        cursore = cnx.cursor(dictionary=True)
        query = """SELECT DISTINCT *
                   FROM filiale f """
        try:
            cursore.execute(query)
            for row in cursore:
                filiale=Filiale(row['id'],row['codice'],row['nome'],row['citta'],row['provincia'],row['latitudine'],row['longitudine'])
                result.append(filiale)
        except Exception as e:
            print(f"Errore durante la query {e}")
        finally:
            cursore.close()
            cnx.close()
        return result
    @staticmethod
    def get_lista_bonifici_direzione_1():
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("Errore nella connessione al database.")
            return None

        cursore = cnx.cursor(dictionary=True)
        query = """SELECT id_filiale_origine,id_filiale_destinazione,count(*) as num_bonifici,sum(importo) as importo_tot
                   FROM bonifico b 
                   GROUP BY id_filiale_origine,id_filiale_destinazione  """
        try:
            cursore.execute(query)
            for row in cursore:
                result[(row['id_filiale_origine'], row['id_filiale_destinazione'])] = [row['num_bonifici'],
                                                                                       row['importo_tot']]
        except Exception as e:
            print(f"Errore durante la query: {e}")
        finally:
            cursore.close()
            cnx.close()
        return result