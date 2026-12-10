"""Exercice 2 : paramètres de requête et filtrage."""
import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# --- Question 1 : URL réellement appelée ---
# requests construit l'URL à partir du dictionnaire params.
reponse = requests.get(f"{BASE_URL}/todos", params={"userId": 3, "completed": "true"})
print(reponse.url)

# --- Question 2 : tâches de l'utilisateur 5 ---
reponse = requests.get(f"{BASE_URL}/todos", params={"userId": 5})
taches = reponse.json()
# "completed" vaut True ou False dans le JSON : on compte les True.
terminees = sum(1 for t in taches if t["completed"])
print(f"Utilisateur 5 : {terminees} terminées, {len(taches) - terminees} non terminées")


# --- Question 3 : pourcentage de tâches terminées par utilisateur ---
def taux(liste_taches):
    """Pourcentage de tâches terminées (0 si la liste est vide)."""
    if not liste_taches:
        return 0.0
    return 100 * sum(1 for t in liste_taches if t["completed"]) / len(liste_taches)


def methode_a(ids):
    """a) Une requête filtrée par utilisateur (10 appels)."""
    resultats = {}
    for uid in ids:
        taches_user = requests.get(f"{BASE_URL}/todos", params={"userId": uid}).json()
        resultats[uid] = taux(taches_user)
    return resultats


def methode_b():
    """b) Une seule requête /todos, puis regroupement en Python."""
    toutes = requests.get(f"{BASE_URL}/todos").json()
    groupes = {}
    for t in toutes:
        groupes.setdefault(t["userId"], []).append(t)
    return {uid: taux(g) for uid, g in groupes.items()}


# Les identifiants viennent de l'API (rien d'écrit en dur) ; cet appel
# n'est pas compté dans la mesure du temps.
ids = [u["id"] for u in requests.get(f"{BASE_URL}/users").json()]

debut = time.perf_counter()
resultat_a = methode_a(ids)
duree_a = time.perf_counter() - debut

debut = time.perf_counter()
resultat_b = methode_b()
duree_b = time.perf_counter() - debut

for uid in sorted(resultat_b):
    print(f"Utilisateur {uid} : {resultat_b[uid]:.1f} % terminées")

print(f"Méthode a (10 requêtes) : {duree_a:.2f} s")
print(f"Méthode b (1 requête)   : {duree_b:.2f} s")
print("Résultats identiques :", resultat_a == resultat_b)

# --- Question 4 : pagination (articles 11 à 20) ---
# _limit = taille de la page, _page = numéro de la page.
reponse = requests.get(f"{BASE_URL}/posts", params={"_limit": 10, "_page": 2})
for article in reponse.json():
    print(f"[{article['id']}] {article['title']}")