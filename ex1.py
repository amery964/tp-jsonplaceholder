"""Exercice 1 : première requête GET sur JSONPlaceholder."""
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# --- Question 1 : requête de départ et type renvoyé ---
reponse = requests.get(f"{BASE_URL}/users/1")
print(reponse.status_code)           # 200 = succès
print(type(reponse.json()))          # <class 'dict'>

# --- Question 2 : nom, e-mail et ville de l'utilisateur 1 ---
utilisateur = reponse.json()
# La ville est imbriquée dans "address" : on enchaîne les clés.
print(utilisateur["name"], utilisateur["email"], utilisateur["address"]["city"])


# --- Question 3 : fonction get_user ---
def get_user(user_id):
    """Renvoie le dictionnaire d'un utilisateur."""
    reponse = requests.get(f"{BASE_URL}/users/{user_id}")
    return reponse.json()


print(get_user(2)["name"])

# --- Question 4 : tous les utilisateurs, une ligne chacun ---
reponse = requests.get(f"{BASE_URL}/users")
for u in reponse.json():
    # L'entreprise est imbriquée dans "company".
    print(f"[{u['id']}] {u['name']} - {u['company']['name']}")