import requests

# 🔐 Token que tu viens d'obtenir
TOKEN = "Koi2ClFA1VX3WkYJEZilGPmO3fg"

url = "https://api.francetravail.io/partenaire/offresdemploi/v2/offres/search"

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Accept": "application/json"
}

params = {
    "motsCles": "python",
    "limit": 5
}

response = requests.get(url, headers=headers, params=params)

print("Status:", response.status_code)

data = response.json()

for offre in data.get("resultats", []):
    print("-" * 40)
    print("Intitulé :", offre.get("intitule"))
    print("Entreprise :", offre.get("entreprise", {}).get("nom"))
    print("Lieu :", offre.get("lieuTravail", {}).get("libelle"))
    print("Type contrat :", offre.get("typeContrat"))

response = requests.get(url, headers=headers, params=params)

print("Status:", response.status_code)
print("Response text:", response.text[:300])  # debug safe

if response.status_code == 200:
    data = response.json()
else:
    print("❌ Erreur API — pas de JSON")
    exit()
