"""Fonctions d'appel à l'API JSONPlaceholder (timeout, réessais, erreurs)."""
import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

_nb_requetes = 0  # compteur de requêtes HTTP réellement envoyées


class ErreurAPI(Exception):
    """Erreur claire renvoyée au script appelant."""


def nombre_requetes():
    """Nombre total de requêtes HTTP envoyées depuis le début."""
    return _nb_requetes


def appel_api(url, tentatives=3):
    """GET avec timeout=2 et réessais (1 s, 2 s, 4 s) sur erreur réseau ou 5xx.

    Renvoie la réponse (succès ou erreur 4xx, qui n'est pas réessayée).
    Lève ErreurAPI si toutes les tentatives échouent.
    """
    global _nb_requetes
    attente = 1
    for essai in range(1, tentatives + 1):
        _nb_requetes += 1
        try:
            reponse = requests.get(url, timeout=2)
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
            pass  # erreur réseau : on réessaie
        else:
            if reponse.status_code < 500:
                return reponse
        if essai < tentatives:
            time.sleep(attente)
            attente *= 2
    raise ErreurAPI(f"API injoignable ou en erreur : {url}")


def recuperer(route):
    """Renvoie le JSON d'une route (par exemple 'users')."""
    reponse = appel_api(f"{BASE_URL}/{route}")
    if not reponse.ok:
        raise ErreurAPI(f"Erreur {reponse.status_code} sur /{route}")
    return reponse.json()