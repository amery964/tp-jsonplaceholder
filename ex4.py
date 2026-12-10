"""Exercice 4 : créer, modifier, supprimer (POST, PUT, PATCH, DELETE)."""
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# --- Question 1 : POST (création) ---
nouvel_article = {"title": "Mon titre", "body": "Mon contenu", "userId": 1}
reponse = requests.post(f"{BASE_URL}/posts", json=nouvel_article, timeout=2)
print("POST   :", reponse.status_code, "| id attribué :", reponse.json()["id"])
# Réponse à écrire ici en commentaire : quel code obtient-on, et pourquoi pas 200 ?

# --- Question 2 : PUT (remplacement complet) puis PATCH (modification partielle) ---
reponse_put = requests.put(
    f"{BASE_URL}/posts/1", json={"title": "Seulement le titre"}, timeout=2
)
reponse_patch = requests.patch(
    f"{BASE_URL}/posts/1", json={"title": "Seulement le titre"}, timeout=2
)
print("PUT    :", reponse_put.status_code, reponse_put.json())
print("PATCH  :", reponse_patch.status_code, reponse_patch.json())
# Réponse à écrire ici : quels champs disparaissent avec PUT ?

# --- Question 3 : DELETE ---
reponse = requests.delete(f"{BASE_URL}/posts/1", timeout=2)
print("DELETE :", reponse.status_code, "| corps :", reponse.text)

# --- Question 5 : en-tête Content-Type explicite ---
entetes = {"Content-Type": "application/json; charset=UTF-8"}
reponse = requests.post(
    f"{BASE_URL}/posts", json=nouvel_article, headers=entetes, timeout=2
)
# reponse.request = la requête envoyée : on y lit les en-têtes réellement transmis.
print("Content-Type envoyé :", reponse.request.headers["Content-Type"])