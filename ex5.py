"""Exercice 5 : gérer les erreurs (ressource absente, réseau, lenteur, 5xx)."""
import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# --- Question 1 : ressource inexistante ---
reponse = requests.get(f"{BASE_URL}/users/999", timeout=2)
print("Q1 :", reponse.status_code, reponse.json())  # 404 et {}


# --- Question 2 : get_user robuste ---
def get_user(user_id):
    """Renvoie le dictionnaire de l'utilisateur, ou None s'il est introuvable."""
    try:
        reponse = requests.get(f"{BASE_URL}/users/{user_id}", timeout=2)
        reponse.raise_for_status()  # lève HTTPError pour un code 4xx ou 5xx
        return reponse.json()
    except requests.exceptions.HTTPError:
        print(f"Utilisateur {user_id} introuvable (code {reponse.status_code}).")
    # Timeout avant ConnectionError : ConnectTimeout hérite des deux.
    except requests.exceptions.Timeout:
        print("Le serveur met trop de temps à répondre.")
    except requests.exceptions.ConnectionError:
        print("Serveur injoignable.")
    return None


print("Q2 :", get_user(1)["name"])
print("Q2 :", get_user(999))

# --- Question 3 : panne réseau simulée (adresse inexistante) ---
try:
    requests.get("https://jsonplaceholder.invalid", timeout=2)
except requests.exceptions.ConnectionError as erreur:
    print("Q3 : serveur injoignable ->", type(erreur).__name__)

# --- Question 4 : délai maximal (timeout=2 partout) ---
# Pour provoquer un Timeout, on met un délai volontairement ridicule.
try:
    requests.get(f"{BASE_URL}/users", timeout=0.001)
except requests.exceptions.Timeout as erreur:
    print("Q4 : réponse trop lente ->", type(erreur).__name__)


# --- Question 5 : réessais avec attente croissante ---
def appel_api(url, tentatives=3):
    """GET avec réessais (1 s, 2 s, 4 s...) sur erreur réseau ou code 5xx.

    Pas de réessai sur un 404 (ou tout autre 4xx) : la réponse est renvoyée.
    Renvoie None si toutes les tentatives échouent.
    """
    attente = 1
    for essai in range(1, tentatives + 1):
        try:
            reponse = requests.get(url, timeout=2)
        except (requests.exceptions.ConnectionError,
                requests.exceptions.Timeout) as erreur:
            print(f"  essai {essai}/{tentatives} : erreur réseau ({type(erreur).__name__})")
        else:
            if reponse.status_code < 500:
                return reponse  # succès ou erreur client : inutile de réessayer
            print(f"  essai {essai}/{tentatives} : erreur serveur {reponse.status_code}")
        if essai < tentatives:
            print(f"  nouvelle tentative dans {attente} s")
            time.sleep(attente)
            attente *= 2
    print("  échec après toutes les tentatives")
    return None


print("Q5 : 404 (pas de réessai)")
r = appel_api(f"{BASE_URL}/users/999")
print("  code :", r.status_code)

print("Q5 : serveur injoignable (réessais)")
appel_api("https://jsonplaceholder.invalid")

print("Q5 : erreur 500 (réessais)")
appel_api("https://httpbin.org/status/500")